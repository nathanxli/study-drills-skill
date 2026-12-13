#!/usr/bin/env python3
"""Blind copy of a bank, for a checker who solves the problems without the key.

    python3 blind_copy.py export bank.json -o <scratch folder> [--only u1-p7,u1-p8]
    python3 blind_copy.py compare bank.json <scratch folder>/answers.json [--all] [--only ids]

export  writes two files into the folder:
        blind.json  the problems with everything that reveals the answer
                    removed (correct flags, why, accept, numeric value,
                    solution, rubric, explanation, hints, anchors). Order
                    items and match sides are shuffled and relabelled.
        key.md      what was removed: the keyed answers, whys, explanations,
                    hints, rubrics and model answers, for the same checker to
                    read AFTER it has written its own answers.
        Both files carry their own instructions for the checker.

compare checks the checker's answers.json ({"<id>": answer, ...}) against the
        key. choice/short/numeric/order/match print AGREE or DISAGREE. open
        answers are printed beside the rubric for you to judge; code answers
        are run with check_exercises.py --answers. A problem whose question
        changed after blind.json was written prints STALE: its answer was to
        an older question. (blind.json is looked for next to answers.json.)
        --all treats problems with no answer as failures; --only limits the
        comparison to the listed ids. Exit status 1 if anything disagrees, is
        stale or is unanswered.
"""
import argparse
import json
import os
import random
import re
import sys

FORMATS = {
    "choice": 'the option letter, e.g. "B"; a list like ["A", "C"] if the problem says select all that apply',
    "short": "the answer as a short string",
    "numeric": "a single number, in the unit the problem states",
    "order": 'the item labels in the correct order, e.g. ["c", "a", "b"]',
    "match": 'an object from each left label to a right label, e.g. {"1": "b", "2": "a"}',
    "open": "your full written answer (a complete proof, explanation, translation…)",
    "code": "the complete code that should replace the starter so the task is done",
}


def norm(s):
    s = re.sub(r"[`'\"]", "", str(s).lower())
    s = re.sub(r"\s+", " ", s)
    return re.sub(r"[.\s]+$", "", s).strip()


def shuffled(seed, n):
    """Deterministic permutation, so compare can rebuild it from the id alone."""
    idx = list(range(n))
    rnd = random.Random("study-drills:" + seed)
    rnd.shuffle(idx)
    if n > 1 and idx == list(range(n)):
        idx = idx[1:] + idx[:1]
    return idx


def letters(n, lower=False):
    base = "abcdefghijklmnopqrstuvwxyz" if lower else "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return [base[i] for i in range(n)]


def problems(bank, only=None):
    for u in bank.get("units", []):
        for p in u.get("problems", []):
            if only is None or p.get("id") in only:
                yield u, p


def blind(u, p):
    t = p["type"]
    out = {"id": p["id"], "type": t, "section": u.get("title", ""), "prompt": p["prompt"]}
    if p.get("code"):
        out["code"] = p["code"]
    if t == "choice":
        opts = p["options"]
        multi = bool(p.get("multi")) or sum(1 for o in opts if o.get("correct")) > 1
        out["options"] = dict(zip(letters(len(opts)), [o["text"] for o in opts]))
        out["select"] = "all that apply" if multi else "exactly one"
    elif t == "numeric":
        if p["numeric"].get("unit"):
            out["answer_unit"] = p["numeric"]["unit"]
    elif t == "order":
        perm = shuffled(p["id"], len(p["items"]))
        out["items"] = dict(zip(letters(len(perm), lower=True), [p["items"][k] for k in perm]))
    elif t == "match":
        n = len(p["pairs"])
        lp, rp = shuffled(p["id"] + ":L", n), shuffled(p["id"] + ":R", n)
        out["left"] = dict(zip([str(i + 1) for i in range(n)], [p["pairs"][k][0] for k in lp]))
        out["right"] = dict(zip(letters(n, lower=True), [p["pairs"][k][1] for k in rp]))
    elif t == "code":
        out["lang"] = p.get("lang", "")
        out["starter"] = p["starter"]
    out["answer_format"] = FORMATS[t]
    return out


def clip(text, n=90):
    text = re.sub(r"\s+", " ", str(text)).strip()
    return text if len(text) <= n else text[:n - 1] + "…"


def key_md(pairs):
    """Everything the blind copy leaves out, for the checker's second pass."""
    out = ["# Answer key to check\n",
           "You have already written your answers. Do not change them now. Read this key against the "
           "source and your own work, and report only real problems:\n",
           "- a keyed answer you still believe is wrong (say why, from the source or by computing);",
           "- a statement in a why, explanation, hint, rubric or model answer that the source contradicts "
           "or does not support;",
           "- a proof or derivation step that does not follow, an unstated assumption, a misused "
           "definition or quantifier;",
           "- a rubric point that the prompt never asks for, or that only one of several valid routes "
           "could earn.\n",
           "Math is LaTeX between dollar signs.\n"]
    for u, p in pairs:
        t = p["type"]
        out.append("## %s [%s] %s\n" % (p["id"], t, clip(p["prompt"])))
        if t == "choice":
            for lab, o in zip(letters(len(p["options"])), p["options"]):
                out.append("- %s%s %s\n  why: %s" % (lab, " (KEY)" if o.get("correct") else "", clip(o["text"], 70),
                                                      o.get("why", "")))
        elif t == "short":
            out.append("Key: %s" % " | ".join(p["accept"]))
        elif t == "numeric":
            n = p["numeric"]
            out.append("Key: %s ± %s %s" % (n["value"], n.get("tol", 0), n.get("unit", "")))
        elif t == "order":
            out.append("Key order:\n" + "\n".join("%d. %s" % (i + 1, it) for i, it in enumerate(p["items"])))
        elif t == "match":
            out.append("Key pairs:\n" + "\n".join("- %s → %s" % (a, b) for a, b in p["pairs"]))
        elif t == "open":
            out.append("Rubric:\n" + "\n".join("- %s" % r for r in p["rubric"]))
            out.append("\nModel answer:\n\n%s" % p["solution"])
        if p.get("explanation"):
            out.append("\nExplanation: %s" % p["explanation"])
        for i, h in enumerate(p.get("hints") or []):
            out.append("Hint %d: %s" % (i + 1, h))
        out.append("")
    return "\n".join(out)


def cmd_export(args):
    bank = load(args.bank)
    only = set(args.only.split(",")) if args.only else None
    pairs = list(problems(bank, only))
    items = [blind(u, p) for u, p in pairs]
    if only and len(items) != len(only):
        missing = only - set(i["id"] for i in items)
        sys.exit("blind_copy: no such problem id: %s" % ", ".join(sorted(missing)))
    doc = {
        "subject": bank.get("title", ""),
        "instructions": (
            "Solve every problem yourself, with the source you were given open as your reference. Compute "
            "rather than guess, and run code if you need to. Write your answers as one JSON object mapping "
            "each problem id to your answer in that problem's answer_format. Add an entry \"<id>:note\" "
            "when a problem is ambiguous, has no correct option or more than one defensible option, cannot "
            "be answered from the source, or only makes sense with the source open (it cites a numbered "
            "result, a listing or a figure without saying what it states). Still give your best answer."
        ),
        "problems": items,
    }
    text = json.dumps(doc, ensure_ascii=False, indent=1)
    if not args.out:
        print(text)
        return
    if args.out.endswith(".json"):
        blind_path = args.out
    else:
        blind_path = os.path.join(args.out, "blind.json")
    key_path = os.path.join(os.path.dirname(os.path.abspath(blind_path)), "key.md")
    write(blind_path, text + "\n")
    write(key_path, key_md(pairs))
    print("wrote %s (%d problems, answers removed) and %s" % (blind_path, len(items), key_path))


def as_list(x):
    if isinstance(x, str):
        return [s for s in re.split(r"[\s,;]+", x.strip()) if s]
    return list(x) if isinstance(x, (list, tuple)) else [x]


def compare_one(p, ans):
    """Return (verdict, detail). verdict: AGREE, DISAGREE, REVIEW."""
    t = p["type"]
    if t == "choice":
        want = sorted(letters(len(p["options"]))[i] for i, o in enumerate(p["options"]) if o.get("correct"))
        got = sorted(str(a).strip().upper()[:1] for a in as_list(ans))
        return ("AGREE" if want == got else "DISAGREE"), "key %s, checker %s" % ("".join(want), "".join(got))
    if t == "short":
        ok = any(norm(a) == norm(ans) for a in p["accept"])
        return ("AGREE" if ok else "DISAGREE"), "key %r, checker %r" % (p["accept"][0], ans)
    if t == "numeric":
        try:
            x = float(str(ans).replace(",", "").split()[0])
        except (ValueError, IndexError):
            return "DISAGREE", "checker's answer %r is not a number" % (ans,)
        v, tol = p["numeric"]["value"], p["numeric"].get("tol", 0)
        ok = abs(x - v) <= tol
        return ("AGREE" if ok else "DISAGREE"), "key %s ±%s, checker %s" % (v, tol, x)
    if t == "order":
        perm = shuffled(p["id"], len(p["items"]))
        labels = letters(len(perm), lower=True)
        want = [labels[perm.index(k)] for k in range(len(perm))]
        got = [str(a).strip().lower() for a in as_list(ans)]
        if want == got:
            return "AGREE", "all %d items in order" % len(want)
        text = dict((labels[j], p["items"][perm[j]]) for j in range(len(perm)))
        return "DISAGREE", "\n            key:    %s\n            checker: %s" % (
            " | ".join(p["items"]), " | ".join(text.get(g, "?" + g) for g in got))
    if t == "match":
        n = len(p["pairs"])
        lp, rp = shuffled(p["id"] + ":L", n), shuffled(p["id"] + ":R", n)
        rl = letters(n, lower=True)
        want = dict((str(i + 1), rl[rp.index(lp[i])]) for i in range(n))
        got = dict((str(k).strip(), str(v).strip().lower()) for k, v in (ans or {}).items()) \
            if isinstance(ans, dict) else {}
        wrong = [k for k in want if got.get(k) != want[k]]
        if not wrong:
            return "AGREE", "all %d pairs" % n
        return "DISAGREE", "; ".join(
            "%r: key %r, checker %r" % (p["pairs"][lp[int(k) - 1]][0], p["pairs"][lp[int(k) - 1]][1],
                                        p["pairs"][rp[rl.index(got[k])]][1] if got.get(k) in rl else got.get(k))
            for k in wrong)
    return "REVIEW", ""


def cmd_compare(args):
    bank = load(args.bank)
    answers = load(args.answers)
    if not isinstance(answers, dict):
        sys.exit("blind_copy: answers file must be a JSON object {id: answer}")
    blind_path = os.path.join(os.path.dirname(os.path.abspath(args.answers)), "blind.json")
    exported = None
    if os.path.isfile(blind_path):
        exported = dict((q.get("id"), q) for q in load(blind_path).get("problems", []))
    bad = stale = seen = agreed = 0
    agree, review = [], []
    only = set(args.only.split(",")) if args.only else None
    for u, p in problems(bank, only):
        pid = p["id"]
        note = answers.get(pid + ":note")
        if pid not in answers:
            if args.all:
                print("MISSING   %s [%s] no answer from the checker" % (pid, p["type"]))
                bad += 1
            continue
        seen += 1
        if exported is not None and exported.get(pid) != blind(u, p):
            print("STALE     %s [%s] the question changed after the blind copy was written, so this answer "
                  "was to an older version" % (pid, p["type"]))
            stale += 1
            continue
        verdict, detail = compare_one(p, answers[pid])
        if verdict == "REVIEW":
            review.append((p, answers[pid], note))
            continue
        agreed += verdict == "AGREE"
        if verdict == "AGREE" and not note:
            agree.append(pid)
            continue
        if verdict == "DISAGREE":
            bad += 1
        print("%-9s %s [%s] %s" % (verdict, pid, p["type"], detail))
        if note:
            print("          checker's note: %s" % note)
    if agree:
        print("AGREE     %s" % ", ".join(agree))
    for p, ans, note in review:
        print("\nREVIEW    %s [%s]" % (p["id"], p["type"]))
        if note:
            print("  checker's note: %s" % note)
        if p["type"] == "open":
            print("  rubric:")
            for r in p["rubric"]:
                print("    - %s" % r)
            print("  checker's answer:\n    %s" % str(ans).replace("\n", "\n    "))
        else:
            print("  -> run by: check_exercises.py <bank> --answers <answers.json>")
    known = set(p["id"] for _, p in problems(bank))
    extra = [k for k in answers if not k.endswith(":note") and k not in known]
    if extra:
        print("\nunknown ids in answers: %s" % ", ".join(extra))
    print("\n%d solved by the checker: %d agree, %d disagree or missing, %d stale, %d to review (open, code)"
          % (seen, agreed, bad, stale, len(review)))
    if stale:
        print("STALE: export those ids again (--only) and have them solved again, unless the change is "
              "exactly the rewording the checker asked for.")
    if any(p["type"] == "open" for p, _, _ in review):
        print("REVIEW (open): a competent answer written from the prompt should earn every rubric point. "
              "If the checker's misses one, fix the prompt or the rubric.")
    sys.exit(1 if bad or stale else 0)


def write(path, text):
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        sys.exit("blind_copy: cannot read %s: %s" % (path, e))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd")
    sub.required = True
    e = sub.add_parser("export", help="write blind.json (no answers) and key.md (what was removed)")
    e.add_argument("bank")
    e.add_argument("-o", "--out", help="scratch folder to write blind.json and key.md into")
    e.add_argument("--only", help="comma-separated problem ids (for newly added problems)")
    e.set_defaults(fn=cmd_export)
    c = sub.add_parser("compare", help="compare the checker's answers with the key")
    c.add_argument("bank")
    c.add_argument("answers")
    c.add_argument("--all", action="store_true", help="treat problems missing from answers as failures")
    c.add_argument("--only", help="comma-separated problem ids to compare")
    c.set_defaults(fn=cmd_compare)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Blind copies of a bank, for solving problems independently of the answer key.

    python3 blind_copy.py export bank.json -o blind.json [--only u1-p7,u1-p8]
    python3 blind_copy.py compare bank.json answers.json

export  writes the problems with everything that reveals the answer removed:
        no correct flags, why, accept, numeric value, solution, rubric,
        explanation, hints or anchors. Order items and match sides are
        shuffled and relabelled, because the bank lists them in the correct
        order. Give blind.json (and nothing else from the bank) to a solver.

compare checks the solver's answers.json ({"<id>": answer, ...}) against the
        key. choice/short/numeric/order/match are compared mechanically and
        print AGREE or DISAGREE. open and code answers are printed for review:
        judge open answers against the rubric yourself, and run code answers
        with check_exercises.py --answers answers.json.
        Exit status 1 if anything disagrees or is unanswered.

Answer formats the solver must use (also written into blind.json):
  choice   "B", or ["A", "C"] when the problem says select all that apply
  short    the answer as a string
  numeric  a number, in the unit the problem states
  order    the item labels in the correct order, e.g. ["c", "a", "b"]
  match    {"1": "b", "2": "a", ...}  (left label -> right label)
  open     the full written answer
  code     the complete replacement for the starter code
"""
import argparse
import json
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
    out = {"id": p["id"], "type": t, "unit": u.get("title", ""), "prompt": p["prompt"]}
    if p.get("code"):
        out["code"] = p["code"]
    if t == "choice":
        opts = p["options"]
        multi = bool(p.get("multi")) or sum(1 for o in opts if o.get("correct")) > 1
        out["options"] = dict(zip(letters(len(opts)), [o["text"] for o in opts]))
        out["select"] = "all that apply" if multi else "exactly one"
    elif t == "numeric":
        if p["numeric"].get("unit"):
            out["unit"] = p["numeric"]["unit"]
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
        out["file"] = p.get("file", "")
        out["starter"] = p["starter"]
    out["answer_format"] = FORMATS[t]
    return out


def cmd_export(args):
    bank = load(args.bank)
    only = set(args.only.split(",")) if args.only else None
    items = [blind(u, p) for u, p in problems(bank, only)]
    if only and len(items) != len(only):
        missing = only - set(i["id"] for i in items)
        sys.exit("blind_copy: no such problem id: %s" % ", ".join(sorted(missing)))
    doc = {
        "subject": bank.get("title", ""),
        "instructions": (
            "Solve every problem on your own. Reply with one JSON object mapping each problem id to "
            "your answer in that problem's answer_format. If a problem is ambiguous, has no correct "
            "option, has more than one defensible option, or cannot be answered as written, still give "
            "your best answer and add an entry \"<id>:note\" saying what is wrong with it."
        ),
        "problems": items,
    }
    text = json.dumps(doc, ensure_ascii=False, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print("wrote %s (%d problems, answers removed)" % (args.out, len(items)))
    else:
        print(text)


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
        return ("AGREE" if want == got else "DISAGREE"), "key %s, solver %s" % ("".join(want), "".join(got))
    if t == "short":
        ok = any(norm(a) == norm(ans) for a in p["accept"])
        return ("AGREE" if ok else "DISAGREE"), "key %r, solver %r" % (p["accept"][0], ans)
    if t == "numeric":
        try:
            x = float(str(ans).replace(",", "").split()[0])
        except (ValueError, IndexError):
            return "DISAGREE", "solver answer %r is not a number" % (ans,)
        v, tol = p["numeric"]["value"], p["numeric"].get("tol", 0)
        ok = abs(x - v) <= tol
        return ("AGREE" if ok else "DISAGREE"), "key %s ±%s, solver %s" % (v, tol, x)
    if t == "order":
        perm = shuffled(p["id"], len(p["items"]))
        labels = letters(len(perm), lower=True)
        want = [labels[perm.index(k)] for k in range(len(perm))]
        got = [str(a).strip().lower() for a in as_list(ans)]
        return ("AGREE" if want == got else "DISAGREE"), "key %s, solver %s" % (" ".join(want), " ".join(got))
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
            "%r: key %r, solver %r" % (p["pairs"][lp[int(k) - 1]][0], p["pairs"][lp[int(k) - 1]][1],
                                        p["pairs"][rp[rl.index(got[k])]][1] if got.get(k) in rl else got.get(k))
            for k in wrong)
    return "REVIEW", ""


def cmd_compare(args):
    bank = load(args.bank)
    answers = load(args.answers)
    if not isinstance(answers, dict):
        sys.exit("blind_copy: answers file must be a JSON object {id: answer}")
    bad = 0
    review = []
    seen = 0
    for u, p in problems(bank):
        pid = p["id"]
        note = answers.get(pid + ":note")
        if pid not in answers:
            if args.all:
                print("MISSING   %s [%s] no answer from the solver" % (pid, p["type"]))
                bad += 1
            continue
        seen += 1
        verdict, detail = compare_one(p, answers[pid])
        if verdict == "REVIEW":
            review.append((p, answers[pid], note))
            continue
        if verdict == "DISAGREE":
            bad += 1
        print("%-9s %s [%s] %s" % (verdict, pid, p["type"], detail))
        if note:
            print("          solver note: %s" % note)
            if verdict == "AGREE":
                print("          ^ agreed but flagged a problem: read the note")
    for p, ans, note in review:
        print("\nREVIEW    %s [%s]" % (p["id"], p["type"]))
        if note:
            print("  solver note: %s" % note)
        if p["type"] == "open":
            print("  rubric:")
            for r in p["rubric"]:
                print("    - %s" % r)
            print("  solver's answer:\n    %s" % str(ans).replace("\n", "\n    "))
            print("  -> A competent independent answer should earn every rubric point. If it misses one,\n"
                  "     the prompt does not ask for that point or the rubric is idiosyncratic: fix one of them.")
        else:
            print("  -> run: check_exercises.py <bank> --answers <answers.json> --only %s" % p["id"])
    extra = [k for k in answers if not k.endswith(":note") and k not in set(p["id"] for _, p in problems(bank))]
    if extra:
        print("\nunknown ids in answers: %s" % ", ".join(extra))
    print("\n%d compared, %d disagree or missing, %d need review" % (seen, bad, len(review)))
    sys.exit(1 if bad else 0)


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
    e = sub.add_parser("export", help="write the problems without their answers")
    e.add_argument("bank")
    e.add_argument("-o", "--out")
    e.add_argument("--only", help="comma-separated problem ids (for newly added problems)")
    e.set_defaults(fn=cmd_export)
    c = sub.add_parser("compare", help="compare a solver's answers with the key")
    c.add_argument("bank")
    c.add_argument("answers")
    c.add_argument("--all", action="store_true", help="treat problems missing from answers as failures")
    c.set_defaults(fn=cmd_compare)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()

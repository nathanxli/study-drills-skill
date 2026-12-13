#!/usr/bin/env python3
"""Optional second checker using Jev, TypeSafe's one-pass decision model.

    python3 jev_check.py ambiguity bank.json [--only u1-p7,u1-p8]
    python3 jev_check.py grade bank.json answers.json      # answers: {"<id>": "written answer"}

The skill runs this only when the learner asked for Jev in their request; it
is off by default. It then needs both environment variables below; without
them it prints one "skipped" line and exits 0, and the skill carries on:

    JEV_API_KEY    the provider's API key
    JEV_BASE_URL   the provider, e.g. https://api.aimlapi.com  or  https://openrouter.ai
                   (or the full URL of its decisions endpoint)
    JEV_MODEL      optional; defaults to the provider's floating Jev id

Jev returns typed answers with calibrated probabilities instead of text
(API: POST {state, questions:{key:{type, instructions, criteria}}} ->
answers:{key:{...}}; see https://docs.aimlapi.com/api-references/decision-models/typesafe/jev
and https://openrouter.ai/docs/guides/features/decisions).

ambiguity  For each single-answer choice problem, asks which option is correct,
           with the options behind neutral labels A, B, C…. Flags the problem
           if Jev's top answer is not the key or the runner-up's probability is
           above --second (default 0.25). Select-all problems get one yes/no
           question per option instead.

grade      For each written answer, asks one yes/no question per rubric item:
           does the answer state this point? Prints yes / no / borderline;
           borderline (0.3–0.7) and unanswered items go to Claude for the call.
           Problems that ask for a proof are skipped: whether a proof is valid
           is never Jev's call.

Every request carries exactly one question. Jev answers all questions of a
request in a single pass, so bundled questions colour each other.
A refusal, an error or a missing answer is "not answered", never a pass.
--dry-run prints the requests without sending them (works without a key).
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

PROOF_RE = re.compile(r"\b(prove|proof|disprove|show that|derive|derivation)\b", re.I)


def endpoint_and_model():
    base = os.environ.get("JEV_BASE_URL", "").strip().rstrip("/")
    on_openrouter = "openrouter.ai" in base
    if base.endswith("/decisions"):
        url = base
    elif on_openrouter:
        url = re.sub(r"/api(/v1|/alpha)?$", "", base) + "/api/alpha/decisions"
    else:
        url = re.sub(r"/v1$", "", base) + "/v1/decisions"
    model = os.environ.get("JEV_MODEL", "").strip() or ("~typesafe/jev-latest" if on_openrouter else "typesafe/jev")
    return url, model


def ask(state, question, dry=False):
    """Send ONE question. Returns the typed answer dict, or {"type": "unanswered", "why": ...}."""
    url, model = endpoint_and_model()
    body = {"model": model, "state": state, "questions": {"q": question}}
    if dry:
        return {"type": "dry-run", "request": body}
    data = json.dumps(body).encode("utf-8")
    last = ""
    for attempt in range(3):
        req = urllib.request.Request(url, data=data, method="POST", headers={
            "Authorization": "Bearer " + os.environ["JEV_API_KEY"],
            "Content-Type": "application/json",
        })
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                doc = json.loads(r.read().decode("utf-8"))
            ans = (doc.get("answers") or {}).get("q")
            if not isinstance(ans, dict) or ans.get("type") != question["type"]:
                kind = ans.get("type") if isinstance(ans, dict) else "missing"
                return {"type": "unanswered", "why": "answer was %s" % kind}
            return ans
        except urllib.error.HTTPError as e:
            last = "HTTP %d %s" % (e.code, e.read().decode("utf-8", "replace")[:200])
            if e.code not in (408, 429, 500, 502, 503, 504):
                break
        except (urllib.error.URLError, OSError, ValueError) as e:
            last = str(e)
        time.sleep(1.5 * (attempt + 1))
    return {"type": "unanswered", "why": last}


def problem_state(p):
    state = {"question": p["prompt"]}
    if p.get("code"):
        state["code"] = p["code"]
    return state


def ambiguity_jobs(p):
    opts = p["options"]
    labels = [chr(65 + i) for i in range(len(opts))]
    multi = bool(p.get("multi")) or sum(1 for o in opts if o.get("correct")) > 1
    state = problem_state(p)
    if not multi:
        q = {"type": "choice",
             "instructions": "Which option is the correct answer to the question?",
             "criteria": dict((lab, o["text"]) for lab, o in zip(labels, opts))}
        return [("choice", None, state, q)]
    jobs = []
    for lab, o in zip(labels, opts):
        s = dict(state)
        s["option"] = o["text"]
        jobs.append(("noul", lab, s,
                     {"type": "noul", "instructions": "Is this option a correct answer to the question?"}))
    return jobs


def cmd_ambiguity(args, pool):
    bank = load(args.bank)
    only = set(args.only.split(",")) if args.only else None
    probs = [p for u in bank["units"] for p in u["problems"]
             if p["type"] == "choice" and (only is None or p["id"] in only)]
    flagged = 0
    for p in probs:
        jobs = ambiguity_jobs(p)
        results = list(pool.map(lambda j: ask(j[2], j[3], args.dry_run), jobs))
        if args.dry_run:
            for r in results:
                print(json.dumps(r["request"], ensure_ascii=False))
            continue
        opts = p["options"]
        key = [chr(65 + i) for i, o in enumerate(opts) if o.get("correct")]
        problems_found = []
        if jobs[0][0] == "choice":
            a = results[0]
            if a["type"] != "choice":
                problems_found.append("not answered (%s): unchecked" % a.get("why", a["type"]))
            else:
                probs_ = sorted(a["probabilities"].items(), key=lambda kv: -kv[1])
                top = a["choice"]
                second = [kv for kv in probs_ if kv[0] != top][:1]
                summary = ", ".join("%s %.2f" % kv for kv in probs_)
                if top != key[0]:
                    problems_found.append("Jev picks %s, key is %s (%s)" % (top, key[0], summary))
                elif second and second[0][1] > args.second:
                    problems_found.append("option %s is also plausible to Jev (%s)" % (second[0][0], summary))
        else:
            for (kind, lab, _, _), a in zip(jobs, results):
                if a["type"] != "noul":
                    problems_found.append("option %s not answered (%s): unchecked" % (lab, a.get("why", a["type"])))
                    continue
                pr, is_key = a["noul"], lab in key
                if 0.3 <= pr <= 0.7:
                    problems_found.append("option %s is borderline (p(correct)=%.2f, key says %s)"
                                          % (lab, pr, "correct" if is_key else "wrong"))
                elif (pr > 0.5) != is_key:
                    problems_found.append("option %s: Jev says %s (%.2f), key says %s"
                                          % (lab, "correct" if pr > 0.5 else "wrong", pr,
                                             "correct" if is_key else "wrong"))
        if problems_found:
            flagged += 1
            print("FLAG  %s  %s" % (p["id"], "; ".join(problems_found)))
        else:
            print("ok    %s" % p["id"])
    if not args.dry_run:
        print("\n%d choice problems checked, %d flagged" % (len(probs), flagged))
        print("A flag means: reread the question as a learner would, then rewrite or drop it. "
              "Jev disagreeing is evidence of ambiguity, not proof that the key is wrong.")
    sys.exit(1 if flagged else 0)


def cmd_grade(args, pool):
    bank = load(args.bank)
    answers = load(args.answers)
    out = []
    for u in bank["units"]:
        for p in u["problems"]:
            text = answers.get(p["id"])
            if p["type"] != "open" or not isinstance(text, str) or not text.strip():
                continue
            if PROOF_RE.search(p["prompt"]):
                out.append({"id": p["id"], "skipped": "asks for a proof or derivation: Claude grades it"})
                continue
            state = {"question": p["prompt"], "answer": text.strip()}
            if p.get("code"):
                state["code"] = p["code"]
            jobs = [{"type": "noul",
                     "instructions": "Does the answer state or clearly show this point? Point: " + r,
                     "criteria": {"true": "The answer makes this point, in any wording.",
                                  "false": "The answer does not make this point, or contradicts it."}}
                    for r in p["rubric"]]
            results = list(pool.map(lambda q: ask(state, q, args.dry_run), jobs))
            if args.dry_run:
                for r in results:
                    print(json.dumps(r["request"], ensure_ascii=False))
                continue
            items = []
            for r, a in zip(p["rubric"], results):
                if a["type"] != "noul":
                    items.append({"rubric": r, "verdict": "claude", "why": "not answered: %s" % a.get("why", a["type"])})
                    continue
                pr = a["noul"]
                verdict = "claude" if args.low <= pr <= args.high else ("yes" if pr > args.high else "no")
                items.append({"rubric": r, "p_yes": round(pr, 3), "verdict": verdict})
            out.append({"id": p["id"], "items": items})
    if not args.dry_run:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        print('\nverdict "claude" = borderline or unanswered: decide it yourself from the answer and the '
              "model answer. Treat yes/no as a first pass and overrule it when the answer plainly shows otherwise.",
              file=sys.stderr)


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        sys.exit("jev_check: cannot read %s: %s" % (path, e))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true", help="print the requests instead of sending them")
    sub = ap.add_subparsers(dest="cmd")
    sub.required = True
    a = sub.add_parser("ambiguity", help="is exactly one option of each choice problem defensible?")
    a.add_argument("bank")
    a.add_argument("--only", help="comma-separated problem ids")
    a.add_argument("--second", type=float, default=0.25, help="flag if the runner-up exceeds this (default 0.25)")
    a.set_defaults(fn=cmd_ambiguity)
    g = sub.add_parser("grade", help="pre-grade written answers against their rubrics")
    g.add_argument("bank")
    g.add_argument("answers")
    g.add_argument("--low", type=float, default=0.3)
    g.add_argument("--high", type=float, default=0.7)
    g.set_defaults(fn=cmd_grade)
    args = ap.parse_args()

    if not args.dry_run and not (os.environ.get("JEV_API_KEY") and os.environ.get("JEV_BASE_URL")):
        print("jev_check: skipped (JEV_API_KEY and JEV_BASE_URL are not both set)")
        sys.exit(0)
    with ThreadPoolExecutor(max_workers=4) as pool:
        args.fn(args, pool)


if __name__ == "__main__":
    main()

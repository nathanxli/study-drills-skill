#!/usr/bin/env python3
"""Run every code problem's tests against its starter and its solution.

    python3 check_exercises.py path/to/bank.json                  # all code problems
    python3 check_exercises.py path/to/bank.json --only u2-p7,u2-p8   # ids that are not code problems are skipped
    python3 check_exercises.py path/to/bank.json --write-solutions
    python3 check_exercises.py path/to/bank.json --answers answers.json   # the checker's code
    python3 check_exercises.py path/to/bank.json --learner        # grade mode: run the files as they are

For each code problem the bank gives: file (relative to the bank's folder),
run (the exact test command, executed in the exercises project root), starter
and solution. This script always works on a temporary copy of the project
(without build output), so nothing in the learner's folder is touched or
created, and checks that

  1. the file contains the starter code verbatim,
  2. the tests FAIL on the starter (the tail of the output is printed: read it
     and confirm they fail for the reason the problem is about, not because
     of a typo or a missing dependency),
  3. the tests PASS once the starter is replaced by the solution. The solution
     must therefore be a complete replacement for the starter.

--write-solutions also writes each passing solution to
<project>/solutions/<file name>, as the reference copy for the learner.
--learner is grade mode: it runs each command once on the learner's files as
they are (in the temporary copy) and reports, per problem,
  PASS / FAIL with the test output,
  NOT ATTEMPTED when the file still holds the starter unchanged,
  and a note when the file differs from the reference copy in solutions/
  outside the part the learner was asked to edit (the tests may have changed).
Its exit status is 0: a learner's failing test is a result, not an error.

Exit status 1 if any check fails.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

SKIP_DIRS = ("target", ".git", "__pycache__", ".pytest_cache", ".mypy_cache", "build", "dist", ".gradle")


def squash(s):
    return "\n".join(ln.rstrip() for ln in s.replace("\r\n", "\n").strip().split("\n"))


def swap(body, starter, replacement):
    """Replace the starter inside the file body; tolerate trailing-space drift."""
    if starter in body:
        return body.replace(starter, replacement, 1)
    sb, ss = squash(body), squash(starter)
    if ss in sb:
        return sb.replace(ss, squash(replacement), 1) + "\n"
    return None


def norm(s):
    return "\n".join(ln.rstrip() for ln in s.replace("\r\n", "\n").split("\n"))


def outside_edits(body, reference, solution):
    """True if body differs from the reference copy outside the solution region,
    None if that cannot be told."""
    ref, sol = norm(reference), norm(solution).strip()
    i = ref.find(sol)
    if not sol or i < 0:
        return None
    pre, suf, nb = ref[:i].strip(), ref[i + len(sol):].strip(), norm(body).strip()
    return not (nb.startswith(pre) and nb.endswith(suf))


def run(cmd, cwd, timeout):
    try:
        r = subprocess.run(cmd, shell=True, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           timeout=timeout)
        return r.returncode, r.stdout.decode("utf-8", "replace")
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"").decode("utf-8", "replace")
        return 124, out + "\n[timed out after %ds]" % timeout


def tail(text, n):
    """The lines that say why a run failed, then the end of the output."""
    lines = text.rstrip().split("\n")
    if len(lines) <= n + 12:
        return "\n".join("      | " + ln for ln in lines)
    # the first block that names the failure (compiler error, panic, traceback, assertion) ...
    first = next((i for i, ln in enumerate(lines)
                  if re.search(r"^error|panicked at|Traceback|AssertionError|^FAIL:|^ERROR:|Exception", ln)), None)
    shown = []
    if first is not None and first < len(lines) - n:
        shown = lines[first:min(first + 12, len(lines) - n)] + ["..."]
    # ... then the end of the output
    return "\n".join("      | " + ln for ln in shown + lines[-n:])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("bank")
    ap.add_argument("--root", help="exercises project root (default: <bank folder>/exercises)")
    ap.add_argument("--only", help="comma-separated problem ids")
    ap.add_argument("--answers", help="JSON {id: code}: test this code instead of the bank's solutions")
    ap.add_argument("--write-solutions", action="store_true")
    ap.add_argument("--learner", action="store_true", help="run the tests on the real files as they are")
    ap.add_argument("--timeout", type=int, default=300, help="seconds per test command (default 300)")
    ap.add_argument("--lines", type=int, default=6, help="lines from the end of the output to show per run")
    args = ap.parse_args()

    with open(args.bank, encoding="utf-8") as f:
        bank = json.load(f)
    bank_dir = os.path.dirname(os.path.abspath(args.bank))
    root = os.path.abspath(args.root) if args.root else os.path.join(bank_dir, "exercises")
    only = set(args.only.split(",")) if args.only else None
    probs = [p for u in bank.get("units", []) for p in u.get("problems", [])
             if p.get("type") == "code" and (only is None or p.get("id") in only)]
    if only:
        known = set(p.get("id") for u in bank.get("units", []) for p in u.get("problems", []))
        if only - known:
            sys.exit("check_exercises: no such problem id: %s" % ", ".join(sorted(only - known)))
    if not probs:
        print("no code problems to check")
        return
    if not os.path.isdir(root):
        sys.exit("check_exercises: exercises project not found: %s" % root)

    answers = None
    if args.answers:
        with open(args.answers, encoding="utf-8") as f:
            answers = json.load(f)
        missing = [p["id"] for p in probs if not isinstance(answers.get(p["id"]), str)]
        probs = [p for p in probs if p["id"] not in missing]
    else:
        missing = []

    bad = 0
    for pid in missing:
        print("FAIL  %s  the answers file has no code for this problem" % pid)
        bad += 1
    tmp = tempfile.mkdtemp(prefix="study-drills-")
    work = os.path.join(tmp, "exercises")
    shutil.copytree(root, work, symlinks=True, ignore=shutil.ignore_patterns(*SKIP_DIRS))
    if args.learner:
        try:
            skipped = 0
            for p in probs:
                pid = p["id"]
                rel = os.path.relpath(os.path.join(bank_dir, p["file"]), root)
                path = os.path.join(work, rel)
                body = None
                if not rel.startswith("..") and os.path.isfile(path):
                    with open(path, encoding="utf-8", errors="replace") as f:
                        body = f.read()
                if body is not None and squash(p["starter"]) in squash(body):
                    print("NOT ATTEMPTED  %s  %s still holds the starter unchanged" % (pid, p["file"]))
                    skipped += 1
                    continue
                code, out = run(p["run"], work, args.timeout)
                print("%s  %s  `%s`" % ("PASS" if code == 0 else "FAIL", pid, p["run"]))
                print(tail(out, args.lines if code else 4))
                bad += code != 0
                refpath = os.path.join(root, "solutions", os.path.basename(rel))
                if body is not None and os.path.isfile(refpath):
                    with open(refpath, encoding="utf-8", errors="replace") as f:
                        changed = outside_edits(body, f.read(), p["solution"])
                    if changed:
                        print("      note: %s differs from solutions/%s outside the part to edit. "
                              "Check that the tests are still the original ones before trusting this result."
                              % (p["file"], os.path.basename(rel)))
            done = len(probs) - skipped
            print("\n%d of %d attempted exercises passing%s"
                  % (done - bad, done, ", %d not attempted" % skipped if skipped else ""))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        sys.exit(0)  # a learner's failing test is a result, not an error

    try:
        for p in probs:
            pid = p["id"]
            rel = os.path.relpath(os.path.join(bank_dir, p["file"]), root)
            if rel.startswith(".."):
                print("FAIL  %s  file %s is outside the exercises project %s" % (pid, p["file"], root))
                bad += 1
                continue
            path = os.path.join(work, rel)
            if not os.path.isfile(path):
                print("FAIL  %s  file not found: %s" % (pid, p["file"]))
                bad += 1
                continue
            with open(path, encoding="utf-8") as f:
                original = f.read()
            candidate = answers[pid] if answers is not None else p["solution"]
            solved = swap(original, p["starter"], candidate)
            if solved is None:
                print("FAIL  %s  %s does not contain the starter code verbatim" % (pid, p["file"]))
                bad += 1
                continue

            if answers is None:
                code, out = run(p["run"], work, args.timeout)
                if code == 0:
                    print("FAIL  %s  tests PASS on the starter: they do not test the task  `%s`" % (pid, p["run"]))
                    bad += 1
                else:
                    print("ok    %s  starter fails (exit %d). Confirm this is the intended reason:" % (pid, code))
                    print(tail(out, args.lines))

            with open(path, "w", encoding="utf-8") as f:
                f.write(solved)
            code, out = run(p["run"], work, args.timeout)
            label = "checker's code" if answers is not None else "solution"
            if code != 0:
                print("FAIL  %s  tests fail on the %s (exit %d)  `%s`" % (pid, label, code, p["run"]))
                print(tail(out, args.lines + 10))
                bad += 1
            else:
                print("ok    %s  %s passes" % (pid, label))
                if args.write_solutions and answers is None:
                    dest = os.path.join(root, "solutions", os.path.basename(rel))
                    os.makedirs(os.path.dirname(dest), exist_ok=True)
                    with open(dest, "w", encoding="utf-8") as f:
                        f.write(solved)
                    print("      wrote %s" % os.path.relpath(dest, bank_dir))
            with open(path, "w", encoding="utf-8") as f:
                f.write(original)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print("\n%d code problems checked, %d failed" % (len(probs) + len(missing), bad))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

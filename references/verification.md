# Checking a bank

A wrong answer key is worse than no problem: the learner trusts the page, so a bad key teaches the error and marks the person who got it right wrong. You wrote the key, so rereading it proves little: you will agree with yourself. The check that counts is one independent reader who has the source and the problems but not your answers.

Keep it in proportion. This is one pass to catch wrong keys, second defensible options and claims the source does not make. It is not an audit, and it does not have to be perfect.

## 1. Export

```
python3 scripts/validate_bank.py <bank> --draft && python3 scripts/blind_copy.py export <bank> -o <scratch>
```

`--draft` skips the checks on the built page, which does not exist yet. `export` writes `<scratch>/blind.json` (the problems with every answer, why, explanation, hint and rubric removed, order and match items shuffled) and `<scratch>/key.md` (what was removed). `<scratch>` is a temporary folder outside the learner's folder.

The checker also needs the source as a file: the `<scratch>/source.txt` that `page_outline.py --text -o` wrote, or the learner's own file (name the pages or section), or what they pasted, saved to `<scratch>/source.txt`.

## 2. One checker

Start one subagent with this prompt, and nothing else from the bank or your own reasoning:

> You are checking practice problems against their source. Read only the files named here, keep any file you create inside `<scratch>`, and do not search the web.
>
> 1. Read the source: `<source file>` (`<which pages or section, if not all of it>`).
> 2. Read `<scratch>/blind.json` and follow the instructions in it. Write your answers to `<scratch>/answers.json`.
> 3. Only after that file is written, read `<scratch>/key.md` and follow the instructions in it.
>
> Reply with only the list of problems step 3 found (the problem id, then one or two sentences each), or "no problems found".

Wait for its reply before comparing: `answers.json` appears before the checker has finished reading the key.

The checker solves with the source open on purpose: it then tests the key against what the source says, including on material no model knows by heart. Its notes also flag problems that only make sense with the source open.

**No subagent tool?** Export, put the bank out of mind, solve from `blind.json` and the source yourself, and write `answers.json` before you look at the key again. It is a weaker check: say "self-checked" in the hand-over.

## 3. Meanwhile: what only you can do

- **Numbers.** Recompute every `numeric.value` in Python from the numbers in the prompt, unit conversions included, along with the numbers inside explanations, hints and distractors. One script for the whole bank. `tol` must admit an answer rounded at an intermediate step and exclude the answers that the likely mistakes produce. Enumerate counting problems by brute force.
- **Code.** `python3 scripts/check_exercises.py <bank> --write-solutions` runs each test on a temporary copy, once with the starter and once with the solution. The starter must fail for the reason the problem is about (read the printed output: a missing import or "no tests ran" is not the reason), and the solution must pass. Also run every snippet a non-code problem depends on and paste the real output into the bank. If the toolchain is missing, say so in the hand-over.
- **Anchors.** Each label names the passage that covers that problem's idea. (`--check-links` in the build step tests that the URLs and fragments exist.)

## 4. Compare and settle

```
python3 scripts/blind_copy.py compare <bank> <scratch>/answers.json --all && python3 scripts/check_exercises.py <bank> --answers <scratch>/answers.json && python3 scripts/build_quiz.py <bank> && python3 scripts/validate_bank.py <bank> --browser --check-links
```

That is the comparison and the build (SKILL.md step 6) in one line: when the checker agrees everywhere and its code passes, the page is built and validated straight away. The line stops at the first part that fails; settle what it shows, then run the rest. Read the output even when it runs through: an open answer or a checker's note can still call for a fix and a rebuild.

- **AGREE:** passed.
- **DISAGREE:** work out who is right from the source passage, computing anything computable. Then:
  - the key was wrong → fix the key *and* the explanation and whys that argued for it;
  - the problem is ambiguous or underspecified → rewrite the stem or options so the intended answer is the only one;
  - the checker slipped on a clear problem → keep it;
  - you cannot tell → drop the problem.
- **A checker's note,** even on a problem that agrees, is a defect report. Act on it.
- **`short` disagreements** are often a format mismatch (`x + 1` against `x+1`). A learner will hit it too: add the variant to `accept`, tighten the prompt's format instruction, or change the type.
- **REVIEW (open):** the checker's answer is printed beside the rubric. A competent answer written from the prompt should earn every point. If it misses one, the prompt does not ask for that point or the rubric is idiosyncratic: change one of them. A valid proof by another route must be able to earn every point too.
- **Code:** if the checker's code, written from the prompt alone, fails the tests, the prompt leaves out something the tests demand. Fix the prompt or the tests.
- **The checker's reply** lists what it found wrong in the key: unsupported claims, proof steps that do not follow, hints or explanations that are false. Check each against the source and fix the ones that hold. A proof that does not survive is repaired or its problem dropped.

Never change a key just to match the checker; work out who is right.

**After fixing.** A problem whose *question* you changed (prompt, code, options, items or pairs) beyond the rewording the checker itself asked for gets one more solve: `export --only <ids>`, a fresh checker with the same prompt, `compare --only <ids>`. You do not have to keep track: `compare` prints **STALE** for any problem whose question no longer matches what the checker saw. Changes to a why, explanation, hint, rubric or model answer need no new solve. A problem that still disagrees after its second solve is dropped. Dropping is a normal outcome; write a replacement (and check it) only if the unit falls below six.

A fix that changes what a problem asks, or its options, items or pairs, in a page the learner already has needs a new id (see writing-problems.md).

## 5. Say how it was checked

The hand-over always carries one line on this, taken from the last line `compare` printed: "Checked by an independent solve against the source: 8 of 8 agree after one fix." If a step did not run (no subagent, no toolchain, no browser), say which instead of leaving it out.

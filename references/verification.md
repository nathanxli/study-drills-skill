# Verifying a bank

A wrong answer key is worse than no problem: the learner trusts the page, so a bad key teaches the error and punishes the person who got it right. Nothing reaches the learner until it has passed the checks here. A problem that fails is **fixed and re-checked, or dropped**. It is never shipped with a doubt about its key attached, and never "fixed" by editing the key to match whoever disagreed without working out who was right.

`scripts/validate_bank.py` checks structure. This file is about whether the content is right, which a schema cannot see.

## Contents

- [Order of work](#order-of-work)
- [1. Solve independently](#1-solve-independently)
- [2. Numeric answers](#2-numeric-answers)
- [3. Code](#3-code)
- [4. Multiple choice](#4-multiple-choice)
- [5. Order and match](#5-order-and-match)
- [6. Open problems and proofs](#6-open-problems-and-proofs)
- [7. Source fidelity](#7-source-fidelity)
- [Optional: Jev as a second checker](#optional-jev-as-a-second-checker)
- [After a fix, and when adding problems later](#after-a-fix-and-when-adding-problems-later)

## Order of work

1. Run `validate_bank.py <bank> --draft` and clear the structural failures, so the later steps work on a well-formed bank. `--draft` skips the checks on the built page, which at this point does not exist or (when adding to an existing bank) is older than the bank.
2. Start the independent solve (step 1 below). While it runs, do steps 2–7 yourself.
3. Compare, fix or drop, re-verify what changed.
4. Build, then validate again with `--browser --check-links` (SKILL.md step 6).

Fixes you make in steps 2–7 land after the blind copy was exported. A changed prompt, code, option, item or pair must be solved blind again (`export --only <ids>`, a fresh solver, `compare --only <ids>`). A changed why, explanation, hint, rubric or model answer needs no new solve, because the solver never saw those.

When problems were appended to an existing bank, verify only the new ones: `blind_copy.py export`, `compare` and `proofs`, `check_exercises.py` and `jev_check.py ambiguity` take `--only id,id`. `validate_bank.py` always checks the whole bank.

## 1. Solve independently

You wrote the key, so you cannot check it by rereading: you will agree with yourself. Someone who sees only the problem has to solve it.

```
python3 scripts/blind_copy.py export <bank.json> -o <scratch>/blind.json
```

The blind copy has the prompts, code, options, shuffled order items and shuffled match sides. It has no correct flags, whys, accepted answers, values, solutions, rubrics, explanations, hints, anchors or file paths. Write it to a scratch folder outside the learner's folder (`<scratch>` below: a temporary directory), and do not tell the solver where the learner's folder is.

**Give it to a subagent** with a prompt along these lines, and nothing else from the bank, the source or your reasoning:

> Read `<scratch>/blind.json`. It holds practice problems on `<subject>` without their answers. Solve every problem independently and carefully; compute rather than guess, and run code if you need to, keeping any files you create inside `<scratch>`. Work from your own knowledge: do not search the web and do not read any file other than `blind.json`. Write your answers to `<scratch>/answers.json` as one JSON object `{"<id>": answer}`, using each problem's `answer_format`. If a problem is ambiguous, has no correct option, has more than one defensible option, or cannot be answered as written, give your best answer and add `"<id>:note"` explaining the defect.

The solver works without the source on purpose: it shows whether each problem stands on its own.

Then:

```
python3 scripts/blind_copy.py compare <bank.json> <scratch>/answers.json --all
python3 scripts/check_exercises.py <bank.json> --answers <scratch>/answers.json
```

- **AGREE** with no note: this check is passed.
- **DISAGREE:** work out who is right by going back to the source and, for anything computable, computing it. Then:
  - the key was wrong → fix the key *and* the explanation and whys that argued for it;
  - the solver was wrong because the problem is ambiguous or underspecified → rewrite the stem or options so the intended answer is the only one;
  - the solver was wrong through its own slip, and the problem is clear → keep it, and note for yourself why it is clear;
  - you cannot tell → drop the problem.
- **A note** on any problem, even one that agrees, is a defect report. Read it and act on it.
- **`short` disagreements** are often a format mismatch (the solver wrote `x + 1`, the key wants `x+1`). That means a learner will hit it too: add the variant to `accept`, tighten the prompt's format instruction, or change the type.
- **REVIEW (open):** the solver's answer is printed beside the rubric. A competent independent answer should earn every rubric point. If it misses one, the prompt does not ask for that point or the rubric is idiosyncratic: change one of them. If the solver's answer contradicts the model answer, find out which is wrong.
- **REVIEW (code):** `check_exercises.py --answers` runs the solver's code against the tests. If code written from the prompt alone fails them, the prompt leaves out something the tests demand (or the tests demand something unstated). Fix the prompt or the tests.

A solver that knows the subject but not the source will sometimes miss a question that depends on the source's particular framing or numbering. That is information too: a good problem is answerable by anyone who learned the material properly. A prompt that leans on "Theorem 2.1.10" must also say what the theorem states, and a question about a view must name who holds it.

Agreement is weaker evidence when the source is famous enough that the solver knows it by heart: it then confirms the key matches the source, but says less about ambiguity. Steps 4 and 5 carry more of the weight for such sources.

**No subagent tool available?** Export the blind copy, put the bank out of mind, and solve from the blind copy alone, writing `answers.json` before you look at the key again. It is a weaker check, so lean harder on steps 2–7, and say in the hand-over that the bank was self-checked.

## 2. Numeric answers

Recompute every `numeric.value` in Python, from the numbers in the prompt, including unit conversions. Do it for numbers inside explanations, hints and distractors too.

```
python3 -c "import math; print(math.sqrt(2*9.8*1.5*math.sin(math.radians(30))))"
```

- The computed value, rounded as the prompt asks, must equal `value`.
- `tol` must admit an answer rounded at an intermediate step, and must exclude every distractor-style wrong answer (forgot the square root, used degrees as radians).
- The prompt states every constant used and the unit to answer in.
- For counting and combinatorics problems, enumerate by brute force rather than trusting a formula.
- For limits, sums and integrals, evaluate numerically at large $n$ or with small steps as a sanity check on the exact answer.

## 3. Code

```
python3 scripts/check_exercises.py <bank.json> --write-solutions
```

For every `code` problem this runs the `run` command on a temporary copy of `exercises/`: once with the starter, once with the starter replaced by the bank's `solution`.

- **The starter must fail**, and for the stated reason. The script prints the failing output; read it. "error[E0382]: borrow of moved value" on a use-after-move exercise is the stated reason. A missing import, a typo in the test, or a "no tests ran" is not.
- **The solution must pass.** `--write-solutions` then writes the passing file into `exercises/solutions/`.
- The solution uses only what the source has covered so far.
- The tests check what the prompt states, including its edge cases, and nothing it does not state.

Also run, with the real toolchain, every snippet that a non-code problem depends on: predicted outputs, "does it compile" verdicts, traced values, error messages quoted in a `why`. Paste real output into the bank; do not predict it. When the behaviour in question is not directly observable (when memory is freed, the order of evaluation), run an instrumented stand-in: for Rust drop order, a struct whose `Drop` prints; for evaluation order, functions that print as they are called. If the toolchain is not installed, say so in the hand-over and treat those problems with extra suspicion, or prefer problems you can check.

## 4. Multiple choice

For each `choice` problem, argue for every distractor as its strongest advocate would:

- Could a well-informed person defend it under a reasonable reading of the stem? Is it "technically true" in an edge case? Does it depend on a version, a jurisdiction, a convention, or a school of thought the stem does not fix?
- If yes: tighten the stem, replace the option, or drop the question. A question with a second defensible option is never shipped.
- For select-all, apply the test to each option separately: each must be clearly in or clearly out.
- Check the key is not given away by length, grammar or a lone hedge, and that the correct option is not always in the same position.
- Each `why` must be a true statement in its own right and must address the reason someone would pick that option.

## 5. Order and match

- **Order:** the sequence must be the only correct one. Look for steps that are simultaneous, interchangeable, or ordered only by convention; for a timeline, check each date in the source and make sure no two items share one. If two items could swap, merge them, remove one, or change the shape.
- **Match:** try every left against every right. Each left must fit exactly one right and each right exactly one left, under the wording as written. Vague rights ("a kind of copy") are the usual culprits.

The independent solver is a strong test for both: its items arrive shuffled.

## 6. Open problems and proofs

- The model answer must itself earn every rubric point, and the prompt must ask for every rubric point.
- **Proofs are checked line by line.** For each step ask what justifies it: a definition, an earlier result in the source, or algebra. Check the quantifiers (is $M$ chosen before $n$? does it depend only on $\epsilon$?), the direction of every inequality, the edge cases ($n = 0$, empty set, division by zero), and that no step uses the conclusion. Test the claim numerically on a few cases where that makes sense.
- Then have a second reader check them. `python3 scripts/blind_copy.py proofs <bank.json> -o <scratch>/proofs.md` writes each open problem's statement and model answer. Give that file to one fresh subagent (not the blind solver), and put above it what a checker cannot know: the source's definitions and conventions where they matter (does $\mathbb{N}$ start at 1? is the inequality strict?), the results the proofs may cite, and any result a problem forbids. Ask it to check every proof step by step and report any step that does not follow, any unstated assumption, and any error. A proof that does not survive is fixed (and re-checked) or the problem dropped.
- When a proof has more than one natural route, the rubric must accept each of them (see writing-problems.md). The blind solver often takes a different route from yours; if its valid proof cannot earn every rubric point, the rubric is the thing to fix.
- A counterexample must be verified, not just named: show it meets the hypotheses and violates the conclusion.
- The proof may use only what the source has established by that section, and must use the source's definitions.

## 7. Source fidelity

Go through the bank with the source open:

- **Every claim** in an explanation, `why`, hint, rubric and model answer is something the source says or that follows directly from it. Where the source hedges ("some historians argue"), the bank hedges.
- **Every anchor** points at a passage that actually covers the idea the problem tests: the label matches a real heading, page, timestamp or slide, and the URL loads and lands there. `validate_bank.py --check-links` tests that each URL loads and each fragment exists; whether the passage is the right one is for you to judge.
- **Where the source contradicts itself or is plainly wrong**, do not build a problem on that passage. If the idea is essential and the rest of the source settles which reading is right, use that reading and say so in the explanation in one sentence ("one sentence in §2 gives 1882; the article's own timeline and the rest of the text give 1894").
- **Nothing outside the scope** of the unit is required to answer, and no solution uses later material.
- **`from: "source"`** problems keep the source's content. `from: "generated"` is everything else.
- For a topic with no source given, check claims against the public reference you anchored to, and say in the overview that the problems were not checked against a source the learner supplied.

## Optional: Jev as a second checker

Jev is TypeSafe's one-pass decision model. It returns typed answers (yes/no, a choice, a score) with calibrated probabilities instead of text, which makes it a cheap, differently-built second opinion. It is off by default: use `scripts/jev_check.py` only when the learner turned Jev on for this request (see "Option: Jev" in SKILL.md). It then needs `JEV_API_KEY` and `JEV_BASE_URL` in the environment. When they are not set, the script prints "skipped" and exits 0: tell the learner in one line which variables to set, and carry on without it.

```
python3 scripts/jev_check.py ambiguity <bank.json> [--only ids]
python3 scripts/jev_check.py grade <bank.json> <answers.json>      # grade mode only
```

- **Ambiguity check** (after step 4): each single-answer `choice` problem is sent with its options behind neutral labels A, B, C…. A problem is flagged if Jev's top answer is not the key, or if the runner-up's probability is above about 0.25. Treat a flag like a solver disagreement: reread the question as a learner would, then fix or drop it. Jev disagreeing is evidence of ambiguity, not proof that the key is wrong.
- **Rubric pre-grading** (grade mode): for each written answer, one yes/no question per rubric item ("does the answer state …?"). Probabilities above 0.7 and below 0.3 are a first pass; anything from 0.3 to 0.7, and anything unanswered, is yours to decide from the answer itself. You are still the grader: overrule Jev whenever the answer plainly shows otherwise.
- **One question per request.** Jev answers everything in a request in a single pass, so bundled questions influence each other. The script already sends them separately; keep it that way if you change it.
- **Never use Jev to judge whether a proof is valid**, and never to generate anything. It can tell you whether an answer *mentions* a step, not whether the argument holds. The script skips problems that ask for a proof or derivation; you check those.
- A refusal, an error or a missing answer means "not checked", never "passed".

The script speaks the Decisions API as documented for AI/ML API (`POST /v1/decisions`) and OpenRouter (`POST /api/alpha/decisions`). Both take `{model, state, questions}` and return `answers` keyed like the questions. If a provider changes that shape, reread its docs before editing the script.

## After a fix, and when adding problems later

- A fixed problem goes back through the checks that apply to it; a rewritten `choice` is solved blind again (`--only`).
- If a fix changes what the problem asks, or its options, items or pairs, it gets a new id (see [writing-problems.md](writing-problems.md)).
- Dropping a problem is a normal outcome. If a unit falls below six, write a replacement and verify it; do not pad with a weak one.
- Appended problems ("more", "harder", "target my misses") are verified with `--only` on the new ids. Existing problems are left alone unless the learner reports one as wrong, in which case verify that one again from scratch.

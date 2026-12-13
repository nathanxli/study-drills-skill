---
name: study-drills
description: Turns a learning source (a textbook chapter or PDF, a documentation page or site, lecture notes, slides or transcripts, a syllabus, or just a topic name) into an interactive practice set - a self-grading quiz.html whose problems link back to the source, plus a runnable exercises project with tests when the subject involves code. Use it whenever the user wants to practise, be quizzed or be drilled on material they are learning, for example "make practice problems for chapter 3", "quiz me on this documentation", "turn these lecture notes into exercises", "drill me on X", "give me exercises for this section", "next unit" or "build unit 3". Also use it whenever a message begins "Using the study-drills skill on" - that is a request pasted from an existing quiz page asking for more problems, harder problems, problems aimed at misses, or grading. Do not use it for ordinary questions about a topic, or for explaining, summarising, or writing notes or flashcards.
---

# Study drills

Turn a learning source into practice the learner can do right after reading it: a quiz page with immediate feedback, and for programming a project of exercises with tests.

The learner reads the source; this skill makes them use what they read. People who learn from books and docs tend to over-invest in notes and under-invest in practice, so everything here is aimed at getting them to a good problem quickly and telling them honestly whether they solved it.

## Ground rules

These were decided on purpose. Do not revisit them with the learner.

1. **The source is the content. Write no lesson text.** The only prose you write is a brief overview recapping what the material covers, a short setup section (only when something must be installed or run), and one or two sentences of motivation at the start of each unit. Explanations say why an answer is the answer; they do not re-teach.
2. **Every problem links back to the source** through an `anchor`: page, section heading, timestamp or slide, with a URL when one exists, so the learner can reread the exact passage. If the input was only a topic name, mark the problems `from: "generated"`, anchor them to the best public reference you can find, and say in the overview that the problems were not checked against a source the learner gave.
3. **The source's own problems come first.** If it has exercises, choose the good ones, tag them `from: "source"`, and write the solutions and grading data they lack. Most sources have none; then generate.
4. **Natural shapes, not forced variety.** For each idea use whichever problem shape tests it best. There is no mix to hit. One guardrail: if the topic involves producing something (code, a proof, a derivation, a translation, an argument), at least one problem must require producing it.
5. **6–10 problems per unit** unless the learner asks for more.
6. **Nothing long-term.** No progress files, spaced repetition or review schedules. The page keeps answers in the browser's localStorage and that is all.
7. **Solutions are visible in the page.** That is fine for self-study; do not hide or obfuscate them.
8. **Hints:** every coding, bug-fix, proof, derivation and other long-form problem gets 2–3 stepped hints, from a nudge to nearly the answer. Short problems get a hint only when it genuinely helps.

## What you produce

A folder, by default `<topic>-drills/` in the current directory:

```
ownership-drills/
  bank.json          the problems (you write this)
  quiz.html          built from bank.json; never edited by hand
  exercises/         only when there are code problems: a runnable project
    solutions/         reference solutions
  README.md          only for large inputs: the unit plan
```

For book-sized sources use one quiz per chapter and keep the units of a chapter together: `ch04.bank.json` builds `ch04.html`. All chapters share one `exercises/` project.

## Workflow

### 1. Ingest

Read the source itself, all of the part you will build from. Do not write problems from memory of a well-known book: editions differ, and anchors and fidelity depend on the actual text.

- **Web page or docs:** fetch it. Collect the heading ids so anchors can link to `page#fragment`. For a docs site or online book, fetch the table of contents for the plan and only the pages of the units you are about to build.
- **PDF:** read the relevant pages and keep the page numbers (the printed ones if they differ from the file's).
- **EPUB or text:** keep chapter and heading names.
- **Lecture transcript or slides:** keep timestamps or slide numbers.
- **Topic name or syllabus with no source:** find the best public reference (official documentation, an open textbook, an encyclopedia article), read it, and use it for anchors. See ground rule 2.
- **Cannot reach the source** (no network, paywall, unreadable file): say so and ask the learner to paste or attach the part they want. Do not quietly fall back to memory.

Then split what you read into **units**. A unit is roughly one study sitting: about one section of a book, one docs page, one lecture segment. For each unit note its title, its anchor, the 3–6 ideas that matter most, and whether the source has exercises for it.

### 2. Scope

- One topic or section → one unit, built now.
- A few sections, a chapter or a single lecture → a few units, built now, in one quiz file.
- A whole book, course, docs site or subject → write the full unit plan to `README.md` and build only the first unit, or the one the learner named. "Next unit" or "build unit X" builds more later.

Say what you are building in one line ("Building unit 1 of 14: §4.1 What Is Ownership?") and carry on. Do not ask for confirmation.

For a large input the README is short:

```markdown
# Rust Book drills

Source: The Rust Programming Language (https://doc.rust-lang.org/book/)

| # | Unit | Source | File | Status |
| - | - | - | - | - |
| 1 | What is ownership? | §4.1 | ch04.html | built |
| 2 | References and borrowing | §4.2 | ch04.html | not built |
| 3 | The slice type | §4.3 | ch04.html | not built |

Ask for "next unit" or "build unit 3" to add more.
```

### 3. Draft the bank

Read [references/writing-problems.md](references/writing-problems.md) before drafting: it has the quality rules and, just as important, how the page grades each type. Use [references/problem-types.md](references/problem-types.md) as the menu of shapes and the relevant section of [references/subject-guide.md](references/subject-guide.md) for the subject's natural shapes and pitfalls.

For each unit:

1. List the 3–6 ideas that matter most. Those are what gets tested; incidental facts are not.
2. If the source has exercises for the unit, pick the good ones first.
3. For each idea choose the shape that tests it best. Important ideas can have two problems from different angles.
4. Order the problems roughly from easy to hard.
5. Write every explanation, and a `why` for every multiple-choice option, wrong ones especially: the `why` is what the learner reads after a wrong pick.
6. Give each problem its `anchor`, and long-form problems their 2–3 hints.

The format is documented in the comment at the top of [templates/quiz.html](templates/quiz.html); read it. [examples/bank.example.json](examples/bank.example.json) is a small complete bank that uses every type. The parts that are easy to get wrong:

- `title` is the localStorage key. Once a file exists, never change it.
- `file` is the page's path as the learner will name it, for example `ownership-drills/quiz.html`. The page puts it into the requests the learner pastes back.
- Problem ids are `<unit id>-p<n>`: `u1-p1`, `u1-p2`… New problems continue the numbering and a number is never reused.
- Text fields are Markdown-lite with `$math$`. In JSON every LaTeX backslash is doubled (`"$\\frac{1}{n}$"`), and every `$` starts math, so write money as "USD 40".
- `order` items are written in the correct order; the page shuffles them. `match` right-hand sides are plain text and must be unique.
- `short` answers are matched almost exactly and `numeric` reads the first number typed. Say in the prompt what form the answer takes.

The three pieces of prose: `overview` (what the material covers, in two to four sentences, and "read it first"), `setup` (only if needed), and each unit's `intro` (one or two sentences on why this unit is worth the effort).

### 4. Coding subjects

Create `exercises/` as a minimal project in the source's language with its standard test tool: one test target per code problem, starter files containing the starter code, and each problem's `run` field set to the exact command for its test. The recipes, and the reason Rust needs one target per exercise, are in the Programming section of [references/subject-guide.md](references/subject-guide.md). `solutions/` is written for you by the check in step 5.

Run every code snippet that any problem depends on, including predicted outputs and "does it compile" questions, with the real toolchain.

### 5. Verify

Follow [references/verification.md](references/verification.md). This step decides whether the learner can trust the page, so do all of it:

- an independent solve by a subagent that sees only the problems (`scripts/blind_copy.py`), compared with the key;
- every numeric value recomputed in Python;
- every code problem's tests failing on the starter and passing on the solution (`scripts/check_exercises.py --write-solutions`);
- every distractor argued for, every order and match checked for a second valid answer;
- every model proof checked line by line;
- every claim and anchor checked against the source;
- if `JEV_API_KEY` and `JEV_BASE_URL` are set, `scripts/jev_check.py ambiguity`. If they are not, skip it without comment.

Fix or drop whatever fails. Never ship a problem with a known doubt, and replace dropped problems if the unit falls below six.

### 6. Build and validate

```
python3 scripts/build_quiz.py <folder>/bank.json
python3 scripts/validate_bank.py <folder>/bank.json --browser
```

Paths to `scripts/` are relative to this skill's folder. `build_quiz.py` injects the bank into the template and escapes `</`. `validate_bank.py` exits non-zero and lists every failure; fix the bank, rebuild, and run it again until it is clean. Read the warnings too: each is either fixed or consciously left. `--browser` loads the page once in headless Chrome or Chromium when one is installed, and reports problems that did not render or math that failed.

Never edit the HTML by hand. Always change `bank.json` and rebuild.

### 7. Hand over

A few lines, no more:

- the path of the quiz file to open;
- the units built (and, for a large input, how many remain and that the plan is in `README.md`);
- the setup line, if there is one;
- what to ask for next: "next unit", or the "More practice" panel at the bottom of the page.

If a verification step could not be run (no toolchain, no subagent, source unreachable), say which in one line.

## Requests pasted from the page

The page's "More practice" panel writes a request for the learner to paste. It begins "Using the study-drills skill on `<file>` (`<title>`):", then gives the ask, the unit, the learner's result on every problem with their wrong answers, their written answers, and the paths of the exercise files.

Find the bank next to the named page: `quiz.html` ↔ `bank.json`, `ch04.html` ↔ `ch04.bank.json`. If only the page survives, recover the bank with `scripts/build_quiz.py --extract <page> -o <bank>`. If you no longer have the source in context, read the relevant section again before writing anything; new problems need anchors and fidelity like the first ones.

**More like these.** Write the requested number of new problems for the unit at the same level. Cover ideas of the unit that are untested or thinly tested first, then give tested ideas a new scenario. Do not duplicate existing problems.

**Harder.** Write problems on the upper rungs of the difficulty ladder (see writing-problems.md), building on what the learner got right: unfamiliar scenarios, two ideas combined, edge cases, less scaffolding, more to produce. Harder never means more obscure.

**Target my misses.** For each problem marked wrong, partly correct or "looked at the solution", work out the idea it tested and, from the learner's wrong answer, what they probably believe instead (for a `choice`, the picked option's `why` names it). Write a new scenario that tests the same idea and would catch the same misunderstanding. A rewording of the missed problem does not count: the learner has now seen its answer. If there are fewer misses than problems requested, approach each missed idea from more than one angle. If there are no misses, say so and offer harder problems instead.

For all three: append to the matching unit in the bank, continuing the id numbering; keep `title` and every existing problem untouched; add exercise files for new code problems; then rebuild, validate, and verify **only the new problems** (`--only <ids>` on the scripts). Tell the learner to reload the page. Their earlier answers are still there.

**Grade my answers.** Grade, in chat, and change nothing in the folder unless asked.

- Written answers: grade each against its rubric and model answer. For every rubric point say whether the answer earns it, quoting the part of the answer that does or naming what is missing, and say what would make the answer complete. Credit correct answers that take a different route from the model answer. Check proofs line by line yourself: a proof that mentions every rubric step can still be invalid, and a valid proof can take another route.
- Coding answers: run `python3 scripts/check_exercises.py <bank> --learner`, which runs each exercise's test on the learner's files as they are. Report pass or fail per exercise; for a failure, read their code and explain what is wrong without simply pasting the solution.
- If `JEV_API_KEY` and `JEV_BASE_URL` are set, `scripts/jev_check.py grade` can pre-grade rubric items; you make the final call on anything borderline, and on everything involving a proof.
- Be specific and honest. "Mostly right" helps nobody; "you chose $M$ before fixing $\epsilon$, so $M$ cannot depend on it" does.

## Later requests without a paste

- **"Next unit" / "build unit X":** read the plan in `README.md`, read that unit's part of the source, and run the workflow from step 3 for it. Append the unit to its chapter's bank (or start the next chapter's file), update the README status, and verify the new unit only.
- **"More problems on …":** treat as "more like these" for that unit.
- **A problem is wrong or unclear:** verify it again from scratch. If it is wrong, fix it (with a new id if what it asks has changed), rebuild, and say what changed.

## Files in this skill

- [references/problem-types.md](references/problem-types.md): the menu of problem shapes by subject, each with when it fits, when it does not, the template type it maps to, and a strong and a weak example.
- [references/subject-guide.md](references/subject-guide.md): per subject, the natural shapes, the pitfalls and an example in bank format; and the recipe for the exercises project.
- [references/writing-problems.md](references/writing-problems.md): how the page grades each type, distractors, explanations, rubrics, hints, anchors, the difficulty ladder, text formatting, id rules.
- [references/verification.md](references/verification.md): how to check a bank before showing it, including the optional Jev checker.
- [templates/quiz.html](templates/quiz.html): the page template. The schema is in the comment at its top. Do not modify it.
- [examples/bank.example.json](examples/bank.example.json): a small complete bank using every type.
- `scripts/build_quiz.py`: bank + template → page; `--extract` recovers a bank from a page.
- `scripts/validate_bank.py`: schema and quality checks, page-in-sync check, optional headless load; non-zero exit on failure.
- `scripts/blind_copy.py`: `export` a bank without answers for independent solving; `compare` the solver's answers with the key.
- `scripts/check_exercises.py`: starter must fail, solution must pass; `--write-solutions`; `--answers` to test a solver's code; `--learner` to run the learner's files when grading.
- `scripts/jev_check.py`: optional ambiguity check and rubric pre-grading with Jev; skips itself when not configured.

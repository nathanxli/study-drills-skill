---
name: study-drills
license: MIT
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

## Option: Jev

Jev is a third-party decision model that can act as an extra checker. It is **off by default**. Turn it on for a request only when the learner asks for it there: the word `jev` given as an argument (`/study-drills jev <source>`), or words like "use Jev" or "with Jev" anywhere in their message, including a line added to a request pasted from the page. Without that, do not run `scripts/jev_check.py`, even when its environment variables are set, and do not mention it.

When it is on, run it at the two places marked below (the ambiguity check in step 5, rubric pre-grading in "Grade my answers") and say in the hand-over that it was used. It needs `JEV_API_KEY` and `JEV_BASE_URL` in the environment; if the script reports that they are missing, tell the learner in one line which to set and carry on with the ordinary checks. It sends problem text, and in grading the learner's written answers, to the provider the learner configured. Details are in [references/verification.md](references/verification.md).

## What you produce

A folder in the current directory, named for the topic (`rust-ownership-drills/`, `ww1-causes-drills/`; `rust-book-drills/` for a whole book):

```
rust-ownership-drills/
  bank.json          the problems (you write this)
  quiz.html          built from bank.json; never edited by hand
  exercises/         only when there are code problems: a runnable project
    solutions/         reference copies of the solved exercise files
  README.md          only when units are planned but not built yet: the unit plan
```

One bank and one page hold every unit of a topic, a section, an article or a single chapter. Only when the plan spans several chapters (a whole book, course or docs site) is there one pair per chapter, `ch04.bank.json` building `ch04.html`, with all chapters sharing one `exercises/` project. Never rename a file once it is built.

## Workflow

### 1. Ingest

Read the source itself, all of the part you will build from. Do not write problems from memory of a well-known book: editions differ, and anchors and fidelity depend on the actual text.

- **Web page or docs:** fetch it. `python3 scripts/page_outline.py <url or saved file>` lists every linkable id on the page with the text that follows it, which gives you the page's outline and the `#fragment`s for anchors; with `--links` it lists the page's links instead, which is how to read a table of contents. A chapter's landing page is often a stub whose sections are separate pages: find them through the table of contents. For a page that changes (a wiki), note the date you read it in the overview.
- **PDF:** read the relevant pages and keep the page numbers (the printed ones if they differ from the file's).
- **EPUB or text:** keep chapter and heading names.
- **Lecture transcript or slides:** keep timestamps or slide numbers.
- **Topic name or syllabus with no source:** find the best public reference (official documentation, an open textbook, an encyclopedia article), read it, and use it for anchors. See ground rule 2.
- **Cannot reach the source** (no network, paywall, unreadable file): say so and ask the learner to paste or attach the part they want. Do not quietly fall back to memory.

How much to read depends on the request: for one section or topic, all of it; for a chapter or an article, enough of every section to plan it and all of the part you build now; for a book, course or docs site, the table of contents and only the pages you build now.

### 2. Scope

Work is divided into **units**. A unit is one study sitting, which 6–10 problems can cover, and by default it is **one section in the source's own division**: a numbered section of a book (§4.1), one docs page, one lecture, one top-level section of a long article. A topic given without a source is one unit. Adjust that default in two cases only:

- **Split** a section into two or three units when ten problems cannot cover what it teaches: typically its subsections each prove or build something of their own, or it has far more exercises than fit. Cut at its subsection headings, grouping short subsections together; the part before the first subsection heading counts as one. If it seems to need more than three, your units are too fine.
- **Merge** neighbouring sections when you could not write six worthwhile problems on one of them alone. An article's introduction goes with its first unit.

Leave out what has nothing to practise (title pages, foreword, preface, introduction about the book itself, acknowledgements, reference appendices), and fold install-only pages into `setup` instead of making a unit of them. The same test applies to both: if six worthwhile problems cannot be written on it, it is not a unit.

What gets built now follows from **what the learner named**, not from how many units you count:

| The learner named | Build now | README plan |
| - | - | - |
| a topic, one section of a book, one docs page, one lecture, an article without several top-level sections | all of it: one unit, or for a long section the two or three it splits into | no |
| a chapter, an article with several top-level sections, a set of lectures | its first unit (or the one they named) | yes |
| a book, a course, a docs site | its first unit (or the one they named) | yes, one row per unit, which for unread parts means one per table-of-contents section |

Only explicit words about amount change this ("all of chapter 4 now", "just the first part", "20 problems"). Naming a chapter or an article is not such a request: the point is practice the learner can finish right after reading, not a backlog.

Say what you are building in one line and carry on without asking for confirmation: "Building §2.1 as three units: the definition of a limit, monotone sequences, tails and subsequences", or "Building unit 1 of 5: the July Crisis. The plan for the rest is in README.md."

The README is short. This one is for a chapter, where every unit joins the same page:

```markdown
# Rust Book ch. 4 drills

Source: The Rust Programming Language, ch. 4 (https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)

| # | Unit | Source | File | Status |
| - | - | - | - | - |
| 1 | What is ownership? | §4.1 | quiz.html | built |
| 2 | References and borrowing | §4.2 | quiz.html | not built |
| 3 | The slice type | §4.3 | quiz.html | not built |

Ask for "next unit" or "build unit 3" to add more.
```

For a whole book the rows run through every chapter, numbered once across the book, and the File column names each chapter's page (`ch04.html`). "Build unit 9" refers to these row numbers; unit ids inside each chapter's bank start again at `u1`. Rows for parts you have not read are provisional. Plan numbers stay fixed: if a section turns out to need two units when you come to build it, row 8 becomes 8a and 8b, and a section merged into its neighbour keeps its row with a note saying so.

### 3. Draft the bank

Read [references/writing-problems.md](references/writing-problems.md) before drafting: it has the quality rules and, just as important, how the page grades each type. Use [references/problem-types.md](references/problem-types.md) as the menu of shapes: read its first two sections ("The seven template types", "Any subject") and the section for your subject. Read your subject's section of [references/subject-guide.md](references/subject-guide.md) for its natural shapes and pitfalls.

For each unit:

1. List the 3–6 ideas that matter most (an idea is something a problem could be about on its own: a definition, a result, a technique, a distinction, a cause). Those are what gets tested; incidental facts are not.
2. If the source has exercises for the unit, pick the good ones first. Informal invitations count ("try changing the code so that…", "prove this yourself").
3. For each idea choose the shape that tests it best. Important ideas can have two problems from different angles.
4. Order the problems roughly from easy to hard.
5. Write every explanation, and a `why` for every multiple-choice option, wrong ones especially: the `why` is what the learner reads after a wrong pick.
6. Give each problem its `anchor`, and long-form problems their 2–3 hints.

The format is documented in the comment at the top of [templates/quiz.html](templates/quiz.html): read lines 1–30 of that file, the rest is the page's code. [examples/bank.example.json](examples/bank.example.json) is a small complete bank that uses every type. The parts that are easy to get wrong:

- This skill is stricter than the template's comment: `explanation` is required on every type except `open`, `why` on every option, and every problem has an `anchor`. `correct: true` goes on the correct options only.
- `title` is the localStorage key. Once a file exists, never change it. So choose one that survives growth: for a section of a book, title the quiz after its chapter ("Rust Book ch. 4: Understanding Ownership"), so a later section can join as another unit.
- `title`, unit titles and anchor labels are plain text: no math, backticks or bold.
- The bank's `file` is the page's path as the learner will name it, for example `rust-ownership-drills/quiz.html`. The page puts it into the requests the learner pastes back.
- A code problem's `file` is relative to the bank's folder (`exercises/tests/u1_p8.rs`), its `run` command is executed inside `exercises/`, and `lang` is the language's lowercase name (`rust`, `python`).
- Problem ids are `<unit id>-p<n>`: `u1-p1`, `u1-p2`… New problems continue the numbering and a number is never reused.
- Text fields are Markdown-lite with `$math$`. In JSON every LaTeX backslash is doubled (`"$\\frac{1}{n}$"`), and every `$` starts math, so write money as "USD 40".
- `order` items are written in the correct order; the page shuffles them. `match` right-hand sides are plain text and must be unique.
- `short` answers are matched almost exactly and `numeric` reads the first number typed. Say in the prompt what form the answer takes.

The three pieces of prose: `overview` (what the material covers, in two to four sentences, and "read it first"), `setup` (only if needed), and each unit's `intro` (one or two sentences on why this unit is worth the effort).

### 4. Coding subjects

Create `exercises/` as a minimal project in the source's language (for a topic without a source: the language the learner mentioned or is working in, otherwise Python) with its standard test tool: one test target per code problem, starter files containing the starter code, and each problem's `run` field set to the exact command for its test. The recipes, and the reason Rust needs one target per exercise, are in the Programming section of [references/subject-guide.md](references/subject-guide.md). `solutions/` is written for you by the check in step 5.

Run every code snippet that any problem depends on, including predicted outputs and "does it compile" questions, with the real toolchain.

### 5. Verify

Follow [references/verification.md](references/verification.md). This step decides whether the learner can trust the page, so do all of it:

- `scripts/validate_bank.py <bank> --draft` first, to clear structural failures (`--draft` skips the checks on the built page, which does not exist yet or is older than the bank);
- an independent solve by a subagent that sees only the problems (`scripts/blind_copy.py export`, then `compare`);
- every numeric value recomputed in Python;
- every code problem's tests failing on the starter and passing on the solution (`scripts/check_exercises.py --write-solutions`);
- every distractor argued for, every order and match checked for a second valid answer;
- every model proof checked line by line, by you and by a second subagent (`scripts/blind_copy.py proofs`);
- every claim and anchor checked against the source;
- only if the learner turned Jev on for this request: `scripts/jev_check.py ambiguity`.

Fix or drop whatever fails. Never ship a problem with a known doubt, and replace dropped problems if the unit falls below six.

### 6. Build and validate

```
python3 scripts/build_quiz.py <folder>/bank.json
python3 scripts/validate_bank.py <folder>/bank.json --browser --check-links
```

Paths to `scripts/` are relative to this skill's folder. `build_quiz.py` injects the bank into the template and escapes `</`. `validate_bank.py` exits non-zero and lists every failure; fix the bank, rebuild, and run it again until it is clean. Read the warnings too: each is either fixed or consciously left.

- `--browser` loads the page in headless Chrome or Chromium, when one is installed, three times: as first shown, with every hint revealed, and with every answer, explanation, rubric and model answer revealed. It reports problems that did not render and math that failed anywhere.
- `--check-links` fetches each anchor URL and checks that it loads and that its `#fragment` is an id on the page.

Both skip themselves with a one-line note when there is no browser or no network.

Never edit the HTML by hand. Always change `bank.json` and rebuild.

### 7. Hand over

A few lines, no more:

- the path of the quiz file to open;
- the units built (and, when there is a plan, how many remain and that it is in `README.md`);
- the setup line, if there is one;
- what to ask for next: "next unit", or the "More practice" panel at the bottom of the page.

If a verification step could not be run (no toolchain, no subagent, source unreachable), say which in one line.

## Requests pasted from the page

The page's "More practice" panel writes a request for the learner to paste. It begins "Using the study-drills skill on `<file>` (`<title>`):", then gives the ask, the unit, the learner's result on every problem, their written answers, and the paths of the exercise files. A wrong result carries what the learner answered only for `choice` ("picked: …"), `short` and `numeric` ("answered: …"); for `order`, `match`, `code` and `open` it gives the result alone.

Find the bank next to the named page: `quiz.html` ↔ `bank.json`, `ch04.html` ↔ `ch04.bank.json`. If only the page survives, recover the bank with `scripts/build_quiz.py --extract <page> -o <bank>`. Script paths (`scripts/…`) are relative to this skill's folder. Before writing new problems, read the relevant section of the source again if it is no longer in context: new problems need anchors and fidelity like the first ones. Grading does not need the source, because the rubric and model answer are the standard; reread it only if one of them looks wrong.

**More like these.** Write the requested number of new problems for the unit at the same level. Cover ideas of the unit that are untested or thinly tested first, then give tested ideas a new scenario. Do not duplicate existing problems.

**Harder.** Write problems on the upper rungs of the difficulty ladder (see writing-problems.md), building on what the learner got right: unfamiliar scenarios, two ideas combined, edge cases, less scaffolding, more to produce. Harder never means more obscure.

**Target my misses.** For each problem marked wrong, partly correct or "looked at the solution", work out the idea it tested and what the learner probably believes instead:

- `choice`: compare what they picked with the key. A wrongly picked option's `why` names the belief; in a select-all, a correct option they left out is a miss too.
- `short`, `numeric`: work out which mistake produces the answer they gave.
- `code`: read their exercise file. It shows what they tried, or that they never started.
- `order`, `match`, an untouched `code` file, "looked at the solution": the paste does not say what went wrong. List the two or three likeliest misunderstandings and write a problem that tells them apart, for example with one distractor per belief.

Write a new scenario that tests the same idea and would catch the same misunderstanding. A rewording of the missed problem does not count: the learner has now seen its answer. Keep to the number requested: with fewer misses than problems, approach each missed idea from more than one angle; with more beliefs than problems, let one problem separate two of them. If there are no misses, say so and offer harder problems instead.

For all three, new problems are drafted and verified exactly like the first ones: workflow steps 3 to 6, with the same reading (writing-problems.md, your subject's sections of problem-types.md and subject-guide.md, verification.md).

1. Append to the matching unit in the bank, continuing the id numbering. Keep `title` and every existing problem untouched. Add exercise files for new code problems. If `setup`, the overview or a unit intro has become untrue because of the additions, correct it.
2. Verify **only the new problems** before the page changes: `validate_bank.py --draft` on the whole bank (it takes a second), then `blind_copy.py export`, `compare` and `proofs`, `check_exercises.py` and (with Jev on) `jev_check.py ambiguity`, which all take `--only <ids>`.
3. Rebuild and run `validate_bank.py --browser --check-links` (step 6).
4. Tell the learner to reload the page. Their earlier answers are still there.

**Grade my answers.** Grade, in chat, and change nothing in the folder unless asked.

- The results in the paste for `code` and `open` problems are the learner's own ticks: the page cannot run tests or read prose. Your grade replaces them. Where they disagree (marked correct, but a test fails), say so plainly.
- Written answers: grade each against its rubric and model answer. For every rubric point say whether the answer earns it, quoting the part of the answer that does or naming what is missing, and say what would make the answer complete. A point is earned only by a correct statement of it: a sentence that says the opposite, or contradicts another part of the answer, does not earn it, and you say what is wrong with it. Credit correct answers that take a different route from the model answer. Check proofs line by line yourself: a proof that mentions every rubric step can still be invalid, and a valid proof can take another route.
- Coding answers: run `python3 scripts/check_exercises.py <bank> --learner`, with `--only <ids>` when the paste covers one unit of a larger bank. It runs each exercise's test on a temporary copy of the learner's files as they are, so nothing in their folder changes. It reports pass or fail, marks exercises still holding the starter as not attempted, and notes a file that differs from its reference copy outside the part to edit (read that file: the tests may have been changed). For a failure, read their code and explain what is wrong without simply pasting the solution.
- Only if the learner turned Jev on for this request: `scripts/jev_check.py grade` pre-grades rubric items; you make the final call on anything borderline, and on everything involving a proof.
- Be specific and honest. "Mostly right" helps nobody; "you chose $M$ before fixing $\epsilon$, so $M$ cannot depend on it" does.
- End with the score per problem (rubric points earned, tests passed) and nothing more, apart from one line pointing to "Target my misses" if ideas were missed.

## Later requests without a paste

- **"Next unit" / "build unit X":** read the plan in `README.md`, read that unit's part of the source, and run the workflow from step 3 for it. Append the unit to the existing bank (for a book, to its chapter's bank, starting the next chapter's pair when a new chapter begins), update the README status, and verify the new unit only. If there is no README because the first request was a single section, the next section of the same chapter becomes the next unit in the same bank.
- **"More problems on …":** treat as "more like these" for that unit.
- **A problem is wrong or unclear:** verify it again from scratch. If it is wrong, fix it (with a new id if what it asks has changed), rebuild, and say what changed.

## Files in this skill

- [references/problem-types.md](references/problem-types.md): the menu of problem shapes by subject, each with when it fits, when it does not, the template type it maps to, and a strong and a weak example.
- [references/subject-guide.md](references/subject-guide.md): per subject, the natural shapes, the pitfalls and an example in bank format; and the recipe for the exercises project.
- [references/writing-problems.md](references/writing-problems.md): how the page grades each type, distractors, explanations, rubrics, hints, anchors, the difficulty ladder, text formatting, id rules.
- [references/verification.md](references/verification.md): how to check a bank before showing it, including the optional Jev checker.
- [templates/quiz.html](templates/quiz.html): the page template. The schema is in the comment at its top. Do not modify it.
- [examples/bank.example.json](examples/bank.example.json): a small complete bank using every type.
- `scripts/page_outline.py`: list a web page's linkable ids with their text, for planning units and choosing anchors; `--links` lists its links, for a table of contents.
- `scripts/build_quiz.py`: bank + template → page; `--extract` recovers a bank from a page.
- `scripts/validate_bank.py`: schema and quality checks, page-in-sync check (`--draft` skips it before a build); `--browser` renders the page with everything revealed; `--check-links` tests anchor URLs; non-zero exit on failure.
- `scripts/blind_copy.py`: `export` a bank without answers for independent solving; `compare` the solver's answers with the key; `proofs` writes model answers out for a proof check.
- `scripts/check_exercises.py`: starter must fail, solution must pass; `--write-solutions`; `--answers` to test a solver's code; `--learner` to run the learner's files when grading. Always works on a temporary copy.
- `scripts/jev_check.py`: ambiguity check and rubric pre-grading with Jev. Off by default; see "Option: Jev".

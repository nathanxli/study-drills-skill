---
name: study-drills
license: MIT
description: Turns a learning source (a textbook chapter or PDF, a documentation page or site, lecture notes, slides or transcripts, a syllabus, or just a topic name) into an interactive practice set - a self-grading quiz.html whose problems link back to the source, plus a runnable exercises project with tests when the subject involves code. Use it whenever the user wants to practise, be quizzed or be drilled on material they are learning, for example "make practice problems for chapter 3", "quiz me on this documentation", "turn these lecture notes into exercises", "drill me on X", "give me exercises for this section", "next unit" or "build unit 3". Also use it whenever a message begins "Using the study-drills skill on" - that is a request pasted from an existing quiz page asking for more problems, harder problems, problems aimed at misses, or grading. Do not use it for ordinary questions about a topic, or for explaining, summarising, or writing notes or flashcards.
---

# Study drills

Turn a learning source into practice the learner can do right after reading it: a quiz page with immediate feedback, and for programming a project of exercises with tests.

The learner reads the source; this skill makes them use what they read. It is casual by design: someone in the middle of studying asks for a quiz and should have one a few minutes later. So get them to a good problem quickly, tell them honestly whether they solved it, and do not turn the job into a production: read what you need once, check the set once, hand it over.

**Later requests** (a message beginning "Using the study-drills skill on", "next unit", "build unit 3", "more problems on …", "this problem is wrong"): read [references/follow-ups.md](references/follow-ups.md) and work from there.

## Ground rules

These are settled defaults. Do not ask the learner about them; if they ask for something different, do what they ask.

1. **The source is the content. Write no lesson text.** The only prose you write is a brief overview of what the material covers, a short setup section (only when something must be installed or run), and one or two sentences of motivation per unit. Explanations say why an answer is the answer; they do not re-teach.
2. **Every problem links back to the source** through an `anchor`: page, section heading, timestamp or slide, with a URL when one exists. If the input was only a topic name, mark the problems `from: "generated"`, anchor them to the best public reference you can find, and say in the overview that the problems were not checked against a source the learner gave.
3. **The source's own problems come first.** If it has exercises, choose the good ones, tag them `from: "source"`, and write the solutions and grading data they lack. Most sources have none; then generate.
4. **Natural shapes, not forced variety.** For each idea use whichever problem shape tests it best. One guardrail: if the topic involves producing something (code, a proof, a derivation, a translation, an argument), at least one problem must require producing it.
5. **6–10 problems per unit** unless the learner asks for another number.
6. **Nothing long-term.** No progress files, spaced repetition or review schedules. The page keeps answers in the browser's localStorage and that is all.
7. **Solutions are visible in the page.** That is fine for self-study; do not hide them.
8. **Hints:** every `code` and `open` problem gets 2–3 stepped hints, from a nudge to nearly the answer. Short problems get a hint only when it genuinely helps.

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

One bank and one page hold every unit of a topic, section, article or chapter. Only a plan that spans several chapters (a book, course or docs site) has one pair per chapter, `ch04.bank.json` building `ch04.html`, all sharing one `exercises/` project. Never rename a file once it is built.

Scripts are in this skill's folder (`scripts/…`). `<scratch>` below is a temporary folder outside the learner's folder; make one at the start and use it throughout.

## Workflow

### 1. Ingest

Read the source itself, and only the part you will build from now. Do not write problems from memory of a well-known book: editions differ, and anchors and fidelity depend on the actual text.

- **Web page or docs:** `python3 scripts/page_outline.py <url> --text --section "<heading or id>" -o <scratch>/source.txt` saves that section as plain text, with a `[#id]` line wherever an anchor can point, and prints it (for a long section it prints only the headings: read the saved file). Work from that text, not the page's HTML (leave out `--section` for the whole page, repeat it for several sections). Without `--text` it lists the page's sections and ids, for when you do not know the heading. `--links` lists a page's links, which is how to read a table of contents; a chapter's landing page is often a stub whose sections are separate pages. For a page that changes (a wiki), note the date you read it in the overview.
- **PDF:** read the relevant pages and keep the page numbers (the printed ones if they differ from the file's).
- **Notes, EPUB, text, transcript, slides:** keep heading names, timestamps or slide numbers.
- **Topic name or syllabus with no source:** find the best public reference (official documentation, an open textbook, an encyclopedia article), read it, and use it for anchors.
- **Cannot reach the source** (no network, paywall, unreadable file): say so and ask the learner to paste or attach the part they want. Do not quietly fall back to memory.

Plan a chapter, book, course or docs site from its headings or table of contents alone; read in full only the unit you are about to build.

### 2. Scope

Work is divided into **units**. A unit is one study sitting of 6–10 problems, and by default **one section in the source's own division**: a numbered section of a book (§4.1), one docs page, one lecture, one top-level section of a long article. A topic given without a source is one unit. Adjust in two cases only:

- **Split** a section into two or three units when ten problems cannot cover what it teaches. Cut at its subsection headings.
- **Merge** neighbouring sections when one alone will not yield six worthwhile problems. Leave out what has nothing to practise (preface, acknowledgements, reference appendices) and fold install-only pages into `setup`.

What gets built now follows from **what the learner named**:

| The learner named | Build now | README plan |
| - | - | - |
| a topic, one section, one docs page, one lecture, a short article | all of it: one unit, or the two or three a long section splits into | no |
| a chapter, an article with several top-level sections, a set of lectures | its first unit (or the one they named) | yes |
| a book, a course, a docs site | its first unit (or the one they named) | yes, one row per table-of-contents section |

Only explicit words about amount change this ("all of chapter 4 now", "just the first part", "20 problems"): the point is practice the learner can finish right after reading, not a backlog. A number of problems with no other instruction means one unit of that size.

Say what you are building in one line and carry on without asking: "Building unit 1 of 5: the July Crisis. The plan for the rest is in README.md."

The README plan is a title, the source, and one table:

```markdown
| # | Unit | Source | File | Status |
| - | - | - | - | - |
| 1 | What is ownership? | §4.1 | quiz.html | built |
| 2 | References and borrowing | §4.2 | quiz.html | not built |
```

followed by: `Ask for "next unit" or "build unit 2" to add more.` For a book the rows are numbered once across all chapters and the File column names each chapter's page. Rows for parts you have not read are provisional; plan numbers stay fixed (a row that later needs two units becomes 8a and 8b).

### 3. Draft the bank

Before drafting, read [references/writing-problems.md](references/writing-problems.md) (the quality rules, and how the page grades each type) and your subject's page in `references/subjects/` (its natural shapes and pitfalls): `programming.md`, `math.md`, `physics-engineering.md`, `chemistry.md`, `biology-medicine.md`, `history-social-science.md`, `literature-philosophy.md`, `law.md`, `economics.md`, `languages.md`, `statistics.md`, or `other.md` for anything else. Read them, and [references/verification.md](references/verification.md) for step 5, in one go. [references/problem-types.md](references/problem-types.md) is a longer menu of shapes with strong and weak examples: open it only if you are unsure which shape fits an idea.

For each unit:

1. List the 3–6 ideas that matter most (a definition, a result, a technique, a distinction, a cause). Those get tested; incidental facts do not.
2. If the source has exercises for the unit, pick the good ones first. Informal invitations count ("try changing the code so that…").
3. For each idea choose the shape that tests it best. Important ideas can have two problems from different angles.
4. Order the problems roughly from easy to hard.

The bank format:

```
Bank     { title, file, source: {label, url?}, overview, setup?, units: [Unit] }   label of a local file includes its path
Unit     { id: "u1", title, intro, anchor?: {label, url?}, problems: [Problem] }
Problem  { id: "u1-p1", type, from: "source" | "generated", anchor: {label, url?},
           prompt, code?, hints?: [text], explanation }
  choice   options: [{text, why, correct?: true}], multi?: true
  short    accept: [text]
  numeric  numeric: {value, tol, unit?}
  order    items: [text]            written in the correct order; the page shuffles them
  match    pairs: [[left, right]]   rights are plain text and unique
  code     lang, file, run, starter, solution
  open     rubric: [2–5 texts], solution    (the model answer; no explanation needed)
```

- `explanation` is required on every type except `open`, `why` on every option (wrong ones especially: it is what the learner reads after a wrong pick), and `anchor` on every problem. `correct: true` goes on the correct options only.
- `title` is the localStorage key: never change it once a file exists. Choose one that survives growth: for a section of a book, title the quiz after its chapter, so a later section can join as another unit.
- `file` is the page's path as the learner will name it (`rust-ownership-drills/quiz.html`); the page puts it into the requests the learner pastes back.
- Ids are `<unit id>-p<n>`. New problems continue the numbering and a number is never reused.
- A code problem's `file` is relative to the bank's folder (`exercises/u1_p8.py`), its `run` command is executed inside `exercises/`, and `lang` is the language's lowercase name.
- The three pieces of prose: `overview` (what the material covers, in two to four sentences, and "read it first"), `setup` (only if needed), and each unit's `intro` (one or two sentences on why the unit is worth the effort).
- In JSON every LaTeX backslash is doubled (`"$\\frac{1}{n}$"`), and every `$` starts math, so write money as "USD 40".

[examples/bank.example.json](examples/bank.example.json) is a complete small bank with every type; look at it only if a field is unclear. The validator in step 5 names any structural mistake.

### 4. Coding subjects

Create `exercises/` as a minimal project in the source's language (for a topic without a source: the language the learner mentioned or is working in, otherwise Python) with its standard test tool: one test target per code problem, starter files containing the starter code, and each problem's `run` field set to the exact command for its test. The recipes are in [references/subjects/programming.md](references/subjects/programming.md). `solutions/` is written for you by the check in step 5.

Run every code snippet that any problem depends on, including predicted outputs and "does it compile" questions, with the real toolchain, and put the real output in the bank.

### 5. Check

You wrote the key, so rereading it proves little. One independent checker, which has the source and the problems but not your answers, solves the set and then reads your key. Follow [references/verification.md](references/verification.md); in outline:

```
python3 scripts/validate_bank.py <bank> --draft && python3 scripts/blind_copy.py export <bank> -o <scratch>
```

- start **one** checker subagent on `<scratch>/blind.json`, `<scratch>/key.md` and the source;
- while it works: recompute every number in Python, and run `python3 scripts/check_exercises.py <bank> --write-solutions` (each test must fail on the starter and pass on the solution);
- when it reports, compare its answers with the key and, if they agree, build in the same line (step 6). Fix or drop whatever the comparison and the checker's report turn up.

Do not ship a problem with a known doubt; a dropped problem is replaced only if the unit falls below six.

### 6. Build

```
python3 scripts/blind_copy.py compare <bank> <scratch>/answers.json --all && python3 scripts/check_exercises.py <bank> --answers <scratch>/answers.json && python3 scripts/build_quiz.py <bank> && python3 scripts/validate_bank.py <bank> --browser --check-links
```

The line stops at the first part that fails. After settling what `compare` found, run the last two parts alone. `validate_bank.py` exits non-zero and lists every failure: fix the bank and run them again until it is clean. Each warning is either fixed or consciously left. `--browser` loads the page in headless Chrome (first view, hints revealed, answers revealed) and reports math that failed to render; `--check-links` checks that each anchor URL loads and its `#fragment` exists. Both skip themselves with a one-line note when there is no browser or no network.

Never edit the HTML by hand, and do not modify [templates/quiz.html](templates/quiz.html). Always change the bank and rebuild.

### 7. Hand over

A few lines, no more:

- the path of the quiz file to open;
- the units built (and, when there is a plan, how many remain and that it is in `README.md`);
- the setup line, if there is one;
- how the set was checked, in one line: "Checked by an independent solve against the source: 8 of 8 agree after one fix", or "self-checked only (no subagent available)", or which step could not run (no toolchain, source unreachable);
- what to ask for next: "next unit", or the "More practice" panel at the bottom of the page.

## Option: Jev

Jev is a third-party decision model that can act as an extra checker. It is off unless the learner asks for it in this request (`/study-drills jev <source>`, "use Jev", "with Jev"). Without that, do not run `scripts/jev_check.py` and do not mention it. When they ask, read [references/jev.md](references/jev.md).

# Subject guide

For each subject: the shapes that come naturally (names refer to [problem-types.md](problem-types.md)), the pitfalls that produce bad problems, and one example in bank format. Read the section for the subject at hand. Programming also has the recipe for the exercises project.

The examples show style and field use. Do not copy their content into a bank unless the learner's source covers it.

## Contents

- [Programming](#programming) (includes [the exercises project](#the-exercises-project))
- [Math](#math)
- [Physics and engineering](#physics-and-engineering)
- [Chemistry](#chemistry)
- [Biology and medicine](#biology-and-medicine)
- [History and social science](#history-and-social-science)
- [Literature and philosophy](#literature-and-philosophy)
- [Law](#law)
- [Economics](#economics)
- [Languages](#languages)
- [Statistics](#statistics)
- [Anything else](#anything-else)

## Programming

**Natural shapes:** write code to pass tests, fix a bug, predict the output, does it compile, trace execution; explain-in-your-own-words for the "why" behind a rule; complexity when the source analyses it. A typical unit is three or four quick prediction problems that rebuild the rules, then two or three `code` problems, then one `open` "why".

**Pitfalls:**
- **Never trust your own prediction.** Run every snippet whose output or compile result a problem depends on, with the toolchain and edition the source uses, and paste the real output into the key.
- Language versions change behaviour and error messages. In `setup`, give the version the source itself requires if it states one (look at its preface or installation page), and the version you tested with ("checked with Rust 1.100"). Never state a version from memory, and do not quote error codes or messages you have not just seen.
- Use only features the source has introduced by this section, in the solution as well as in the starter. A solution that needs next chapter's tool (borrowing in a unit on moves) is the wrong exercise. The one exception is the placeholder in a write-from-scratch starter (`todo!()`, `raise NotImplementedError`, `throw new Error("todo")`): it is scaffolding the learner deletes.
- Compilers often print the fix. rustc's "help: consider cloning" answers a plain use-after-move exercise outright. Reading that help is a real skill, so one such exercise is fine, but make the others require a decision the compiler does not make: a constraint in the prompt ("without cloning", "without changing the signature"), or a choice between two valid fixes that the tests then pin down.
- Output-prediction answers must not depend on addresses, hash order, timing or locale.
- A `code` prompt states inputs, outputs and edge cases. The tests check exactly those: everything stated, nothing unstated.
- In "does it compile" problems the options are verdict plus reason, and the snippet is complete enough to compile (or fail) on its own.

**Example:**

```json
{
  "id": "u2-p2", "type": "choice", "from": "generated",
  "anchor": { "label": "§4.1 Variables and Data Interacting with Move", "url": "https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html#variables-and-data-interacting-with-move" },
  "prompt": "What happens when you compile and run this?",
  "code": "fn main() {\n    let s1 = String::from(\"hi\");\n    let s2 = s1;\n    println!(\"{s1} {s2}\");\n}",
  "options": [
    { "text": "It prints `hi hi`", "why": "That would need two valid owners of one heap buffer. A `String` assignment moves; it does not copy." },
    { "text": "It fails to compile: `s1` was moved into `s2`", "correct": true, "why": "`let s2 = s1;` moves ownership, so `s1` cannot be used afterwards." },
    { "text": "It compiles, then crashes with a double free", "why": "The double free is what the move rule exists to prevent, and it prevents it at compile time." }
  ],
  "explanation": "Assigning a `String` copies the pointer, length and capacity and invalidates the old variable. The compiler rejects the later use of `s1`."
}
```

### The exercises project

When a bank has `code` problems, create `exercises/` next to the bank: a minimal project in the source's language, using its standard test tool and no dependencies you can avoid.

Rules that hold in every language:

- **One test target per code problem**, runnable by itself, so one unfinished or non-compiling exercise never blocks another. The problem's `run` field is the exact command, run from `exercises/`.
- **Name files after the problem id** with `-` turned into `_`: problem `u2-p3` lives in `u2_p3.*`. When a folder holds several quiz files, prefix the chapter: `ch04_u2_p3.*`.
- **The exercise file contains the `starter` text verbatim.** Tests may sit below it in the same file or in a sibling file. Mark where the learner's part ends ("tests below: do not edit").
- **`solution` is a complete replacement for `starter`**: swapping one for the other in the file must make the test pass. `scripts/check_exercises.py` does exactly this swap, and with `--write-solutions` writes the passing file to `exercises/solutions/`.
- **The starter must fail its test for the reason the problem is about**: a `todo!()`/`NotImplementedError` for write-from-scratch, the specific bug or compile error for fix-a-bug. Read the failure output to confirm.
- Tests are readable, since the learner will open them: plain assertions with the inputs visible. Cover each case the prompt states, including edge cases.
- `exercises/solutions/` holds, for each problem, a complete copy of the exercise file with the solution in place, for the learner to compare with their own. Nothing runs it; `check_exercises.py --write-solutions` writes it after the solution has passed.
- Add a `.gitignore` for the build output the toolchain will create (`target/`, `node_modules/`, `__pycache__/`).
- `setup` in the bank gives the install requirement and how to run one exercise, in three or four lines. Do not count or number the exercises in it ("problems 8 and 9", "one of them does not compile"): more get appended later and the sentence goes stale.

Recipes:

| Language | Layout | `file` | `run` |
| - | - | - | - |
| Rust | `Cargo.toml`, an empty `src/lib.rs`, one file per problem in `tests/` holding starter and `#[test]`s | `exercises/tests/u2_p3.rs` | `cargo test --test u2_p3` |
| Python | `u2_p3.py` (starter) and `test_u2_p3.py`; `unittest` needs no install, use `pytest` only if the source does | `exercises/u2_p3.py` | `python3 -m unittest test_u2_p3 -v` |
| JavaScript / TypeScript | `package.json` with `"type": "module"`, `u2_p3.js` and `u2_p3.test.js` using the built-in `node:test` | `exercises/u2_p3.js` | `node --test u2_p3.test.js` |
| Go | one package directory per problem: `u2_p3/u2_p3.go` and `u2_p3/u2_p3_test.go`, one `go.mod` at the root | `exercises/u2_p3/u2_p3.go` | `go test ./u2_p3/` |
| Java | plain files with a `main` that asserts, run with `java -ea`, unless the source uses Maven or Gradle | `exercises/U2P3.java` | `java -ea U2P3.java` |
| C / C++ | `u2_p3.c` plus `u2_p3_test.c` using `assert.h`, and a `Makefile` target per problem | `exercises/u2_p3.c` | `make u2_p3` |
| SQL | `schema.sql`, `u2_p3.sql` (the query) and a small script comparing its output with the expected rows in SQLite | `exercises/u2_p3.sql` | `sh check.sh u2_p3` |

For other languages follow the same rules with the language's standard test runner. Whatever the layout, it is not done until `scripts/check_exercises.py` reports that every starter fails and every solution passes.

A minimal `Cargo.toml` for the Rust layout, with the edition the source uses:

```toml
[package]
name = "exercises"
version = "0.1.0"
edition = "2024"

[dependencies]
```

Rust needs the per-target layout for a specific reason: in a single crate, one exercise that does not compile stops every test from building, and "fix this compile error" is the most natural Rust exercise there is. Files in `tests/` are separate targets, so `cargo test --test u2_p3` builds only that one. Plain `cargo test` builds all of them and fails until every exercise compiles, so tell the learner in `setup` to run exercises one at a time.

In Python, name solution files so the test runner does not collect them (`solutions/u2_p3.py` is fine; `solutions/test_…` is not).

## Math

**Natural shapes:** computation; proof; counterexample; fill a gap in a proof; why is this hypothesis needed; true/false with justification; spot the error in a worked answer.

**Pitfalls:**
- A unit on a proof-based section needs at least one full proof to write. Recognising a correct proof does not count.
- When a proof has more than one natural route, write the rubric so each route can earn every point (either/or items); see writing-problems.md.
- Use the source's own definitions and notation exactly (does its sequence start at $n = 1$? is $\mathbb{N}$ with or without 0? is the bound $<\epsilon$ or $\le\epsilon$?). A proof graded against a different definition is graded wrongly.
- Use only results the source has established by this section. If the model proof needs the Archimedean property, the source must have it earlier.
- Recompute every number, and check every proof line by line (see [verification.md](verification.md)).
- Symbolic answers do not fit `short`. Ask for a number, offer forms as `choice`, or use `open`.
- Double every LaTeX backslash in JSON.

**Example:**

```json
{
  "id": "u1-p6", "type": "open", "from": "source",
  "anchor": { "label": "Exercise 2.1.3 (see Example 2.1.8)", "url": "https://example.org/analysis/sequences.html#example-2-1-8" },
  "prompt": "Is the sequence $\\left\\{ \\frac{(-1)^n}{2n} \\right\\}$ convergent? If so, find the limit and prove your answer from the definition.",
  "rubric": [
    "States that the sequence converges to 0",
    "Starts from an arbitrary $\\epsilon > 0$ and chooses $M$ with $M > \\frac{1}{2\\epsilon}$ (or any $M$ that works, such as $M > 1/\\epsilon$)",
    "Shows $\\left|\\frac{(-1)^n}{2n} - 0\\right| = \\frac{1}{2n} \\le \\frac{1}{2M} < \\epsilon$ for all $n \\ge M$"
  ],
  "hints": [
    "The sign alternates, but what happens to the size of the terms?",
    "In the definition you must bound $\\left|\\frac{(-1)^n}{2n} - 0\\right|$. Simplify the absolute value first.",
    "You need $\\frac{1}{2n} < \\epsilon$ for all $n \\ge M$. Solve that inequality for $n$ to see how large $M$ must be."
  ],
  "solution": "The sequence converges to 0.\n\nLet $\\epsilon > 0$. By the Archimedean property there is an $M \\in \\mathbb{N}$ with $M > \\frac{1}{2\\epsilon}$. For every $n \\ge M$,\n\n$$\\left|\\frac{(-1)^n}{2n} - 0\\right| = \\frac{1}{2n} \\le \\frac{1}{2M} < \\epsilon .$$\n\nSo the sequence converges to 0."
}
```

## Physics and engineering

**Natural shapes:** numeric with units and tolerance; dimensional analysis; Fermi estimation; design under constraints; misconception-based choice for concepts; spot the error.

**Pitfalls:**
- Give every constant with the precision you expect ($g = 9.8\ \text{m/s}^2$ or 9.81; they differ in the third figure) and name the unit to answer in.
- Recompute every value in Python and set `tol` to cover rounding of intermediate steps (about 1–2%).
- Keep answers as ordinary numbers by choosing the unit (kJ, mm, µF). The page reads `2.5 x 10^3` as 2.5.
- Extra data in a prompt is a fair test of modelling, but say nothing false and leave nothing needed unstated.
- Conceptual questions need distractors from the well-documented misconceptions (force implies motion, heavier falls faster, current is used up).
- Figures cannot be shown. Describe the set-up in words precisely enough to draw it.

**Example:**

```json
{
  "id": "u1-p4", "type": "numeric", "from": "generated",
  "anchor": { "label": "§7.3 Conservation of Energy, p. 214" },
  "prompt": "A block starts from rest and slides 1.5 m down a frictionless incline that makes 30° with the horizontal. Take $g = 9.8\\ \\text{m/s}^2$. What is its speed at the bottom, in m/s? Give two decimal places.",
  "numeric": { "value": 3.83, "tol": 0.05, "unit": "m/s" },
  "hints": ["How far does the block drop vertically while it slides 1.5 m along the slope?"],
  "explanation": "The block drops $h = 1.5 \\sin 30° = 0.75$ m. Energy conservation gives $v = \\sqrt{2gh} = \\sqrt{2 \\cdot 9.8 \\cdot 0.75} = 3.83$ m/s. The mass cancels, which is why it was not given."
}
```

## Chemistry

**Natural shapes:** balance an equation (coefficients as a fixed-format `short`); stoichiometry; predict the product; mechanism steps as `order`; sorting (strong/weak acids, soluble/insoluble) as select-all.

**Pitfalls:**
- Give molar masses and constants; otherwise correct answers differ in the last figure.
- Subscripts and charges: write formulas in math, `$\\text{H}_2\\text{O}$`, or with Unicode subscripts (H₂O). Never rely on plain "H2O" where it could be misread.
- Structures cannot be drawn. Use systematic names, and skip problems that need a drawn mechanism.
- "Predict the product" needs stated conditions (solvent, temperature, catalyst, with or without peroxides).
- Significant figures: say how many you expect and set `tol` to match.

**Example:**

```json
{
  "id": "u1-p2", "type": "short", "from": "generated",
  "anchor": { "label": "§3.1 Balancing Chemical Equations, p. 96" },
  "prompt": "Balance $\\text{C}_3\\text{H}_8 + \\text{O}_2 \\to \\text{CO}_2 + \\text{H}_2\\text{O}$ with the smallest whole-number coefficients. Type the four coefficients in order, separated by spaces (write 1 where a coefficient is 1).",
  "accept": ["1 5 3 4", "1, 5, 3, 4", "1,5,3,4"],
  "explanation": "Carbon: 3 on the left needs 3 CO₂. Hydrogen: 8 needs 4 H₂O. Oxygen on the right is then 6 + 4 = 10 atoms, so 5 O₂."
}
```

## Biology and medicine

**Natural shapes:** trace a pathway; matching structure to function; case-based diagnosis; experimental design; cause-and-effect chains ("what happens to X if Y is blocked"); cloze for essential vocabulary.

**Pitfalls:**
- The pull towards pure vocabulary is strong. Keep recall to the terms the learner needs for the other problems, and spend the rest on mechanism and prediction.
- Pathways and cycles need a stated starting point.
- Biology is full of exceptions. Write stems that match the source's level of generality ("in a typical human cell…") so that an exception does not make a distractor defensible.
- Clinical vignettes: use only findings the source ties to the condition, avoid buzzwords that settle the case, and remember this is study material, not advice.
- Figures cannot be shown: "label the diagram" becomes matching structures to functions, or is skipped.

**Example:**

```json
{
  "id": "u1-p5", "type": "choice", "from": "generated",
  "anchor": { "label": "§9.4 Oxidative Phosphorylation, p. 176" },
  "prompt": "A poison makes the inner mitochondrial membrane freely permeable to protons, while the electron transport chain keeps running. What happens to ATP synthesis by ATP synthase?",
  "options": [
    { "text": "It rises, because electrons flow faster", "why": "Electron flow continues, but ATP synthase is driven by the proton gradient, not by electron flow directly." },
    { "text": "It falls sharply, because the proton gradient collapses", "correct": true, "why": "Protons leak back without passing through ATP synthase, so the gradient that drives it is lost." },
    { "text": "It is unchanged, because oxygen is still being reduced", "why": "Oxygen consumption continues, but it is now uncoupled from ATP production." }
  ],
  "explanation": "ATP synthase is powered by protons flowing down their gradient. A membrane that leaks protons uncouples electron transport from ATP synthesis: the energy is released as heat."
}
```

## History and social science

**Natural shapes:** ordering a timeline; cause and effect; source analysis; argue a claim with evidence; matching (actors ↔ aims, historians ↔ interpretations); misconception-based choice on firm facts.

**Pitfalls:**
- Separate **fact** from **interpretation**. Dates, treaty terms and who did what can be auto-graded. "The main cause", "the most important factor" and "who was to blame" are debates: never a single-answer `choice`. Either attribute the view ("According to Fischer…", when the source says so) or make it an `open` argument whose rubric rewards evidence, not a side.
- Tertiary sources such as Wikipedia summarise disputes; keep their hedges. If the article says "some historians argue", the problem may not say "historians agree". They also change and sometimes contradict themselves: note the date you read the page in the overview, and avoid passages that conflict with the rest of the article.
- In a `match`, put the long side (aims, interpretations, outcomes) on the left and the short names (actors, historians, crises) on the right, because the right side is a dropdown.
- Timelines need events with firm, distinct dates. Check each against the source.
- Do not ask for dates as bare recall unless the date carries meaning (which came first matters; the day of the month rarely does).
- At least one problem should make the learner build an argument or explain a causal link in writing.
- Anchor to the section of the article or chapter, not just the page.

**Example:**

```json
{
  "id": "u1-p7", "type": "open", "from": "generated",
  "anchor": { "label": "Causes of World War I § July Crisis", "url": "https://en.wikipedia.org/wiki/Causes_of_World_War_I#July_Crisis" },
  "prompt": "Explain in a short paragraph how a dispute between Austria-Hungary and Serbia became a war involving Russia, Germany and France within about a week. Name the step that brought in each of the three.",
  "rubric": [
    "Russia: mobilised in support of Serbia after Austria-Hungary's declaration of war",
    "Germany: backed Austria-Hungary and declared war on Russia in response to Russian mobilisation",
    "France: allied to Russia; Germany declared war on France",
    "Links the steps as a chain in which each move triggered the next"
  ],
  "hints": [
    "Start from Austria-Hungary's declaration of war on Serbia. Which great power saw itself as Serbia's protector?",
    "Mobilisation is the hinge: whose mobilisation led to whose declaration of war?"
  ],
  "solution": "Austria-Hungary declared war on Serbia on 28 July. Russia, which backed Serbia, ordered mobilisation. Germany, committed to Austria-Hungary, treated Russian mobilisation as a threat and declared war on Russia on 1 August. France was Russia's ally, and Germany declared war on France on 3 August. Each step triggered the next, so a local war became a continental one in a week."
}
```

## Literature and philosophy

**Natural shapes:** close reading; map an argument into premises and conclusion; strongest objection; compare and contrast (two readings, two positions); explain in your own words; cloze only for technical terms.

**Pitfalls:**
- Interpretive questions have a range of good answers. Use `open`, and write rubrics about what a good answer does (cites specific words, names the premise, anticipates a reply), not which reading it reaches.
- `choice` suits what the text literally says, what a term means, and which statement is the conclusion. It does not suit "what the author really means".
- Quote the passage being discussed (in the `code` field, which keeps line breaks), and keep it short. Quote only what the source or the public domain allows; otherwise cite the lines.
- Plot recall is the weakest use of the learner's time. One or two orienting questions at most.
- For philosophy, at least one problem has the learner reconstruct or attack an argument in writing.

**Example:**

```json
{
  "id": "u1-p3", "type": "open", "from": "generated",
  "anchor": { "label": "Meditation II, ¶3" },
  "prompt": "Descartes concludes that 'I am, I exist' is necessarily true whenever he thinks it. Set out the argument as numbered premises and a conclusion, then say which premise a sceptic would attack first.",
  "rubric": [
    "Premise that he is doubting, or being deceived, which are forms of thinking",
    "Premise that whatever thinks (or is deceived) must exist while it does so",
    "Conclusion: he exists, at least for as long as he is thinking",
    "Picks a premise and gives a reason it could be challenged"
  ],
  "hints": [
    "What is Descartes doing at the very moment he considers that a deceiver might be fooling him?",
    "The argument needs a link from 'there is thinking' to 'there is an I that thinks'. Write that link as its own premise."
  ],
  "solution": "1. I am doubting whether anything exists (or: I am being deceived).\n2. Doubting and being deceived are kinds of thinking.\n3. Whatever is thinking must exist while it thinks.\nTherefore, I exist, at least while I am thinking.\n\nA sceptic would attack premise 3 or its hidden assumption: that thinking requires a thinker, an 'I', rather than there merely being thoughts."
}
```

## Law

**Natural shapes:** issue spotting; IRAC; applying a rule's elements to facts (`choice` on one element at a time); matching doctrines to their tests; spot the error in a worked answer.

**Pitfalls:**
- Law differs by jurisdiction and changes over time. State the jurisdiction and follow the source's statement of the rule, even where you know a refinement.
- Fact patterns must contain every fact the answer depends on, and no accidental extra issue.
- Grade reasoning, not only outcome: IRAC rubrics give separate points for issue, rule, application and conclusion.
- Cite cases and statutes only as the source does.
- This is study material, not legal advice; no disclaimer is needed in the quiz, but do not write as if advising.

**Example:**

```json
{
  "id": "u1-p4", "type": "choice", "multi": true, "from": "generated",
  "anchor": { "label": "Ch. 3 Offer and Acceptance, pp. 61–64" },
  "prompt": "Ann emails Bob offering to sell her car for 5,000, adding 'this offer is open until Friday'. Bob gives nothing in return for that promise. On Wednesday a mutual friend tells Bob that Ann has sold the car to Cara. On Thursday Bob emails Ann 'I accept'. Under the common-law rules in the chapter, which issues does this raise? Select all that apply.",
  "options": [
    { "text": "Whether Ann could revoke before Friday although she promised to keep the offer open", "correct": true, "why": "A promise to keep an offer open is not binding without consideration, so this is a live issue." },
    { "text": "Whether Bob learning of the sale from a third party counts as revocation", "correct": true, "why": "Revocation must reach the offeree; whether reliable indirect notice is enough is the issue." },
    { "text": "Whether an acceptance sent by email can ever be valid", "why": "Nothing in the facts restricts the mode of acceptance; Ann herself used email." },
    { "text": "Whether Cara paid a fair price", "why": "The adequacy of the price in a different contract has no bearing on whether Bob accepted in time." }
  ],
  "explanation": "The pattern turns on revocation: an offer can be withdrawn any time before acceptance unless the promise to hold it open was paid for, and the withdrawal is effective once the offeree knows of it from a reliable source."
}
```

## Economics

**Natural shapes:** graph shifts (in words); model calculations; case decisions; misconception-based choice (shift versus movement along a curve, nominal versus real, accounting versus economic cost); explain the mechanism in an `open`.

**Pitfalls:**
- A `$` starts math on the page. Write "USD 40", "40 dollars", or leave the currency to the numeric `unit` label.
- Diagrams cannot be drawn. Describe the market and the event; ask which curve moves and what happens to price and quantity.
- State functional forms and the assumptions (competitive market, ceteris paribus, short run).
- Schools of thought disagree on policy questions. Auto-grade only what the source's model implies ("in this model…"); put judgement questions in `open`.
- Recompute every equilibrium and elasticity.

**Example:**

```json
{
  "id": "u1-p3", "type": "numeric", "from": "generated",
  "anchor": { "label": "§4.3 Market Equilibrium, p. 82" },
  "prompt": "Demand is $Q_d = 100 - 2P$ and supply is $Q_s = 20 + 2P$, with $P$ in dollars. What is the equilibrium quantity?",
  "numeric": { "value": 60, "tol": 0, "unit": "units" },
  "hints": ["At equilibrium $Q_d = Q_s$. Solve for $P$ first."],
  "explanation": "Setting $100 - 2P = 20 + 2P$ gives $P = 20$. Substituting into either equation gives $Q = 60$."
}
```

## Languages

**Natural shapes:** translation both ways; conjugation in context; sentence building; cloze for vocabulary and particles; matching (word ↔ meaning, only for words that get confused); spot the error in a sentence.

**Pitfalls:**
- There must be production in the target language, not only recognition: at least one translation into it or a sentence to write.
- Sentences have several right translations. `short` is for single words, fixed forms and conjugations; sentences go in `open` with the key structures in the rubric and two acceptable versions in the model answer.
- `short` matching ignores case but not accents: `está` and `esta` are different answers (and often different words). Say in the prompt whether accents are required, and do not add the unaccented form to `accept` unless you mean to allow it.
- Use only vocabulary and grammar the source has introduced up to this unit.
- For word-order tasks, check that exactly one arrangement is grammatical.
- Say which variety and register you want (tú or usted, UK or US spelling) when it changes the answer.

**Example:**

```json
{
  "id": "u1-p6", "type": "open", "from": "generated",
  "anchor": { "label": "Unidad 5, 'Desde hace / llevar', p. 74" },
  "prompt": "Translate into Spanish: 'I have been living here for three years.'",
  "rubric": [
    "Uses the present tense, or `llevar` + gerund, not a perfect tense",
    "Expresses the duration with `desde hace tres años` or `llevo tres años`",
    "Verb form agrees with *yo*"
  ],
  "hints": [
    "English uses a perfect tense here. Does Spanish, for an action that is still going on?",
    "The unit gives two patterns for 'for + time' with ongoing actions. Either one works."
  ],
  "solution": "*Vivo aquí desde hace tres años.*\n\nAlso correct: *Llevo tres años viviendo aquí.* Spanish uses the present for an action that began in the past and continues now."
}
```

## Statistics

**Natural shapes:** choose the test; interpret output; computation (a statistic, an interval, a probability); misconception-based choice on what a p-value or a confidence interval means; experimental design; spot the error in a conclusion.

**Pitfalls:**
- State the design completely: number of groups, paired or independent, type of variable, sample size, assumptions. An underspecified design makes two tests defensible.
- Interpretation questions should use the standard misreadings as distractors (p as the probability the null is true; "95% probability the parameter is in this interval"; no evidence of an effect read as evidence of no effect).
- Follow the source's conventions: $z$ or $t$, $n$ or $n-1$, one- or two-sided, which table values. Recompute every statistic in Python and set `tol` for table rounding.
- Put software output in the `code` field, exactly as the source's tool prints it.

**Example:**

```json
{
  "id": "u1-p2", "type": "choice", "from": "generated",
  "anchor": { "label": "§8.2 Interpreting Confidence Intervals, p. 301" },
  "prompt": "A study reports a 95% confidence interval for the mean difference between two treatments of (−0.4, 2.1). Which conclusion is justified at the 5% significance level?",
  "options": [
    { "text": "There is a 95% probability that the true difference lies between −0.4 and 2.1", "why": "The true difference is fixed, not random. 95% describes how often the method produces an interval that covers it." },
    { "text": "The data are compatible with no difference, since 0 lies inside the interval", "correct": true, "why": "A two-sided test at the 5% level rejects only values outside the 95% interval, and 0 is inside." },
    { "text": "The treatments differ, since most of the interval is positive", "why": "How much of the interval lies on one side of 0 is not a test; what matters is whether 0 is inside." }
  ],
  "explanation": "A 95% interval contains exactly the values a two-sided 5% test would not reject. Zero is among them, so the study has not shown a difference. It has not shown that there is none, either."
}
```

## Anything else

For a subject not listed, find the nearest relative above and ask three questions:

1. What does a competent person in this field *produce*? (A diagnosis, a plan, a drawing, a critique, a calculation.) At least one problem makes the learner produce it, as `open` if no other type fits.
2. What do beginners characteristically get wrong? Those are the distractors and the bugs.
3. Which answers are fact and which are judgement? Facts can be auto-graded; judgements go in `open` with a rubric about the quality of the reasoning.

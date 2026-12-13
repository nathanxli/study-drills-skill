# Writing problems

Quality rules for everything that goes into a bank, and how the page grades each type: half of all bad problems are good questions that the page grades wrongly.

## What a problem is for

The learner has just read the source. A problem makes them retrieve or use one idea from it and tells them at once whether they could. Three tests:

1. **It tests an idea, not a sentence.** Ask what the learner should be able to do next week because of this section. Problems about the author's wording, the order of examples, or incidental facts fail.
2. **It is answerable from the source:** from the passage the anchor points to, plus what the source assumes the reader already knows. If you need outside knowledge to write the key, the learner needs it to answer.
3. **One idea per problem.** If a wrong answer could come from either of two misunderstandings, the feedback cannot say which. Split it.

## Prompts

- Self-contained: define every symbol, give every constant, state the language version if it matters. If the prompt cites a numbered result from the source, say what it states ("the monotone convergence theorem (Theorem 2.1.10): a monotone sequence converges if and only if it is bounded").
- Say what form the answer takes whenever the page grades by matching: "Type the output exactly as Python shows it", "Answer in m/s to two decimal places".
- Put code and quoted passages in the `code` field, not in the prompt. It is shown verbatim and never run through Markdown.
- Ask one question. "What is X and why?" is two unless the type is `open`.
- Do not give an answer away before the learner has tried: not in the prompt, the unit intro, or the prompt, code or options of an earlier problem. (Feedback shown after answering may.)
- Do not prop up a factual question with "according to the text". Attribution is for interpretations and contested claims: name who holds the view, or say that the selection is the source's ("the three long-term factors the article lists").

## Shapes

Pick the shape that makes the learner do what someone who understands the idea can do. Eight problems of one shape are fine if the material calls for it.

| Shape | Type | Avoid when |
| - | - | - |
| Apply the idea to a scenario the source did not use (the default for a unit's central idea) | any | it is the source's example with new numbers |
| Misconception-based multiple choice | `choice` | you would have to invent filler distractors |
| True/false **with the reason** ("False, because …" options) | `choice`, `open` | bare true/false: a coin flip |
| Sorting into a category ("select every item that is X") | `choice` + `multi` | membership is opinion |
| Recall of a term, symbol or value | `short` | several phrasings are right |
| Computation, predicted output, traced value | `numeric`, `short` | the answer has many equivalent forms |
| Ordering a process, chain or timeline (3–7 items) | `order` | steps are parallel or ordered by convention |
| Matching confusable items (3–6 pairs) | `match` | the pairs are unrelated, or a right side fits two lefts |
| Spot the error in a worked answer | `choice`, `open` | the planted error is a typo |
| Write or fix code | `code` | |
| Explain why, prove, derive, compare, argue, translate | `open` | the answer is a definition to recite, or no rubric could grade it |

Figures cannot be shown: describe the set-up in words or skip the problem.

## How the page grades each type

**`choice`.** A single-answer question is graded the moment an option is clicked. It is select-all when `multi` is true or more than one option is `correct`; then the learner must pick exactly the correct set. Options appear in bank order, so vary where the correct one sits. After answering, the learner sees the `why` of each option they picked, then the `explanation`.

**`short`.** The answer must equal one of the `accept` strings after lower-casing, removing backticks and quotes, collapsing spaces and dropping a final period. Nothing else is forgiven: `[9,16,25]` and `[9, 16, 25]` differ, as do `x+1` and `1+x`. So use `short` only for a word, a symbol, a short output or a fixed format spelled out in the prompt; list every reasonable variant, canonical form first (it is what "Show answer" displays); if you cannot list the variants, use `choice` or `open`.

**`numeric`.** The page takes the **first number** typed (commas removed, `1.5e3` understood) and accepts it within `tol` of `value`. So `2.5 x 10^3` is read as 2.5 and `1/3` as 1: choose the unit so the answer is an ordinary number, or ask for a decimal. `tol` is absolute: about 1–2% of a computed value, 0 only for counts and exact integers. `unit` is a label beside the box and is not checked, so the prompt names the unit.

**`order`.** The whole sequence must match, so the order has to be the only defensible one.

**`match`.** The rights go into a dropdown as plain text: no math, bold or links, under about 70 characters, and unique. Put the long or formatted side on the left. Every pair must be correct.

**`code`.** The page shows the starter, the file path and the run command; the learner works in their editor and clicks "Tests pass" or "Show solution". The test is the grader. `solution` must be a complete replacement for `starter`.

**`open`.** The learner writes, clicks "Compare with model answer", then ticks the rubric items their answer covered. All ticked counts as correct. Nothing checks the ticks, so each rubric item must be something a learner can apply honestly to their own answer.

## Distractors

A distractor is worth including only if someone who half-understands the material would choose it.

- **Start from misconceptions.** For each wrong option, name the wrong belief or slip that leads to it: confusing two terms, applying a rule outside its conditions, an off-by-one, a sign error. If you cannot name it, delete the option. Three options are enough when only two real misconceptions exist.
- **Each `why` names that belief** and corrects it in a sentence or two: "This assumes `b = a` copies the list. Assignment only adds a second name." Never just "Incorrect."
- **Exactly one defensible answer** (or exactly the marked set). Read each distractor as a well-informed pedant would: is it true in an edge case, or under a version, convention or school of thought the stem does not fix? Then fix the option or the stem.
- **No tells.** Keep options similar in length, grammar and detail. No "all of the above" or "none of the above".
- **Numbers:** make distractors the results of specific mistakes (forgot to square, used the diameter), and compute them.

## Explanations and `why`

- Two to four sentences: the reasoning that produces the answer, then, if useful, the general rule. A learner who got it wrong should see where their thinking diverged.
- Every claim must be supported by the source. If the source and your own knowledge differ (an older edition, a simplification), follow the source; if the source is plainly wrong or contradicts itself there, do not build a problem on that passage.
- Do not introduce material the source has not covered. A pointer forward is fine ("§4.2 removes the need for the clone").

## Rubrics and model answers

- **2–5 rubric items, each one checkable point** that an answer either contains or does not. "States that both variables would free the same memory" is checkable. "Shows good understanding" is not.
- **The prompt must ask for every rubric item.** If the rubric wants an example, the prompt says "and give an example".
- **Proofs:** rubric items are the load-bearing steps: the set-up ("fixes an arbitrary $\epsilon > 0$"), the key choice ("chooses $M > 1/\epsilon$"), the verification, and the result that licenses a step where one is needed. The page counts the problem correct only when every item is ticked, so phrase items by what must be established rather than how, or as either/or, so that every valid route can earn them. Give a second route in the model answer after the first.
- **Arguments and essays:** the rubric rewards structure and evidence (a position, two specific pieces of evidence, a counter-argument addressed), never one side of a real debate.
- **Translations:** the rubric lists the structures that matter (tense, agreement, word order, the key idiom); the model answer gives two acceptable versions when they exist.
- **The model answer** is what a strong learner would write: complete, correct, about the length you expect of them, and earning every rubric point. For proofs, write the whole proof with every step justified; it may use only what the source has established by that section, and must use the source's definitions.

## Hints

- **2–3 hints** on every `code` and `open` problem and on any prompt over about 400 characters (the validator enforces this). On short problems add one only where a learner could be stuck on how to begin.
- **A ladder from nudge to nearly the answer;** the page reveals one at a time:
  1. *Orient:* which idea, definition or passage applies.
  2. *Method:* the key move, without carrying it out.
  3. *Nearly there:* the first step done, or the skeleton of the answer.
- A hint never restates the prompt, and the last one stops short of the full answer.

## Anchors

Every problem carries `anchor: {label, url?}` naming the passage that covers its idea. The label is always shown; the url makes it a link.

| Source | label | url |
| - | - | - |
| Web docs, online book, wiki | section number and heading: "§4.1 Ownership Rules" | the page URL with the section's `#fragment` |
| PDF | "p. 112, §3.2 Limits" (printed page number) | a relative link with `#page=112` if the PDF sits in or near the drills folder; otherwise none |
| Notes, EPUB, plain text | the nearest heading: "§7.4 Fencing: the tide number" | none |
| Video or audio | "Lecture 4, 12:30" | the video URL with its time parameter |
| Slides | "Lecture 4, slide 18" | none, or the deck URL |
| Topic only, no source | the public reference you found, at section level | its URL |

- Take fragments from the page itself (the `[#id]` lines that `page_outline.py` prints), never guess them.
- Point at the passage that covers *this* idea, as precisely as the source allows. Eight problems that all link to the top of the chapter are not anchored.
- A passage with no id of its own gets the page URL without a fragment and a label that says where to look.
- A problem taken from the source's exercises still links to the passage that teaches it, with the exercise's number in the label: "Exercise 2.1.5 (see Example 2.1.8)".
- Only a source with no addressable locations at all (an unstructured pasted paragraph) justifies running the validator with `--no-anchors`.

## Difficulty ladder

Order a unit roughly from easy to hard:

1. **Retrieve:** state or recognise the idea.
2. **Use, familiar:** apply it in a case like the source's examples.
3. **Use, unfamiliar:** a scenario the source did not show; a bug to fix.
4. **Produce:** write the function, the proof, the paragraph.
5. **Stretch:** combine two ideas of the unit, a boundary case, "why is this hypothesis needed".

Most problems sit on rungs 2–4. **Harder** problems, when asked for, are rungs 4–5: unfamiliar scenarios, combined ideas, less scaffolding. Harder never means more obscure facts or trickier wording.

## Using the source's own problems

- Pick the ones that test the unit's main ideas and suit the page. Skip those needing figures, long multi-part projects, and exercises that depend on later sections.
- Keep the mathematical or technical content exactly; you may shorten the wording and must make the prompt self-contained. A multi-part exercise can become several problems or one `open` problem with a rubric item per part.
- Write what the source lacks: the solution, rubric, hints, explanation, and for code the tests.
- An adapted exercise is still `from: "source"` if its substance is the source's. A new problem inspired by one is `from: "generated"`.

## Text formatting

The bank `title`, unit titles, anchor labels and the source label are **plain text**. Every other text field is **Markdown-lite**, and the page renders only:

- paragraphs (blank line between) and line breaks within one;
- `- ` bullet lists, when every line of the block is a list item, so put a blank line before a list;
- `**bold**`, `*italic*`, `` `inline code` ``, fenced code blocks;
- `[text](https://…)` links, with parentheses in the URL percent-encoded;
- `$inline math$` and `$$display math$$` (KaTeX; not full LaTeX: use `aligned` inside `$$…$$`, no custom macros).

Not rendered: headings, numbered lists, tables, images, HTML tags.

- **JSON needs every backslash doubled:** `"$\\frac{1}{n}$"`. Undoubled, `\frac`, `\to`, `\times`, `\text`, `\neq`, `\rho` and others silently turn into control characters.
- **Every `$` starts math** (write "USD 40"), and **`*` outside code and math starts emphasis** (write `$a \\cdot b$` or use backticks).

## Changing existing problems

The page stores the learner's answers in the browser under the bank's `title`, per problem `id`.

- Keep `title` unchanged once a file exists, or every stored answer is orphaned.
- New problems continue the numbering in their unit and never reuse a number, even one whose problem was dropped. Appending never reorders or renumbers.
- Wording fixes keep the id. If you change what a problem asks, or its options, items or pairs, give it a new id and remove the old one: a stored answer to the old version would otherwise be shown against the new one.

# Writing problems

Quality rules for everything that goes into a bank. Read this before drafting. The page's own behaviour (how it matches answers, what Markdown it renders) is described here too, because half of all bad problems are good questions that the page grades wrongly.

## Contents

- [What a problem is for](#what-a-problem-is-for)
- [Prompts](#prompts)
- [How the page grades each type](#how-the-page-grades-each-type)
- [Distractors](#distractors)
- [Explanations and `why`](#explanations-and-why)
- [Rubrics and model answers](#rubrics-and-model-answers)
- [Hints](#hints)
- [Anchors](#anchors)
- [Difficulty ladder](#difficulty-ladder)
- [Using the source's own problems](#using-the-sources-own-problems)
- [Text formatting](#text-formatting)
- [Ids, titles and changing existing problems](#ids-titles-and-changing-existing-problems)

## What a problem is for

The learner has just read the source. A problem makes them retrieve or use one idea from it and tells them at once whether they could. That gives three tests for every problem:

1. **It tests an idea, not a sentence.** Ask what the learner should be able to do next week because of this section. Problems about the author's wording, the order of examples, or incidental facts fail this test.
2. **It is answerable from the source.** Everything needed is in the passage the anchor points to, plus what the source assumes the reader already knows. If you need outside knowledge to write the key, the learner needs it to answer.
3. **One idea per problem.** If a wrong answer could come from either of two misunderstandings, the feedback cannot say which. Split it.

The skill writes no lessons. Explanations say why the answer is the answer and point back to the source. They do not re-teach the section.

## Prompts

- Make the prompt self-contained: define every symbol, give every constant, state the language version if it matters. If it cites a numbered result or definition from the source, say what that result states ("the monotone convergence theorem (Theorem 2.1.10): a monotone sequence converges if and only if it is bounded"), so the problem still makes sense with the book closed.
- Say what form the answer takes whenever the page grades it by matching: "Type the output exactly as Python shows it", "Answer in m/s to two decimal places", "Give the four coefficients separated by spaces".
- Put code and quoted passages in the `code` field, not in the prompt. It is shown verbatim, keeps line breaks and indentation, and is never run through Markdown.
- Ask one question. "What is X and why?" is two questions unless the type is `open`.
- Do not give the answer away before the learner has tried: not in the prompt, the unit intro, or the prompt, code or options of an earlier problem. Feedback shown after answering is different. An explanation may state what a later problem asks the learner to assemble, and a closing `open` problem that draws the unit's earlier answers together is good design.
- Do not prop up a factual question with "according to the text": a fact is a fact. Attribution is for interpretations and contested claims: name who holds the view ("Fischer argued that…"), or, when the source itself is the one making a judgement or selection, say so ("the three long-term factors the article lists").

## How the page grades each type

Knowing this is what keeps a correct learner from being marked wrong.

**`choice`.** A single-answer question is graded the moment an option is clicked. A question is select-all when `multi` is true or more than one option is `correct`; then the learner must pick exactly the correct set. Options appear in bank order (they are not shuffled), so vary where the correct one sits. After answering, the learner sees the `why` of each option they picked, then the `explanation`.

**`short`.** The answer must equal one of the `accept` strings after both are lower-cased, backticks and quotes removed, runs of spaces collapsed, and trailing periods dropped. Nothing else is forgiven: `[9,16,25]` and `[9, 16, 25]` are different, as are `x+1` and `1+x`, "colour" and "color". So:
- use `short` only when the answer is a word, a symbol, a short output or a fixed format you spelled out in the prompt;
- list every reasonable variant in `accept`, canonical form first (the first entry is what "Show answer" displays);
- if you cannot list the variants, the problem is a `choice` or an `open`.

**`numeric`.** The page takes the **first number** in what the learner typed (commas removed, `1.5e3` understood) and accepts it if it is within `tol` of `value`. Consequences:
- `2.5 x 10^3` is read as 2.5 and `1/3` as 1. Choose the unit so the answer is an ordinary number (kJ rather than J), or ask for e-notation or a decimal explicitly.
- `tol` is absolute. For a computed quantity set it to cover sensible rounding, about 1–2% of the value. Use 0 only for counts and exact integers.
- `unit` is a label shown beside the box. It is not checked, so the prompt must name the unit to answer in.

**`order`.** `items` are written in the correct order and shuffled on screen. The whole sequence must match, so the order has to be the only defensible one.

**`match`.** Each `pairs` entry is `[left, right]`. The rights go into a dropdown as plain text: backticks are stripped, and math, bold and links do not render there. So the right side is the short, plain one (a name, a term, a value; under about 70 characters) and the long or formatted side goes on the left: descriptions on the left, the names they describe on the right. Rights must be unique. Every pair must be correct for the problem to count.

**`code`.** The page shows the starter, the file path and the run command. The learner works in their editor and clicks "Tests pass" or "Show solution"; the page cannot run anything. So the test is the grader: see the coding section of [subject-guide.md](subject-guide.md). `solution` must be a complete replacement for `starter`. `file` is relative to the bank's folder, `run` is executed inside `exercises/`, and `lang` is the language's lowercase name.

**`open`.** The learner writes, clicks "Compare with model answer", then ticks the rubric items their answer covered. All ticked counts as correct. Nothing checks the ticks, so the rubric has to be something a learner can apply honestly to their own answer.

## Distractors

A distractor is worth including only if someone who half-understands the material would choose it.

- **Start from misconceptions.** For each wrong option, name the wrong belief or slip that leads to it: confusing two terms, applying a rule outside its conditions, an off-by-one, a sign error, the everyday meaning of a technical word. If you cannot name it, delete the option.
- **Each `why` names that belief** and corrects it in one or two sentences: "This assumes `b = a` copies the list. Assignment only adds a second name." The `why` of the correct option says why it is right. Write "why you might think so, and why not", never "Incorrect."
- **Exactly one defensible answer** (or exactly the marked set, for select-all). Read each distractor as a well-informed pedant would. If they could argue for it, fix the option or the stem.
- **No tells.** Keep options similar in length, grammar and level of detail. The correct option must not be the longest, the only one with a hedge, or the only one echoing the stem's wording.
- **No "all of the above" / "none of the above".** They test test-taking. If several options are true, make it select-all.
- **Three options are enough** when only two real misconceptions exist. A fourth filler option adds nothing.
- **Numbers:** make distractors the results of specific mistakes (forgot to square, used diameter for radius), and compute them.

## Explanations and `why`

- Required on every type except `open` (whose model answer plays that role).
- Two to four sentences: the reasoning that produces the answer, then, if useful, the general rule. A learner who got it wrong should be able to see where their thinking diverged.
- Every claim must be supported by the source. If the source and your own knowledge differ (an older edition, a simplification), follow the source and do not "correct" it silently; if the source is plainly wrong, drop the problem.
- Do not introduce material the source has not covered. A pointer forward is fine ("§4.2 removes the need for the clone").

## Rubrics and model answers

For `open` problems.

- **2–5 rubric items, each one checkable point** that an answer either contains or does not. "States that both variables would free the same memory" is checkable. "Shows good understanding" is not.
- **The prompt must ask for every rubric item.** If the rubric wants an example, the prompt says "and give an example". An independent, competent answer to the prompt should earn every point; verification tests exactly this.
- **Proofs:** rubric items are the load-bearing steps, in order: the set-up ("fixes an arbitrary $\epsilon > 0$"), the key choice ("chooses $M > 1/\epsilon$"), the verification, and where needed the result that licenses a step ("by the Archimedean property"). Do not list one particular route's algebra if another route is valid; say "shows $|x_n - x| < \epsilon$ for all $n \ge M$".
- **Proofs with more than one route:** the page counts an `open` problem correct only when every item is ticked, so an item that only one route can earn marks a valid proof wrong. Write such items as either/or ("Gets a contradiction: either from the Archimedean property applied to a supposed bound, or by comparing two terms $x_M$ and $x_{M+2}$ with $\epsilon = 1$"), or phrase them by what must be established rather than how. Give the second route in the model answer after the first ("Another way: …").
- **Arguments and essays:** the rubric rewards structure and evidence (a position, two specific pieces of evidence, a counter-argument addressed), never one side of a real debate.
- **Translations:** the rubric lists the structures that matter (tense, agreement, word order, the key idiom). The model answer gives two acceptable versions when they exist.
- **The model answer** is what a strong learner would write: complete, correct, about the length you expect of them. It must itself earn every rubric point. For proofs, write the whole proof, with every inequality justified.

## Hints

Hints keep a stuck learner working instead of opening the solution.

- **Always 2–3 hints** on coding, bug-fix, proof, derivation and other long-form problems (every `code` and `open` problem, and any prompt over about 400 characters). On short problems add a hint only where a learner could be stuck on how to begin.
- **A ladder from nudge to nearly the answer.** The page reveals one at a time.
  1. *Orient:* which idea, definition or passage applies. "What does the definition of convergence ask you to produce for each $\epsilon$?"
  2. *Method:* the key move, without carrying it out. "You need $1/M < \epsilon$. Which property of the real numbers gives you such an $M$?"
  3. *Nearly there:* the first step done, or the skeleton of the answer. "Take $M > 1/\epsilon$. Then for $n \ge M$, bound $1/n$ by $1/M$."
- A hint never just restates the prompt, and the last hint stops short of the full answer: the learner should still have something to do.
- For code, hints follow the same ladder: what the error message means, which construct from the section applies, the shape of the fix.

## Anchors

Every problem carries `anchor: {label, url?}` naming the passage that covers its idea, so the learner can reread exactly that. The label is always shown; the url makes it a link.

| Source | label | url |
| - | - | - |
| Web docs, online book | section number and heading: "§4.1 Ownership Rules" | the page URL with the heading's `#fragment` |
| Wikipedia and similar | "Causes of World War I § Alliances" | article URL with the section's `#fragment` |
| PDF | "p. 112, §3.2 Limits" (printed page number if the two differ; say which) | a relative link to the file with `#page=112` if the PDF sits in or near the drills folder; otherwise none |
| EPUB or plain text | chapter and nearest heading: "Ch. 3, 'The Monotone Convergence Theorem'" | none |
| Video or audio lecture | "Lecture 4, 12:30" | the video URL with its time parameter (`&t=750s` on YouTube) |
| Slides | "Lecture 4, slide 18" | none, or the deck URL |
| Topic only, no source | the best public reference you found, at section level | its URL |

- Take fragments from the page itself (the `id` on the heading), never guess them. Check that each URL loads and lands on the heading.
- Point at the passage that covers *this* idea, as precisely as the source allows. Twelve problems that all link to the top of the chapter are not anchored.
- Any element's `id` works as a fragment, and on many sites the ids sit on an enclosing section, theorem or paragraph element rather than on the heading. `scripts/page_outline.py` lists them. Wikipedia-style ids with commas, dashes and accents work as they are; copy them exactly.
- A passage with no id of its own (a page's introduction above the first heading) gets the page URL without a fragment and a label that says where to look ("Introduction, above the first heading").
- A unit that spans several sections: list them in the label and link the first.
- **A problem taken from the source's exercises** still links to the passage that teaches it, since that is what the learner needs to reread. The exercise's number goes in the label: `"Exercise 2.1.5 (see Example 2.1.8)"`. An unnumbered exercise is named by where it sits ("the exercise after Listing 4-3").
- The unit's own `anchor` is the section the unit covers. The page falls back to it in the feedback of auto-graded problems that have none, but every problem should have its own.
- A source with no addressable locations at all (an unstructured pasted paragraph) is the only case for running the validator with `--no-anchors`.

## Difficulty ladder

Order the problems in a unit roughly from easy to hard, so early ones rebuild the idea and later ones stretch it:

1. **Retrieve:** state or recognise the idea (cloze, a plain choice).
2. **Use, familiar:** apply it in a case like the source's examples (predict the output, compute, match).
3. **Use, unfamiliar:** a scenario the source did not show; a distractor-rich choice; a bug to fix.
4. **Produce:** write the function, the proof, the paragraph.
5. **Stretch:** combine two ideas of the unit, a boundary case, "why is this hypothesis needed".

Not every unit needs every rung, and most of a unit's problems should sit on rungs 2–4. When the learner asks for **harder** problems, add at rungs 4–5: unfamiliar scenarios, combined ideas, less scaffolding, edge cases. Harder never means more obscure facts or trickier wording.

## Using the source's own problems

If the source has exercises, they come first: the author chose them to fit the text.

- Pick the ones that test the unit's main ideas and suit the page. Skip those needing figures the page cannot show, long multi-part projects, and exercises that depend on later sections.
- Tag them `from: "source"` and include the source's numbering in the anchor label (see Anchors). Informal invitations count too ("try adding code that uses `s` after the call", "prove this yourself"). Keep the mathematical or technical content exactly; you may shorten the wording and must make the prompt self-contained. A multi-part exercise can become several problems or one `open` problem with a rubric item per part.
- Write what the source lacks: the solution, rubric, hints, explanation, and for code the tests.
- An adapted exercise (changed numbers, a part of a larger exercise turned into a `choice`) is still `from: "source"` if its substance is the source's. A new problem inspired by one is `from: "generated"`.
- Fill the remaining ideas with generated problems.

## Text formatting

The bank `title`, unit titles, anchor labels and the source label are **plain text**: they also appear in the unit menu and in the request the learner pastes, where nothing renders. Prompts, options, whys, hints, explanations, rubric items, solutions, overview, setup and intro are **Markdown-lite**. The page renders only:

- paragraphs (blank line between), and line breaks within a paragraph;
- `- ` bullet lists, when *every* line of the block is a list item, so put a blank line before a list;
- `**bold**`, `*italic*`, `` `inline code` ``, fenced code blocks (put a blank line before and after);
- `[text](https://…)` links, http(s) only. A `)` in the URL cuts the link, so percent-encode parentheses as `%28` and `%29`;
- `$inline math$` and `$$display math$$`, rendered with KaTeX loaded from a CDN (offline, the learner sees the raw LaTeX).

Not rendered: headings, numbered lists, tables, images, HTML tags, underscores for emphasis.

Things that bite:

- **JSON needs every backslash doubled.** `"$\\frac{1}{n}$"` is right. `"$\frac{1}{n}$"` is valid JSON that silently becomes a form-feed character followed by `rac`; `\to`, `\times`, `\text`, `\theta`, `\beta`, `\neq`, `\nu`, `\rho` and `\right` are destroyed the same way. The validator catches these, but write them doubled from the start.
- **Every `$` starts math.** For money write "USD 40" or "40 dollars". Inside inline code a `$` is safe.
- **`*` outside code and math starts emphasis.** Write multiplication as `$a \\cdot b$` or put the expression in backticks.
- Code that the learner should read carefully goes in the `code` field or a fenced block, never inline in a sentence across several lines.
- Match right-hand sides are plain text (see above).
- KaTeX is not full LaTeX: no `\begin{align}` (use `aligned` inside `$$…$$`), no custom macros, no `\label`.

## Ids, titles and changing existing problems

The page stores the learner's answers in the browser under the bank's `title`, per problem `id`.

- Keep `title` unchanged once a file exists, or every stored answer is orphaned.
- Ids are `<unit id>-p<n>`: `u1-p1`, `u1-p2`… New problems continue the numbering in their unit and never reuse a number, even one whose problem was dropped.
- Wording fixes keep the id. If you change what a problem asks, or its options, items or pairs, give it a new id (the next free number) and remove the old one: a stored answer to the old version would otherwise be shown against the new one.
- Appending never reorders or renumbers what exists.

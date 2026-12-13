# Math

**Natural shapes:** computation; proof; counterexample; fill a gap in a proof; why is this hypothesis needed; true/false with justification; spot the error in a worked answer.

**Pitfalls:**
- A unit on a proof-based section needs at least one full proof to write. Recognising a correct proof does not count.
- When a proof has more than one natural route, write the rubric so each route can earn every point (either/or items); see writing-problems.md.
- Use the source's own definitions and notation exactly (does its sequence start at $n = 1$? is $\mathbb{N}$ with or without 0? is the bound $<\epsilon$ or $\le\epsilon$?). A proof graded against a different definition is graded wrongly.
- Use only results the source has established by this section. If the model proof needs the Archimedean property, the source must have it earlier.
- Recompute every number, and go through each model proof line by line before the checker does: what justifies each step, are the quantifiers in the right order, do the edge cases hold.
- Symbolic answers do not fit `short`. Ask for a number, offer forms as `choice`, or use `open`.
- Double every LaTeX backslash in JSON.

**Example** (for style and field use; do not copy its content):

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

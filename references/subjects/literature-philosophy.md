# Literature and philosophy

**Natural shapes:** close reading; map an argument into premises and conclusion; strongest objection; compare and contrast (two readings, two positions); explain in your own words; cloze only for technical terms.

**Pitfalls:**
- Interpretive questions have a range of good answers. Use `open`, and write rubrics about what a good answer does (cites specific words, names the premise, anticipates a reply), not which reading it reaches.
- `choice` suits what the text literally says, what a term means, and which statement is the conclusion. It does not suit "what the author really means".
- Quote the passage being discussed (in the `code` field, which keeps line breaks), and keep it short. Quote only what the source or the public domain allows; otherwise cite the lines.
- Plot recall is the weakest use of the learner's time. One or two orienting questions at most.
- For philosophy, at least one problem has the learner reconstruct or attack an argument in writing.

**Example** (for style and field use; do not copy its content):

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

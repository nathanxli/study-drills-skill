# Biology and medicine

**Natural shapes:** trace a pathway; matching structure to function; case-based diagnosis; experimental design; cause-and-effect chains ("what happens to X if Y is blocked"); cloze for essential vocabulary.

**Pitfalls:**
- The pull towards pure vocabulary is strong. Keep recall to the terms the learner needs for the other problems, and spend the rest on mechanism and prediction.
- Pathways and cycles need a stated starting point.
- Biology is full of exceptions. Write stems that match the source's level of generality ("in a typical human cell…") so that an exception does not make a distractor defensible.
- Clinical vignettes: use only findings the source ties to the condition, avoid buzzwords that settle the case, and remember this is study material, not advice.
- Figures cannot be shown: "label the diagram" becomes matching structures to functions, or is skipped.

**Example** (for style and field use; do not copy its content):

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

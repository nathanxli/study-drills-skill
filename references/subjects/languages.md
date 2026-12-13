# Languages

**Natural shapes:** translation both ways; conjugation in context; sentence building; cloze for vocabulary and particles; matching (word ↔ meaning, only for words that get confused); spot the error in a sentence.

**Pitfalls:**
- There must be production in the target language, not only recognition: at least one translation into it or a sentence to write.
- Sentences have several right translations. `short` is for single words, fixed forms and conjugations; sentences go in `open` with the key structures in the rubric and two acceptable versions in the model answer.
- `short` matching ignores case but not accents: `está` and `esta` are different answers (and often different words). Say in the prompt whether accents are required, and do not add the unaccented form to `accept` unless you mean to allow it.
- Use only vocabulary and grammar the source has introduced up to this unit.
- For word-order tasks, check that exactly one arrangement is grammatical.
- Say which variety and register you want (tú or usted, UK or US spelling) when it changes the answer.

**Example** (for style and field use; do not copy its content):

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

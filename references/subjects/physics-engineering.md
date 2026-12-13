# Physics and engineering

**Natural shapes:** numeric with units and tolerance; dimensional analysis; Fermi estimation; design under constraints; misconception-based choice for concepts; spot the error.

**Pitfalls:**
- Give every constant with the precision you expect ($g = 9.8\ \text{m/s}^2$ or 9.81; they differ in the third figure) and name the unit to answer in.
- Recompute every value in Python and set `tol` to cover rounding of intermediate steps (about 1–2%).
- Keep answers as ordinary numbers by choosing the unit (kJ, mm, µF). The page reads `2.5 x 10^3` as 2.5.
- Extra data in a prompt is a fair test of modelling, but say nothing false and leave nothing needed unstated.
- Conceptual questions need distractors from the well-documented misconceptions (force implies motion, heavier falls faster, current is used up).
- Figures cannot be shown. Describe the set-up in words precisely enough to draw it.

**Example** (for style and field use; do not copy its content):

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

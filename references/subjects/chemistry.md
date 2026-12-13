# Chemistry

**Natural shapes:** balance an equation (coefficients as a fixed-format `short`); stoichiometry; predict the product; mechanism steps as `order`; sorting (strong/weak acids, soluble/insoluble) as select-all.

**Pitfalls:**
- Give molar masses and constants; otherwise correct answers differ in the last figure.
- Subscripts and charges: write formulas in math, `$\\text{H}_2\\text{O}$`, or with Unicode subscripts (H₂O). Never rely on plain "H2O" where it could be misread.
- Structures cannot be drawn. Use systematic names, and skip problems that need a drawn mechanism.
- "Predict the product" needs stated conditions (solvent, temperature, catalyst, with or without peroxides).
- Significant figures: say how many you expect and set `tol` to match.

**Example** (for style and field use; do not copy its content):

```json
{
  "id": "u1-p2", "type": "short", "from": "generated",
  "anchor": { "label": "§3.1 Balancing Chemical Equations, p. 96" },
  "prompt": "Balance $\\text{C}_3\\text{H}_8 + \\text{O}_2 \\to \\text{CO}_2 + \\text{H}_2\\text{O}$ with the smallest whole-number coefficients. Type the four coefficients in order, separated by spaces (write 1 where a coefficient is 1).",
  "accept": ["1 5 3 4", "1, 5, 3, 4", "1,5,3,4"],
  "explanation": "Carbon: 3 on the left needs 3 CO₂. Hydrogen: 8 needs 4 H₂O. Oxygen on the right is then 6 + 4 = 10 atoms, so 5 O₂."
}
```

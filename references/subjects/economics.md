# Economics

**Natural shapes:** graph shifts (in words); model calculations; case decisions; misconception-based choice (shift versus movement along a curve, nominal versus real, accounting versus economic cost); explain the mechanism in an `open`.

**Pitfalls:**
- A `$` starts math on the page. Write "USD 40", "40 dollars", or leave the currency to the numeric `unit` label.
- Diagrams cannot be drawn. Describe the market and the event; ask which curve moves and what happens to price and quantity.
- State functional forms and the assumptions (competitive market, ceteris paribus, short run).
- Schools of thought disagree on policy questions. Auto-grade only what the source's model implies ("in this model…"); put judgement questions in `open`.
- Recompute every equilibrium and elasticity.

**Example** (for style and field use; do not copy its content):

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

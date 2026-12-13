# Statistics

**Natural shapes:** choose the test; interpret output; computation (a statistic, an interval, a probability); misconception-based choice on what a p-value or a confidence interval means; experimental design; spot the error in a conclusion.

**Pitfalls:**
- State the design completely: number of groups, paired or independent, type of variable, sample size, assumptions. An underspecified design makes two tests defensible.
- Interpretation questions should use the standard misreadings as distractors (p as the probability the null is true; "95% probability the parameter is in this interval"; no evidence of an effect read as evidence of no effect).
- Follow the source's conventions: $z$ or $t$, $n$ or $n-1$, one- or two-sided, which table values. Recompute every statistic in Python and set `tol` for table rounding.
- Put software output in the `code` field, exactly as the source's tool prints it.

**Example** (for style and field use; do not copy its content):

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

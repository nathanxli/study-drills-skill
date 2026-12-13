# History and social science

**Natural shapes:** ordering a timeline; cause and effect; source analysis; argue a claim with evidence; matching (actors ↔ aims, historians ↔ interpretations); misconception-based choice on firm facts.

**Pitfalls:**
- Separate **fact** from **interpretation**. Dates, treaty terms and who did what can be auto-graded. "The main cause", "the most important factor" and "who was to blame" are debates: never a single-answer `choice`. Either attribute the view ("According to Fischer…", when the source says so) or make it an `open` argument whose rubric rewards evidence, not a side.
- Tertiary sources such as Wikipedia summarise disputes; keep their hedges. If the article says "some historians argue", the problem may not say "historians agree". They also change and sometimes contradict themselves: note the date you read the page in the overview, and avoid passages that conflict with the rest of the article.
- In a `match`, put the long side (aims, interpretations, outcomes) on the left and the short names (actors, historians, crises) on the right, because the right side is a dropdown.
- Timelines need events with firm, distinct dates. Check each against the source.
- Do not ask for dates as bare recall unless the date carries meaning (which came first matters; the day of the month rarely does).
- At least one problem should make the learner build an argument or explain a causal link in writing.
- Anchor to the section of the article or chapter, not just the page.

**Example** (for style and field use; do not copy its content):

```json
{
  "id": "u1-p7", "type": "open", "from": "generated",
  "anchor": { "label": "Causes of World War I § July Crisis", "url": "https://en.wikipedia.org/wiki/Causes_of_World_War_I#July_Crisis" },
  "prompt": "Explain in a short paragraph how a dispute between Austria-Hungary and Serbia became a war involving Russia, Germany and France within about a week. Name the step that brought in each of the three.",
  "rubric": [
    "Russia: mobilised in support of Serbia after Austria-Hungary's declaration of war",
    "Germany: backed Austria-Hungary and declared war on Russia in response to Russian mobilisation",
    "France: allied to Russia; Germany declared war on France",
    "Links the steps as a chain in which each move triggered the next"
  ],
  "hints": [
    "Start from Austria-Hungary's declaration of war on Serbia. Which great power saw itself as Serbia's protector?",
    "Mobilisation is the hinge: whose mobilisation led to whose declaration of war?"
  ],
  "solution": "Austria-Hungary declared war on Serbia on 28 July. Russia, which backed Serbia, ordered mobilisation. Germany, committed to Austria-Hungary, treated Russian mobilisation as a threat and declared war on Russia on 1 August. France was Russia's ally, and Germany declared war on France on 3 August. Each step triggered the next, so a local war became a continental one in a week."
}
```

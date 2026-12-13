# Law

**Natural shapes:** issue spotting; IRAC; applying a rule's elements to facts (`choice` on one element at a time); matching doctrines to their tests; spot the error in a worked answer.

**Pitfalls:**
- Law differs by jurisdiction and changes over time. State the jurisdiction and follow the source's statement of the rule, even where you know a refinement.
- Fact patterns must contain every fact the answer depends on, and no accidental extra issue.
- Grade reasoning, not only outcome: IRAC rubrics give separate points for issue, rule, application and conclusion.
- Cite cases and statutes only as the source does.
- This is study material, not legal advice; no disclaimer is needed in the quiz, but do not write as if advising.

**Example** (for style and field use; do not copy its content):

```json
{
  "id": "u1-p4", "type": "choice", "multi": true, "from": "generated",
  "anchor": { "label": "Ch. 3 Offer and Acceptance, pp. 61–64" },
  "prompt": "Ann emails Bob offering to sell her car for 5,000, adding 'this offer is open until Friday'. Bob gives nothing in return for that promise. On Wednesday a mutual friend tells Bob that Ann has sold the car to Cara. On Thursday Bob emails Ann 'I accept'. Under the common-law rules in the chapter, which issues does this raise? Select all that apply.",
  "options": [
    { "text": "Whether Ann could revoke before Friday although she promised to keep the offer open", "correct": true, "why": "A promise to keep an offer open is not binding without consideration, so this is a live issue." },
    { "text": "Whether Bob learning of the sale from a third party counts as revocation", "correct": true, "why": "Revocation must reach the offeree; whether reliable indirect notice is enough is the issue." },
    { "text": "Whether an acceptance sent by email can ever be valid", "why": "Nothing in the facts restricts the mode of acceptance; Ann herself used email." },
    { "text": "Whether Cara paid a fair price", "why": "The adequacy of the price in a different contract has no bearing on whether Bob accepted in time." }
  ],
  "explanation": "The pattern turns on revocation: an offer can be withdrawn any time before acceptance unless the promise to hold it open was paid for, and the withdrawal is effective once the offeree knows of it from a reliable source."
}
```

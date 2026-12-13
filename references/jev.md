# Option: Jev as a second checker

Jev is TypeSafe's one-pass decision model. It returns typed answers (yes/no, a choice) with probabilities instead of text, which makes it a cheap, differently-built second opinion. Use it only when the learner asked for it in this request; say in the hand-over that it was used.

It needs `JEV_API_KEY` and `JEV_BASE_URL` in the environment. When they are not set, the script prints "skipped" and exits 0: tell the learner in one line which variables to set, and carry on without it. It sends problem text, and in grading the learner's written answers, to the provider the learner configured.

```
python3 scripts/jev_check.py ambiguity <bank.json> [--only ids]     # after compare, in the check step
python3 scripts/jev_check.py grade <bank.json> <answers.json>      # in "Grade my answers"
```

- **Ambiguity check:** each single-answer `choice` problem is sent with its options behind neutral labels. A problem is flagged if Jev's top answer is not the key, or if the runner-up's probability is above about 0.25. Treat a flag like a checker's disagreement: reread the question as a learner would, then fix or drop it. Jev disagreeing is evidence of ambiguity, not proof that the key is wrong.
- **Rubric pre-grading:** for each written answer, one yes/no question per rubric item. Probabilities above 0.7 and below 0.3 are a first pass; anything between, and anything unanswered, is yours to decide from the answer itself. You are still the grader: overrule Jev whenever the answer plainly shows otherwise.
- **Never use Jev to judge whether a proof is valid**, and never to generate anything. It can tell you whether an answer *mentions* a step, not whether the argument holds. The script skips problems that ask for a proof or derivation.
- A refusal, an error or a missing answer means "not checked", never "passed".
- The script sends one question per request on purpose: Jev answers everything in a request in a single pass, so bundled questions influence each other.

The script speaks the Decisions API as documented for AI/ML API (`POST /v1/decisions`) and OpenRouter (`POST /api/alpha/decisions`). If a provider changes that shape, reread its docs before editing the script.

# Follow-up requests

Requests about a quiz that already exists: ones pasted from the page, "next unit", "more problems on …", and reports of a bad problem.

## Requests pasted from the page

The page's "More practice" panel writes a request for the learner to paste. It begins "Using the study-drills skill on `<file>` (`<title>`):", then gives the ask, the unit, the learner's result on every problem, their written answers, and the paths of the exercise files. A wrong result carries what the learner answered only for `choice` ("picked: …"), `short` and `numeric` ("answered: …"); for `order`, `match`, `code` and `open` it gives the result alone.

Find the bank next to the named page: `quiz.html` ↔ `bank.json`, `ch04.html` ↔ `ch04.bank.json`. If only the page survives, recover the bank with `scripts/build_quiz.py --extract <page> -o <bank>`.

### More like these, harder, target my misses

**More like these.** Write the requested number of new problems for the unit at the same level. Cover ideas of the unit that are untested or thinly tested first, then give tested ideas a new scenario. Do not duplicate existing problems.

**Harder.** Write problems on the upper rungs of the difficulty ladder (writing-problems.md), building on what the learner got right: unfamiliar scenarios, two ideas combined, edge cases, less scaffolding, more to produce. Harder never means more obscure.

**Target my misses.** For each problem marked wrong, partly correct or "looked at the solution", work out the idea it tested and what the learner probably believes instead:

- `choice`: compare what they picked with the key. A wrongly picked option's `why` names the belief; in a select-all, a correct option they left out is a miss too.
- `short`, `numeric`: work out which mistake produces the answer they gave.
- `code`: read their exercise file. It shows what they tried, or that they never started.
- `order`, `match`, an untouched `code` file, "looked at the solution": the paste does not say what went wrong. List the two or three likeliest misunderstandings and write a problem that tells them apart, for example with one distractor per belief.

Write a new scenario that tests the same idea and would catch the same misunderstanding. A rewording of the missed problem does not count: the learner has now seen its answer. Keep to the number requested. If there are no misses, say so and offer harder problems instead.

**For all three:**

1. Read the part of the source the unit covers again if it is not in this conversation (new problems need anchors and fidelity like the first ones), and [writing-problems.md](writing-problems.md) if you have not read it in this conversation. The existing bank shows the format and the subject's style. The bank's `source` names the source: a URL, or for the learner's own file its path or title (look next to the quiz folder; ask if you cannot find it).
2. Append to the matching unit in the bank, continuing the id numbering. Leave `title` and every existing problem untouched. Add exercise files for new code problems. If `setup`, the overview or a unit intro has become untrue because of the additions, correct it.
3. Check **only the new problems**, following [verification.md](verification.md) with `--only <new ids>` added to `blind_copy.py export`, to `check_exercises.py --write-solutions`, and to the first two parts of its compare-and-build line (`compare … --all --only <new ids>`, `check_exercises.py … --answers … --only <new ids>`). `validate_bank.py` always checks the whole bank; an exercise file the learner has already worked in gets a warning, which is fine.
4. That line ends with the rebuild and validation. Tell the learner to reload the page (their earlier answers are still there), with the same one line on how the new problems were checked.

### Grade my answers

Grade in chat, and change nothing in the folder unless asked. Grading needs neither the source nor the other reference files: the rubric and model answer are the standard. Reread the source only if one of them looks wrong.

- The results in the paste for `code` and `open` problems are the learner's own ticks: the page cannot run tests or read prose. Your grade replaces them. Where they disagree (marked correct, but a test fails), say so plainly.
- **Written answers:** grade each against its rubric and model answer. For every rubric point say whether the answer earns it, quoting the part that does or naming what is missing, and say what would make the answer complete. A point is earned only by a correct statement of it: a sentence that says the opposite, or contradicts another part of the answer, does not earn it. Credit correct answers that take a different route from the model answer. Check proofs line by line yourself: a proof that mentions every rubric step can still be invalid.
- **Coding answers:** run `python3 scripts/check_exercises.py <bank> --learner`, with `--only <ids>` when the paste covers one unit of a larger bank. It runs each test on a temporary copy of the learner's files, so nothing in their folder changes. It reports pass or fail, marks exercises still holding the starter as not attempted, and notes a file that differs from its reference copy outside the part to edit (read that file: the tests may have been changed). For a failure, read their code and explain what is wrong without simply pasting the solution.
- Be specific and honest. "Mostly right" helps nobody; "you chose $M$ before fixing $\epsilon$, so $M$ cannot depend on it" does.
- End with the score per problem (rubric points earned, tests passed) and nothing more, apart from one line pointing to "Target my misses" if ideas were missed.

## Requests without a paste

- **"Next unit" / "build unit X":** read the plan in `README.md`, read that unit's part of the source, and run the SKILL.md workflow from step 3 for it. Append the unit to the existing bank (for a book, to its chapter's bank, starting the next chapter's pair when a new chapter begins), update the README status, and check the new unit only (`--only`). If there is no README because the first request was a single section, the next section of the same chapter becomes the next unit in the same bank.
- **"More problems on …":** treat as "more like these" for that unit.
- **A problem is wrong or unclear:** look at it again against the source. If it is wrong, fix it (with a new id if what it asks has changed), rebuild, and say what changed. No checker is needed for a fix the learner pointed out and the source settles.

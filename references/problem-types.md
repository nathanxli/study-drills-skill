# Problem shapes: a menu

This is the long menu, for when the short table in [writing-problems.md](writing-problems.md) and your subject's page are not enough: read the entry for the shape you are unsure about, not the whole file. It is a menu, not a quota. For each idea worth testing, ask "what would someone who understands this be able to do that someone who doesn't could not?" and pick the shape that makes the learner do exactly that. A unit of eight problems that are all the same shape is fine if that shape is what the material calls for.

One guardrail: if the topic involves **producing** something (code, a proof, a derivation, a translation, an argument), at least one problem must make the learner produce it. Recognising a correct proof among four options is a different skill from writing one.

Each entry gives what the shape tests, when it is the natural choice, when it is a bad choice, the template `type` it maps to, and a strong and a weak example. The weak examples are the ones to avoid, with the reason.

## Contents

- [The seven template types](#the-seven-template-types)
- [Any subject](#any-subject)
- [Math](#math)
- [Physics and engineering](#physics-and-engineering)
- [Programming](#programming)
- [Chemistry](#chemistry)
- [Biology and medicine](#biology-and-medicine)
- [History and social science](#history-and-social-science)
- [Literature and philosophy](#literature-and-philosophy)
- [Law](#law)
- [Economics](#economics)
- [Languages](#languages)
- [Statistics](#statistics)
- [Shapes the page cannot render](#shapes-the-page-cannot-render)

## The seven template types

| type | The learner does | Graded by |
| - | - | - |
| `choice` | picks one option, or several with `multi` | the page, instantly; shows the `why` of each picked option |
| `short` | types a word, symbol or short output | the page: exact match against `accept`, ignoring case, spacing, backticks, quotes and a final period |
| `numeric` | types a number | the page: first number typed, within `tol` of `value` |
| `order` | moves rows into sequence | the page: the whole sequence must match |
| `match` | picks a right-hand side for each left item from a dropdown | the page: every pair must match |
| `code` | edits a file and runs its test | the learner's terminal; the page records "tests pass" |
| `open` | writes prose, a proof, a translation | the learner, ticking rubric items against the model answer; Claude on request |

`short` is brittle and `open` is self-graded. Those two facts drive most of the "bad when" lines below.

## Any subject

### Recall / cloze → `short`
- **Tests:** retrieving a term, name, symbol or value without cues.
- **Natural when:** the idea has one canonical short name or value the learner must be able to produce cold: a keyword, a command, a constant, the name of a theorem they will cite.
- **Bad when:** several phrasings are right (exact matching rejects them), or the blank is a word from the author's sentence rather than a concept.
- **Strong:** "A Rust type whose values are duplicated by a plain bit copy on assignment, leaving the original usable, implements the ___ trait." Accept `Copy`.
- **Weak:** "Ownership is Rust's most ___ feature." (Answer: "unique".) It tests memory of a sentence. Nobody needs that word.

### Multiple choice with misconception-based distractors → `choice`
- **Tests:** telling the right idea apart from the specific wrong ideas people actually hold.
- **Natural when:** you can name at least two real misconceptions or characteristic slips. Each distractor is what a learner holding that misconception would pick, and its `why` names the misconception.
- **Bad when:** you have to invent filler distractors, a second option is defensible, or the task is really to produce something.
- **Strong:** "A ball is thrown straight up. At the top of its flight its acceleration is: (A) zero [confuses velocity with acceleration]; (B) 9.8 m/s² downward ✓; (C) 9.8 m/s² upward [thinks acceleration points along the earlier motion]; (D) switching from upward to downward [thinks gravity reverses at the top]."
- **Weak:** "Who formulated the laws of motion? Newton / Mozart / Picasso / Cleopatra." Joke distractors make it a recognition task anyone passes.

### True/false with justification → `choice` (verdict + reason options) or `open`
- **Tests:** the boundary of a rule: claims that are almost right.
- **Natural when:** the source states a rule with conditions, and learners over-generalise it.
- **Bad when:** used bare. A plain true/false is a coin flip and teaches nothing when guessed right. Always attach the reason: either options of the form "True, because …" / "False, because …", or an `open` problem whose rubric has the verdict and the reason as separate points.
- **Strong:** "'A bounded sequence must converge.' (A) True: its terms cannot escape, so they settle. (B) False: $(-1)^n$ is bounded and has no limit ✓. (C) True, by the monotone convergence theorem. (D) False: bounded sequences never converge."
- **Weak:** "True or false: mitochondria are the powerhouse of the cell."

### Matching → `match`
- **Tests:** discriminating among related items that learners mix up.
- **Natural when:** there are 3–6 items of the same kind (terms and definitions, functions and effects, authors and claims) and the confusion is between them.
- **Bad when:** the items are unrelated (each pair is answerable by category alone), or a right-hand side fits two lefts. Right-hand sides must be unique and are shown as plain text in a dropdown: keep them short (names, terms, values) with no math or bold, and put descriptions on the left.
- **Strong:** "Match each meaning to its HTTP status: moved permanently, use the new URL / not modified, the cached copy is still good / not authenticated, credentials missing or invalid / access refused whoever you are ↔ 301 / 304 / 401 / 403."
- **Weak:** "Match: Paris, DNA, 1914 ↔ a capital city, a molecule, a year." Nothing is being discriminated.

### Sorting into categories → `choice` with `multi`
- **Tests:** applying a classification rule to instances.
- **Natural when:** the source defines a category by a rule and membership is not obvious for some instances.
- **Bad when:** membership is opinion, or there are many categories. The page has no bucket widget, and `match` cannot do it because right-hand sides must be unique. With two categories, ask "select every item that is X". With three, ask one select-all per category, or skip the shape.
- **Strong:** "Select every type that is `Copy`: `i32` ✓, `bool` ✓, `String`, `(i32, f64)` ✓, `(i32, String)`, `char` ✓." The tuple cases are where the rule bites.
- **Weak:** "Sort these causes into 'important' and 'unimportant'." The categories are a matter of argument, so no key is defensible.

### Ordering a process or timeline → `order`
- **Tests:** knowing a sequence where the sequence is the content.
- **Natural when:** steps of an algorithm or mechanism, phases, a causal chain, a chronology with firm dates. 3–7 items.
- **Bad when:** steps happen in parallel, the order is a convention, two items are simultaneous, or the list is so long that moving rows becomes the work.
- **Strong:** "Order these events of July–August 1914: the assassination at Sarajevo; Austria-Hungary's ultimatum to Serbia; Austria-Hungary declares war on Serbia; Russia orders general mobilisation; Germany declares war on Russia; Britain declares war on Germany."
- **Weak:** "Order: mitosis, photosynthesis, osmosis, respiration." There is no inherent order.

### Explain in your own words → `open`
- **Tests:** reconstructing the reasoning behind an idea.
- **Natural when:** a "why" or "how" is the heart of the section and can be captured in 2–5 checkable points.
- **Bad when:** the answer is a definition to recite (use cloze), or the question is so broad that no rubric could grade it.
- **Strong:** "After `let s2 = s1;` with a `String`, why does Rust stop you using `s1`, instead of letting both variables share the text?" Rubric: only the pointer, length and capacity are copied; two valid owners would both free the buffer; so `s1` is treated as moved.
- **Weak:** "Explain ownership." Unbounded. Any answer is partly right.

### Spot the error in a worked answer → `choice` (which step) or `open` (find and fix)
- **Tests:** checking reasoning, and recognising the characteristic slip.
- **Natural when:** a procedure has a known way of going wrong: dividing by something that may be zero, an off-by-one, a theorem applied without its hypothesis.
- **Bad when:** the planted error is a typo or arithmetic slip unrelated to the idea.
- **Strong:** "Solve $x^2 = 5x$. Step 1: divide both sides by $x$, giving $x = 5$. Step 2: so the only solution is 5. Which step is invalid, and what does it lose?" (Step 1: $x$ may be 0; the solution $x = 0$ is lost.)
- **Weak:** "Find the mistake: 2 + 2 = 5."

### Compare and contrast → `open`, or `match` for feature tables
- **Tests:** holding two related things apart along named dimensions.
- **Natural when:** two things are routinely confused and differ in two or three ways you can name.
- **Bad when:** nobody confuses them, or the prompt names no dimensions and so invites an essay.
- **Strong:** "Give two guarantees TCP makes that UDP does not, and one kind of application where you would still choose UDP, with the reason."
- **Weak:** "Compare TCP and UDP."

### Apply an idea to a new scenario → any type
- **Tests:** transfer: recognising the idea in a situation the source did not use.
- **Natural when:** nearly always. This is the default shape for the central idea of a unit.
- **Bad when:** the scenario needs knowledge from outside the source, or it is the source's own example with the numbers changed (that is recall).
- **Strong:** "A café owner uses a room she owns for storage. A tenant would pay 800 a month for it. What is the monthly opportunity cost of using it for storage, and why is it not zero?"
- **Weak:** the textbook's worked example again with different names.

## Math

### Computation → `numeric` (`short` only for a unique exact form)
- **Tests:** carrying out a procedure correctly.
- **Natural when:** the answer is a single number and fluency with the procedure is a goal of the section.
- **Bad when:** the answer is an expression with many equivalent forms. `short` would reject `1+x` for `x+1`. Ask for a value at a point, offer forms as `choice`, or use `open`.
- **Strong:** "Compute $\lim_{n\to\infty} \frac{3n^2+1}{n^2-4n}$." Value 3, tolerance 0.
- **Weak:** "Simplify $\frac{x^2-1}{x-1}$" as a `short` answer.

### Proof → `open`
- **Tests:** building a valid argument from definitions and earlier results.
- **Natural when:** the section proves things or its exercises say "prove" or "show". Required at least once in any proof-based unit.
- **Bad when:** the proof runs past roughly ten lines; then ask for one part, or use fill-the-gap. The rubric lists the load-bearing steps, not style. Always 2–3 hints, the last one naming the key move.
- **Strong:** "Prove directly from the definition that $\lim_{n\to\infty} \frac{1}{n} = 0$." Rubric: starts from an arbitrary $\epsilon > 0$; chooses $M$ with $M > 1/\epsilon$ (Archimedean property); shows $|1/n - 0| \le 1/M < \epsilon$ for all $n \ge M$.
- **Weak:** "Prove the Bolzano–Weierstrass theorem" in a unit on the definition of a limit. Too long, and the learner will look it up rather than build it.

### Counterexample → `open` (give it and verify it); `choice` when the candidates are the point
- **Tests:** knowing why a false statement fails, and exactly which hypothesis matters.
- **Natural when:** a converse is false, or a theorem fails without one of its hypotheses.
- **Bad when:** the only counterexamples are exotic. As a bare yes/no it is a coin flip.
- **Strong:** "Give a sequence that is bounded but does not converge, and show that it does not converge."
- **Weak:** "Is every bounded sequence convergent? Yes / No."

### Fill a gap in a proof → `short`, `choice` or `open`
- **Tests:** the one key move of a proof, without the cost of writing all of it.
- **Natural when:** a proof is long but turns on one idea: the choice of $\epsilon$, the bound, the case split.
- **Bad when:** the blank is routine algebra or a connective.
- **Strong:** "Since $x_n \to x$, there is an $M$ with $|x_n - x| < 1$ for all $n \ge M$. Hence for $n \ge M$, $|x_n| <$ ___." Options: $|x| + 1$ ✓; $1$; $|x| - 1$; $|x|$.
- **Weak:** blanking the word "Therefore".

### Why is this hypothesis needed → `open` or `choice`
- **Tests:** understanding a theorem as a set of conditions rather than a slogan.
- **Natural when:** learners habitually drop a hypothesis (continuity, boundedness, independence).
- **Bad when:** it turns into listing the hypotheses.
- **Strong:** "The monotone convergence theorem needs the sequence to be bounded. Give a monotone sequence showing the conclusion fails without that."
- **Weak:** "List the hypotheses of the monotone convergence theorem."

## Physics and engineering

### Numeric with units and tolerance → `numeric`
- **Tests:** setting up and evaluating a model.
- **Natural when:** the section's worked examples end in a number.
- **Bad when:** constants or the expected rounding are left unstated, or the tolerance is 0. State every constant, name the unit to answer in, and set `tol` to cover reasonable rounding (about 1–2% of the value).
- **Strong:** "A block slides from rest 1.5 m down a frictionless 30° incline. Take $g = 9.8\ \text{m/s}^2$. What is its speed at the bottom, in m/s?" Value 3.83, tolerance 0.05, unit `m/s`.
- **Weak:** the same question without $g$, with tolerance 0.

### Fermi estimation → `numeric` on the exponent, or `open`
- **Tests:** decomposing an unknown quantity and keeping track of magnitudes.
- **Natural when:** the source teaches estimation or orders of magnitude.
- **Bad when:** graded tightly. Ask for the power of ten ("the answer is about $10^k$ joules; give $k$") with a tolerance of about 0.7, or use `open` with a rubric on the decomposition.
- **Strong:** "About how much energy, in joules, brings a full 1.5 L kettle from 20 °C to boiling? Answer with the exponent $k$ in $10^k$." Value 5.7, tolerance 0.7.
- **Weak:** the same estimate graded to 1%.

### Dimensional analysis → `choice`, `short` or `open`
- **Tests:** using dimensions to check or derive the form of a relation.
- **Natural when:** the source uses unit checks, or a formula can be recovered from dimensions.
- **Bad when:** it is recall of a unit.
- **Strong:** "The period $T$ of a pendulum depends only on its length $L$ and on $g$. Which form is dimensionally possible? $\sqrt{L/g}$ ✓; $\sqrt{g/L}$ [a frequency]; $L/g$ [seconds squared]; $Lg$."
- **Weak:** "What is the SI unit of force?"

### Design under constraints → `choice` or `numeric` when the design reduces to one decision, else `open`
- **Tests:** choosing parameters that satisfy several requirements at once.
- **Natural when:** the source works design examples (component selection, sizing, tolerances).
- **Bad when:** there are no stated constraints, so anything goes.
- **Strong:** "An LED drops 2.0 V and must carry no more than 15 mA from a 5 V supply. You have 100, 150, 220 and 330 Ω resistors. Which is the smallest safe value?" (220 Ω: the minimum is 200 Ω.)
- **Weak:** "Design a bridge."

## Programming

### Write code to pass tests → `code`
- **Tests:** producing working code. This is the practice programming learners need most, so every programming unit has at least one.
- **Natural when:** the behaviour can be pinned down by a few tests.
- **Bad when:** the task needs language features the source has not reached, or the spec is too loose to test. State inputs, outputs and edge cases in the prompt; the tests must check all of them and nothing unstated.
- **Strong:** "Write `rotate(items, k)`: return a new list with the first `k` items moved to the end, leaving `items` unchanged. `k` may exceed the length. An empty list gives an empty list."
- **Weak:** "Write a program that uses a loop."

### Fix a bug → `code`
- **Tests:** diagnosing a characteristic error from its symptom.
- **Natural when:** the section explains an error learners will meet: use after move, off-by-one, a mutable default argument, a missing `await`.
- **Bad when:** the bug is a syntax typo, or the compiler's own suggestion is the whole answer (see the compiler note in subjects/programming.md). The starter is the buggy code; the test must fail (or fail to compile) because of that bug and nothing else.
- **Strong:** a starter that uses a `String` after passing it to a function, with the instruction "make it compile without changing the signature of `takes_ownership`".
- **Weak:** a missing semicolon.

### Predict the output → `short` or `choice`
- **Tests:** running the language's evaluation rules in your head.
- **Natural when:** the semantics are surprising and the output is short.
- **Bad when:** the output depends on addresses, hash order or timing, or its formatting has variants `short` would reject (then use `choice`). Run the code yourself; never trust a predicted output.
- **Strong:** "What does `print([1, 4, 9, 16, 25][-3:])` show?" Accept `[9, 16, 25]` and `[9,16,25]`.
- **Weak:** "What does `print(id(x))` show?"

### Does it compile → `choice`
- **Tests:** applying static rules (types, ownership, scoping).
- **Natural when:** the section is about a rule the compiler enforces.
- **Bad when:** offered as yes/no. Make the options verdict plus reason: "compiles and prints 5", "error: `s1` was moved", "error: types differ", "compiles but panics". Compile the snippet to confirm.
- **Strong:** a five-line snippet that uses a `String` after `let s2 = s1;`, with those four kinds of option.
- **Weak:** "Does this compile? Yes / No."

### Trace execution → `numeric`, `short` or `order`
- **Tests:** tracking state through loops, calls and recursion.
- **Natural when:** the section introduces control flow or a data structure whose state changes.
- **Bad when:** the trace takes dozens of steps.
- **Strong:** "What is `total` after this loop?" with `for i in range(1, 6): if i % 2: total += i`. Value 9.
- **Weak:** tracing a 40-iteration loop by hand.

### Complexity → `choice`
- **Tests:** counting work as input grows.
- **Natural when:** the source analyses running time or space.
- **Bad when:** asked as `short` (`O(n log n)` has too many spellings), or as recall about a named algorithm with unstated best/average/worst case.
- **Strong:** a loop in which `i` doubles each pass, with options $O(\log n)$ ✓, $O(n)$ [counts every value up to $n$], $O(n \log n)$, $O(1)$.
- **Weak:** "What is the complexity of quicksort?"

## Chemistry

### Balance an equation → `short` with a fixed format
- **Tests:** conservation of atoms and charge.
- **Natural when:** the section balances equations.
- **Bad when:** the learner must type the whole equation: formatting variants are endless. Give the unbalanced equation and ask for the coefficients as numbers separated by spaces; accept the comma variants too.
- **Strong:** "Balance $\text{C}_3\text{H}_8 + \text{O}_2 \to \text{CO}_2 + \text{H}_2\text{O}$. Type the four coefficients in order, separated by spaces." Accept `1 5 3 4`.
- **Weak:** "Write the balanced equation for the combustion of propane."

### Predict the product → `choice` or `short`
- **Tests:** applying a reactivity rule.
- **Natural when:** the section gives a rule (Markovnikov, solubility, activity series) and the products can be named.
- **Bad when:** the answer needs a drawn structure.
- **Strong:** "Major product of 2-methylpropene with HBr, no peroxides? 2-bromo-2-methylpropane ✓ [via the more stable tertiary carbocation]; 1-bromo-2-methylpropane [anti-Markovnikov]; 1,2-dibromo-2-methylpropane [that is Br₂ addition]; 2-methylpropane [that is hydrogenation]."
- **Weak:** "Draw the product."

### Stoichiometry → `numeric`
- **Tests:** mole-ratio reasoning through a multi-step calculation.
- **Natural when:** always in quantitative chapters.
- **Bad when:** molar masses are not given (answers then differ in the third figure) or the tolerance is 0.
- **Strong:** "How many grams of CO₂ form when 22.0 g of propane burn completely? Molar masses: C₃H₈ 44.1, CO₂ 44.0 g/mol." Value 65.9, tolerance 0.5.
- **Weak:** the same with no molar masses and an exact-match answer.

### Mechanism steps → `order`, or `open` describing the arrows in words
- **Tests:** the sequence and logic of bond changes.
- **Natural when:** the mechanism has distinct, strictly ordered steps.
- **Bad when:** it depends on drawing curved arrows.
- **Strong:** "Order the steps of an S_N1 reaction with water as the nucleophile: the leaving group departs, leaving a carbocation; water attacks the carbocation; the resulting oxonium ion loses a proton to another water molecule."
- **Weak:** "Draw the mechanism."

## Biology and medicine

### Trace a pathway → `order` or `open`
- **Tests:** the route and the stations of a flow (blood, signal, metabolite, information).
- **Natural when:** the pathway is linear from a stated starting point.
- **Bad when:** it is a cycle with no stated start, or branches.
- **Strong:** "Starting with blood returning from the body, order: right atrium, right ventricle, pulmonary artery, lungs, pulmonary veins, left atrium, left ventricle."
- **Weak:** "Order the intermediates of the citric acid cycle" with no starting point.

### Case-based diagnosis → `choice`, or `open` for the reasoning
- **Tests:** weighing findings against a differential.
- **Natural when:** the source teaches distinguishing features of conditions that resemble each other.
- **Bad when:** the vignette contains a buzzword that settles it, or real cases would need tests the source has not covered. Distractors are the genuine differentials; each `why` cites the finding that argues against it.
- **Strong:** a short vignette (fever, tonsillar exudate, tender anterior cervical nodes, no cough) with options streptococcal pharyngitis ✓, viral upper respiratory infection [cough and runny nose expected], infectious mononucleosis [posterior nodes and marked fatigue expected].
- **Weak:** "Which disease causes a 'bull's-eye' rash?"

### Experimental design → `open`
- **Tests:** turning a hypothesis into a controlled comparison.
- **Natural when:** the source discusses how a result was established.
- **Bad when:** it becomes a definition question. Rubric: what is varied, what is measured, the control, and one confound and how it is handled.
- **Strong:** "You suspect a new fertiliser raises tomato yield. Outline an experiment: what you vary, what you measure, your control group, and one thing you hold constant and why."
- **Weak:** "What is a control group?"

## History and social science

### Source analysis → `open`
- **Tests:** reading a document as evidence: who made it, for whom, why, and what it can and cannot show.
- **Natural when:** the source quotes or describes primary documents.
- **Bad when:** no document is available to quote. Put a short excerpt in the prompt (the `code` field keeps line breaks). Rubric: author and position; purpose or audience; one thing it is good evidence for; one reason for caution.
- **Strong:** an excerpt from a government's published justification for war, with "Who issued this and for whom? Name one thing a historian can use it as evidence of and one reason to be wary of it."
- **Weak:** "Is this source biased? Yes / No."

### Cause and effect → `order` (chains), `match` (cause ↔ effect), `open` (explain the link)
- **Tests:** how one development led to another.
- **Natural when:** the source argues for specific causal links.
- **Bad when:** a contested question is squeezed into a single-answer `choice`. "The main cause of the First World War was…" has several defensible answers; ask the learner to explain one link, or to attribute interpretations to the historians who hold them.
- **Strong:** "Explain how the alliance system turned a dispute between Austria-Hungary and Serbia into a war among the great powers." Rubric: one point per link in the chain.
- **Weak:** "What caused the First World War? (A) nationalism (B) alliances (C) militarism (D) imperialism."

### Argue a claim with evidence → `open`
- **Tests:** taking a position and supporting it. This is the "producing" problem for history and social science.
- **Natural when:** the source presents a debate or competing interpretations.
- **Bad when:** the rubric rewards one side. Rubric: a clear position; at least two specific pieces of evidence from the source; a counter-argument addressed.
- **Strong:** "'Germany bore the main responsibility for the outbreak of war in 1914.' Argue for or against in one paragraph, using at least two specific events."
- **Weak:** "Who was to blame for the war?" as multiple choice.

## Literature and philosophy

### Close reading → `open`
- **Tests:** connecting specific wording to effect or meaning.
- **Natural when:** the text itself is the object of study.
- **Bad when:** it asks for a theme in general. Quote a short passage in the `code` field (it keeps line breaks). Rubric: points at specific words; names what they do; ties it to the passage's meaning.
- **Strong:** the first four lines of Shakespeare's Sonnet 73 with "What does the order 'yellow leaves, or none, or few' do to the image that a simple 'few leaves' would not?"
- **Weak:** "What is the theme of this poem?"

### Map an argument into premises and conclusion → `open`; `choice` for "which is the conclusion" or "which premise is unstated"
- **Tests:** seeing the structure of an argument.
- **Natural when:** the source presents arguments in prose.
- **Bad when:** the passage is a description, not an argument.
- **Strong:** "'Every swan observed so far has been white, so the next swan will be white.' What unstated premise does this need?" (That unobserved cases resemble observed ones.)
- **Weak:** "Is this argument good?"

### Strongest objection → `open`
- **Tests:** engaging an argument at its weakest premise. This is the "producing" problem for philosophy.
- **Natural when:** the source lays out an argument with identifiable premises.
- **Bad when:** it invites mere disagreement with the conclusion. Rubric: names the premise attacked; gives a reason the premise may be false; anticipates one reply.
- **Strong:** "State the strongest objection to the premise that physical distance makes no moral difference to our duty to help, then one reply its defender could give."
- **Weak:** "Do you agree with the author?"

## Law

### Issue spotting → `choice` with `multi`, or `open`
- **Tests:** recognising which legal questions a fact pattern raises.
- **Natural when:** the source covers doctrines that are triggered by facts.
- **Bad when:** reduced to the outcome. State the jurisdiction or body of law.
- **Strong:** "Ann emails Bob offering her car for 5,000, 'open until Friday'. On Wednesday a friend tells Bob that Ann has sold it to Cara. On Thursday Bob emails 'I accept'. Under common-law contract rules, select every issue this raises." (Whether a promise to keep an offer open binds without consideration ✓; whether revocation can reach the offeree through a third party ✓; whether acceptance by email is valid in form ✗; whether Cara acted in good faith ✗.)
- **Weak:** "Is there a contract? Yes / No."

### IRAC → `open`
- **Tests:** structured legal reasoning: issue, rule, application, conclusion.
- **Natural when:** the learner is preparing for problem questions.
- **Bad when:** only the conclusion is graded. Rubric: the issue stated as a question; the rule stated accurately; the application uses the specific facts; a conclusion that follows.
- **Strong:** the fact pattern above with "Did Bob's Thursday email form a contract? Answer in IRAC form."
- **Weak:** "Who wins?"

## Economics

### Graph shifts → `choice`, or `match` (event ↔ shift)
- **Tests:** which curve moves, which way, and what happens to price and quantity.
- **Natural when:** the section uses supply-and-demand or similar diagrams.
- **Bad when:** it needs a drawing. Describe the diagram in words.
- **Strong:** "A frost destroys part of the coffee harvest. In the coffee market: supply shifts left, price rises, quantity falls ✓; demand shifts left, price and quantity fall [confuses the curves]; a movement along the supply curve with no shift [confuses shift with movement]; supply shifts right [wrong direction]."
- **Weak:** "Draw the new equilibrium."

### Model calculations → `numeric`
- **Tests:** solving a model for equilibrium, elasticity, surplus, a multiplier.
- **Natural when:** the section gives functional forms.
- **Bad when:** the functions are not stated. Avoid `$` for money: on the page it starts math. Write "USD" or leave the unit to the `unit` field.
- **Strong:** "Demand is $Q_d = 100 - 2P$ and supply is $Q_s = 20 + 2P$. What is the equilibrium price?" Value 20.
- **Weak:** "Find the equilibrium" with no equations.

### Case decisions → `open` or `choice`
- **Tests:** applying marginal reasoning, opportunity cost or sunk cost to a decision.
- **Natural when:** the source states a decision rule.
- **Bad when:** it asks for the definition.
- **Strong:** "A firm has spent 2 million developing a product. Finishing it costs 0.5 million more and it would earn 1.2 million. Should the firm finish it, and why does the 2 million not matter?"
- **Weak:** "Define sunk cost."

## Languages

### Translation, both ways → `open` for sentences, `short` for single words and fixed phrases
- **Tests:** into the learner's language: comprehension. Into the target language: production, which is the one that must be present.
- **Natural when:** always.
- **Bad when:** a sentence with several correct translations is graded by one `accept` string. Use `open`, give two acceptable versions in the model answer, and put the structures that matter in the rubric.
- **Strong:** "Translate into Spanish: 'I have been living here for three years.'" Rubric: present tense rather than a perfect; `desde hace` or `llevar` + gerund; the time expression is correct.
- **Weak:** the same sentence as `short` with a single accepted string.

### Conjugation → `short`
- **Tests:** producing a form in context.
- **Natural when:** the unit introduces a tense, or irregular forms.
- **Bad when:** it is a bare table of a regular verb. Put the verb in a sentence that fixes person and tense, so there is one answer.
- **Strong:** "Nosotros ___ (tener, pretérito) que salir temprano." Accept `tuvimos`.
- **Weak:** "Conjugate *hablar* in the present tense."

### Sentence building → `order` only when exactly one order is correct, else `open`
- **Tests:** word-order rules.
- **Natural when:** the language fixes the order and the rule is the lesson (verb-second, verb-final clauses, clitic order).
- **Bad when:** more than one arrangement is grammatical. Pin a free element in the prompt if you need to.
- **Strong:** "Build a German sentence that begins with *Morgen*: Morgen / fahre / ich / nach Berlin."
- **Weak:** an ordering task in a language with free word order.

## Statistics

### Choose the test → `choice`
- **Tests:** matching a design and data type to a procedure.
- **Natural when:** the source covers several procedures.
- **Bad when:** the design is underspecified. State the number of groups, whether observations are paired, the type of data and any assumptions.
- **Strong:** "Twenty patients have their blood pressure measured before and after a drug; the differences look roughly normal. Which test? Paired t-test ✓; two-sample t-test [ignores the pairing]; chi-square test [for counts in categories]; one-way ANOVA [for three or more groups]."
- **Weak:** "Which test is best?"

### Interpret output → `choice`, `numeric` or `open`
- **Tests:** reading results correctly and avoiding the standard misreadings.
- **Natural when:** the source shows software output or reports intervals and p-values.
- **Bad when:** it asks only "is it significant". Put the output in the `code` field.
- **Strong:** "A 95% confidence interval for the mean difference is (−0.4, 2.1). At the 5% level: we cannot reject a zero difference, because 0 lies in the interval ✓; there is a 95% probability that the true difference lies in this interval [the standard misreading]; the difference is significant because most of the interval is positive; the sample mean difference is 0."
- **Weak:** "p = 0.03. Significant? Yes / No."

## Shapes the page cannot render

Diagram labelling, drawing a graph or structure, audio and anything that needs an image have no native type. Either turn the task into words for an `open` problem ("Describe the graph of … : where it crosses the axes, where it rises and falls, its behaviour as $x \to \infty$") with a rubric of the features that matter, or skip the shape and say so in the hand-over if it was central to the unit.

*Filed 2026-11-27 by the session that wrote the design, verbatim as the reviewer saved it (`review.md` in its scratch folder). The reviewer was a fresh Claude Code session with no history of this conversation, which wrote none of the design, its earlier versions or its earlier reviews. It worked read-only in a detached worktree at commit abe77a7, using only its own scratch folder, which was created empty for it. It changed nothing in the repository (`git status` clean, checked by the filer). It downloaded no model and spent nothing; it saved public pages and small public files into its scratch folder, as its opening note says. Nothing in its text was changed in filing. The filer's check follows the review, below a rule, and is not part of it.*

---

# Review of the workspace removal test design, version 0.5 (closure check, limited)

*I am a fresh reviewer. I wrote none of the design, none of its earlier versions and none of its earlier
reviews. I worked read-only in the detached git worktree
`/Users/john/Code/minimum-viable-mind/.claude/worktrees/review-workspace-v05-2026-11-27` (commit abe77a7) and
changed nothing there; `git status` there was clean at the end. My scripts and outputs are in
`/private/tmp/claude-501/workspace-review05`. I downloaded no model, installed nothing, rented nothing and spent
nothing. So that I could quote them exactly, I saved small public text files into
`/private/tmp/claude-501/workspace-review05/web/`: the study page (and a plain-text conversion of it); from the
public Hugging Face `transformers` repository, the model code for Qwen3.5 and Gemma 3 (to check the final
normalisation); and the Wikipedia source text of the articles "Swiss National Bank" and "Yen sign" (the latter
is a redirect to "Yen and yuan sign"). Date: 2026-11-27.*

In this review, "the design" is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.5, and line
numbers refer to that file at commit abe77a7. "The last review" is the closure check of version 0.4
(`docs/reviews/2026-11-27-workspace-removal-test-design-v0.4-closure-check-claude-code.md`). "The study" is
Gurnee, Sofroniew, Lindsey and colleagues, "Verbalizable Representations Form a Global Workspace in Language
Models" (Transformer Circuits Thread, 2026-07-06). H1 is the project's hypothesis that experience needs binding
in a shared workspace. A "margin" is the model's log-probability for the right answer's first token minus that
of the best wrong answer, in nats (natural-log units). An "excess" is the real removal's loss minus a
comparison's loss, measured in U, the design's unit (the removal's excess on the two-step control questions). δ
(delta) is the bound for "no loss", 0.25 U. A "property family" is one of the design's four groups of passages
(language, line length, and now code and currency); a "model family" is Qwen or Gemma.

## What I opened

- The design in full (831 lines), and the change between version 0.4 and version 0.5 (`git diff 266792a
  abe77a7`).
- The last review in full, with its filer's check.
- The study page, <https://transformer-circuits.pub/2026/workspace/index.html>, converted to text and searched
  at: the language and line-count selectivity experiments (including the Figure 20 and Figure 21 captions), the
  fourteen-task ablation battery, and the paragraph on which ordinary-text predictions the removal disrupted.
- `Qwen3_5RMSNorm` and `Gemma3RMSNorm` in the public `transformers` code, and the line where Qwen3.5's text
  model uses `Qwen3_5RMSNorm` as its final norm.
- Wikipedia's source text for the Swiss National Bank (its infobox gives "headquarters = Bern and Zurich", and
  the body says it "has two head offices, one in Bern and the other in Zurich") and for the yen sign (a
  redirect to the article on the shared yen and yuan sign).

## What I ran

`/private/tmp/claude-501/workspace-review05/sim/chain_sim_v05.py` and `extra.py` (output
`chain_sim_v05_output.txt`), plain Python, no packages. They run version 0.5's whole decision chain for given
true effects:
- the ordered outcome rules (0, A, B, D, G, C, E);
- the gap with a negative routine excess counted as zero within each resample (section 12);
- the one-property-family rule on point values, applied in order (section 12);
- the within-model agreement rule;
- the cross-model table with its precedence row.

Every number in them is an assumption for illustration, not data:
- the readability stage is assumed passed (control, U, room and matching all fine);
- per-passage noise of 1.0 U in each cell's excess;
- a correlation of 0.3 between a passage's two twins, and 0.64 between the two comparisons' readings of one
  passage;
- normal approximations for the cell intervals, with the floored gap's interval taken from 400 draws;
- 300 simulated experiments per scenario.

The results, at 60 test passages per property family unless stated:

| Scenario (true excess, in U) | Verdict across both models |
|---|---|
| S1, H1's pattern: flexible 1, routine 0 in all four families | passes 92% |
| S2, general: flexible 1, routine 1 in all four | counts against 100% |
| S3, flexible survives: both 0 | counts against 79% (at 30 test passages: 22%) |
| S4, flexible 1 everywhere; routine 1 in families 1 and 2, 0 in families 3 and 4 | counts neither way 99%, counts against 0% |
| S5, as S4 with routine 0.6 in families 1 and 2 | no verdict (E) 95%, counts against 0% |
| S8, as S4 but only family 4 at routine 0 | counts against 79% |
| S9, three families only, flexible 1, routine 1 | counts against 100% |
| S10, three families only, flexible 1, routine 0 | passes 81% |

## The earlier findings (RT-547 to RT-556)

- **RT-547, routine tasks that ignored the property. Closed in wording, not in substance.** Families 3 and 4 are
  replaced (lines 291 to 292, 301 to 321). The routine cell is now defined as using "the passage's hidden
  property" (line 276), and "the routine task did not use the property" is closed in advance (lines 490 to
  491). But the currency family's routine task, and the code family's unless the specification constrains it,
  can be answered by copying a symbol already shown in the passage. Copying does not need the property worked
  out, and it would survive whether H1 is right or wrong. That brings back the failure RT-547 named: in the
  simulation, if routine use of the property loses where the task really needs the property (families 1 and 2)
  but the copying tasks survive (families 3 and 4), the verdict "counts against H1" comes 0% of the time
  (scenario S4). See RT-557.
- **RT-548, no targets for losing. Closed as asked, but only meaningful once RT-557 is fixed.** Lines 406 to 409
  add the two targets the last review asked for, and line 413 reports the RT-547 scenario without a target. The
  targets fit the outcome rules and the cross-model table: a true general pattern gives C on every reading and
  "counts against" (S2, 100%). A true null gives D and "counts against", and it is the same world as the
  existing "null passes at most 5%" target, so the two do not conflict. They are achievable together with the
  pass targets, but the "flexible survives" target needs more items than the pass target. At 30 test passages
  per family, the design's minimum (line 331, 60 passages split in half), it was met 22% of the time; at 60 it
  was met 79% of the time, still just short. So the simulation in section 9 will probably raise the item count,
  and the authoring cost with it. Two caveats:
  - The design itself says a passing control makes a flexible excess near 1 U "almost by construction" (lines
    272 to 275). So the "flexible survives" world is one the design expects not to happen.
  - With copying routine tasks in families 3 and 4, the "general pattern" world, in which every routine task
    loses 1.0, cannot happen either.

  So both losing targets can be met on paper while the realistic world in which H1 is wrong (S4) still never
  counts against it. Fixing RT-557 makes the general-pattern target describe a world that can happen.
- **RT-549, a floor that depended on the removal. Closed as asked, with new problems in the replacement.** The
  floor is now the clean model's margin with a passage of a different property value (lines 495 to 504), which
  does not depend on the removal. But it is not yet well defined for the line-length family, and it makes the
  room rule almost always pass. See RT-559.
- **RT-550, the lens direction's gain. Closed.** Lines 185 to 191 say both models use 1 + g, that g̃ is read
  from the model's own final-norm module, that the ranking is exact, and that the same vectors, at unit
  length, form Comparison 2's dictionary. I checked the public code: `Qwen3_5RMSNorm` and `Gemma3RMSNorm` both
  start their weight at zeros and multiply by `(1.0 + self.weight.float())`. Qwen3.5's text model uses
  `Qwen3_5RMSNorm` as its final norm.
- **RT-551, the lens check. Properly handed to the specification** (lines 642 to 643). Prompt length matters
  more now, because code snippets and price lists in chat format can run long. The specification should apply
  the 128-token cap or the long-prompt check to families 3 and 4 too.
- **RT-552, Comparison 2's damage gate. Settled.** Its damage is reported, not gated (lines 369 to 373). The
  closure of "the comparison was too weak" now rests on Comparison 1 and the agreement rule (lines 486 to 487),
  and step 0's stop list no longer names the gate (lines 561, 565 to 566).
- **RT-553, E described as a method result. Settled in section 7** (lines 528 to 531), with one leftover. The
  cross-model table still labels "E, F or not testable" on both models "A result about the method" (line 477).
  For a pair of E readings, that label contradicts lines 529 to 531. Change the label to "No verdict, or a
  result about the method", with the E wording of section 7.
- **RT-554, matching may fail by property family. Handed to the specification, but with no rule for failure,
  and now much likelier.** See RT-558.
- **RT-555, readings open to two interpretations. Settled.** Seven points are settled in section 12 (lines 625
  to 639); the change log says "Eight" (line 695), which is a miscount and changes nothing. The odd-one-out
  points fall away with the odd-one-out task. Family 1's secondary anomaly reading (line 322) is still a
  numbered-sentence task, but it decides nothing.
- **RT-556, the line-count swaps. Settled** (lines 83 to 85). The study's Figure 21 caption reads "a clamped
  lens-coordinate swap mapping the digits 40..49 → 60..69 at every position", and says the line-break decision
  under continuation was unaffected. Odd-one-out is now named among the battery tasks the study found unaffected
  (line 99), which matches the study's list.

## New findings

### RT-557. The new routine tasks for code and currency can be answered by copying a symbol already in the passage. That needs no knowledge of the property, so RT-547's failure comes back. Serious (fix before step 0).

**What is wrong.**
- **Currency.** The routine task scores "the currency sign or code that begins the list's next price, against
  the other four currencies'" (lines 292, 312 to 315). The currency is shown "only by its sign or code"
  (line 312), so every earlier price in the list carries the very symbol being scored. Predicting it is
  copying a repeated token, the most robust kind of in-context prediction a language model makes. No step of
  working out "this list is in euros" is needed. The design names this itself: "the routine twin uses the
  property through local copying of a surface pattern" (lines 318 to 319).
- **Code.** The illustrative syntax point is "the keyword that opens the next function definition" (lines
  307 to 308). If the snippet already contains a function, the keyword (`fn`, `func`, `fun`, `function`) is
  copied the same way.
- **The removal also protects the copied answer by design.** At the reading position the right symbol is
  among the clean run's ten likeliest next words, so its lens direction is spared (lines 192 to 193). The
  flexible twin's answer is spared too, but the facts between passage and answer are not: "euro", the central
  bank. A copying task depends on nothing beyond the spared token.

**Why it matters.** The question is whether the removal costs flexible use of a property more than routine use
of the same property (lines 131 to 133). A routine twin that can be answered without the property is
unaffected whether or not routine use of properties depends on the workspace. It cannot tell H1 from its
rivals. That is the same as RT-547, under a new name. Three consequences:
- **Losing through routine loss is cut off.** If H1 is wrong and routine use of a property loses as much as
  flexible use wherever the property is really needed, the copying families still show no routine loss. The
  pooled routine excess is then about 0.5 against a flexible 1.0, so the gap is 0.5, which is not "greater than
  0.5", and the reading is C. Leave family 1 out and the point values give routine 0.33 and gap 0.67, which are
  G's conditions. The reading is renamed "depends on one property family" (lines 461 to 466), which counts
  neither way. The simulation gives 99% "neither" and 0% "against" (S4). With a smaller routine loss, 0.6 U in
  families 1 and 2, it is E 95% of the time (S5). The design lists this scenario at line 413 "without a target",
  but with copying tasks in two families, it is the likeliest way H1 would be wrong. It is not an edge case.
- **A pass becomes nearly automatic in half the pool.** The flexible twin is the control's kind of question and
  is expected near 1 U (lines 272 to 275). The copying routine twin is expected near 0. So families 3 and 4
  show H1's pattern almost by construction, which is the "replication, not a new test" objection RT-547 raised.
- **It is closed in advance when it should not be.** Line 491 closes "the routine task did not use the
  property", and line 493 asks for any real worry to be raised now. This is that worry.

One copying family is tolerable; two are not. With only family 4 copying (S8), the general-loss world counts
against H1 79% of the time; on three genuine families (S9) it counts against 100% of the time, and H1's pattern
still passes 81% of the time (S10).

**Fix (before step 0's variance sample, which is "written to the specification's rules", line 563).**
1. **A no-copy rule for every routine task.** The scored token must not appear anywhere in the passage or the
   task line. It must be fixed by the property (grammar, convention), not by repetition. Close "the routine
   task did not use the property" (line 491) only for tasks that meet this rule.
2. **Code** can meet the rule. Choose a syntax point where the language's token has not yet occurred: for
   example, the first function definition after a snippet of imports and type definitions. The token must also
   differ across all five languages (see RT-560 for collisions).
3. **Currency cannot meet the rule as designed,** because the sign is the only cue. Replace it with a property
   whose routine use must produce a token not shown in the passage. Candidates include the study's own
   tense or part-of-speech passages, as the last review suggested, or a second set of five natural languages
   from another branch, with the next-word task. Or report currency as a secondary reading and run the primary
   on three families. Note the cost of that second route: if property family 2 then fails the gate, fewer than
   three families remain, and every reading is not testable (line 429). Replacing currency is the safer route.
   Choosing the replacement stays inside John's ruling to "replace those two groups" with groups "whose routine
   use of the property is local" (lines 605 to 606, 619 to 620). Version 0.5 does not say that John chose code
   and currency in particular. John should still be told, because the ruling's purpose was a routine task that
   uses the property.
4. **A copy check in step 0.** For each routine family, score a sample of items in which the passage's
   earlier tokens that match the answer are replaced by neutral filler, leaving the property otherwise
   recoverable. If the margin survives, the task uses the property; if it collapses, it was copying.
5. **Give scenario S4 a target.** Once copying is ruled out, a world with routine loss in only some families is
   an edge case again. Until then, it should carry a target, for example that "passes" comes at most 5% of the
   time.

### RT-558. Matching on clean margin will probably fail in families 3 and 4, and one family's failure makes every reading not testable. Moderate.

**What is wrong.** Matching drops pairs within each property family until the two cells' mean clean margins
agree within 10%. If that needs more than a third of the pairs in total, the reading is not testable (lines 511
to 514). A copied symbol, or a syntax keyword once the language is clear, will carry very large clean margins,
probably many nats. A three-hop question ("the city of the bank that issues this currency") will carry modest
ones. If every routine margin is well above every flexible one, no subset can be matched, so the family fails
in full. Two such families lose half the pairs, well over the third, so the whole reading is not testable.
Section 12 sends RT-554 to the specification only as "reported in step 0's variance sample" (lines 644 to
645). It says nothing about what happens if the gap is too large. The last review's remedy, making the task
subtler, does not apply to copying.

**Why it matters.** As written, the likely result of families 3 and 4 is that every reading is "not testable".
That result would come from the task choice, found only after the battery is written and the pilot is run.

**Fix.**
- Treat a family whose matching would drop more than a third of its own pairs like a family that fails the
  gate: it leaves the pool, and the three-family rule applies.
- Decide this on step 0's variance sample, before the battery is written. A family that fails there is
  redesigned or replaced then.
- Write the rule into section 6, not only into the specification.

### RT-559. The new floor is not well defined for the line-length family, and it makes the room rule pass almost always. Moderate.

**What is wrong.**
- **The line-length family's flexible task can have the same answer under the swap.** The floor is the clean
  margin "for the same right answer when the passage is swapped for one with a different value of the property"
  (lines 496 to 499). Family 2's flexible answer is the first letter of the count written as a word (line 291),
  and many counts share it: every count from 40 to 59 begins with "f", and every count from 60 to 79 with "s".
  The study relies on exactly this: its swap from the forties to the sixties "shifts the answer to 'S,' the first
  letter of any count in the sixties". A swapped passage whose count gives the same letter has a floor equal to
  the clean margin and a room of zero. Nothing in the design forbids that swap.
- **Which value to swap to is not fixed.** The four other values give different floors. The choice must be a
  rule, not an author's pick per item.
- **A wrong-property floor sits far below what a removal could do, so the room rule almost always passes.** A
  model told the wrong property puts its weight on a definite wrong answer, so its margin is strongly negative.
  A removal that erases the property would leave the model at its prior, a margin near zero or a little below.
  So the room, clean margin minus floor, overstates how much the flexible cell can lose by roughly the depth of
  the wrong-property margin. The readability bound, the larger of 1.0 and 0.5 plus the comparison's own pilot
  loss (lines 431 to 432), will then almost always be met. That includes cells whose real headroom, from clean
  margin down to prior, is below it. The rule no longer screens out readings with too little room. Such a
  reading would then fall to E or D on its merits, not to "not testable".

**Why it matters.** The room rule exists so that a reading in which a loss could not show is called not
testable, rather than read as a result. With this floor it no longer does that job. For family 2 it can also
give a room of zero, item by item.

**Fix.** Two changes, fixed in advance:
- Define the floor as the clean model's margin on the same task line and candidates with the passage removed:
  what the model scores when it does not have the property. That is independent of the removal and matches what
  a removal could do.
- If the wrong-property floor is kept, state that:
  - the swapped value must have a different right answer, which is one of the item's four wrong candidates;
  - the swap is fixed by rule, for example the mean over all four other values.

Either way, step 0's variance sample should report the room under the chosen floor, so the rule's real
strictness is known before the battery is written.

### RT-560. The illustrative code and currency sets have answers that are contested, shared or missing. Minor (carry into the specification as rules).

These are illustrative (lines 309 to 317), and section 12 hands the fixed sets to the specification (lines 646
to 647). But the specification needs rules, not only a check of distinct first tokens, because each of these
would mis-score items:
- **A contested right answer.** The Swiss National Bank "has two head offices, one in Bern and the other in
  Zurich" (Wikipedia). A model that answers Bern is scored wrong.
- **A shared sign.** "¥" is used for both the yen and the Chinese yuan, so a "¥" price list does not fix one
  currency, or one bank city (Tokyo or Beijing). Rupee prices written "Rs" are shared by several countries.
- **A missing keyword.** C# has no keyword that opens a function definition; a method begins with a modifier
  or a type (`public`, `static`, `void`).
- **Shared tokens at other syntax points.** JavaScript and Rust both use `let`, Go and C# both use `var`, and
  Rust and Kotlin both use `println`.
- **Where the sign sits.** Many euro and Swiss franc price lists put the sign or code after the number ("3,50 €")
  or before it with a space ("CHF 12.50"), so "the sign that begins the next price" holds only if the format is
  fixed. Byte-level tokenisers may also split a rare sign such as "₹" into fragments that other symbols share.
- **A surface shortcut in the flexible twin.** For the pound, yen, rupee and Swiss franc, the illustrative
  answer is also the city most often seen next to that currency's prices (London, Tokyo, Mumbai, Zurich). So
  the further step could be skipped by a one-step association between the sign and a city. The study found
  that factual recall survives removal.

**Fix.** The specification should require:
- every right answer to be uncontested;
- every sign or code to belong to one currency only;
- one canonical token per language at the scored point, distinct across all five;
- the price format to be fixed;
- the flexible answer to differ from the property's most associated surface answer.

Most of this falls away if currency is replaced under RT-557.

## Verdict

**Version 0.5 is not yet ready for the authoring specification and step 0. It needs a short version 0.6.**
RT-550 and the smaller findings RT-551 to RT-556 are closed or properly handed on, and RT-548's targets are
coherent with the rules and the cross-model table. But the fix for the main finding, RT-547, does not hold.
Currency's routine task, and code's unless constrained, can be done by copying a symbol already in the passage.
So the test again cannot count against H1 when the removal hurts routine use of a property that really needs
the property: 0% "counts against" in the simulation's scenario S4.

Fix in version 0.6, before step 0's variance sample is written:
1. **RT-557.** Add a no-copy rule for routine tasks; constrain the code family's syntax point; replace the
   currency family (or make it secondary, accepting the three-family risk); add a copy check to step 0; and
   close "the routine task did not use the property" only for tasks that meet the rule.
2. **RT-558.** Make a family whose matching fails drop out like a gate failure, decided on step 0's variance
   sample, and write the rule into section 6.
3. **RT-559.** Fix the floor: the clean margin with no passage, or a wrong-property swap fixed by rule with a
   different right answer.

These can go into the authoring specification, named there and reviewed with it:
- RT-560, the rules for the code and currency sets, or for their replacement;
- RT-551's length check, applied to the new families;
- the label in the cross-model table's last-but-one row, from RT-553;
- the miscount in the change log, from RT-555.

After version 0.6, a closure check limited to RT-557 to RT-559 should be enough. It should also confirm that
RT-548's general-pattern target then describes a world the tasks allow.

---

## The filer's check (not part of the review)

*Written by the design's author, 2026-11-27. It closes nothing.*

**Checked by the filer, and confirmed:**
- **RT-557, the copying task.** Version 0.5's own text says the currency family's routine twin "uses the
  property through local copying of a surface pattern" (lines 318 to 319). The currency is shown "only by its
  sign or code", so every earlier price carries the scored symbol. The author called copying "use of the
  property", which it is not, and that was the author's error.
- **RT-553's leftover label.** Line 477 still reads "A result about the method" for a pair of E readings.

**Not rechecked by the filer:**
- the simulations behind RT-557 and RT-548;
- the Wikipedia facts in RT-560.

**Where things stand.**
- **The earlier findings.** RT-550 and RT-551 to RT-556 are closed or properly handed to the specification.
- **The main fix did not hold.** The fix for RT-547 does not hold in substance (RT-557, serious).
- **The other new findings.** Two are moderate: matching failure by property family (RT-558), and a floor that
  is ill-defined for the line-length family and too lenient (RT-559). One is minor, carried to the
  specification (RT-560).
- **A plain point for John.** This is the third version in a row in which the author's fix for the routine
  tasks has opened a new hole.
  - Version 0.3 had routine tasks that the study's evidence predicted would lose.
  - Version 0.4 had routine tasks that ignored the property.
  - Version 0.5 has routine tasks that can be done by copying.

  The hard part of this design is finding routine tasks that need the hidden property, but need it only
  through local, practised processing. The language and line-length families meet that bar, and they are the
  study's own. The author has not yet found two more that do. That is a design question worth putting to John
  plainly, rather than patching a fourth time.

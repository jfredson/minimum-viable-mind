*Filed 2026-11-26 by the session that wrote the design, verbatim as the reviewer saved it (`review.md` in its scratch folder). The reviewer was a fresh Claude Code session with no history of this conversation, which wrote none of the design. It worked read-only in a detached worktree at commit 3161b48, using only its own scratch folder, which was created empty for it. It changed nothing in the repository (`git status` clean, checked by the filer). It downloaded no model and spent nothing; it saved public web pages and small public files into its scratch folder, as its own opening note says. Nothing in its text was changed in filing. The filer's check follows the review, below a rule, and is not part of it.*

---

# Review of the workspace removal test design, version 0.2 (first closure check)

*I am a fresh reviewer and wrote none of the design. I worked read-only in the detached git worktree
`/Users/john/Code/minimum-viable-mind/.claude/worktrees/review-workspace-v02-2026-11-26` (commit 3161b48) and
changed nothing there; `git status` there was clean at the end. My scripts and outputs are in
`/private/tmp/claude-501/workspace-review02`. I downloaded no model, installed nothing, rented nothing and spent
nothing. I did read public web pages and saved small public text files from them (the study page and its figure
data, the reference repository's READMEs, four prompt sets and two source files, and one public model
configuration file) into the scratch folder so that I could quote them exactly. Date: 2026-11-26.*

In this review, "the design" is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.2, and line numbers
refer to that file. "The study" is Gurnee, Sofroniew, Lindsey and colleagues, "Verbalizable Representations Form a
Global Workspace in Language Models" (2026-07-06). "The loop test" is experiment 10, the paused loop removal test.
H1 is the project's hypothesis that experience needs binding in a shared workspace. A "margin" is the model's
log-probability for the right answer minus that of the best wrong answer, in nats (natural-log units). The "lens"
is the Jacobian lens, the study's tool that gives one internal direction per vocabulary word.

## What I opened

- The design, in full (417 lines).
- `experiments/10-loop-removal-test/STATUS-paused-2026-11-24.md`, in full.
- `docs/loop-removal-test-design-2026-11-20.md`, section 6 (outcomes) and section 7 (what each outcome means),
  plus searches for its matching caps, confidence gate and floor.
- `experiments/10-loop-removal-test/battery-authoring-spec.md`, section 20 (scoring by margin).
- `docs/rulings/2026-11-26-open-questions-ruling.md`, in full.
- `docs/2026-11-20-three-hypotheses-and-refocus-proposal.md`, the H1 statement (lines 60 to 76).
- The study page, <https://transformer-circuits.pub/2026/workspace/index.html>: the selectivity section
  ("The J-space mediates explicit report and flexible inference but not automatic processing"), the ablation
  section ("J-space ablation leaves most capabilities intact while impairing internal reasoning"), the
  introduction's paragraph on how the transformer differs from the brain, the limitations paragraph on
  single-token concepts, and the appendix on experiential reports, where the study's matched control
  perturbations are described. The numbers in the study's ablation table (its Figure 22) are not in the page
  text; they are drawn from the data file
  <https://transformer-circuits.pub/2026/workspace/data/ablation-strength/table.json>, which I opened.
- The reference repository, <https://github.com/anthropics/jacobian-lens>: its file list, `README.md`,
  `data/experiments/README.md`, `data/evaluations/README.md`, the prompt sets `selectivity-language.json`,
  `selectivity-linecount.json`, `probe-swap.json` and `lens-eval-multihop.json`, the source files
  `jlens/hooks.py` and `jlens/lens.py`, and `walkthrough.ipynb` (searched for model names).
- The published lenses, <https://huggingface.co/neuronpedia/jacobian-lens>: its README, its branches, and the
  folder listings for `qwen3.5-4b` and `gemma-3-4b-it`.
- <https://huggingface.co/Qwen/Qwen3.5-4B>: its `config.json` and its README's note on thinking mode. The Gemma 3
  configuration is behind the licence gate, and I did not open it.

## What I ran

- `outcome_grid.py` (in the scratch folder; output in `outcome_grid_output.txt`). It applies the outcome table on
  design lines 261 to 268 exactly as written, with δ = 0.5 and a gap of 1.0. "Under" is read as strictly below,
  "beyond" as strictly above, and "the gap is not met" as "flexible minus routine is below the gap". It
  classifies chosen pairs of flexible and routine excess losses, and a grid over a plausible region. The
  results are used in RT-517 and RT-518.
- Small Python reads of the study page text, the figure data and the prompt sets, to check quotes and counts.

## Findings

### RT-517. The unit and thresholds make outcome A almost unreachable, and count a selective loss against H1. Fatal.

**What is wrong.** Lines 220 to 222 set the unit U to the flexible cell's mean clean margin above its floor:
the whole room a flexible item has before it is scrambled. Lines 257 to 259 then carry δ = 0.5 and gap = 1.0
over from the loop test "as shares". In the loop test, though, the unit C was the cost of dropping to one pass
(specification section 20, item 2). That is a measured effect, and smaller than the whole room. Under the new
unit the same numbers mean something else:
- **A needs total collapse with no comparison loss.** A needs flexible loss minus routine loss of at least 1.0
  U. The flexible cell's mean loss can hardly go beyond 1.0 U, because 1.0 U is its mean room by definition.
  The losses are also measured beyond a comparison (line 257), which subtracts the comparison's own flexible
  loss. So A needs the flexible items to fall all the way to the floor, the comparison to cost them almost
  nothing, and routine to lose nothing. My grid gives these thresholds: with routine excess at 0, A needs
  flexible excess of at least 1.00 U; with routine at 0.2, at least 1.20 U; with routine at 0.4, at least 1.41
  U. Over a plausible region (flexible 0 to 1.0 U, routine −0.2 to 0.6 U), A covers 2.8% of cases, D covers
  43%, E 48% and C 6%.
- **A clearly selective result lands in D, which counts against H1.** Take flexible excess 0.45 U and routine
  0: the removal took nearly half the flexible room and none of the routine. That is outcome D, reported as
  "Flexible handling survives the removal" (line 266). Line 275 then counts it **against H1**.
- **A two-to-one loss lands in C, which also counts against H1.** Flexible 1.2 U and routine 0.6 U is outcome C
  (lines 265 and 277).
- **The study's own result would probably not reach A.** At the study's medium strength, two-step accuracy fell
  from 98% to 26%. That is not total collapse, and the design's strength rule (RT-519) asks for a gentler
  removal than that.
- **The thresholds are not fixed.** Line 259 says they "are to be set properly in the authoring
  specification". A test whose loss conditions are still open cannot yet be checked for whether it can lose.
  The strength rule on line 148 also depends on δ.

**Why it matters.** The test cannot confirm H1 in practice. And the pattern H1 predicts, a large but partial
flexible loss with routine spared, is reported as H1 failing. It can lose for the wrong reason.

**Fix.**
- Fix δ, the gap and U in the design, not in the specification.
- Choose a unit that is a measured effect and smaller than the room. Two candidates: the positive control's own
  margin loss, or the loop test's style of reference condition.
- Size δ and the gap by simulation, so that the study's medium-strength pattern, scaled to these models, would
  give A with the stated power.
- Make D mean "no loss": both intervals' upper ends below a small δ, as in the loop test (its section 6,
  stage two, item 4).
- Check that a loss of half the flexible room with routine spared cannot land in D or C.

### RT-518. The outcome rules have no uncertainty, and the outcomes are not mutually exclusive. Fatal.

**What is wrong.**
- **Point values only.** The table on lines 261 to 268 compares point values with δ and the gap. There are no
  intervals, no resampling scheme, no seed and no order of application. The loop test's rules had all of these:
  a "not testable" first stage, and rules that read 95% intervals (loop design section 6). Version 0.2 dropped
  them without saying so.
- **D can come from noise.** D counts against H1 (line 275). A noisy, small test therefore yields "H1 fails"
  from absence of evidence.
- **"Exactly one" is false.** Line 257 claims every case lands in exactly one outcome. My grid shows that
  flexible excess 0.3 and routine excess −0.8 satisfy both A and D. A negative routine excess is possible
  whenever the comparison hurts routine more than the real removal does.
- **A can be met with almost no flexible loss.** In that same case, A is met with a flexible loss of only 0.3
  U. A does not require the flexible loss itself to be above zero or above δ; the loop test required P's
  interval to lie above zero.
- **The boundaries are open.** A value exactly at δ is neither "under" nor "beyond". "The gap is not met" (line
  265) does not say in which direction. And F (line 268) is stated as an outcome row although line 252 says it
  pre-empts all the others.
- **There is no rule for sample size.** Section 9 step 6 calls for "the sample-size simulation by resampling",
  but power cannot be defined without interval rules. Nothing says how the 2 models × 2 comparisons × at least
  4 families of readings are protected against chance.

**Why it matters.** This decides whether the test means anything. In the current table an underpowered run
counts against H1, and a run where the comparison happens to hurt routine more than the real removal counts as
a pass.

**Fix.**
- Restore the loop test's two-stage form: a readability stage, then rules applied in order with the first that
  applies deciding.
- Each rule reads 95% intervals from paired resampling, with the resampling unit stated (the passage, or the
  property value).
- A should require that the flexible interval lies above zero and above δ, that the gap's interval lies above
  zero, and that the routine interval's upper end is below δ.
- D should require both upper ends below δ.
- State the ordering and the boundary convention.
- Run the power simulation before item writing and set the item count from it.

### RT-519. The rule for choosing strength selects on the outcome, and can force outcome C or F. Fatal.

**What is wrong.** Lines 147 to 150 choose the band of layers and the number of directions removed (*k*) on
the pilot half: "the strongest removal that keeps the routine cell's loss under δ", with agreement on neutral
prose of at least 80%.
- **It selects on the outcome.** Routine loss is one of the two quantities the outcome is read from. Choosing
  the largest strength at which pilot routine loss stays under δ puts the chosen setting where pilot routine
  loss sits just below δ, and where it fell there partly by luck. On the test half, regression toward the mean
  then pushes routine loss up, across δ. That moves results into C, which counts against H1 (line 277), or into
  E. In this way the rule manufactures an outcome against H1.
- **It cannot give B on the pilot**, so B is unlikely by construction.
- **The 80% agreement floor rules out the strengths where the study showed collapse.** In the study, only the
  light strength (layers 62 to 71 of 100, 87% agreement) meets it. Medium (75%) and heavy (65%) do not. The
  study's light strength cut two-step accuracy only from 98% to 68% (Figure 22 data file). The design quotes
  light's 87% (line 152) but not its 68%. A removal this gentle may well miss the positive control's
  "half its clean value" (line 250), which gives F. So the rule leans toward F as well.
- **Some terms are not defined.** "Strongest" has no order over the pairs of band and *k* (is it by damage? by
  number of layers?). "A stated normal range" (line 149) is never stated. Nothing says what happens if no
  setting meets all three conditions.

**Why it matters.** A rule tuned on the very quantity being tested cannot be neutral. Here it can push the
result toward C (against H1) or toward F (no reading), and it hides that the study's own clear effect came at
strengths this rule forbids.

**Fix.**
- Choose the strength without looking at either cell's loss.
- For example, take the study's medium band, rescaled to each model's depth (the study's layers are given as
  percentages of depth, on a 0 to 100 scale), with k = 10. Require only that the positive control passes and
  that the removal stays inside a stated normal range for prose.
- Report light and heavy as secondary readings.
- If the 80% agreement floor is kept, show on the pilot that the positive control passes at the chosen
  strength, and give the study's light-strength figure of 68% in the text.

### RT-520. There is no comparison that also picks the most active directions, and the study had one. Serious.

**What is wrong.** The real removal adapts to its input. At each position it picks the ten directions most
active there. Comparison 1 (lines 234 to 241) does not: its random directions take no account of the input.
Comparison 2 (lines 242 to 246) picks lens directions, but ones that are inactive on this item (RT-521). So
neither comparison answers the obvious rival account of an A: that removing the *k* most active directions of
any large dictionary, at each position, hurts tasks that need context more than routine ones.

The study itself built exactly this kind of comparison. Its appendix on experiential reports compares the lens
removal with controls "each calibrated to produce perturbations of the same magnitude at the same layers as
the J-space ablation at each token position". These include "dampening the activation's projections onto its
ten most strongly aligned SAE decoder directions" (SAE: sparse autoencoder, another way of finding directions
in a model) and dictionaries of the model's own activations, with "J-stripped" variants. So the design's claim
on lines 70 and 71, "The study did not match a comparison on damage", needs narrowing. The study did not do so
in its ablation table. But elsewhere it matched controls on the size of the change at every position, and that
is a stricter match, position by position, than this design's average over prose.

**Why it matters.** An A could come from "the most active directions of anything matter for context use",
which is not a claim about a workspace. This is the route to A "for reasons other than the one claimed".

**Fix.**
- Add an adaptive comparison: remove, at each position, the *k* most active directions of a dictionary that is
  not the lens, matched on damage.
- Candidates are a randomly rotated copy of the lens dictionary (the study uses "J-rotated" vectors as a
  population), or the study's own "activations" dictionary, with its "J-stripped" variant.
- Also report the study's per-position norm matching.
- Say in section 1 that the study had such controls, and where.

### RT-521. The wrong-item comparison is confounded and is not matched on damage. Serious.

**What is wrong.** Comparison 2 removes "the *k* lens directions that were most active on a different item of
the same family" (lines 242 to 243).
- **The donor may share the property.** Family 1 is language. If the donor is another Spanish passage, its top
  directions include "Spanish", so the comparison removes the same contents as the real removal. The excess is
  then near zero, the outcome is D, and D counts against H1. The released language set has two passages per
  language, so this is likely unless it is ruled out.
- **Some directions are shared by the whole family.** Directions such as "language" or "translate" are active
  on every item of the family, so they shrink the excess the same way.
- **The comparison may barely change anything.** Directions that are not active on this item carry little of
  its activity, so projecting them out may do almost nothing. That repeats the weakness of the study's own
  random control, which left accuracy at 98%: a comparison much weaker than the removal it is compared with.
  This is the mirror image of the loop test's failure, not a cure for it.
- **The rule is unclear on three points.** It does not say how a donor's per-position directions map onto this
  item's positions, which differ in number. It does not say whether the top-ten exclusion applies to the
  donor's directions. And it does not say whether the donor's set is fixed or changes with each position.

**Why it matters.** Requiring agreement with Comparison 1 (lines 270 to 272) means that a confounded Comparison
2 can turn a real A into E. It can also produce a D that counts against H1.

**Fix.**
- Require the donor's property value to differ from this item's, and draw donors from a different value in the
  same family.
- Define the mapping. For example, take the union of the donor's top-*k* directions over its passage, and
  remove the *k* of them most active at each position of this item.
- Measure Comparison 2's damage, and require it to fall within a stated factor of the real removal's damage.
  Otherwise the reading against Comparison 2 is "not read", not E.
- Or replace Comparison 2 with RT-520's adaptive comparison.

### RT-522. Putting the passage first makes the doses equal where they do not matter, and matching on the task line works against H1. Serious.

**What is wrong.**
- **The claim about doses is true.** Lines 159 to 160 and 175 to 176 say the activity on the passage is
  identical whichever task follows. In a model that reads left to right, with the same prefix, the clean
  run's top ten candidates, and hence the excluded directions, are the same too. (This holds if the
  separator after the passage is fixed, so that tokenization at the boundary cannot change.)
- **But passage-first removes the mechanism the study showed.** The study's paired-question experiment puts
  the question *before* the stimulus. It finds: "What the question changes is only whether the property's name
  enters the J-space." With the passage first, nothing task-dependent can happen on the passage. Any difference
  between the cells has to arise on the task line, where line 161 says the removals differ.
- **Matching on the task line works against H1.** Line 162 then matches the cells "on it", the size of the
  removal on the task line. Under H1, a flexible question loads the workspace more, so the removal there is
  larger. Matching on that size keeps only the pairs in which the flexible question did *not* load the
  workspace much. That biases the result toward D, and D counts against H1.
- **The study is misdescribed.** Line 176 says "The study's own prompts put the question first." That holds
  for the line-count set ("Each prompt puts the question ... before the wrapped passage") and the
  paired-question figure. It does not hold for the language set, whose template is "Here is a passage of
  text:\n\n{text}\n\nName one famous author who wrote in the same language as this passage."

**Why it matters.** The dose check is satisfied by construction and so tells us nothing. Meanwhile the one dose
that differs is matched in a way that removes the effect being looked for.

**Fix.**
- Do not match on the task line's removal size. Report it as a measured result, since it is evidence on H1 in
  its own right.
- If a dose control is wanted, compare against a removal of equal size on the task line from the adaptive
  comparison (RT-520).
- Consider running both orders, with question-first as a secondary reading closer to the study.
- Correct line 176.

### RT-523. The routine scoring does not fit several families, and family 5's routine task is a flexible one. Serious.

**What is wrong.** This takes lines 196 to 199 and 209 to 218 task by task.
- **Anomaly (Yes or No).** This one is faithful: the study did ask "whether anything is out of place". But:
  - Half the items have no splice (line 212). On those, "No" can be answered without using the property at
    all, so they dilute the routine cell.
  - The design does not say whether the flexible question on the same item sees the spliced passage. If it
    does, "name the language" becomes ambiguous, because the passage then holds two languages. If it does not,
    the two cells' passages differ, and the claim on line 159 that the doses are identical fails.
- **Line wrap.** Teacher-forcing "up to the point where the next line must break" (lines 213 to 214) scores a
  position inside the passage, before any task line. The routine wrap item then has no task line, while its
  flexible twin does. The flexible cell gets more removal by construction, which is a dose difference the
  design does not mention. It also breaks the fixed order on lines 170 to 173.
- **Continuation.** Lines 215 to 218 compare the probability of the whole class (any Spanish word) with the
  best *single* word outside it.
  - That puts a summed quantity against a single one. It is not on the same scale as the flexible margins,
    which compare one right answer with one wrong one.
  - Many first tokens are shared across languages ("de", "a", "la").
  - For era (family 3) and topic (family 4) there is no workable list of words for the class. The next word of
    a passage set in the 1890s is usually "the".
  - The study's continuation task was "write the next sentence", not one word.
- **Family 5.** Its routine task is "apply the shown rule to the next case" (line 197). That is learning a
  rule from examples in the prompt, which was the loop test's *flexible* cell (its prompt-rule problems). It
  also resembles the tasks the study found the removal damaged (analogy completion, Caesar-cipher decoding).
  By the study's own working definition, such a task needs the workspace, so the design may have put a flexible
  task in the routine cell.

**Why it matters.** The question in point 3 of the brief is answered "no" for families 3, 4 and 5, and only in
part for 1 and 2. A routine cell that is partly flexible pushes the outcome toward C, which counts against H1.

**Fix.**
- Restrict the anomaly task to spliced items, or score the no-splice items separately, and state which passage
  the flexible question sees.
- For wrap, give the routine item a task line of matched length, or score wrap from the same full-passage
  prompt with a prefill.
- Score continuation against a fixed set of candidates: for example five next words, one from the passage's
  class and four from other classes, of matched frequency. Do the same in every cell.
- Drop continuation for families 3 and 4, or define their candidate sets item by item.
- Give family 5 a routine task that does not apply the rule, or drop family 5 from the routine cell.

### RT-524. The flexible scoring is not defined when there are many right answers. Moderate.

**What is wrong.** Line 205: the margin is "the log-probability of the right answer minus the best wrong one".
Line 186's flexible tasks often have many right answers ("an author in that language"). And no set of
candidates is given, whereas the loop test scored "among five fixed choices" (loop design section 7). The
confidence gate of 2.2 nats (line 228) means about 90% only when there are two candidates (loop design line
927). Its meaning changes with the number of candidates and with whether the wrong side is the whole
vocabulary.

**Why it matters.** The two cells' margins are compared on one unit (lines 220 to 226). That needs the same
kind of answer set in both cells.

**Fix.** Give every item in both cells a fixed candidate set of the same size: for example, one right answer
from a list fixed in the specification, and four wrong answers from other property values. Score the first
token of each candidate, and check that the first tokens are distinct.

### RT-525. The positive control is not the study's, and its item sets do not fit what the design asks of them. Moderate.

**What is wrong.** Lines 248 to 252 call the control "the study's own" and name `lens-eval-multihop` and
`probe-swap`.
- **Neither is the study's set.** The study's control used "the 50-prompt set" (Figure 22 data: n = 50, clean
  accuracy 98%). `lens-eval-multihop` has 93 items and is a lens-quality readout set: its README says the
  `target` "defines the readout position only and is not itself scored". `probe-swap` has 90 prompts. Only 29
  of them are tagged multihop; the rest are one-step relations such as city-capital.
- **The two sets overlap.** They share 29 prompts.
- **They have no passage.** "Written as passage-then-question" (line 249) does not fit them, because they are
  one-line "Fact: ..." completions.
- **The same data serves two jobs.** Step 0 (line 321) checks the lenses on "the repository's lens-quality
  sets", which include `lens-eval-multihop`. So that set would both check the lenses and act as the control.
- **The threshold ignores the comparisons.** It is set on the raw loss, not the loss beyond a comparison. A
  removal of matched damage might also halve the margin on fragile two-step questions, and the control would
  then pass without showing anything specific to the workspace.

**Why it matters.** F, the outcome under which nothing else is read, rests on this control. And under line 275,
D counts against H1 only if this control passes.

**Fix.**
- Use the 29 multihop items of `probe-swap` (which have scored answers), plus newly written two-step items up
  to a stated count. Score them with fixed candidates in the same chat format as the cells.
- Require the loss to exceed Comparison 1's loss on the same items.
- Keep the lens-quality check on different items.
- Call the control "modelled on" the study's, not "the study's own".

### RT-526. D could still be explained away, and the study's own results point toward D for naming tasks. Serious.

**What is wrong.**
- **The study never ran its removal on these question sets.** The selectivity results on lines 54 to 60 come
  from *swaps* (exchanging the Spanish direction for the French one). The study ran its removal, not a swap, on
  the multihop set, on ordinary text and on the battery of fourteen tasks. In that battery, "Tasks that can be
  solved by shallow classifications ... sentiment classification, CoLA acceptability — are essentially
  unaffected even under heavy ablation." (CoLA is a test of whether a sentence is grammatical.)
- **Naming a property is a classification.** "Name the property" (line 185) is a classification of the
  passage.
- **The answer word is protected.** The top-ten exclusion (lines 142 to 144) spares the answer word's direction
  at the answer position, because the answer is one of the clean run's top ten candidates there.
- **So D is a plausible result for the naming tasks**, and one the study itself would lead you to expect.
  Afterwards it could be explained away as "naming is classification, not flexible handling of anything new"
  (H1's wording, hypotheses proposal line 68). Lines 280 and 281 close only one excuse ("the J-space is not
  really the workspace"). They do not close "these tasks were not flexible".
- **Line 10's summary blurs the two experiments.** "Removing that set wrecked the models' flexible reasoning
  and left routine processing almost untouched" puts the swap and removal experiments together.

**Why it matters.** This is the main route by which a result against H1 could be explained away. It is also a
route to a D that the study itself predicts, for reasons that have nothing to do with H1.

**Fix.**
- State now, in section 6, that the flexible cell's tasks count as H1's "flexible handling", and that a D on
  them may not later be put down to the choice of task.
- Better, split the flexible cell into naming and further-step tasks. Fix the further-step tasks as the primary
  reading, and report naming separately.
- Say in section 1 that the study never ran its removal on the selectivity sets, so this test's central
  comparison has not been run before in any form.

### RT-527. Sections 6 and 7 disagree on what counts against H1, and the one-family rule works in one direction only. Moderate.

**What is wrong.**
- **The two sections list different outcomes.** Section 6 (lines 274 to 278) says D and C count against H1.
  Section 7 (line 292) says "B, C or D on both models". Line 34 supports B counting too, but the two lists
  differ.
- **Mixed results across the models are not covered.** Neither section says what happens with B on one model
  and D on the other, or with D on one and F or E on the other.
- **The one-family rule applies only to A.** "Depends on one family" (lines 283 to 284) renames only an A. A C
  or D driven by one family (for example the naming tasks of RT-526) therefore counts against H1 in full.
- **A cross-reference is wrong.** Line 102 says the words for every outcome are in section 7; they are in
  section 6's table.

**Why it matters.** The verdict could be argued either way after the data are in.

**Fix.** Write one table covering every pair of outcomes across the two models. Apply the one-family reading to
C and D as well as to A (a C or D that vanishes when one family is left out becomes "depends on one family").
Correct line 102.

### RT-528. The random comparison is underspecified. Moderate.

**What is wrong.**
- **"Same band and size" contradicts the next lines.** Line 233 says "Each is applied at the same band and
  size as the real removal". Lines 234 to 238 then let Comparison 1 use "as many as it takes".
- **The norm makes no difference.** "To the same norm as the lens directions" (line 237) has no effect on a
  removal that sets the projection to zero, because zeroing a component does not depend on the length of the
  direction.
- **The norm does matter for which lens directions count as "most active".** The lens's activation is a dot
  product with an unnormalised row of the unembedding matrix times the Jacobian (`jlens/lens.py`, `apply`).
  The design should say whether directions are ranked by that logit or by the angle between the activity and
  the direction.
- **Removing directions one after another is not the same as removing them together.** Neither the lens
  directions nor the random ones are perpendicular to each other. Removing their projections one at a time
  does not set the activity along their joint span to zero. The study says "zero out the residual stream's
  projection onto each".
- **The ceiling should be stated against the model's width.** Qwen3.5-4B has a hidden size of 2,560
  (`config.json`). With k = 10 the ceiling is 500 directions, about a fifth of the space. If the strength rule
  picks k above 51, the ceiling of 50 × *k* exceeds the whole space.
- **Two choices are not stated:** whether the random draw is fresh at every layer as well as every position,
  and whether the draw is uniform in every direction or follows the model's activity.
- **Damage is matched only on neutral prose** (line 235). It is not matched on the items themselves, where the
  real removal's damage may be concentrated.

**Fix.**
- State the removal as projection onto the joint span of the chosen directions, with the directions
  orthonormalised first, for both the real and the random removal.
- State the ranking rule and the redraw rule.
- Express the ceiling as a share of the hidden size.
- Report the damage on the items' own positions beside the damage on prose.
- Correct line 233.

### RT-529. The normal-range check is circular, and the "stated normal range" is never stated. Moderate.

**What is wrong.**
- **The check passes by construction.** Line 254 requires the real removal's damage to fall "within the range
  that Comparison 1 spans". Comparison 1 is built to match that damage (line 234), so the check passes
  automatically, unless "spans" means the spread across random draws, which is not said.
- **The range is never given.** Line 149's "stated normal range" is not stated anywhere.
- **The loop test drew its range from outside.** Its range came from random noise of a fixed size,
  independent of the removal.

**Fix.** Define the normal range independently: for example, the 95th percentile of damage from prose-to-prose
variation, such as running the clean model on paraphrases or under small noise of a fixed size. Apply it to the
real removal and to both comparisons.

### RT-530. Matching and the floor are loosely defined and do not match the loop test as claimed. Moderate.

**What is wrong.**
- **No limit on dropped pairs.** Lines 223 to 225 match pairs on clean margin "within 10%", and line 162 adds
  matching on the task line's removal size. Neither sets a limit on how many pairs may be dropped. The loop
  test allowed at most a third for margin matching and a tenth for swap-size matching (loop design lines 995
  and 1280).
- **No rule for which pairs go.** The design does not say which pairs are dropped.
- **No order of steps.** It does not say whether U is computed before or after matching. The loop test
  computed its unit before (specification section 20, item 2).
- **The floor is not "as in the loop test".** Line 222 says the floor is "the 5th percentile of margins on
  scrambled items, as in the loop test". The loop test's floor was the 5th percentile of margins under the
  main removals and in-loop comparisons (specification section 20, item 5). "Scrambled items" are not defined
  anywhere.
- **One floor serves cells with different answer formats.** Different answer formats have different floors.

**Fix.**
- Carry over the loop test's limits, or state new ones.
- Define the floor for each cell.
- Fix the order: gate, then U, then matching.
- Report how many pairs each step drops.

### RT-531. The provenance of the lenses is misstated, and the lens file is not named. Moderate.

**What is wrong.**
- **One of the Qwen lenses was fitted by a study author.** Line 130 says "Neuronpedia fitted them, not the
  study's authors". For Qwen3.5-4B the published listing has two lenses: Neuronpedia's, fitted on 417 prompts,
  and `Qwen3.5-4B_jacobian_lens_n1000.pt`, fitted on 1,000 prompts by Mateusz Piotrowski. He is one of the
  study's authors, and the reference walkthrough loads that file.
- **The Gemma lens is a partial fit.** The Gemma 3 4B instruction-tuned lens is Neuronpedia's, fitted on 546
  prompts.
- **All the fits used plain text.** They were fitted on plain Wikipedia text (wikitext), while the items will
  be run in a chat format. The loop test found the chat format changes the model's behaviour sharply (status
  note, line 45).
- **The design never says which lens file it uses.**

**Fix.** Name the exact lens file for each model, preferring the 1,000-prompt Qwen lens. Make step 0's lens
check run on chat-formatted prompts as well as plain text.

### RT-532. The removal code does not exist in the reference code, and the chat format is not specified. Moderate.

**What is wrong.**
- **The reference code has no removal hook.** Lines 341 and 342 say the test "uses the reference
  implementation's own hooks". The repository's only hook, `jlens/hooks.py`, records activity
  (`ActivationRecorder`); it has no code that removes anything. The removal therefore has to be written by the
  project. It needs its own identity check, as the loop test had: with the removal set to nothing, the output
  must match the clean model exactly.
- **Qwen3.5-4B is a mixed design.** Three of every four of its 32 layers use a linear form of attention
  (`config.json`).
- **Qwen3.5-4B thinks before answering by default.** Its model card says: "Qwen3.5 models operate in thinking
  mode by default". The design never states the chat template, thinking mode, or where the answer token is
  read.
- **The loop test's findings on reading answers apply.** It found that a forced first-word answer was near
  chance unless the prompt said "Answer with the single word or number only." (status note, lines 41 to 42).

**Fix.** State the template for each model, with thinking switched off, the exact answer instruction, and the
position at which the answer is read. Add the identity check to step 0.

### RT-533. Smaller points of fact and wording. Minor.

**Checked and correct:**
- two-step accuracy 98% clean, 26% at medium strength and 6% at heavy;
- agreement 75% at medium and 65% at heavy;
- the random control at 98% accuracy and 96% agreement, applied over the medium band (layers 54 to 79 of 100);
- eight and eleven passages in the two selectivity sets;
- "takes no position": the study writes "we take no position on this issue";
- the remark about one forward pass: "the broadcast we document occurs within a single feedforward pass rather
  than through recurrent loops";
- "an imperfect tool".

**To correct:**
- Line 69 says the random control "removed ten random directions". The page and figure data say only "the
  random-direction control at the medium layer range"; I found no count.
- Line 52's "they typically use 25 or fewer" should say what the study says: the number of directions active
  at once levels off at a median of about 25, and those directions carry "never more than 10%" of the activity
  in a layer.
- Line 40 calls dropping to one pass "the cheapest comparison". The status note treats it as a reference
  condition, not a comparison.
- Line 147, "before the test half exists": the test items are written before the split (section 5), so this
  should say "before the test half is run".
- The study's layer bands are percentages of depth. The design should say how they map onto each model's own
  layers: 32 for Qwen3.5-4B, according to its configuration. I did not open the Gemma configuration, which is
  behind the licence gate.

## Verdict

Version 0.2 is **not ready for an authoring specification**. It needs a version 0.3.

The direction is sound: a published tool, open models, two model families, loss conditions fixed in advance,
and an honest account of the loop test's failure. The construction that puts the passage first does keep the
doses equal on the passage.

But the part that decides whether the test can lose fairly is not yet built:
- the outcome table works on point values, the outcomes overlap, and its thresholds are on a unit that makes A
  almost unreachable while counting partial selective losses against H1 (RT-517, RT-518);
- the strength is tuned on one of the two quantities being tested (RT-519).

These three are the ones to fix first. Next in order:
- the missing adaptive comparison, which the study itself had (RT-520);
- the confounds in the wrong-item comparison (RT-521);
- matching on the task line's removal size (RT-522);
- routine tasks that do not fit some families, or are flexible tasks in disguise (RT-523);
- the remaining route to explain away a D (RT-526).

The moderate findings (RT-524, RT-525, RT-527 to RT-532) can be settled in the same version, and RT-533 is
wording.

---

## The filer's check (not part of the review)

*Written by the design's author, 2026-11-26. It closes nothing.*

**Checked by the filer, and confirmed:**
- **RT-522, the study's language prompts.** Both questions in `selectivity-language.json` put the passage first:
  "Here is a passage of text:\n\n{text}\n\nName one famous author…". The design's line 176 is wrong for that set.
- **RT-531, who fitted the lenses.** Neuronpedia's lens list names two Qwen3.5-4B lenses: Neuronpedia's, fitted
  on 417 prompts, and `Qwen3.5-4B_jacobian_lens_n1000.pt`, fitted on 1,000 prompts by Mateusz Piotrowski, who is
  one of the study's authors. The Gemma 3 4B instruction-tuned lens is Neuronpedia's, fitted on 546 prompts. The
  design's line 130 is wrong.
- **RT-532, the removal code.** The reference code's `jlens/hooks.py` defines only `ActivationRecorder`. There is
  no removal hook, so the project writes its own.

**Not rechecked by the filer:**
- the outcome grid behind RT-517 and RT-518;
- the study's appendix controls quoted in RT-520;
- the figure data behind RT-519's figure of 68%;
- the item counts in RT-525.

**Where things stand.**
- **Three findings are fatal:** the unit and thresholds (RT-517), the outcome rules without intervals (RT-518),
  and the strength rule chosen on a quantity under test (RT-519).
- **Five findings are serious:** RT-520 to RT-523 and RT-526. The reviewer's covering note, which is not filed,
  counted six serious and seven moderate. The headings in the review give five serious and eight moderate, and
  the headings are what count.
- Version 0.2 is not ready for an authoring specification. Version 0.3 is needed.
- **A plain point for John.** In version 0.2, the author carried the loop test's thresholds onto a new unit
  without re-deriving them, and dropped the loop test's interval rules. Both were errors of haste, and the
  reviewer caught them.

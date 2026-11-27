*Filed 2026-11-27 by the session that wrote the design, verbatim as the reviewer saved it (`review.md` in its scratch folder). The reviewer was a fresh Claude Code session with no history of this conversation, which wrote none of the design, its earlier versions or its first review. It worked read-only in a detached worktree at commit 83b54ca, using only its own scratch folder, which was created empty for it. It changed nothing in the repository (`git status` clean, checked by the filer). It downloaded no model and spent nothing; it saved public pages and small public files into its scratch folder, as its opening note says. Nothing in its text was changed in filing. The filer's check follows the review, below a rule, and is not part of it.*

---

# Review of the workspace removal test design, version 0.3 (closure check)

*I am a fresh reviewer. I wrote none of the design, none of its earlier versions and none of its first review. I
worked read-only in the detached git worktree
`/Users/john/Code/minimum-viable-mind/.claude/worktrees/review-workspace-v03-2026-11-27` (commit 83b54ca) and
changed nothing there; `git status` there was clean at the end ("nothing to commit, working tree clean"). My
scripts and outputs are in `/private/tmp/claude-501/workspace-review03`. I downloaded no model, installed nothing,
rented nothing and spent nothing. So that I could quote them exactly, I saved small public text files into
`/private/tmp/claude-501/workspace-review03/web/`: the study page and its figure data file; from the reference
repository, its README, the prompt-set READMEs, `probe-swap.json`, `selectivity-language.json`,
`selectivity-linecount.json`, `jlens/hooks.py` and `jlens/lens.py`; from the published lenses, the README, the
Qwen credit file and the two lens configuration files; and Qwen3.5-4B's public `config.json`. I also used the
public GitHub and Hugging Face file-listing interfaces. Date: 2026-11-27.*

In this review, "the design" is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.3, and line
numbers refer to that file at commit 83b54ca. "The first review" is
`docs/reviews/2026-11-26-workspace-removal-test-design-v0.2-first-check-claude-code.md`. "The study" is Gurnee,
Sofroniew, Lindsey and colleagues, "Verbalizable Representations Form a Global Workspace in Language Models"
(Transformer Circuits Thread, published 2026-07-06). "The loop test" is experiment 10, the paused loop removal
test. H1 is the project's hypothesis that experience needs binding in a shared workspace. A "margin" is the
model's log-probability for the right answer minus that of the best wrong answer, in nats (natural-log units).
The "lens" is the Jacobian lens, the study's tool that gives one internal direction per vocabulary token; the
"J-space" is the set of those directions. An "excess" is the real removal's loss minus a comparison's loss. U is
the design's unit (section 6). δ (delta) is the design's bound for "no loss", 0.25 U.

## What I opened

- The design, in full (580 lines).
- The first review, in full, with the filer's check.
- `experiments/10-loop-removal-test/STATUS-paused-2026-11-24.md`, in full.
- `docs/loop-removal-test-design-2026-11-20.md`: searches for the 2.2-nat gate and "five fixed choices".
- `docs/2026-11-20-three-hypotheses-and-refocus-proposal.md`: the H1 statement (lines 67 to 74).
- `docs/rulings/2026-10-24-split-test-three-choices-ruling.md` (the two-families rule) and
  `experiments/09-split-removal-test/template-coverage-2026-10-24.md` (opening sections).
- The study page, <https://transformer-circuits.pub/2026/workspace/index.html>, converted to text and searched:
  the author list and date; the methods paragraphs on reading the lens and on sparse decomposition; the line
  "we report results on 25 evenly spaced layers ... reindexed to the range [0–100]"; the selectivity section;
  the ablation section, including the paragraph after Figure 22 on ordinary text; the occupancy and variance
  paragraphs; the limitations; and the appendix "Effects of J-space ablation on experiential reports:
  additional details", including Figure 86's caption.
- The figure data, <https://transformer-circuits.pub/2026/workspace/data/ablation-strength/table.json>.
- The reference repository, <https://github.com/anthropics/jacobian-lens>: its file list and licence, `README.md`,
  `data/experiments/README.md`, `data/evaluations/README.md`, `probe-swap.json`, the two selectivity sets,
  `jlens/hooks.py` and `jlens/lens.py`.
- The published lenses, <https://huggingface.co/neuronpedia/jacobian-lens>: its branches, the file listings for
  `qwen3.5-4b` and `gemma-3-4b-it`, the README's table of who fitted each lens, the Qwen `CREDIT.md`, and both
  lens `config.yaml` files.
- <https://huggingface.co/Qwen/Qwen3.5-4B> `config.json`, and the gating flag of `google/gemma-3-4b-it`
  (gated, manual approval).

## What I ran

All of it is in `/private/tmp/claude-501/workspace-review03/sim/`, in plain Python (no packages). Every number
in it is an assumption chosen for illustration, not data. Normal approximations stand in for the design's
10,000-draw resampling, which at these sizes gives nearly the same intervals.

- `u_sim.py` (output `u_sim_output.txt`). It applies the design's readability stage and its ordered rules A, B,
  D, C, E (lines 316 to 342) to one reading. U is the true control excess plus pilot noise (50 control items,
  per-item standard deviation 1.2 nats). The cells have 120 test passages pooled over four families, with a
  per-passage standard deviation of 1.0 nat for each cell's excess and a correlation of 0.3 between a
  passage's two twins. It varies the true U from 0.3 to 2.0 nats and the true pattern. Used in RT-534, RT-536
  and RT-537.
- `loo_sim.py` (output `loo_sim_output.txt`). It simulates four families, applies the "depends on one family"
  rule (line 347) by leaving out each family in turn, and asks how often the full pass (A on both comparisons,
  on both models, surviving the leave-one-out rule) happens. Used in RT-535 and RT-536.
- Small reads of the saved files, to check quotes and counts.

## The earlier findings (RT-517 to RT-533)

- **RT-517 (fatal), the unit and thresholds. Partly closed.** U is now a measured effect (lines 285 to 293), δ
  and the gap are fixed (lines 295 to 298), and D needs evidence of no loss (line 336). But two things remain.
  First, the first review's two-to-one example (flexible 1.2, routine 0.6) still lands in C and counts against
  H1 (line 337, table line 357); my simulation puts it in C 96% of the time when U is 1 nat (RT-534). Second,
  the change log's claim on line 504 is wrong: a loss of 0.45 on flexible and 0 on routine cannot read as A,
  because A needs the gap's point value to be at least 0.5 (line 332). It reads E.
- **RT-518 (fatal), the outcome rules. Mostly closed.** There is a readability stage, 95% intervals from paired
  resampling by passage, a fixed seed and a fixed order (lines 307 to 342). The rules do put every reading in
  exactly one outcome. Three small pieces are left. Line 311 says all inequalities are strict, but line 332
  says "at least 0.5". The power simulation has no target (RT-536). And a negative routine excess can still
  carry A with a small flexible loss (RT-541).
- **RT-519 (fatal), the strength rule. Closed.** The study's medium strength is fixed, with light and heavy as
  secondary readings (lines 168 to 174), and the study's 68% is quoted (line 77). The rule for what happens
  if the removal is far too strong went with the old gate (RT-542).
- **RT-520, an adaptive comparison. Closed in principle, open in detail.** Comparison 2 is the study's
  position-matched control (lines 272 to 283), and section 1 now says where the study used it (lines 85 to
  90). But the description has a factual error and is not specified well enough to build (RT-538). It is also
  matched on the size of the change, not on damage, and has no check on its damage (RT-539).
- **RT-521, the wrong-item comparison. Closed.** The comparison is dropped (lines 282 to 283, choice 4 on line 467).
- **RT-522, dose. Closed.** The task line's removal size is reported, not matched (lines 191 to 194), and the
  study's prompt order is described correctly (lines 207 to 208). The optional suggestion to run the question
  first as well was not taken up. That matters more than it seemed, because the study's swaps acted only on the
  question tokens (RT-537).
- **RT-523, routine tasks. Partly closed.** The table of families is fixed (lines 228 to 235). Family 5 is
  dropped, continuation is limited to family 1, the flexible twin sees the same spliced passage, and the wrap
  item has a task line. What is still open: the routine anomaly task is scored only on items whose right
  answer is always "Yes" (RT-540); the wrap item's long forced continuation is a new difference in dose
  (RT-543); and the claim that the era and topic tasks use the property without bringing it to mind is weak
  (RT-537, RT-540).
- **RT-524, the answer sets. Partly closed.** Line 210 says every item has five candidates, but three of the
  four routine tasks have two (lines 225 to 226 and the table, lines 233 to 235). The two cells are therefore
  still scored on different kinds of margin (RT-536).
- **RT-525, the positive control. Mostly closed.** It is "modelled on" the study's, uses the 29 two-step items
  of `probe-swap` (I counted 29 tagged `multihop` among its 90) plus new items to 100, and the lens check uses
  other sets (lines 252 to 257). It must beat both comparisons through U (line 319). Still unstated: how the
  100 control items are split into pilot and test halves, whether the 2.2-nat gate applies to them, and on
  which run F is decided (RT-536).
- **RT-526, the naming route. Closed.** The further-step tasks are the primary flexible reading (lines 219 to
  224), naming is secondary, "these tasks were not flexible" is closed in advance (lines 363 to 364), and
  section 1 says the study never ran its removal on these question sets (lines 91 to 92).
- **RT-527, the cross-model reading. Partly closed.** There is one table (lines 352 to 359), and the one-family
  rule now applies to A, C and D. But "depends on one family" has no row in that table, and the rule as
  written mostly penalises small samples rather than finding dependence on one family (RT-535). The old line
  102 cross-reference is fixed (line 118 now points to sections 6 and 7).
- **RT-528, the random comparison. Closed.** The removal is onto the joint span of directions made
  perpendicular to each other, in both the real and the random removal (lines 161 and 265). The ranking rule
  and the redraw rule are stated, the ceiling is a quarter of the width (640 for Qwen3.5-4B, whose width I
  confirmed as 2,560), and damage on the items is reported (line 271). One definition is still missing: the
  vector that "a lens direction" is (RT-544).
- **RT-529, the normal-range check. Closed as a gate, with a new gap.** The gate is dropped and the damage is
  reported (lines 176 to 184). The stated reason is partly sound, but nothing now stops a removal that is far
  too destructive from producing a C (RT-542).
- **RT-530, matching and the floor. Mostly closed.** The order of steps, the limit of a third, and a floor for
  each cell are stated (lines 369 to 382). The rule for which pairs are dropped is still ambiguous, and the room
  check is too lenient (RT-545, RT-536).
- **RT-531, the lenses. Closed.** I confirmed the files and fitters: `Qwen3.5-4B_jacobian_lens_n1000.pt`, by
  Mateusz Piotrowski (a study author), on 1,000 prompts; `gemma-3-4b-it_jacobian_lens.pt`, by Neuronpedia, on
  546 prompts. Both were fitted on wikitext at 128 tokens. One gap remains: there is no pass rule for the
  chat-format lens check (RT-546).
- **RT-532, the code and chat format. Closed.** The project writes its own removal code (`jlens/hooks.py`
  defines only `ActivationRecorder`; I confirmed this). There is an identity check (lines 196 to 197),
  thinking is off, the answer instruction is fixed, and the reading position is the first answer position.
  The mixed attention is noted; I confirmed 24 of Qwen3.5-4B's 32 layers are linear attention.
- **RT-533, smaller points. Closed.** The random control's count is gone, the median of about 25 and "never
  more than 10%" match the page, "reference condition" is used, and the mapping of layer bands is stated
  (line 170).

## New findings

### RT-534. Outcome C still counts a strongly selective loss against H1. Serious.

**What is wrong.** C is "both cells' excess intervals lie above δ" (line 337), whatever the gap. A needs the
routine excess's upper end below δ = 0.25 U (line 334). So any pattern where routine loses a little more than a
quarter of U lands in C, however much more flexible loses. My simulation (`u_sim_output.txt`), with U = 1 nat:
- flexible 1.2 U, routine 0.6 U (two to one): C 96%, A 0%;
- flexible 1.0 U, routine 0.4 U (two and a half to one): C 39%, E 61%, A 0%;
- with U = 2 nats, the two-and-a-half-to-one pattern reads C 89% of the time.

C on both models "counts against H1" (line 357) and the account's text is then revised (lines 389 to 391). It is
also reported as "general" loss, which misdescribes a loss that is two to three times larger on the flexible
side. The change log's claim (line 504) that a partial selective loss now reads A is also wrong for its own
example (0.45 against 0 fails the gap rule on line 332).

**Why it matters.** H1 says routine output keeps "running" (line 37), which is a qualitative claim. Whether a
loss of 0.4 U on routine refutes it is a judgment, and the design makes it silently, through the order of the
rules. This is the route by which the test loses for the wrong reason, and the first review named it.

**Fix.** Split C. Keep C, "general", for both cells above δ with the gap's interval including zero, or the gap
below some stated value. Add a "graded" outcome for both cells above δ with the gap at least 0.5 and its
interval above zero, and say in advance how it counts. Counting neither way is the plain choice. Alternatively,
justify δ = 0.25 U on the routine side as the line H1 itself draws, and say so in section 7. Correct line 504.

### RT-535. "Depends on one family" mostly measures sample size, and has no place in the cross-model table. Serious.

**What is wrong.** Line 347: "If leaving out any one family moves the outcome to a different letter", the
outcome is renamed. Leaving out a family removes a quarter of the passages, so the intervals widen and a
reading often falls from A to E. Falling to E counts as "a different letter". In `loo_sim_output.txt`, with all
four families given exactly the same true effect (flexible 1.0 U, routine 0, U = 1 nat, 30 test passages per
family), a single reading is A 80% of the time. But an A that survives all four leave-one-out readings happens
only 43% of the time. So more than half of the A results would be renamed, although no family drives them.
The same applies to C and D, so the rule is not biased toward one side, but it throws away most of the power
in both directions. Five more points are undefined:
- whether it is applied to each of the four readings, or after the two comparisons are combined;
- what happens if only three families pass the gate (line 321 allows that), since leaving one out leaves two,
  and the readability stage needs three;
- whether the left-out readings must pass the readability stage;
- where "depends on one family" goes in the cross-model table (lines 352 to 359), which has no row for it;
- the word "family" is used for model families (line 133) and for property families (line 228), which a
  reader will mix up.

**Why it matters.** As written, the rule makes the full pass, and a full count against H1, much rarer than the
power simulation (lines 300 to 305) would show. It also leaves at least one outcome with no reported meaning.

**Fix.** Define the dependence as a contradiction, not a loss of significance. For example: the outcome
depends on one family if, with any one family left out, the point values would meet a different outcome's
conditions among A, B, C, D (or "graded", from RT-534), while E from wider intervals alone does not count.
Alternatively, test whether the families differ, with a stated test. Apply the rule per reading, before
combining. State that it needs four families passing the gate, and say what applies with three. Add a row to
the cross-model table. Call the four property groups "property families" or "task sets" throughout.

### RT-536. The decision as a whole has no power target, and its scale rests on a U that may be small or not comparable. Serious.

**What is wrong.**
- **No targets.** Lines 300 to 305 say the simulation "checks the power to read A" and how often D or A is read
  in error, but give no required power and no acceptable error rate. Two builders would size the battery
  differently.
- **The simulation looks at one reading; the pass needs many.** A full pass needs A against both comparisons
  on both models, with each A surviving the one-family rule. In `loo_sim_output.txt` the whole chain passes
  only 4% of the time with 30 test passages per family, and 10% with 60, even though each single reading is A
  80 to 85% of the time. That run treats the four readings as independent; real ones share items and will
  agree more often, so 4% is too low. But the gap between one reading and the full chain is the point, and the
  design's simulation is not set up to see it.
- **The power depends on U in nats, which is unknown until step 0.** The thresholds are fixed in units of U, so
  in nats they shrink with U. With per-passage noise of 1 nat (`u_sim_output.txt`):
  - with a true U of 0.3 nats, 58% of runs are F, 39% are E, and a true H1 pattern reads A 3% of the time;
  - with U at 0.6 nats, A comes 38% of the time;
  - with U at 1.0 nat, A comes 76% of the time.

  A small U cannot make the test read wrongly. It sends results to E or F, so it fails safe, but it can waste
  the whole run. The F rule (line 319) asks only that U's interval lie above zero, which a small U can pass.
  The pilot noise in U itself matters little: estimated and known U gave similar rates once U was 0.6 nats or
  more.
- **U is defined against the larger comparison, but each reading uses one** (lines 287 to 291). The reading
  against the weaker comparison is then put on a unit built from the stronger one.
- **U may not be on the cells' scale.**
  - The control items are one-line factual prompts ("Fact: The language spoken in the country where the
    Amazon River ends is"). The cells are passages followed by a task line, so clean margins and floors can
    differ.
  - Three of the four routine tasks are scored between two candidates (lines 225 to 226, 233 to 235), against
    the control's five. A two-candidate margin has one competitor, not the best of four, so its size, floor and
    response to damage differ.
  - The 2.2-nat gate means different things for two and for five candidates (the loop design, line 927, ties
    2.2 nats to about 90% "when only those two" are compared).
  - Matching on clean margin across the two formats (lines 375 to 382) may drop more than a third of the pairs
    for this reason alone.
- **The flexible primary is the same kind of question as the control.** Both are two-step: work out a hidden
  fact, then apply a further fact to it. So the flexible excess is close to 1 U by construction, if the control
  passes. The test's ability to lose then sits almost entirely in the routine cell's bound δ, which makes
  RT-534 more important. This is acceptable, but section 6 should say it.
- **Undefined steps for the control.** How the 100 control items are split into halves; whether the gate
  applies to them; and whether F is decided on step 0's run (line 425), the pilot (line 289) or the test half
  (line 318).
- **The room check equals the gap.** Line 372 requires the flexible cell's mean room to be at least 0.5 U, the
  same as the gap. But the most a cell's excess can be is its room minus the comparison's own loss on it. A room
  of 0.5 U therefore makes A nearly impossible: the loop test's failure (0.72 C of room against a target of 1.0
  C, status note line 58) in a new form.

**Fix.**
- State targets for the whole chain, not for one reading. For example: at least 80% chance of "the workspace
  half of H1 passes" under flexible 1.0 U and routine 0; at most 5% chance of "counts against H1" under that
  pattern; and at most 5% chance of a pass under a true general pattern.
- Simulate the whole chain, with the readings' real correlation taken from step 0.
- Add a readability condition on U's size against noise, fixed now, such as U's 95% interval having a lower end
  of at least half its point value.
- Use a separate U for each comparison.
- Use five candidates in every routine task (see RT-540 for the anomaly task). Otherwise compute a separate U
  from a two-candidate form of the control and say how the two scales are joined.
- Say how the control is split, gated and when F is decided.
- Raise the room requirement to at least 1.0 U, or to the gap plus the comparison's pilot loss on that cell.

### RT-537. The study's own evidence points to routine loss under removal, and the design does not report it. Serious.

**What is wrong.** Two things in the study bear directly on the routine cell, and section 1 leaves both out.
- **The swaps acted only on the question tokens.** The study writes: "In every condition, we apply a J-lens swap
  across the question tokens". Continuation and anomaly detection were untouched by the swap, but the passage's
  own positions were never altered. Lines 61 to 67 describe the swap without this restriction. The design's
  removal acts at every position, the passage included (line 155). So "the routine cell is tasks the study's
  swaps left untouched" (line 225) gives much weaker grounds than it seems to for expecting routine use to
  survive this removal.
- **The study found removal disrupts ordinary next-word prediction that depends on an inferred description of
  the context.** Right after Figure 22, the study shows next-word predictions that the removal disrupts, where
  the prediction "depends on having silently assembled an abstract characterization of the surrounding
  context". Its examples include "the topic of a clinical paper" and "the historical setting of a quoted
  speech". Those are this design's families 4 (topic) and 3 (era). A routine task that rests on the era or
  topic may therefore lose under removal, by the study's own evidence. That gives C, which counts against H1.
- **The anomaly task for era and topic may need the property brought to mind.** Spotting an anachronism needs
  the era, and then a comparison with it. That is closer to a further-step inference than to "a local coherence
  judgment" (the study's words for spotting a sentence in another language). Lines 233 to 235 do not say how
  the spliced sentence differs from the passage.

**Why it matters.** Line 367 says any worry about the tasks "has to be raised now, in review". This is one. If
it is not settled in advance, a C on families 3 and 4 will be argued about afterwards: as a refutation, or as
"those routine tasks were never routine".

**Fix.**
- Report both points in section 1.
- State in section 6 whether a routine task that depends on an inferred era or topic counts as H1's "routine,
  practised output". If not, replace those routine tasks.
- Define the splice for families 3 and 4 so that spotting it does not need the hidden property. A change of
  register or of grammatical person would do, rather than an anachronism or an off-topic claim. Or else drop
  anomaly as the routine task for those families.
- Add a secondary reading with the removal on the task line only, the positions the study swapped. That is
  the reading closest to the study's selectivity result.

### RT-538. Comparison 2 is misdescribed in one fact and is not specified well enough to build. Serious.

**What is wrong.**
- **The count is wrong.** Line 275 says the study stripped the bank's J-space part with "a limit of at most 25
  lens directions per vector". The study says "computed using gradient pursuit with k=16", and Figure 86's
  caption says "removes each entry's projection onto its top-16 J-lens components".
- **It is the extended battery, not the main controls.** The study's main controls were "perturbing along a
  random direction", "shrinking the non-J-space component" and "dampening the activation's projections onto its
  ten most strongly aligned SAE decoder directions". The J-stripped bank is in "a larger set of control
  perturbations" (Figure 86), run on Sonnet 4.5 only, for experiential reports, not reasoning. Lines 88 to 90
  should say so.
- **"Strip" has two readings.** One is to subtract the non-negative reconstruction that gradient pursuit
  returns. The other is to project out the span of the chosen lens vectors, which is the caption's wording.
  They give different vectors.
- **Undefined at each position and layer** (lines 276 to 278):
  - what "most aligned" means: signed cosine, absolute cosine, or dot product;
  - whether the ten bank vectors are made perpendicular to each other before dampening, and whether one shrink
    factor is shared by all ten;
  - what happens if removing the whole projection onto the ten still falls short of the target size;
  - where the target size comes from. It could be the real removal's change recorded in a separate run, or the
    change the removal "would be" making on the comparison's own, already-perturbed activity. That second is
    the study's wording: "what the norm of the perturbation induced by a J-space ablation would be at the same
    layer and token position". From the second layer of the band on, these differ.
- **The bank is undefined:** which plain-text prompts, how many vectors, which positions, whether there is one
  bank per layer of the band, and whether vectors are centred (have the average activation subtracted) or
  scaled to unit length. Raw activations share a large common direction. Without centring, the ten "most
  aligned" bank vectors will nearly all point along it, and the comparison becomes "shrink the common
  direction".
- **Cost.** Gradient pursuit over a dictionary of about 248,000 lens vectors (Qwen3.5-4B's vocabulary), for
  every bank vector at every layer of the band, is not in the cost estimate (line 401).

**Why it matters.** Two competent builders would build different comparisons, and the like-for-like rule and
the within-model agreement rule (line 345) make this comparison decisive.

**Fix.** Correct k to 16 (or state 25 as the project's own choice and say why), and say where in the study the
control comes from. Then fix every choice above in section 6, or in a named section of the authoring
specification that must be reviewed before step 0. My suggestion: a bank of at least 10,000 positions per layer
from held-out wikitext, the first positions excluded, centred and scaled to unit length; J-part removed by
projecting out the span of the top 16 vectors from gradient pursuit; "most aligned" as absolute cosine; the ten
made perpendicular; one shared shrink factor; target size computed on the fly, as the study's "would be"
implies; and if the target cannot be reached, the shortfall at that position reported and the whole projection
removed.

### RT-539. Comparison 2 is matched on size, not damage, and nothing checks that it is comparable. Serious.

**What is wrong.** Lines 29 and 261 say both comparisons are "matched on damage". Comparison 2 is matched on the
size of the change at each position (lines 277 to 278), which is not damage. A change of the same size along
directions the model largely ignores does little harm. The study's own text says its matched-norm controls
"leave it near baseline" while the removal cut the experiential score "dramatically". In the reasoning table,
its random control left two-step accuracy at 98% against 26% (line 80). The design checks reach for Comparison 1
only (lines 268 to 270). The like-for-like rule (lines 325 to 327) catches a comparison that hurts more than the
removal, but not one that hurts far less.

**Why it matters.** If Comparison 2 barely damages anything, the excess against it is just the removal's raw
loss. Then a "general" removal reads C against Comparison 2, and a selective one reads A for reasons the
comparison cannot test. That is the loop test's lesson on line 48 in a new form: "A removal far more destructive
than anything it can be compared with cannot be read." The within-model agreement rule would often turn this
into E, which is safe but wastes the run.

**Fix.** Call Comparison 2 "matched on size at every position", not "matched on damage". Measure its damage to
neutral prose in step 0, beside the removal's. Fix now a condition such as "Comparison 2's mean damage is at
least half the removal's". If that fails, the reading against Comparison 2 is "not like for like", and the
design returns to John, as for Comparison 1's reach check.

### RT-540. The routine anomaly score is a Yes-bias score. Serious.

**What is wrong.** In families 3 and 4, the routine cell is scored only on spliced items (lines 237 to 240),
whose right answer is always "Yes", as Yes against No (line 234). The no-splice items are "not part of the
outcome". So the routine margin is log P(Yes) − log P(No) on items that all want Yes. A removal or a comparison
that moves the model's general leaning toward Yes or No changes this margin without touching the property. The
routine excess then measures a change in leaning, in either direction. The check on no-splice items is reported
but decides nothing. These are two-candidate margins too (RT-536).

**Why it matters.** Half the routine cell, in families 3 and 4, can show a loss or a gain for a reason that has
nothing to do with the property. A shift toward No gives C, which counts against H1; a shift toward Yes can help
A.

**Fix.** Make the anomaly task a five-way choice: number five sentences and ask "Which sentence does not belong?
Answer with its number." That gives five candidates with distinct first tokens, and no leaning toward one
answer. If Yes/No is kept, the routine score should be the mean of the margin on spliced items (Yes right) and on
no-splice items (No right), so that a change in leaning cancels out. Also require that the spliced sentence's
source does not share its property value with any of the flexible twin's four wrong candidates.

### RT-541. A negative routine excess can carry A with a small flexible loss. Moderate.

**What is wrong.** A needs the flexible excess's lower end above 0.25 U, the gap's point value at least 0.5 U,
and the routine excess's upper end below δ (lines 330 to 334). The like-for-like rule only fires when an upper
end is below −0.25 U (line 325). So a flexible excess of 0.32 U with a tight interval, and a routine excess of
−0.2 U, gives a gap of 0.52 U and reads A. The flexible loss there is about a third of what two-step questions
lose. The gap is made up by the comparison hurting routine more than the removal does.

**Why it matters.** Line 297 explains the gap as "the flexible cell loses at least half of what two-step
questions lose, beyond what routine loses". A negative routine excess means a gap is not the same as that.

**Fix.** Compute the gap with the routine excess floored at zero. Or require the flexible excess's lower end
above 0.5 U as well as the gap.

### RT-542. Dropping the normal-range gate leaves no limit on a removal that is far too strong. Moderate.

**What is wrong.** The reason given (lines 177 to 180) is partly sound. A gate on the next-word change would
reject the study's own medium strength, which changes one next word in four in the study's model, and v0.2's
version was circular. But the first review's fix was not circular: a range drawn from the clean model's own
variation. The design reports that range (line 182) but gives it no role. Meanwhile the strength is carried over
from Sonnet 4.5 (a large model) to 4-billion-parameter models (lines 169 to 170), with no rule if it turns out
far more destructive there. The only upper bound is Comparison 1's reach check (line 269), and Comparison 2 has
none (RT-539). If the medium removal wrecks the small models, the positive control passes easily, both cells
lose, and C (against H1) is possible wherever the comparisons fall short of the removal's damage on items.

**Why it matters.** This is the part of the loop test's failure that the gate guarded against: a removal so
destructive that what is left cannot be read as selective.

**Fix.** Fix a ceiling now. For example, if the removal's top-1 agreement with the clean model on neutral prose
is below 50% (the study's heavy strength gave 65%), that model's reading is "not testable". The test then
returns to John, rather than reading C. Keep the paraphrase range as reported context, as now.

### RT-543. The wrap task's forced continuation adds a dose and a writing step that only the routine twin has. Moderate.

**What is wrong.** Family 2's routine twin is "teacher-forced to the column where the next line must break"
(line 233). That is, the model's reply is filled in, word by word, up to the break, and then scored. The
flexible twin's answer is read at the first reply position. So the routine twin has a forced reply of roughly
40 to 80 characters, about 10 to 20 tokens, all under removal, that the flexible twin lacks. The removal there
can disturb the line-length count on its own. The design does not say who writes the forced text, nor how its
words are chosen. It is also a two-candidate score (RT-536). And a 4-billion-parameter model may not track
character counts reliably at all; the study's line-count results are from Claude models. Losing family 2 at
the gate leaves three families, with no room for the one-family rule (RT-535).

**Fix.** Write the forced continuation's rules into the design: taken from the passage's own source text,
same register, with a fixed length in characters. Count the forced reply's positions in the reported dose.
Check family 2's clean confidence in step 0's variance sample first, and name a reserve family now in case
family 2 fails.

### RT-544. Several building blocks are still open to two readings. Moderate.

Two people would not build the same experiment from the text at these points:
- **The lens direction itself.** Lines 156 to 157 rank by the lens readout, which is the unembedding of the
  normalised, transported activity. But step 4 removes "the *k* directions" without saying which vector a
  direction is. It might be J_ℓᵀ W_U[t]; or that with the final norm's gain folded in, J_ℓᵀ (g ⊙ W_U[t]). Gemma's
  norm uses (1 + g). The two give different spans.
- **Where the hook sits.** "The residual stream between layers" (line 145): is it the output of each layer in
  the band, or the input?
- **Family 1's routine item.** Where the next word is read is not given: at the end of the passage, with no task
  line, or after a task line such as "Continue the passage", at the first reply position. Line 242 gives only
  family 2 a stated task line. Nor is it said how the "one word in the passage's language" is chosen.
- **Matching** (lines 380 to 381). "Drops pairs from the side with the higher mean clean margin, largest
  difference first" does not say what the difference is between, since a pair contains both twins. It also
  does not say whether the 10% is checked per family or pooled.
- **The gate.** It is not said whether the 2.2-nat gate applies to each twin or to the pair. "At least half
  their items passing" (line 321) needs the same.
- **Layer mapping.** The study reports "25 evenly spaced layers ... reindexed to the range [0–100]". It does
  not say whether its ablation acted on every layer in the band or on those 25. The design acts on every model
  layer in the band (line 170). For Qwen3.5-4B, the medium band maps to layers 17 to 24, 8 of 32. This is a
  reasonable reading, but it should be stated as the project's choice.

**Fix.** Settle each point in the design or in a named part of the authoring specification. Extend the identity
check to both comparisons' hooks at zero strength.

### RT-545. The like-for-like and readability rules are placed oddly. Minor.

Line 316 says a reading that fails the readability stage "gets no outcome", but the like-for-like rule there
gives it E (line 327). Section 7 (line 389) repeats "with the control passing on both", which the readability
stage already requires. Neither changes a verdict, but both invite a second reading.

**Fix.** Move the like-for-like rule into the ordered rules as rule 0, "E, not like for like", and drop the
repetition.

### RT-546. Smaller points of fact and wording. Minor.

**Checked and correct:**
- the authors, title, venue and date; Mateusz Piotrowski is an author and fitted the 1,000-prompt Qwen lens;
- the figure data (light 68% and 87%, medium 26% and 75%, heavy 6% and 65%, random 98% and 96%, 50 items,
  clean 98%);
- "essentially unaffected even under heavy ablation";
- "never more than 10%" and the median occupancy of about 25;
- "we take no position", "within a single feedforward pass rather than through recurrent loops", and "an
  imperfect tool";
- García Márquez becoming Hugo under the swap;
- eight and eleven passages in the selectivity sets;
- the language set puts the passage first, and the line-count set the question;
- Apache 2.0 licences; the lens file paths and fitters; the Gemma model is gated; Qwen3.5-4B has 32 layers,
  width 2,560, and three linear-attention layers in four.

**To correct:**
- Line 275: k = 16, not "at most 25" (RT-538).
- Lines 61 to 67: add "across the question tokens" (RT-537).
- Line 311 against line 332: make "at least 0.5" strict, or say the gap is the one exception.
- Line 504: the example does not read A (RT-534).
- Line 133: the two-families rule is in `docs/rulings/2026-10-24-split-test-three-choices-ruling.md` (rule 1,
  which also requires "both removal methods agreeing"). That file is not in the sources list; add it.
- No pass rule is given for step 0's lens check on chat-formatted prompts (lines 146 to 147, 418). Say what
  result would stop the test.

## Verdict

Version 0.3 is **not yet ready for step 0 or an authoring specification. It needs a version 0.4**, though a much
shorter step than the last one. The three fatal findings of the first review are answered in substance:
- the unit is a measured effect;
- the rules read intervals in a fixed order;
- the strength is fixed in advance.

Most moderate points are closed, and the facts I checked are right, with one exception (k = 16). The design is
honest about its loop-test lesson and invites exactly this pressure.

What still decides whether the test can lose only for the right reasons:
1. **RT-534**: C counts a two-to-one selective loss against H1. Decide how a graded loss counts.
2. **RT-537 and RT-540**: the routine cell for era and topic. The study's own evidence predicts a loss there,
   and the anomaly score measures a leaning toward Yes. Settle these before any item is written.
3. **RT-536 and RT-535**: power targets for the whole chain, a U on the same scale as the cells (five
   candidates everywhere), a stronger room rule, and a one-family rule that looks for contradiction rather than
   lost significance.
4. **RT-538 and RT-539**: Comparison 2 specified so that it can be built, and checked for comparable damage.

RT-541 to RT-544 can be settled in the same version, and RT-545 and RT-546 are wording. Once these are fixed, a
short closure check should be enough before step 0.

---

## The filer's check (not part of the review)

*Written by the design's author, 2026-11-27. It closes nothing.*

**Checked by the filer against the study's page, and confirmed:**
- **RT-538, the size of the stripping.** Figure 86's caption reads: the "J-stripped" variant "removes each entry's
  projection onto its top-16 J-lens components". Version 0.3's "at most 25" was the author's error: it took the
  study's general occupancy figure and put it where the study gives a specific one.
- **RT-537, where the swaps acted.** The study writes "In every condition, we apply a J-lens swap across the
  question tokens". Version 0.3 left this restriction out of section 1. It matters, because this design removes
  at every position, the passage included.
- **RT-538, the target size.** The study's controls are "matched in norm to what the norm of the perturbation
  induced by a J-space ablation would be at the same layer and token position". That reads as computed on the
  comparison's own activity, as the reviewer says.

**Also confirmed, from the review's own arithmetic:** the change log's claim on line 504 is wrong. Flexible 0.45
against routine 0 fails the gap rule (at least 0.5), and so reads E, not A.

**Not rechecked by the filer:**
- the simulations behind RT-534, RT-535 and RT-536;
- the 24 linear-attention layers of 32;
- the layer mapping to 17 to 24.

**Where things stand.**
- **The first review's three fatal findings are answered in substance.** RT-519 is closed, RT-518 mostly
  closed and RT-517 partly closed.
- **The new findings are not fatal.** There are thirteen, RT-534 to RT-546: seven serious, four moderate and
  two minor.
- **The reviewer asks for a version 0.4, "a much shorter step than the last one".** Four groups decide whether
  the test can lose only for the right reasons:
  - how a graded loss counts (RT-534);
  - the routine cell for era and topic (RT-537 and RT-540);
  - power for the whole chain, one scale for U, the room rule and the one-family rule (RT-535 and RT-536);
  - Comparison 2 specified and checked for damage (RT-538 and RT-539).
- **For John, RT-534 is a judgement.** Does a loss on routine use that is a third the size of the flexible loss
  refute "routine output keeps running"? The design should state an answer in advance. That answer is a
  reading of H1, so it is his.

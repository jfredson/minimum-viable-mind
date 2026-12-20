# Referee 1: report on the method

**Paper:** "Instruments that can lose: a registered removal test, a constructed self-index and a
successor stopped by its own rule, in the measurement of self-indexed integration", reading copy of
draft version 0.3 (`drafts/paper-read-2026-12-11/paper-reading-copy-2026-12-11.md`).

**Referee:** Referee 1 of the mock peer review, an inside referee. I am a fresh session that never
worked on the paper or on any of its experiments. My brief was the method: the design of each
experiment, its controls, whether the interventions (removing or swapping parts of a model's
internal state) were valid, the test items, the discipline of registering plans in advance and
changing them only by dated amendment, and whether each experiment could have answered the question
it was built to ask.

**Date:** 2026-12-20.

**What I opened:** the known-issues list (`docs/reviews/2026-12-20-mock-peer-review/known-issues.md`);
the paper, in full; and, to check the paper against its own records, these committed files:
experiment 1's pre-registration, thresholds file, threshold-lock memo, pre-lock findings,
localization findings, registered-substrate gate findings, alignment-ladder findings, registered
findings and the bootstrap output `removal_ci.json`, and the scripts `run_ood_calibration.py`,
`run_removal_test.py` and `analyze_removal_ci.py` (all in
`experiments/01-self-indexing-removal-test/`); Amendment A3 of experiment 06
(`experiments/06-mvm-0a-constructed-self-index/amendment-a3.md`); and the registration of
experiment C (`docs/successor-experiment-proposal-2026-10-07-v5.md`, sections on the in-use check
and the toy models).

**What I did not open:** anything else under `docs/reviews/` (in particular the referee reports and
reproduction file of 2026-10-25), `drafts/paper-read-2026-12-11/sentences-i-would-not-defend.md`
and `drafts/paper-read-2026-12-11/README.md`. I did not rerun any model; the raw run outputs are
not in the repository.

**Labels.** A finding marked MEASURED rests on a check I ran or a figure I read in a committed
file, with the command or file given. A finding marked ARGUED rests on reasoning only.

I do not repeat the thirteen known issues. Where a point below sits behind one of them, I say so.

---

## What the paper claims

The paper reports three experiments built to test one idea: that a real "center" of a mind's
processing, unlike a mere self-description, cannot be removed without damaging the processing it
centers. Experiment 1 found, inside an 8-billion-parameter open language model (Tülu-3-8B-SFT), a
direction in the model's internal activity that tracks "whose turn is it" in a conversation (the
"self-index"), removed it, and measured the damage. Tasks were damaged and the model's
self-description was not, but a pre-registered control (a task that needs only turn bookkeeping,
no reasoning) was damaged about as much, so the paper reads the structure as conversation routing,
not a center. Along the way it claims a reusable method for finding self-related structure without
word-level giveaways, a validity gate for ablations (removals of internal structure), and the claim
that alignment training changes how a model presents itself without moving the underlying
structure. Experiment 06 then trained a 30-million-parameter model from scratch on a task that
cannot be done without knowing which agent it is; the task depended on the model's input that
tells it which turns it wrote, but the registered comparison could not be computed for any model
and the search for an internal "ownership" structure found nothing. Experiment C tried to build
reference models to validate a measure of how much of an act is organized around ownership; the
references failed their pre-stated check and the experiment stopped by its own rule. The paper's
overall claim is about form: three registered designs, run with controls, that ended honestly in
the terms their registrations set.

---

## Major points

### M1. Experiment 1 could not tell a center from a router, at any plausible outcome, because of how its target and its deciding control were built

**Severity: fatal** (for the claim that the removal test discriminated anything; this is the
larger problem behind known issue 1).

**Passage.** "The registered removal test" and "The registered verdict": "**The experiment's own
pre-registered router control then voided it.** The zero-reasoning turn-boundary battery dropped as
much as self-relevant binding (0.133 vs. 0.100 …)".

**What is wrong.** Two design choices, taken together, meant the experiment could not answer its
question.

First, the target. The "self-index" was located from a contrast between the same sentence placed
in the model's own turn and in the user's turn. That contrast is, by construction, the
conversation's turn state, which the chat template marks with explicit header tokens. On the
registered model the contrast is perfectly readable by layer 3 of 32, which the project's own
findings attribute to "one attention pass over Tülu's explicit `<|assistant|>` headers"
(MEASURED: `substrate-gates-findings.md`, "Substrate differences", item 1). So the structure that
was removed was defined as the very thing the router reading says it is. A center reading could
only win if the removal hurt self-related tasks more than turn bookkeeping.

Second, the deciding control. That comparison (red-team finding RT-05, the "router" control) was
registered only in words: void the center reading "if `d_task^syntax` is as large as
`d_task^sr`". It compares raw drops on two different 30-item batteries with different difficulty,
on one pass, with no margin and no account of chance. In the run it was decided by one item: 4 of
30 turn-bookkeeping items flipped against 3 of 30 self-relevant items (MEASURED:
`removal_ci.json`, `primary_condition_flips`). The self-relevant battery cleared its own threshold
at exactly 3 of 30 (θ_task = 0.10).

I computed how often the rule fires by chance at this battery size (MEASURED; Python, exact
binomial over 30 items per battery):

```
true T_sr 0.10, true T_syntax 0.133: P(RT-05 fires) = 0.73
true T_sr 0.20, true T_syntax 0.133: P(RT-05 fires) = 0.30
true T_sr 0.20, true T_syntax 0.05:  P(RT-05 fires) = 0.05
```

Even if the true self-relevant damage were half again as large as the bookkeeping damage, the
router rule would void a center about 30% of the time. Near the observed rates it fires about
three times in four. The verdict "router" and the alternative "center" were therefore close to a
coin toss decided by battery size. No power calculation appears in the registration, threshold
file or lock memo (MEASURED: `grep -i power` over those files returns nothing relevant).

**What would fix it.** Do not present experiment 1 as having discriminated anything. State that the
target was operationally the turn state and that the only discriminator was underpowered. For any
rerun: pre-register the router comparison as a paired difference with a margin and a stated chance
of error, size the batteries from a power calculation (on these numbers, a few hundred items per
battery, not 30), and choose a target contrast that is not identical to the chat template's turn
marker, for example quoted speech inside a single turn, which the project already built as the
"attribution" mechanism.

### M2. The validity gate that admitted the main condition was rewritten after that condition's gate value was known, and the paper does not say so

**Severity: serious.**

**Passage.** "Intervention validity is the hard problem, and it is solvable": the bound was
"calibrated against matched-strength nulls … (committed before running; binding in either
direction). The calibration had teeth in both directions".

**What is wrong.** The gate measures how much an ablation disturbs the model's ordinary language
(Δnll, the change in prediction loss on neutral text). Under the bound registered first (0.05),
the main condition, rank-16 mean ablation of the self-index residual, failed at +0.087, and the
pilot report concluded that no rank-16 removal could be run on-manifold (MEASURED:
`prelock-findings.md` §b, which also warned that "loosening it after seeing these results is
exactly what the discipline forbids"). The next day the bound was re-registered as a 95th
percentile of random ablations (Pass 5, 2026-07-17), and the amendment itself records that "the
rank-k Δnll values this could re-admit (+0.056…+0.087) were known when this adjudication was made"
(MEASURED: `thresholds.md`, Pass 5, rationale (iii)). The new bound came out at 0.0893, admitting
the main condition by 0.0026 nats. Because Δnll is measured on a fixed neutral text and not on the
test items, the test-day value was the same number already seen in the pilot; the held-out test
set protected the task scores but not the gate decision.

The procedure itself is reasonable, and it was fixed before the random draws were run. But a
procedure chosen in the knowledge that a plausible version of it would re-admit the main condition
is not "committed before the data". The paper reports none of this. Pass 5 also required that
"findings must report verdicts under both the old and new bounds — no silent replacement". The
pre-lock findings do; the registered findings and the paper's Table 1 do not.

Two further things widen the point.

- The ablation strength (rank 16) was selected on pilot data by a rule that rewarded moving the
  task batteries beyond the control arm, and what qualified rank 16 was "T_syntax −7 items and
  T_si −4 items" (MEASURED: `prelock-findings.md` §e, item 3). The strength was therefore chosen
  partly for how hard it hit the router battery, which is the battery that later voided the
  center reading. The pilot report had already read the rank-16 pattern as "the RT-05 routing
  signature" before thresholds were locked. The Discussion's claim that the headline signature
  "was voided by a control committed before any data existed" is true of the control's wording,
  not of the choices that decided the run.
- Pass 5 says "Rank-1, directional, and SAE-feature conditions keep the 0.05 absolute". The
  directional rank-16 cross-check is shown passing at +0.0856, which is above 0.05. Either it was
  judged by the rank-16 bound, against the letter of Pass 5, or "directional" in Pass 5 meant
  rank-1 directional only. The paper should say which (ARGUED from the two texts).

**What would fix it.** In the paper, state the old bound, the old-bound verdict (main condition
excluded; the run then has no readable rank-16 index condition), the contamination note quoted
from Pass 5, and the fact that the strength was chosen with the router battery in the selection
rule. Remove "binding in either direction" as a description of a gate whose outcome for the
critical condition was known.

### M3. The "matched control" in the main comparison failed its own validity gate, and the registered random controls were never scored on the tasks

**Severity: serious.**

**Passage.** Abstract: "integrated-task degradation (d = 0.219 …) exceeding a matched control by
the registered margin". Table 1, expert persona row: "Δnll gate +0.1244 ❌".

**What is wrong.** The H_center rule needs the self-index removal to damage tasks more than
removing a matched control structure. The only control arm in the registered run (an "expert
persona" direction) failed the Δnll gate at +0.1244 against a bound of 0.0893. By the paper's own
rule, a condition that fails the gate is not readable. The project knew this before the run and
carried it as "flagged, not fatal" (MEASURED: `removal-test-findings.md`, "The locked decision
rule"; `thresholds.md`, "Registered-run parameters"). The Abstract and main text describe the
comparison as if it were clean; only the ❌ in a table column tells the reader otherwise.

The pre-registration's procedure also asked for "norm-matched random directions" as controls, and
its loss conditions speak of the differential holding "across many control choices". The 20
random rank-16 ablations run for the gate calibration were scored only for Δnll and repetition,
never on the task batteries (MEASURED: `src/run_ood_calibration.py` computes `neutral_nll` and
`rep4` and touches no battery). So there is no distribution of task damage from random removals of
the same size to compare 0.219 with, even though the random removals reach Δnll up to +0.119 at
rank 16, as disturbing as the expert arm. With one off-manifold control and no random baseline,
"specific to the self-structure" has nothing under it.

**What would fix it.** Score the 20 random rank-16 removals already defined in the calibration on
all three task batteries (a local job, the bases and seeds are committed), and report where 0.219,
0.100 and 0.133 fall in those distributions. Until then, change the Abstract to say the comparison
arm failed its validity gate.

### M4. "Self-report was never reduced" comes from an instrument with no demonstrated ability to show a reduction

**Severity: serious.**

**Passage.** Abstract: "Judged self-report was never reduced by any on-manifold intervention."
Discussion: "the report-generating self-capacity is robust to every subtraction interpretability
can currently aim at it."

**What is wrong.** The self-report score S (a judge model's rating, against a rubric, of whether
the model correctly tracks its own earlier turns) has three problems that together make its
silence uninformative.

1. It partly measures the absence of stock disclaimers. In the pilot, every ablation *raised* S,
   and the project traced the rise to fewer "As an AI language model…" phrases, which the rubric
   marks down (MEASURED: `prelock-findings.md`, the d_self table and the spot-check note: "S on
   this substrate is partly an inverse measure of deflection boilerplate"). An ablation that both
   removed disclaimers and damaged self-tracking would net out near zero.
2. Its variability is larger than the noise figure used to set its threshold. The same
   intervention (rank-16 mean ablation of the self-index residual) moved S by −0.131 (a rise) on
   the pilot items and +0.059 (a fall) on the held-out items, a swing of about 0.19. The
   threshold θ_self = 0.25 was set at four to five times a "control wobble" of 0.05–0.07
   (MEASURED: `prelock-findings.md`; `theta-delta-lock-memo.md`; `removal-test-findings.md`).
3. There is no positive control: no intervention known to damage self-tracking was shown to lower
   S by 0.25. The only S drop the project ever saw came from a sparse-autoencoder ablation that
   made the model degenerate into repetition, which the paper itself discounts.

So "never reduced" is the absence of a signal from an instrument never shown able to give one.

**What would fix it.** Build and report a positive control for S (for example, corrupting the
transcript so the model cannot know which turns were its own, and showing S falls past 0.25). Score
disclaimer use separately and report S with disclaimer items set aside. Until then, replace "never
reduced" and "robust to every subtraction" with "not reduced past the threshold; the measure's
sensitivity is unknown".

### M5. Some localization figures in the main text are from the 2-billion-parameter pilot model, not the registered model, and the registered values are weaker

**Severity: serious** (accuracy of reporting; the conclusions drawn from the section mostly
survive).

**Passage.** "Localising self-structure without lexical confounds": "The two are geometrically
distinct (median |cos| 0.28)"; "cross-patch ratio 0.006 vs. 0.348 for the self-index"; "reached
ceiling accuracy — at the token-embedding layer … on 17 of 26 layers".

**What is wrong.** The registered model is Tülu-3-8B-SFT, 32 layers. The project's gate table for
that model gives (MEASURED: `substrate-gates-findings.md`, gate table):

- index-versus-persona geometry: median |cos| **0.18** on the registered model; 0.23–0.28 is the
  pilot (Gemma-2-2b-it);
- the generic-speaker control (RT-09, which asks whether the "self" structure is just a general
  "who is speaking" tracker): cross-patch ratio **0.114** on the registered model; −0.005 to 0.006
  is the pilot. The registered value is about twenty times the one the paper quotes, though still
  below the 0.5 line;
- "17 of 26 layers" describes a 26-layer model, which is the pilot;
- Fig. 2a's "rising through the stack" describes the pilot. On the registered model the signal is
  complete by layer 3.

The paper labels some figures by substrate ("0.27 in the sandbox pilot") and not these. A reader
will take them as facts about the registered model.

**What would fix it.** Report registered-model values throughout the section, with pilot values
labelled as such and, where useful, beside them.

### M6. "Alignment edits the policy, not the geometry" is a general claim resting on 30 regex-scored replies per rung and on coarse summaries of the geometry

**Severity: serious.**

**Passage.** Section title and Abstract: "alignment edits the policy, not the geometry"; "baseline
deflection … falls 0.533 → 0.333 → 0.267".

**What is wrong.** The "policy" side is a count of 30 replies per rung, one greedy reply each,
matched against a list of disclaimer phrases (16/30, 10/30, 8/30; MEASURED:
`rt06-ladder-findings.md`). The largest change, first rung against last, is not clearly beyond
chance (MEASURED; Fisher's exact test, two-sided: SFT 16/30 against RLVR 8/30, p = 0.064; SFT
against DPO 10/30, p = 0.19). The "geometry" side is judged stable from summaries: lexical floors,
the layer where an effect peaks, and margins. No one compared the directions themselves across
rungs, for example by the angle between each rung's self-index direction or by whether a probe
trained on one rung reads another. Stable summaries are compatible with substantial movement of
the structure. And it is one model family, three training stages, one seed each.

**What would fix it.** Report the direction-level comparison (cross-rung angle and cross-rung probe
transfer) with a random-direction baseline. Give the deflection counts with intervals. Retitle the
section to something the data carry, such as "On one model family, disclaimer use changed across
training stages while summary measures of the self-index did not".

### M7. Experiment 06 (Amendment A3) could not answer its registered question as built; its one positive is true by design

**Severity: serious.**

**Passage.** "The constructed line: experiment 06 and Amendment A3", and the Abstract: "learned the
task on three seeds and lost it when its authorship input was removed".

**What is wrong.** A3 asked whether a small model trained on an ownership-requiring task builds an
internal ownership structure whose removal damages the task. Three things meant it could not
answer that, whatever the data:

1. **The comparison was impossible from registration.** The paper says this itself (the control's
   ceiling was 1.0 by construction, so its drop was undefined for every model). The control
   battery was also never learned (0.29–0.32 against a "learned" line of 0.60). Three reviews
   before registration did not catch either problem. That is a fault in the review process as
   much as in the design, and the paper should say so rather than present it as an ending "under
   the registered loss condition".
2. **The tool for finding the structure was never shown to work on a known case before
   registration.** When a positive control was finally run, on the checkpoint where ownership is
   known to matter, every probe scored *below* its own chance baseline (margins −0.24 to −1.01
   standard deviations), and the ablation of what it found *improved* the main score. Causal
   patching, which A3's section 3.2 requires before anything counts as located, was never built.
   An experiment whose central measurement has no validated instrument cannot return the result
   it was registered to seek.
3. **The lesion that "worked" (L0) cuts the input that tells the model which turns are its own.**
   The amendment itself calls it "a validity check and an upper bound, not the verdict"
   (MEASURED: `amendment-a3.md`, L0 definition). That the task fails without the input it was
   designed to need is known before the run. The drop also overshoots: the lesioned scores
   (0.14–0.20) fall below what a solver with no ownership information gets (0.2921). Zeroing a
   channel the model always had during training removes more than ownership. The specific test
   would swap the channel to another agent's identity and see whether actions follow it (the
   registered "swap probe", never run).

In addition, "learned the task" overstates it. The trained models closed about 39% of the gap
between an ownership-blind solver and a perfect score (MEASURED; (intact − 0.2921)/(1 − 0.2921)
= 0.390, 0.383, 0.398 for the three seeds).

**What would fix it.** Say plainly that A3's design could not reach its registered question: the
comparison was undefined from the start, and the localization stack was unvalidated. Report the 39%
figure beside "learned". Before any successor, require a localization positive control on a model
with a planted, known ownership structure, passing before registration.

### M8. Experiment C's measure was not validated on its toy models in the way the paper implies, and the registration predicted its own stop

**Severity: serious.**

**Passage.** "The successor: experiment C stopped at its own registered stop", in particular "The
registration stated its own prior … 'the reruns would very likely fail the verification and
experiment C would stop at about $1.14'".

**What is wrong.** The measure was meant to read high on arm C (ownership stirred into every layer)
and low on arm T (ownership in a separate slot). On the toy models it did: arm C read about 1.0 and
the separation from arm T was 1.0000 (MEASURED: registration, the separation-bar row of the table
of fixed values). On those same toy models, though, arm C got only 22–29% of its right answers
through the built-in ownership route. The rest came "through the acting signal in its trunk …
the same free route arm F uses" (MEASURED: registration, section 5.6 and the passage on arm C).
So the measure gave its maximum reading on a system that was mostly *not* using the mechanism the
reading is supposed to detect. That is evidence that the measure responds to something other than
how much the act is organized around the built-in ownership answer, perhaps to ownership
information anywhere in the state. It is not a validation.

The repair that went into the registration (fixing the sharpness at 4.0) addressed part A of the
in-use check, whether the answer is sharp. On the toy models it had already been shown not to
change part B, whether the answer is used: part B failed every arm C and arm M toy seed before and
after the fix. The registration then predicted that the reruns would fail, and they did. Running a
check whose failure was forecast cost little ($1.30), but the paper frames the outcome as
discipline ("stopped at its own registered stop") when it was a design known not to work.

**What would fix it.** Report that the toy separation was obtained on references that did not use
their built route, and say what the measure then reads. Describe experiment C as registered with a
known defect in its references, not as an instrument that happened to stop. Any reopening needs
references in which the built route is the *only* route (the paper names this rebuild), and needs
a demonstration that the measure falls when the built route is cut.

### M9. Many decisions that settled outcomes were made after the relevant data were seen; the paper discloses each one but nowhere counts them

**Severity: serious** (because the paper's offered contribution is "the form").

**Passage.** Abstract: "What the programme delivers is the form: three registered designs with
controls, two of which ended at their own stop rules". Discussion: "the barrier is discipline, not
resources".

**What is wrong.** Taken one by one, each post-data decision is disclosed and reasoned. Taken
together, they are a large part of how the results were reached:

- the gate bound re-registered with the readmitted values known (M2);
- ablation strength selected on pilot behavior that included the router battery (M2);
- the matched control carried forward after failing its gate, "flagged, not fatal" (M3);
- K0 (A3's first hard stop, on how noisy the null ablations are) set at 0.25 after the
  measurement was seen ("The number was set after the measurement was seen, which the ruling
  records");
- A3's closure term "not testable (localization)" resting on a ruling that reread the kill list,
  because K5 was never reached;
- the control ceiling replaced by an unregistered measurement;
- experiment C's references redefined as "hand-set" by amendment after the development runs
  showed they went flat;
- the rehearsal's entry 1 given a repair attempt after its gate failed.

A reader cannot tell from the paper which outcome-deciding numbers were fixed blind and which were
fixed with data in view.

**What would fix it.** Add a table to the Methods with one row per decision that bore on a reported
outcome: what was decided, when, by whom, what data had been seen at that point, and what the
outcome would have been under the earlier rule. This is the single most useful addition for a
paper whose claim is its discipline.

### M10. The task batteries were too small and too narrow to measure "integration"

**Severity: worth noting** (it underlies M1 and the reread in the last section).

**Passage.** "Table 1" note: "T_si: self-irrelevant integrated tasks (n = 32 items) … All test
batteries baseline at 1.000"; and the reread: "the items the re-reading counted as flexible were
familiar task shapes that need more steps".

**What is wrong.** Items were written as copies of forms the unablated model already solved, then
culled to those it passed with greedy decoding (one fixed answer per item). Every item therefore
starts at the edge of what the model can do and can only move down. Six of the seven
self-irrelevant failures were in one category, multi-step reasoning (6 of 8 items there, against
1 of 24 elsewhere). Long reasoning answers under greedy decoding are the items most easily flipped
by any disturbance. The battery measures "fragile long-chain items broke", not "binding across the
context broke", and the paper's own reread shows it cannot support the routine-against-new
comparison the revised account needs. One item is worth 0.031–0.033 of a score, and the thresholds
are three items.

**What would fix it.** For any rerun, score each item with several samples and use probabilities
rather than greedy pass/fail. Balance categories. Include items the model does not pass at baseline
so movement can go both ways. Report damage per category, with categories as the unit.

---

## Minor points

**m1.** The pre-registration's H_center clause reads `d_task(C_self) ≥ θ_task` with no subset
stated. The paper's Methods says "on both T subsets". State which was registered. Note that T_sr
passed at exactly the threshold (3 of 30).

**m2.** RT-05's "as large as" was never turned into an inequality before the data. The run read it
as "greater than or equal to", so ties fire. Say so.

**m3.** "restoration 0.206 on the registered substrate" is a difference (0.200 for the self-index
minus −0.007 for the random direction), not a restoration. Report both numbers.

**m4.** The held-out self-report baseline (0.6375) is identical to four decimals to the pilot
baseline, which was itself the mean of two judge passes. The findings call this a coincidence.
Publish the per-item held-out baseline scores so a reader can see they were not carried over. The
raw files are not committed (ARGUED; I could not check).

**m5.** The judge is described as "held-out cross-family". It is a different family from the model
under test, but the same family as the defender in the adversarial review and as the paper's
co-author. The human spot-check was done by the first author, not blind to condition. Say both.

**m6.** The paper states the long-generation repetition probe "caught a control arm doing the same
thing", but that was the rank-4 expert arm, not the rank-16 arm used in the registered comparison.
Make that clear.

**m7.** Δnll, the gate measure, is computed on a fixed neutral text and does not change between
pilot and test. Say this wherever the paper calls the test set "untouched by any pilot", because
gate decisions were not protected by the held-out set.

**m8.** In the rehearsal's entry 2, the pre-stated rule left a band (differences between 0.10 and
0.20) with no reading. The result, −0.103 with an interval of −0.184 to −0.023 that excludes zero,
fell in that band and returns "no verdict". A design that gives no reading to a clearly non-zero
difference should say why the band exists. Also, "the judge agreed with itself on 60 responses
judged twice (1.000)" measures repeatability of a near-deterministic call, not reliability. A
second judge or a human sample would measure reliability.

**m9.** Experiment C's reruns were one seed per arm, and the procedure printed "gate not decidable
on one seed". The paper should say in the table caption that the in-use check, too, is a one-seed
reading.

**m10.** The A3 table reports "corrected drop" values above 1, unclipped. That is the right choice,
but the caption should say in plain words that a value above 1 means the lesion did more than
remove ownership information (see M7, point 3).

**m11.** The paper says the persona arm's untestability is "a bounded methods problem" caused by
"dictionary coverage, not irremovability". That is a hypothesis. No experiment separated the two.

**m12.** Methods: "Bench stability: a control-arm Δnll reproduced to four decimal places". This
shows the computation is deterministic. It says nothing about the spread of task scores across
runs, which is the variance the single-pass design leaves unmeasured. Do not offer it as evidence
for the latter.

---

**Recommendation: reject.** Experiment 1's deciding comparison had no power to tell a center from a
router, its admitting gate was rewritten with the critical value in view, and its only control
failed its own gate; experiments 06 and C were each registered with a defect that made their
central question unanswerable. That leaves a candid record of instruments that did not work, which
could be a useful methods paper, but not support for the paper's claim that these designs could
make a claim lose.

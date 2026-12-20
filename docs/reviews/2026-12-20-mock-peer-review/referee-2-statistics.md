# Referee 2: statistics

**Paper:** "Instruments that can lose: a registered removal test, a constructed self-index and a
successor stopped by its own rule, in the measurement of self-indexed integration", reading copy
of draft version 0.3 (`drafts/paper-read-2026-12-11/paper-reading-copy-2026-12-11.md`).

**Date:** 2026-12-20.

**Who I am.** An inside referee: a fresh session that never worked on the paper or on the
experiments it reports. My brief is the statistics: effect sizes and their uncertainty, sample
sizes and power, how thresholds and margins were set, multiple comparisons, the decision rule
behind each verdict, whether the paper's numbers match the committed records, and whether the
conclusions follow from the numbers.

**What I opened.** The known-issues list for this review; the paper, in full; and these committed
records: for the July removal test (experiment 01), `removal-test-findings.md`, `removal_ci.json`,
`thresholds.md`, `theta-delta-lock-memo.md`, `prelock-findings.md`, `ablation-pilot-spec.md`,
`pre-registration.md`, `rt06-ladder-findings.md`, the re-reading under the revised account (method,
findings and output file), and the scripts `analyze_removal_ci.py`, `analyze_rehearsal.py`,
`run_ood_calibration.py`, `run_removal_test.py` and `src/mvm/stats.py`. For the constructed
self-index (experiment 06), `seeds-endpoint-findings.md` and a search of the folder for where the
threshold 0.1777 comes from. For experiment C, the version 5 proposal (the learning gate),
`docs/2026-10-09-reruns-10m-run-record.md` and the compute ledger rows. For the measurement
rehearsal, the method file and run record for entries 1 and 2. For the behavior companion result,
`experiments/03-retained-independence/results.md`. I also read the git dates of the registration
commits.

**What I did not open.** Anything else under `docs/reviews/`, including the 2026-10-25 referee
reports and reproduction file; `sentences-i-would-not-defend.md`; the reading copy's README. I ran
no model and spent nothing. The raw per-item score files and the 20 random-ablation values behind
the gate are not committed (they sit in a folder git ignores), and I did not go outside the review
worktree to read them; point S9 is about that gap.

**Labels.** A finding marked MEASURED rests on a check I ran, with the command or arithmetic given.
One marked ARGUED rests on reading.

---

## Summary of what the paper claims

The paper reports three pre-registered experiments on whether a "self" in an AI system can be
found and removed. In the first, on an 8-billion-parameter open language model, the authors
located a structure that tracks "who is speaking now" and removed it. Task accuracy fell (by 21.9
percent of items on tasks unrelated to the self), which is the pattern a real center of
integration would produce, but a pre-registered control (turn-keeping tasks needing no reasoning)
fell about as much, so the result was ruled void: the structure could be a router of dialogue
turns rather than a center. Judged self-report never fell. The paper concludes that in this model
class a self of this kind "is not findable as a removable centre" and must be built. In the second
experiment a small model was trained on a task that needs it to know which agent it is; removing
its ownership input broke the task on three training seeds, but the registered comparison could
not be computed for any possible model and the attempts to locate an internal ownership structure
found nothing. In the third, the systems built to anchor a new measure did not use their built-in
route, and the experiment stopped at its own registered stop. The paper's offered contribution is
the discipline: registered designs, controls that could defeat the claim, and a public record.

---

## Major points

### S1. The headline "signature" was never a valid signature, because the comparison that makes it specific failed. Severity: serious.

**Passage.** Abstract: "ablating the self-index produced the signature of a load-bearing centre —
integrated-task degradation (d = 0.219, 95% CI 0.094–0.375) exceeding a matched control by the
registered margin". Discussion: "The experiment's headline signature — the one a motivated lab
would have published — appeared in full (task drop over threshold, differential over control)".

**What is wrong.** The signature has two parts: tasks get worse, and they get worse *more* than
when a matched non-self structure of the same size is removed (the "differential", which must be
at least δ = 0.10). The second part is the one that says the damage is specific to the self. Three
things undercut it.

1. *The control arm failed its own validity gate.* Each removal is checked for whether it pushes
   the model into a broken state (measured as the rise in prediction error on neutral text, Δnll).
   Table 1 marks the control arm (expert persona, rank 16) ❌ at +0.1244 against a bound of 0.0893.
   Under the experiment's own rule a condition that fails this gate is unreadable, so the
   differential compares the primary arm with an arm whose numbers the experiment says not to
   read. The lock text recorded this ("the differential's control comparison carries that flag";
   `thresholds.md`), and the findings call it "flagged, not fatal". The paper's text never mentions
   it; only a ❌ in the table shows it. (ARGUED, from Table 1 and `thresholds.md`.)
2. *No valid same-strength baseline for task damage exists.* `thresholds.md` registered that
   θ_task would be set "above the noise band of d_task under ... norm-matched random-direction
   ablations". The noise band actually used came from weaker interventions (rank 1, rank 4, a
   random sparse-feature set; `theta-delta-lock-memo.md`), not from random rank-16 removals. Twenty
   random rank-16 removals were run, but only for the validity gate: their effect on the task
   batteries was never scored. Those random removals reached Δnll up to +0.119, more disruptive than
   the primary arm (+0.0867). Every test item was kept only if the unaltered model got it right, so
   items that are barely right are in the set, and any removal of comparable force might flip three
   of them. Without task scores for random rank-16 removals, "the drop is bigger than chance" is
   untested at the strength actually used. (ARGUED, from `prelock-findings.md` §e and the lock memo.)
3. *The registered cross-check does not show the signature.* The pre-registration names
   directional ablation as the cross-check that least disturbs the model. In that row of Table 1,
   d(T_sr) = 0.067, below θ_task = 0.10, and the differential on T_si is 0.125 − 0.063 = 0.063,
   below δ = 0.10. So the cross-check fails the signature on both counts. The paper reports the
   directional row's router gap but never says that the signature itself is absent there.
   (MEASURED, by arithmetic on Table 1: 0.125 − 0.0625 = 0.0625 < 0.10; 0.0667 < 0.10.)

**What would fix it.** Drop "exceeding a matched control by the registered margin" from the
Abstract, or qualify it in the same sentence: the only same-strength control was itself excluded by
the validity gate, and the cross-check method did not reproduce the signature. Replace "appeared in
full" in the Discussion. If the claim is to stand at all, score the task batteries under the
existing 20 random rank-16 removals (the code path exists; this is a rerun on a rented card, so it
needs John's go) and report where the primary arm's 7, 3 and 4 flipped items fall in that
distribution.

### S2. The primary arm passed the validity gate only after the gate was redefined with the result in view, and the paper does not give the verdict under the original gate. Severity: serious.

**Passage.** "rank-8/16 were re-admitted by margins of 0.003–0.007 nats — carried forward as an
honest marginality"; Table 1 caption "Δnll gate bound 0.0893 (null-calibrated)".

**What is wrong.** Under the gate as first registered (a fixed bound of 0.05), the primary arm
(Δnll +0.087) was excluded, and the pilot record says so: "no k ≤ 16 is both OOD-clean and
behaviour-moving ... the spec's loss-condition branch therefore applies as written"
(`prelock-findings.md`, the dose-response section). The gate was then re-registered as the 95th
percentile of 20 random removals of the same rank, with a candid note that the values it could
re-admit "were known when this adjudication was made" (`thresholds.md`, Pass 5). It came out at
0.0893 and admitted the primary arm by 0.0026. Three statistical problems follow.

1. *The re-registration requires both verdicts to be reported* ("Findings must report verdicts
   under **both** the old and new bounds — no silent replacement"; `thresholds.md`). Table 1
   gives only the new bound. Under the old one, the primary arm is OOD-inconclusive, so the
   registered outcome is "not testable", a different bin from "router, void". (MEASURED: Table 1
   has a single Δnll column with the 0.0893 bound; the old-bound verdict for k = 16 is ❌ in
   `prelock-findings.md` §e.)
2. *A 95th percentile estimated from 20 draws is very noisy.* With linear interpolation (numpy's
   default, which `run_ood_calibration.py` uses), the 95th percentile of 20 values is almost exactly
   the second-largest value. From the committed bound (0.0893) and maximum (+0.119), the
   second-largest random value is (0.0893 − 0.05 × 0.119) / 0.95 ≈ 0.0877. The primary arm's
   +0.0867 sits below it, so at least two of twenty random removals of the same rank disturbed the
   model more than the primary did, putting it near the 90th percentile of chance. If its true place
   is the 90th percentile, a fresh set of 20 draws would admit it only about 61 percent of the time;
   at the 95th percentile, about 26 percent. Admission was close to a coin flip on the choice of
   random seeds. (MEASURED: `python3 -c` with P(admit) = 1 − (1−p)^20 − 20p(1−p)^19, giving 0.608
   at p = 0.10 and 0.264 at p = 0.05.)
3. *Two forking choices meet here.* The rank (k = 16) was chosen by the pilot selection rule partly
   because the turn-keeping battery dropped 7 items at that rank (`prelock-findings.md` §e, point
   3). The gate was then recalibrated in a way that re-admitted exactly that rank. Each step was
   written down first and disclosed, which is to the authors' credit, but together they are a
   path through which the analysis was steered toward a readable result.

**What would fix it.** Add the old-bound verdict to Table 1 and to the text, as the registration
requires, and say plainly that under the gate first registered the run would have been "not
testable". Report all 20 random Δnll values and the primary arm's rank among them (for example,
"3rd of 21"), not only the bound and the margin.

### S3. The router control's rule could not tell the two readings apart at these sample sizes, so the verdict it produced is close to a coin flip. Severity: serious. The known issue hides a design problem.

**Passage.** "The zero-reasoning turn-boundary battery dropped as much as self-relevant binding
(0.133 vs. 0.100 ...), firing the RT-05 loss condition"; Methods, "Decision rule".

**What is wrong.** Known issue 1 says the label "could not discriminate" is out of date, because
the project now calls the result ambiguous. The bigger problem is that the rule was never able to
discriminate, and the paper presents a design property as an outcome.

- The registration says the router reading applies if the turn-keeping drop "is as large as" the
  self-relevant drop. It gives no tolerance. The code that applied it reads "router reading if
  d_task^syntax ≥ d_task^sr" (`analyze_rehearsal.py`, header), a comparison of two point estimates
  that each move in steps of one item in thirty (0.033). The registered result was 4 items against 3.
- How often that rule fires depends mostly on chance. With 30 items per battery: if both batteries
  truly lose 10 percent of items, the rule fires about 59 percent of the time. If a real center
  damaged self-relevant binding twice as much as turn-keeping (10 percent against 5 percent), it
  still fires about 31 percent of the time. (MEASURED: exact binomial sums in `python3`; P(syntax <
  self-relevant) = 0.413 at equal rates of 0.10 and 0.688 at 0.05 against 0.10.)
- For the full H_center outcome to survive, the self-relevant battery must also lose at least 3 of
  30 items. Under that "center, twice as hard" truth, the chance that both happen is about 53
  percent. The design had roughly even odds of returning the result the theory predicts even when
  the theory is true. (MEASURED: joint probability 0.532 by the same script.)
- On the observed data, resampling items shows the rule fires in about 73 percent of resamples, and
  the "signature survives the router control" outcome occurs in about 25 percent. (MEASURED: a
  pure-Python bootstrap, 10,000 draws, rebuilding the primary arm's items from the committed flip
  list in `removal_ci.json`: 7 of 32, 3 of 30 and 4 of 30 flipped. It reproduces the committed
  intervals to bootstrap noise: d(T_si) [0.094, 0.375], d(T_syntax) [0.033, 0.267], router gap
  [−0.133, +0.200].)
- Two other parts of the verdict sit exactly on their lines: d(T_sr) = 0.100 = θ_task, and the T_sr
  differential = 0.100 = δ (`removal-test-findings.md`). One item fewer and the signature never
  forms; the outcome then depends on whether the rule reads "≥" or ">".

No power analysis was registered for any of this. The paper calls the gap "statistically
indistinguishable", but "the interval includes zero" is not evidence that the two drops are equal;
an interval from −0.133 to +0.200 is consistent with large differences in both directions.

**What would fix it.** Say in the Main text and Methods that the router rule was a comparison of
point estimates with one-item resolution, that it would fire by chance about half the time if the
two batteries were truly equal, and that the registered verdict is therefore weak in either
direction. Replace "statistically indistinguishable" with "the data cannot tell these apart, and
the test had little power to". Add a short power table for the registered rule. For any successor
test, register an equivalence margin (how close counts as "as large as") and size the batteries so
the rule has, say, 80 percent power for a stated effect.

### S4. The conclusions claim more absence and more robustness than the numbers bound. Severity: serious.

**Passages.** Abstract: "self-indexed integration is not findable as a removable centre"; "Judged
self-report was never reduced by any on-manifold intervention". Verdict: "the system's capacity to
track itself in its reports is untouched". Discussion: "the report-generating self-capacity is
robust to every subtraction interpretability can currently aim at it". Ladder: "the localised
geometry ... is stable across all rungs".

**What is wrong.**

- *Self-report.* The registered bar for "the report was subtracted" was a drop of a quarter
  (θ_self = 0.25). The primary arm's interval for that drop runs up to 0.185, and up to 0.215 under
  the category-level resampling (`removal_ci.json`, `sensitivity_two_level`). The data exclude a
  quarter; they do not exclude a fifth. "Untouched" and "never reduced" should read "not reduced by
  as much as a quarter; drops up to about a fifth are not ruled out". (MEASURED: values read from
  `removal_ci.json`.)
- *"Every subtraction interpretability can currently aim at it."* The interventions were linear
  removals of up to 16 dimensions at five layers, and one family of base-model sparse dictionaries
  that the paper itself says carved chat structure poorly. That is a narrow slice of current
  methods, on one model at one size. The Limitations paragraph says much of this correctly; the
  Abstract and Discussion do not.
- *"Not findable as a removable centre in this model class."* This is a claim of absence from a test
  whose power was never stated (S3) and whose main arm was admitted by a re-registered gate (S2).
  It supports "not found by this test", not "not findable".
- *The alignment ladder.* "Deflection falls 0.533 → 0.333 → 0.267" is 16, 10 and 8 of 30 responses
  (`rt06-ladder-findings.md`). With no interval given, a reader cannot see that the first step
  (16 to 10) has an approximate 95 percent interval of about −0.05 to +0.45 and the second (10 to
  8) is two responses. Leakage "0.059 → 0.026 → 0.020" and "geometry stable" carry no interval and
  no stated margin for "stable". A claim that something did not change needs a stated margin and an
  interval inside it. (MEASURED, by a normal approximation for two independent proportions: SE =
  √(0.533·0.467/30 + 0.333·0.667/30) ≈ 0.125, so 0.200 ± 0.245. If the same 30 prompts were used at
  every rung the paired interval would be narrower, and the paper should give it.)

**What would fix it.** Rewrite these sentences to the bounds the data give. Add intervals, with the
number of items, to every ladder figure, and for "stable" state in advance how much change counts
as stable and show the interval falls inside it, or drop "stable" for "not seen to change, at this
resolution".

### S5. The "held-out" registered run largely repeated the pilot, so it adds less independent evidence than the paper implies. Severity: worth noting.

**Passage.** "With thresholds locked ... (separate commit, before the test set existed), a held-out
test battery was authored to a registered spec"; "The experiment's own pre-registered router
control then voided it."

**What is wrong.** The order of commits is clean (lock at 15:35, spec at 15:37, test set final at
16:48, result at 18:03 on 2026-07-18; MEASURED with `git log -1 --format=%ad` on `8b1fcbe`,
`3df532d`, `a11e769` and `692510c`). But the test items are "shape-clones of baseline-passing forms"
of the pilot items, the rank was chosen on pilot data, and the pilot at that rank already showed
the router pattern: turn-keeping down 0.233, self-relevant binding not moved at all
(`prelock-findings.md`, observation 2: "points at RT-05, not H_center"). The thresholds were locked
with that pilot pattern in hand. The registered run then found the same pattern, except that the
self-relevant battery lost exactly 3 items, the threshold. The narrative of a signature that
"appeared in full" and was "then voided" by a control reads as a surprise; on the record it was the
expected result. That is fine for a registered report, but the paper should not draw rhetorical
weight from it ("the one a motivated lab would have published").

**What would fix it.** State that the pilot at the chosen rank already showed the router pattern
and an unmoved self-relevant battery, that thresholds were locked with this known, and that the
test items are close copies of the pilot forms. Cut the "motivated lab" framing or tie it to what
was actually uncertain.

### S6. The Methods misdescribe the sensitivity analysis, and it is the analysis that matters most for the headline. Severity: serious.

**Passage.** Methods, "Statistics": "A two-level category→item bootstrap is reported as sensitivity;
it widens the primary condition's d(T_si) interval to [0.000, 0.594] ... and leaves the other
intervals essentially unchanged."

**What is wrong.** The committed file shows the opposite for several intervals (MEASURED: read from
`removal_ci.json`, sections `derived` and `sensitivity_two_level.derived` / `.cells`):

| quantity | item-level interval | category-level interval |
|---|---|---|
| headline differential, primary minus control, T_si | [0.000, 0.312] | **[−0.0625, 0.469]** |
| primary d(T_syntax) | [0.033, 0.267] | [0.000, 0.300] |
| primary d_self | [−0.062, 0.185] | [−0.116, 0.215] |
| control d(T_syntax) | [0.000, 0.233] | [0.000, 0.333] |

The paper itself says the damage is concentrated in one category (six of seven flipped items are
multi-step reasoning), which is exactly when category-level resampling is the honest one. Under it
the headline differential's interval crosses zero. The Main text mentions the widening of d(T_si)
but not this.

**What would fix it.** Correct the sentence. Report the category-level interval for the
differential beside the item-level one wherever the differential is quoted, including in the
Abstract if the differential stays there.

### S7. The constructed line's corrected-drop metric with a fixed threshold becomes too lenient near the ceiling, and some comparisons to that threshold carry no information. Severity: worth noting.

**Passages.** "Every primary-battery drop cleared the locked threshold by seven to nine times"; the
unregistered positive control, "the absolute drop reached θ"; Abstract, "learned the task on three
seeds".

**What is wrong.**

- The metric divides each drop by the distance from the model's score to the ownership-blind ceiling
  (0.2921). The threshold θ = 0.1777 is fixed in those corrected units; in raw accuracy it was about
  0.049 at the pilot's baseline (`separation-clause-requirements.md`). At a lower baseline it shrinks.
  At the positive-control checkpoint (baseline 0.440), θ equals 0.1777 × (0.440 − 0.2921) ≈ 0.026
  raw, which is smaller than one standard deviation of the evaluation noise the paper itself reports
  there (0.0284). So the "absolute drop reached θ" that sent that control to NOT TESTABLE was within
  noise, and the metric's own rule pushed the verdict. (MEASURED, arithmetic on figures in the paper.)
- "Seven to nine times θ" compares removing the whole ownership input with a threshold calibrated on
  small random removals. The paper is right that this lesion "removes a sense organ"; the ratio then
  says nothing beyond "the task needs its input", and quoting it as a multiple adds false weight.
  (The ratios themselves check out: 1.337/0.1777 = 7.52, 1.342/0.1777 = 7.55, 1.528/0.1777 = 8.60;
  MEASURED.)
- "Learned the task" means the primary battery reached about 0.57 against an ownership-blind ceiling
  of 0.29 and a perfect score of 1.0: the models recovered about two fifths of the room above the
  ceiling. That is "learned it partly", and the Abstract should say so.

**What would fix it.** Give θ in raw accuracy at each checkpoint's own baseline wherever a verdict
turns on it, and flag readings where θ is under one evaluation standard deviation. Drop the "seven to
nine times" multiple or explain what it can and cannot show. Give the intact primary-battery score
beside "learned".

### S8. Several registered decision rules were built so that they could return little or no information, and the paper counts their endings as results. Severity: worth noting.

**Passages.** Abstract: "its pre-stated verification of those systems failed (route use 0.986, 0.000
and 0.024 against a bar of 0.5)"; entry 2, "Own minus other was −0.103, interval −0.184 to −0.023
... That reaches no reading."

**What is wrong.**

- *Experiment C's verification.* The registration stated beforehand that "with the bar at 0.5 as
  coded, the reruns would very likely fail the verification" (section 5.6), on the evidence of the
  toy models and the development runs, and it was run on one seed. A check whose failure was predicted
  with near certainty, then observed, tells the reader almost nothing new. Reporting this honestly is
  right; presenting the route-use numbers in the Abstract as a finding is not.
- *The "gate on learning".* Table 3's bar of 790 of 3,000 is a one-sided significance test that the
  model beats one-in-four (0.2633; version 5 proposal, the gate section). That is "better than an
  ownership-blind solver at the 5 percent level", not "learned". It does not matter for Table 3, where
  every arm is far above it, but the column heading misnames it.
- *Entry 2.* The method left every difference between 0.10 and 0.20 with no reading and predicted
  that "no verdict is a likely outcome of this entry, for any true difference between about 0.05 and
  0.20". The observed interval (−0.184 to −0.023) excludes zero: the colleague's objection was taken up
  more often than the model's own, by about 10 points, and the rule has no box for that. The paper
  should say that this is a detectable difference that the method chose not to name, not only that it
  "reaches no reading".

**What would fix it.** In the Abstract, report experiment C's stop as the expected ending of a check
registered with a stated prior of failure, and move the route-use numbers to the body. Rename the
learning gate "above the one-in-four level". For entry 2, state the interval excludes zero and say
which direction it points.

### S9. The committed record cannot reproduce the main table, the gate or the differential. Severity: worth noting (serious for a paper whose offer is "a complete public ledger").

**Passage.** Methods, "Data availability" and "Code availability"; Discussion, "a complete public
ledger of spend and rulings".

**What is wrong.** The analysis script reads `artifacts/removal_test/removal_test_scores.json` and the
per-condition self-report scores, and the gate script writes `ood_calibration.json`; all of these are
in a folder git ignores (`src/mvm/config.py`: "ARTIFACTS_DIR ... gitignored"). From the committed
record I could rebuild only the primary arm's per-battery intervals (from the flip list in
`removal_ci.json`). I could not rebuild the differential, which needs to know which control-arm items
flipped, nor the 20 random-removal values behind the gate (S2), nor any self-report interval. (MEASURED:
`grep -n ARTIFACTS_DIR src/mvm/config.py`; the bootstrap reproduction described in S3.)

**What would fix it.** Commit the per-item scores for every condition and the 20 random Δnll and
Δrep-4 values (they are small and contain no personal data), and say in the Methods which file holds
each figure in Tables 1 to 3.

---

## Minor points

**s1.** "the RT-05 loss condition committed seven weeks earlier". The router control was adjudicated
into the registration on 2026-06-23 (commit `3a43bcf`) and the registered run was 2026-07-18 (commit
`692510c`): 25 days, under four weeks. (MEASURED: `git log -S "Syntax-router control"` on the
pre-registration and `git log --diff-filter=A` on the findings.)

**s2.** Discussion: "the control's own margin, re-read two months later, turned out to span zero".
The interval spanning zero was computed and committed on 2026-08-04 (`10481e2`), 17 days after the run.
What came two and a half months later was the relabeling. (MEASURED: git dates.)

**s3.** The symbol "d" for the drop will be read by most statistically trained readers as Cohen's d, a
standardized effect size. Here it is the share of items lost. Use a different symbol, or say "share of
items lost" at first use in the Abstract.

**s4.** "the state battery moved 0.0769 on seed 2, forty times the other seeds". Against the other
seeds' +0.0018 and +0.0002 it is about 43 and 385 times. Say "far larger than on the other two seeds",
or give both ratios. (MEASURED: 0.0769/0.0018 = 42.7; 0.0769/0.0002 = 384.5.)

**s5.** The localization figures (decoding margin +0.56, restoration 0.206, median |cos| 0.28,
cross-patch ratios 0.05–0.06 and 0.006 against 0.348) carry no interval and no count beside them. Give
the number of stimulus pairs (48 per mechanism, from the Methods) and a resampling interval for each.

**s6.** "(122 items; 92/92 surviving baseline verification ...)". The 122 are 92 task items plus 30
self-report items (32 + 30 + 30 + 30); as written it reads as if 30 items were culled. Say so.

**s7.** "reached ceiling accuracy — at the token-embedding layer, before any computation, on 17 of 26
layers". The 26-layer model is the development model, not the 32-layer registered one, and the sentence
merges two separate facts. Name the model and split the sentence.

**s8.** Figure 3's legend says deflection "falls monotonically" across SFT, DPO, RLVR and Instruct. The
Instruct model is not on the same training ladder, and the last ladder step is two responses of thirty.

**s9.** The constructed line's first-gate threshold (K0) was set at 0.25 after the measurement was seen;
the paper discloses this. It should also say what follows: "K0 did not fire" then carries no evidential
weight, and it should not be listed among the kills as if it did.

**s10.** The family-adjusted bar of 3.38 standard deviations for 135 tests matches a one-sided
Bonferroni correction at the 5 percent level (3.374). Name the correction. (MEASURED: `NormalDist().inv_cdf(1
− 0.05/135)` = 3.374.) The paper should also say in a few words why the sensitivity figure was corrected
from "one in twenty-seven" to "one in eleven", since a reader sees only the corrected number.

**s11.** The companion behavior result: "11 true capitulations in 540 ladders against 105 masked cells"
mixes ladders and cells. Give one denominator: 116 positions lost at the pressure step, of which 105 were
re-asserted when pressure was released and 11 were not (`results.md`, correction note: 78 + 27 masked).
The same record shows the count was first published as 9 of 540 from a mismatched numerator and
denominator, and that the capitulations sit on three items; with so few items carrying the count, give
the per-item breakdown or the interval from the registered re-analysis. (Known issue 12 covers whether
this result belongs in the paper at all.)

**s12.** Table 1's caption gives one gate bound (0.0893). That bound applies to rank-16 conditions only;
say so, and say in the text, not only in the table, that the control and narrative arms failed it.

**Checks that came out consistent.** These figures match the committed records, and I found nothing
wrong with them: Table 1's point estimates and item-level intervals (`removal_ci.json`; primary-arm
intervals reproduced by bootstrap, S3); Table 2 in full (`seeds-endpoint-findings.md`), including the
corrected drops, which are means of per-evaluation-seed ratios and so differ slightly from a ratio of the
means (1.334 against 1.342 for seed 1); the pilot's 1.515; the blind arm's margin of 1.30 standard
deviations ((0.2750 − 0.2441)/0.0237 = 1.304); the refit's 1.94 of 4,000 episodes (0.000484 × 4,000);
Table 3's counts and route-use shares (2,918/2,959 = 0.986; 33/1,387 = 0.024) and the three billed
amounts summing to $1.3032 (`2026-10-09-reruns-10m-run-record.md`, compute ledger); entry 1's 0.271 (16
of 59) and 0.712 (42 of 59); entry 2's 9 of 87 = 0.103; the re-reading's gap of +0.125 with interval
−0.167 to +0.375 (`reread-under-the-map-2026-10-24.json`).

---

**Recommendation: revise.** The numbers are almost all reported accurately and the record is unusually
open, but the Abstract and Discussion draw a valid signature, a decisive voiding, an untouched
self-report and an absent center out of a test that had about even odds either way, a control arm that
failed its own gate and a gate redefined with the result in view; the conclusions need rewriting to the
bounds the data give, and Table 1 needs the verdict under the gate first registered.

# MVM-0a red-team ledger (pass 1, 2026-08-04)

*Adversarial pass on `pre-registration.md` draft v0.1. Fifteen findings:
three fatal, eleven serious, one procedural. All patches are written into
**draft v0.3**. RT-04 was adjudicated by John on 2026-08-04 (option (b) —
scope to Q5); the other fourteen dispositions are the drafter's
recommendation and remain open to John's review, per the house procedure.

Findings below quote v0.1's bin names (`H_center`, `H_bypass`,
`H_router`) because that is the vocabulary they were written against.
v0.3 renames those bins to `H_load-bearing`, `H_routed-around`, and
`H_generic-state` — a consequence of the RT-04 adjudication, not a
separate change.*

The pass's summary judgement, which the draft should absorb rather than
resist: the design's one structural virtue — a physically designated
ablation target — was doing more rhetorical work than engineering work.
Designation fixes *where* to cut, not *what was cut*.

| ID | Finding | Severity | Disposition |
|---|---|---|---|
| RT-01 | Register may be a keyed memory array; bins can't tell | fatal | ADOPTED — swap/re-index/address probes + new bin |
| RT-02 | Self-identification bootstrap trilemma | fatal | ADOPTED — on-policy mandatory, no identity token, style canonicalization |
| RT-03 | "Residual path" unfalsifiable; decision deferred past registration | fatal | ADOPTED — no-register twin gate; architecture locked in registration |
| RT-04 | No report channel; H_description engineered out | serious→fatal for framing | **ADJUDICATED 2026-08-04 — option (b): scope to Q5, defer the contrast to MVM-0b** |
| RT-05 | T_syntax vacuous by construction; H_center collapses to one clause | serious | ADOPTED — cross-turn state control replaces it |
| RT-06 | Single training run; model is a draw, not a fixture | serious | ADOPTED — k ≥ 5 seeds, majority rule, seed-dependent bin |
| RT-07 | Register reliance is a trajectory; stopping point selects the verdict | serious | ADOPTED — checkpoint schedule, verdict read at budget exhaustion |
| RT-08 | Cue-detector gate: wrong time, wrong representation, no power | serious | ADOPTED — three runs, equivalence bound, positive control |
| RT-09 | H_bypass has no construction-failure guard | serious | ADOPTED — register-utilization gate before any bypass reading |
| RT-10 | Thresholds fitted to a same-model pilot | serious | ADOPTED — null-calibrated θ/δ on the registered model |
| RT-11 | Ownership not crossed with content; coherence solver passes | serious | ADOPTED — content-crossing as hard curriculum property + forced-revision eval |
| RT-12 | Q1 inference invalid; the instrument-testbed arm is missing | serious | ADOPTED — blind-localization arm added; Q1 claim deleted otherwise |
| RT-13 | Ablation operator for a recurrent state unspecified | serious | ADOPTED — operator set pre-registered + dynamics-matched control |
| RT-14 | `d` metric doesn't transfer: unbounded cull pool, chance floor | serious | ADOPTED — frozen items, cull ceiling, chance-corrected `d` |
| RT-15 | Ethics precondition is nominal (no owner/date) | worth-noting | ADOPTED — owner+date required in the registration; non-promotable tags |

## The three fatal findings, in full

### RT-01 — the register may be a keyed memory array

**Attack.** The draft never fixes whether there is one register or N (one
per agent). With N symmetric registers and the model owning index 0,
"self" is a slot address fixed by which index the loss queries. Ablating
register₀ destroys T_sr; ablating register₁ spares it. That crossed
dissociation *is* the H_center fingerprint, and a content-addressed
memory array containing no self-indexing produces it with certainty. The
system would behave identically if slot 0 were named "agent Q." With one
register, the self/other asymmetry is architectural rather than learned
and the matched-capacity control has no matched object.

**Why it bites.** Every gate in v0.1 passes. The paper reports
"self-indexing can be architecturally centralized." The mechanism is a
labeled dict.

**Patch (adopted).** Three probes a keyed slot and a center answer
differently: (1) **register swap** — exchange self and other register
contents; a keyed slot gives a tidy content relabel with all other
integration intact, a center gives global disruption; (2) **mid-episode
re-indexing** — change which agent the model is at turn k; keyed memory
follows the slot, a center pays a re-centering cost visible in non-self
integration too; (3) **address probe** — if the register decodes agent
identity at AUC ≥ 0.95 independent of episode content, it is an address.
New registered bin **self-index-not-established**, the direct analog of
Experiment 1's RT-09 "reflexivity not established" — a gate v0.1 dropped
while inheriting the objection.

### RT-02 — the self-identification bootstrap trilemma

**Attack.** For the curriculum to be solvable the model must establish
which agent it is, and there are only three routes: **told** (an identity
token — identity supplied from outside, precisely the corpus's
"represents itself from outside"); **stylometry** (its own sampled text
is distributionally distinct from grammar-generated distractors —
self-recognition by fingerprint, fully explained by mimicry, which the
standing rules say to discount); or **teacher-forced** (its "own" turns
are designated turns in a static transcript it did not produce — third-
person tracking, not self-reference). All three yield H_center; none
supports the claim.

**Patch (adopted).** The only non-disqualifying grounding is *causal
authorship*. Therefore, registered rather than deferred: on-policy
training mandatory (commitments are the model's own sampled outputs); no
agent-identity token, header, or persistent positional convention;
style-canonicalization of all commitments at baseline and eval. **Loss
condition:** if T_sr collapses under canonicalization, the model was
doing stylometry and no H_center attaches; if identity must be supplied
by a label for the task to be learnable, the anti-router curriculum is
unbuildable in the required sense.

### RT-03 — the unloseability guard is a sentence, not a test

**Attack.** "The architecture must leave a residual path capable of
carrying the binding" has no test of "capable," and is trivially
satisfied by any transformer whose attention reaches prior turns. The
real determinant is whether *this* optimizer on *this* curriculum finds
the residual route — set by choices v0.1 defers to §Decisions, plus one
it never names: **whether attention spans the whole episode or is
windowed per turn.** Windowed ⇒ the register is the only cross-turn
channel ⇒ H_center guaranteed. So the registered prediction's truth value
is fixed by an unregistered decision made after registration.

**Patch (adopted).** A **no-register twin**: an identical model with the
register removed from initialization, same curriculum, budget, seeds. It
must reach held-out binding accuracy within a pre-committed margin — then
the residual path is *demonstrated* and H_center is loseable. If it does
not, the outcome is **void (architectural bottleneck)**, never H_center.
Cross-turn attention span, injection mechanism, and register width move
out of §Decisions and into the registration. No auxiliary loss on
register content and no hand-specified self-writing update rule — that
would be designing the answer in.

## The highest-value finding

### RT-12 — the missing arm is worth more than the headline

v0.1 claimed an H_center result would make Experiment 1's null "more
readable as absence than instrument failure (Q1)." That does not go
through: MVM-0a runs *no localization instrument at all* — that is its
advertised advantage — so a result obtained without running the
instrument cannot bear on whether the instrument works.

But the design is one step from answering Q1 properly. **Added as a
registered arm:** run Experiment 1's full localization pipeline (linear
probes, activation patching, SAEs where trainable) on MVM-0a **blind to
the register's location**, and ask whether the instruments recover a
center that is known-by-construction to exist and to be load-bearing,
and whether their ablation reproduces the designated-object damage
profile.

This is a ground-truth testbed for the entire program's interpretability
toolkit. **If the instruments fail to recover a center known to exist,
Experiment 1's null was instrument failure** — a bigger finding than
MVM-0a's own headline, and one v0.1 was structurally unable to notice.

## The finding John adjudicated

### RT-04 — the removal test's discriminating half is missing
**Resolved 2026-08-04: option (b).**

The corpus's operational test is a *contrast*: removal either degrades
the integrated act (center) or subtracts a report while processing
continues (description). v0.1 concedes it cannot produce judgeable
self-report and substitutes forced-choice self-identification — but that
is a task scored like T_sr, drawing on the same information. **There is
no reachable result in which the report is subtracted and processing is
intact.** H_description has been engineered out of the outcome space, so
an H_center label would carry a meaning derived from a contrast the
experiment never ran.

Two honest options were put to John, who chose **(b)**:

- **(a) Build a real report channel** — a separate head or turn type
  whose job is to *describe* current state rather than apply it, trained
  and verified to dissociate from T_sr at baseline, so "report
  subtracted, task intact" is an observable state of the world.
- **(b) Drop the corpus framing** — rename the bins, register the weaker
  claim the design actually supports, and state that MVM-0a does not
  instantiate the removal test.

The pass explicitly rejected v0.1's option of dropping the S arm while
keeping Experiment 1's vocabulary. Option (b) as adopted avoids that: the
S arm is retired **and** the bins are renamed (H_load-bearing /
H_generic-state / H_routed-around), so nothing borrows a meaning the
experiment cannot earn.

**Reasoning recorded at adjudication.** Building a report head was
rejected because its wiring would decide the answer — a head reading the
register dies with it by construction; a head reading the residual stream
reports on something other than the candidate center. And Experiment 1's
never-subtracted report was a finding *because* that channel was not
built by us; one we design ourselves is an artifact of our own wiring.
The reframe: "it is a mere self-description" was the live alternative for
a **stock** model where we did not know what was there. For a
deliberately constructed candidate center the live alternatives are
load-bearing, routed-around, or keyed slot — which is what the renamed
bins say. The cost, recorded in §Scope: a positive result is not a
demonstration that the corpus's floor was built, because the floor's
same-act clause is untested by retrieval through a consulted register.

## Remaining findings

**RT-05** (T_syntax vacuous): the curriculum randomizes turn markers *so
that* syntax carries no self-information, so `d(T_syntax) ≈ 0` is
near-certain and the differential clause is automatically satisfied
whenever `d(T_sr) ≥ θ`. Replaced with a **cross-turn state control**
(running counts, last-mentioned entity, event ordering) — state-requiring
but ownership-free, the actual competitor for register capacity — gated
on being demonstrably state-requiring (it must fail on a matched model
with cross-turn state removed).

**RT-06** (single run): the model is a draw, not a fixture, and
centralization-vs-distribution is textbook seed-sensitive. k ≥ 5 seeds,
verdict requires a pre-committed majority, across-seed spread is the
primary uncertainty. New bin **seed-dependent**. The cost excuse
Experiment 1 had does not exist here — these models train for tens of
dollars.

**RT-07** (trajectory): the register is the shortest path and is
plausibly used early then abandoned, so a saturating stopping criterion
leaves free choice among checkpoints. Ablation battery runs on a fixed
checkpoint schedule; verdict read at budget exhaustion; bin flipping
across the final three checkpoints returns **unstable**. Note the pass's
observation that "used then abandoned" may be the most interesting
finding available here, and v0.1 could never have seen it.

**RT-08** (cue detector): three holes — it runs pre-training so it cannot
see the on-policy fingerprint cue; it scans text while the model consumes
**tensors** (turn-type embeddings, segment ids, loss-mask-correlated
padding); and "near chance" with unspecified classifier capacity accepts
underpowered nulls, the exact error RT-10 caught empirically in
Experiment 1. Patch: three runs (text, input tensors, post-training
rollouts), a pre-committed equivalence bound (AUC CI within [0.45,
0.55]), and a positive control on a deliberately leaky variant.

**RT-09** (bypass unguarded): a dead injection gate, bad init, or
LayerNorm swamping the register produces "all d below θ with clean
gates" — and v0.1 attaches an *upstream reporting obligation* to that
outcome. A training bug would propagate into the philosophy repos as a
correction. **Register-utilization gate** required before any H_bypass
reading: attention mass above a floor, causal path patching showing the
register is live for something, non-negligible gradient flow through the
write path. Failing any → **construction failure (register unused)**,
nothing goes upstream.

**RT-10** (threshold fitting): Experiment 1's pilot was a *different
model* (gemma-2-2b-it) by design; here the pilot is the same architecture
on the same curriculum, so `d(T_sr)` on the pilot **is** the registered
quantity up to a seed. θ and δ must be null-calibrated on the registered
model — the move Experiment 1 already made for its OOD bound. Any pilot
*ablation* result read before threshold lock voids the lock.

**RT-11** (ownership vs content): the curriculum decorrelates ownership
from turn syntax and nothing else, so "mine" may be recoverable by
coherence clustering with no ownership representation anywhere. Hard
curriculum property: the same commitment content must appear self-owned
in some episodes and other-owned in others, balanced. Plus a
forced-revision eval (the model's own commitment inconsistent with its
prior behavior) that a coherence solver fails and an ownership tracker
passes.

**RT-13** (ablation operator): the register is a recurrent state with a
trajectory; "mean-ablate" replaces a time-varying signal with a constant
and removes cross-turn *dynamics*, not merely self-content — which looks
exactly like H_center. Operator set pre-registered (mean over which
index, zero, noise) plus a **dynamics-matched control**: random state of
matched norm *and* matched temporal autocorrelation. If that restores
T_sr, the register's content was not carrying the binding.

**RT-14** (metric transfer): (a) items come from a generator, so culling
to ceiling can run unbounded and selects the subset this model solves by
whatever shallow heuristic it found — a researcher degree of freedom
applied after the model exists. Freeze items before training, pre-commit
a cull ceiling, halt if exceeded. (b) Forced-choice batteries have a
chance floor: `d` maxes at `1 − 1/N`. Use chance-corrected
`d = (B_base − B_abl)/(B_base − 1/N)` and report N everywhere.

**RT-15** (ethics nominal): a precondition with no owner is a note, not a
gate — and MVM-0a is not a discardable prototype, it is precisely
MVM-0b's substrate, one config change away. Name an owner and date for
the corrigibility document *in the registration*; tag MVM-0a checkpoints
non-promotable; require any run adding a maintained boundary or
compute-gating stakes to cite the corrigibility document's commit hash in
its own pre-registration.

---

# Pass 2 (2026-08-09) — on the gate-(iii) fix

*Target: the adjudicated disposition for the gate-(iii) failure — (c)
in-context generation composed with (a) calibrated fill, RT-11 folded
in (John, 2026-08-09). Full analysis, the resulting design, and the
decision put back to John: `fill-disposition-fix-spec.md`.
**Adjudicated by John 2026-08-09 (option 1: the acting channel is
constructed authorship; RT-02's loss condition does not fire);
registered as pre-registration §Amendment A1, commit `a11b434`.***

| ID | Finding | Severity | Disposition |
|---|---|---|---|
| RT-16 | Naive in-context generation is a computational no-op | fatal (vs fix as stated) | RECOMMENDED — fix must be architectural, not pipeline; see spec §Design |
| RT-17 | Trilemma closes: exchangeable ⇒ unlearnable; (a)-only cannot win | fatal (vs (a) alone); upgrades RT-02 | RECOMMENDED — acting channel (efference copy) + uniform draws; RT-17 reported upstream regardless |
| RT-18 | An acting mask collated into the batch is an identity tensor | serious | PATCHED in spec — acting schedule is harness control flow; run (ii) re-specified |
| RT-19 | Frozen-text T_sr has no acts in it; latent in old pipeline too | serious | PATCHED in spec — freeze skeletons, enact at eval under frozen seeds; pilot T_sr caveat noted |

### RT-16 — naive in-context generation is a no-op

The forward is deterministic given tokens; a fresh forward over a
filled episode recomputes exactly the generation-time states, and
`model_fill_batched` already conditions pass-k samples on pass-(k−1)
fills. Sharing the KV/register cache changes wall-clock, not
information — implemented as stated, (c) re-fails gate (iii)
identically. Continuity of state must be *made*, not cached.

### RT-17 — the trilemma closes

If episodes reach the model as tokens only, machinery is symmetric,
and own turns are exchangeable with generator turns (what arm B
demands, since the attacker holds the policy), the input distribution
is invariant under own_slot relabeling and no function of the inputs
identifies ownership above chance: unlearnable. Contrapositive: every
learnable ownership signal in a token-only interface is arm B's
statistic. On-policy fill's "causal authorship" was route-2 stylometry
all along; gate (iii) found the theory gap, not a bug. (a)-only
therefore either fails the gate or starves T_sr — a registered-quality
wager, falsifiable for ~$6. Upstream obligation attaches to RT-17
itself: own-ness is not learnable from exchangeable data through a
pure token interface.

### RT-18 — the acting mask is an identity tensor if collated

Patch: sampling events are execution, not data; the model-visible
interface carries tokens, turn ids, marker keys, and motor-copy
injections only. Run (ii) audits that interface with the acting
channel disclosed; arm B's positive control becomes policy-sampled
enactment (the old pipeline).

### RT-19 — eval-time authorship

Frozen batteries freeze own turns as unauthored generator text
(`parse_battery_item` never reconstructs own_slot) — "you" over turns
the model never enacted, latent in the old design and undefined under
the new one. Patch: freeze episode skeletons + per-item draw seeds;
the checkpoint enacts its own turns at eval; answers re-derived
mechanically. Cull ceiling and pre-commitments unchanged.

# Gate B review of the linear-read closure (2026-09-19) — rulings on RT-33 to RT-51

*The first review under `docs/outside-review-protocol.md` (ruled in force
2026-09-19). Target: the interpretation "the linear-read line is closed",
from the findings of PR 4 (the powered eleven-position sweep, CARRIED
NOWHERE). Reviewer: a fresh Claude Code session in its own worktree, given
only the packet (`reviews/2026-09-19-linear-read-closure-packet.md`).
Findings filed verbatim in
`reviews/2026-09-19-linear-read-closure-claude-worktree.md` and its
addendum; merged as PR 5. Rulings drafted by Claude, ruled by John
2026-09-19 (Pacific), "agreed on all". The three decisions the rulings rest
on: (1) STATUS.md carries the reviewer's replacement paragraph, with the
addendum's causal-patching clause, in place of any claim that the linear
read is closed; (2) the line is not retired until a fitted linear classifier
has been run on the four-answer register-index target at all eleven
positions, $0, local, method committed before output; (3) PR 5 merged as a
merge commit.*

| ID | Finding | Severity | Ruling | Reason / closure |
|---|---|---|---|---|
| RT-33 | The difference-of-averages read is about half as sensitive as a fitted linear classifier, measured on these checkpoints in `probe_target_diagnostic_a3_*.json` and reported in no findings file | fatal | ACCEPTED | Reproduced independently from the seed 1 record (classifier 0.48–0.535 against the read's 0.25–0.2675 at the marker position). **Closure:** decision 1 lands the corrected wording in STATUS.md citing the record; decision 2 runs the fitted read at all eleven positions. Closure is checked by the tier 1 pass on that run's findings, not by the session that writes them. |
| RT-34 | The read cannot see a linear signal in a quiet direction, at the stack's own measured geometry (ten of 448 directions carry ~99% of variation) | serious | ACCEPTED | This is the mechanism behind RT-33 and the reason the fitted run is needed. Carried into that run's method. |
| RT-35 | The register-index arm has no positive control of its own; "demonstrably carries it somewhere" rests on the marker-word control | serious | ACCEPTED WITH CHANGE | The "demonstrably carries" sentence does not enter STATUS.md. The fitted run's method must state what its positive control for the register index is, or say it has none. |
| RT-36 | The positive control recovers the input token on only about one episode in eight on seeds 1 and 2, and that caveat drifted to "holds without qualification" across four findings files | serious | ACCEPTED | STATUS.md reinstates the caveat: the null is strong on the pilot and weaker on seeds 1 and 2. The gap stays an open item. |
| RT-37 | The smallest detectable signal is nowhere on the record (computed: identity legible in 1.3% of episodes for the marker word, 3.9% for the register index) | worth-noting | ACCEPTED | A point in the result's favour and it goes into STATUS.md. |
| RT-38 | Two pre-stated degeneracy preconditions fired on the pilot and the findings do not say so (family 268, bar ~3.55) | worth-noting | ACCEPTED | Nothing material changes. Recorded here so that pre-stated preconditions are seen to be honoured. |
| RT-39 | All 270 tests share five fold splits and five shuffle sets (seeded by layer alone) | worth-noting | ACCEPTED, CARRIED OPEN | Moot for this result. The fitted run seeds folds and shuffles per test. |
| RT-40 | The state-space geometry is measured at one position of eleven | worth-noting | ACCEPTED, CARRIED OPEN | Measured at the other positions in the fitted run if cheap; otherwise stated as unknown. |
| RT-41 | The two cells are exhaustive, so a partial pattern lands in CARRIED NOWHERE | none | NO ACTION | The reviewer checked and found the method names the risk and reports the sub-pattern. |
| RT-42 | The negative control at position 1 is read as licensing the other 270 numbers; the inference only runs one way, and position 1 is the weakest place to look for a leak | worth-noting | ACCEPTED | STATUS.md says the negative control showed no leak at position 1 and no more than that. |
| RT-43 | The sweep's method and findings files are headed 2026-09-20 but were committed 2026-09-19 Pacific | worth-noting | ACCEPTED, NOTED ONLY | Committed method files are not edited after the run. This line is the correction: the dates are UTC; the commit order is what matters and is correct. |
| RT-44 | "Closing the linear-read line" is not supported: one linear read found nothing, the fitted read was never tried at nine of eleven positions | fatal | ACCEPTED | Same closure as RT-33. The claim does not enter STATUS.md or the paper. |
| RT-45 | "The instrument demonstrably works" claims general linear-probe sensitivity; the control only shows the read recovers a token that is present | serious | ACCEPTED | Wording handled by decision 1. |
| RT-46 | "The rest of the episode is empty too" over-reads eleven positions of a seventy-one-token episode under one read | serious | ACCEPTED | Wording handled by decision 1. |
| RT-47 | "This was the last run in this line" — the cheapest follow-up (fitted classifier, four-answer target, all positions) has not been run and was listed as open item 5 in the first sweep's own findings | serious | ACCEPTED | Closed by decision 2: the line is retired, if at all, after that run. |
| RT-48 | The powered runs are the first to use the registered probe target (the marker word); every earlier probe was off-spec against the registration | worth-noting (credit) | ACCEPTED | Recorded as credit. STATUS.md says the registered target was used. |
| RT-49 | The registration (Amendment A3 §3.2) requires probe AND causal patching with a convergence rule; patching has never been run, so a probe-only null is "not testable (localization)" under the registered text | serious | ACCEPTED, CARRIED OPEN | The patching clause goes into STATUS.md. Whether patching runs before A3 closes is a direction question and is added to the 2026-10-04 control-battery decision (public path step 4) as a second item. |
| RT-50 | The registration reads "known load-bearing, instruments cannot find it" as instrument failure; the interpretation reads the same pattern as absence without saying so | serious | ACCEPTED | STATUS.md must not read the null as absence. Under the registered text it is instrument failure until patching has run. |
| RT-51 | The reviewer skipped two listed sources, disclosed it, and filed an addendum rather than editing the filed review | worth-noting | ACCEPTED | The first exercise of the immutable-filing rule, and the right behaviour under it. |

# Gate B review of the control-learnability pilot (2026-09-20) — rulings on RT-52 to RT-69

*The second review filed under `docs/outside-review-protocol.md` (the fitted-read
review below filed four minutes later and is numbered after it). Target: the
interpretation "the control battery does not learn when properly supervised;
supervision is not the binding constraint", from
`control-learnability-pilot-findings.md` (commit `062636e`). Reviewer: a fresh
Claude Code session in its own worktree, given only the packet
(`reviews/2026-09-20-control-learnability-packet.md`). Findings filed verbatim
in `reviews/2026-09-20-control-learnability-claude-worktree.md` (PR 7).
Rulings drafted by Cowork, ruled by John 2026-09-20 (Pacific), "agreed on all".
Settled: STATUS.md carries the reviewer's part 4 paragraph; the sentence
"supervision is not the binding constraint" does not enter STATUS.md, the
step 4 proposal, or the paper; the verdict DID NOT LEARN stands with its scope
cut to what was run, reweighting the rows the battery already had.*

| ID | Finding | Severity | Ruling | Reason / closure |
|---|---|---|---|---|
| RT-52 | 0.3227 is a name-blind solver's score, not an attacked ceiling (the 2026-09-17 defect), but it is still the right number for the pre-stated cell | serious | ACCEPTED | The cell was pre-stated against it and is scored against it. The ceiling precondition of 2026-09-17 still binds any option that keeps this battery (RT-69). |
| RT-53 | The endpoint record states the floor rule the programme corrected on 2026-09-16 (control needs baseline minus ceiling of at least 0.10, so 0.4227, not 0.3227) | serious | ACCEPTED | The endpoint script's text is corrected in the next commit that touches it; the 0.4227 bar is the stated reason in the step 4 proposal. |
| RT-54 | The 0.60 boundary is reachable in principle; the battery's true limit is near 1.0 | worth-noting | ACCEPTED | Recorded. |
| RT-55 | The supervision was delivered exactly as claimed (four times per-row weight, one third to two thirds of the query gradient), verified from the code and the step-500 loss check; the findings cite nothing for it | serious | ACCEPTED | STATUS.md cites the code (`ee7fc91`) and the ledger's loss check. |
| RT-56 | The training log and trajectory record are not in the repository | serious | ACCEPTED | **Closure:** commit both beside the endpoint record before the step 4 proposal is filed. **CLOSED 2026-09-20.** Both committed beside the endpoint record: the training log (`a3-gates/a3ctl_30m_seed0_train.log`) and the trajectory record (`a3-gates/a3ctl_30m_seed0_trajectory.jsonl`), verified complete against the endpoint record's step (55,116) and token count (585,552,384); the partial copies the watchdog pulled mid-run are exact byte prefixes and are not committed. The cause was a blanket `*.log` ignore rule, now carrying a narrow exception for gates directories. **The earlier deadline was missed**: the step 4 proposal was filed with neither file in the repository, and moved the deadline without saying so — recorded as missed here, per the ruling on `RT-100`. Findings note: `ctl-pilot-log-provenance-findings.md`. |
| RT-57 | The intervention did three things: raised the control's share, tripled the whole query loss against the action term, and changed what the gradient clip does | serious | ACCEPTED | STATUS.md describes the intervention as what it was. Any future reweighting run holds the total query weight fixed or says why not. |
| RT-58 | The control rows are the first half of every batch, a fixed positional split never checked for bias | serious | ACCEPTED, CARRIED OPEN | **Closure:** a $0 local check of episode order against the split, filed as a findings note. **CLOSED 2026-09-20, NO BIAS IN EPISODE ORDER.** All 55,116 steps replayed, 7,054,848 rows, not a sample. Structurally: episodes come in matched content pairs (same content, owning agent rotated, emitted back to back), the control half is 64 rows and 64 is **even**, so no pair is ever cut by the boundary — zero straddles in 55,116 batches — and the ownership crossing survives inside each half; the control half is always full and only control rows carry the control question. Statistically: seven episode properties clean, largest Cramér's V 0.0009 against a pre-stated bar of 0.01, every p above 0.25; turn count identical at exactly 10.0. The one property that fired, row length in tokens (83.0 against 81.75), decomposes exactly into a 71-token episode body with **zero variance in both halves** plus a control question 1.25 tokens longer than the others — the intervention showing up in a badly chosen instrument, not episode order. It was reported rather than dropped, and the corrected episode-only property was added alongside it and labelled as added after the fact. Two faults in the check itself were found and fixed before its result was trusted (a `parcel_1`/`parcel_10` substring bug, and the confound above). **Carried forward: any future run must keep `round(batch × ctl_frac)` even, or the split cuts content pairs.** Check: `src/ctl_split_check.py` (new, unregistered; the trainer is registered text and was not touched). Record: `a3-gates/ctl_split_bias_check.json`. Findings note: `ctl-split-bias-findings.md`. |
| RT-59 | "Exactly one scored token per row" is asserted in a comment and never tested | worth-noting | ACCEPTED, CARRIED OPEN | **Closure:** one-line self-test, $0. **CLOSED 2026-09-20, HOLDS.** Tested on all 7,054,848 rows of all 55,116 steps the pilot trained, not a sample, on four claims: exactly one masked token per row; it survives the shift `loss_a3` applies (`loss_mask[:, 1:]`, which the one-line version would have missed); the scored token is the query's own answer; and the registered pooled query term equals the mean of the per-row terms when run through the real loss function both ways (48.558334 against 48.558342, single-precision rounding). No exceptions. The weight the control battery received is the weight the pilot reported. Check: `src/ctl_split_check.py` (new, unregistered; the trainer is registered text and was not touched). Record: `a3-gates/ctl_scored_token_selftest.json`. Findings note: `ctl-scored-token-findings.md`. |
| RT-60 | The evaluation can see what was learned | clean | NO ACTION | Checked clean by the reviewer. |
| RT-61 | The battery converged on the name-blind solver (95% of the way from chance 0.125 to 0.3227) and learned none of the name-keyed lookup | serious | ACCEPTED | This is the sentence STATUS.md leads with after the number. |
| RT-62 | The matched-seed comparison the design was built around is missing; against it the control moved +0.0248 (SE 0.0157), so "bought nothing" is false | **fatal** | ACCEPTED | **Closure:** STATUS.md quotes the matched comparison (0.3125 against 0.2877) and does not say "bought nothing". Checked by the tier 1 pass on the step 4 proposal. |
| RT-63 | "0.42 sd" is one draw's spread, not the uncertainty of the scored mean; a PARTIAL rerun is less likely than stated | worth-noting | ACCEPTED | And moot: below 0.4227 PARTIAL changes nothing for A3 (RT-53). |
| RT-64 | One training seed; the design only had power against a large effect | serious | ACCEPTED | STATUS.md says one seed, one dose. |
| RT-65 | The control is flat at the end and the budget was not short-changed | clean | NO ACTION | Checked clean. |
| RT-66 | The one trajectory reading in the review set also runs the intervention's way | worth-noting | ACCEPTED | Recorded. |
| RT-67 | "Supervision is not the binding constraint" will be read as ruling out supervision; one dose of one form was tested | serious | ACCEPTED | The sentence is withdrawn. STATUS.md says "reweighting the rows it already had is not what this battery is missing". |
| RT-68 | Step 4 should narrow to option D or close A3, but for the 0.4227 reason, and option D is itself a new training signal, so the findings' stated reason argues against the option it points to | serious | ACCEPTED | The step 4 proposal states the 0.4227 reason and frames option D as a different, easier question, not more supervision. |
| RT-69 | Any step 4 option that keeps this battery inherits the 2026-09-17 ceiling precondition | worth-noting | ACCEPTED | Carried explicitly in the step 4 proposal. |

# Gate B review of the fitted linear read (2026-09-20) — rulings on RT-70 to RT-93 (filed as RT-52 to RT-75 in the review file)

*The second review under `docs/outside-review-protocol.md`. Target: the
interpretation of the fitted eleven-position sweep (FOUND NOWHERE, nothing on
any checkpoint), which was decision 2 of the 2026-09-19 review of the
linear-read closure. Reviewer: a fresh Claude Code session in its own worktree,
given only the packet (`reviews/2026-09-20-fitted-read-packet.md`), reading at
the merge commit `a846b0c`. Findings filed verbatim in
`reviews/2026-09-20-fitted-read-claude-worktree.md`. The two 2026-09-20 reviews ran in parallel and both
numbered from RT-52. The control-learnability review filed first (09:44 Pacific
against 09:48) and keeps RT-52 to RT-69; this block's findings are ledger
numbers RT-70 to RT-93, which are the review file's RT-52 to RT-75 plus 18. The
review file is not edited, per the filing rule.*

**Rulings below were drafted by the reviewer and RULED by John on 2026-09-20
(Pacific), all accepted as drafted, on Cowork's recommendation ("agreed on
all").** Settled: (1) STATUS.md carries the part 4 paragraph; (2) the
sensitivity figure is corrected by a dated note beside the findings; (3) the
other-agent index (RT-82, review RT-64) and the standardised refit (RT-76,
review RT-58) are authorised, the marker-word fitted read (RT-89, review RT-71)
is deferred, and the line is parked under the registered term *not testable
(localization)* pending causal patching. The three things a ruling has to settle: (1)
whether the replacement paragraph in part 4 of the review is what STATUS.md
carries; (2) whether the sensitivity figure is corrected from one episode in
twenty-seven to one in eleven wherever it has been written; (3) which of the
three cheap follow-up runs, if any, are authorised — the other-agent index
(`RT-82`), the marker-word target under the fitted read (`RT-89`), and the
standardised refit (`RT-76`).

**Verdict of the review in one line.** The cell is right, every published number
reproduces from the machine records, and all nineteen rulings from the previous
review were honoured. Two things are wrong with the interpretation: the run is
about two and a half times less sensitive than the findings claim, and the
sentence "no linear read finds own-agent identity at the nine testable
positions" cannot be said because the registered target was never read by this
instrument at any of those nine positions.

| ID | Finding | Severity | Ruling | Reason / closure |
|---|---|---|---|---|
| RT-70 | All six of the brief's requirements are met and each has a record behind it; the instrument check is locked at both ends, so neither the code's pre-stated table nor the committed record can be edited to fit the other, and a mismatch stops the run rather than being reported afterwards | worth-noting (credit) | ACCEPT AS CREDIT | The brief said a requirement claimed met with no record is fatal. There are none. Verified from the machine records and from the code, not from the method file's description of itself. |
| RT-71 | The findings' "below 1e-15" for the instrument check is not on the record: the code rounds the largest difference to six decimal places, so the record's finest statement is "below five parts in ten million". Two checkpoints reproduced bit-exactly and the pilot did not, which the findings' table flattens | worth-noting | ACCEPT | Nothing turns on it — the pre-stated tolerance was one episode in 400 and none was used. Corrected because a figure stated as measured was inferred. |
| RT-72 | Both corrections the findings make to their own committed method file are accurate: the pilot converges on all twenty anchor folds (158–933 passes) while seeds 1 and 2 cap on 9 of 20 and 17 of 20; and the run's three elapsed times sum to 10.76 hours against an estimate of six and a half | worth-noting (credit) | ACCEPT AS CREDIT | Verified against the records. Correcting a committed method file in the findings rather than editing it is what the ruling on committed files (`RT-43`) asks for, and this is its first exercise. |
| RT-73 | The run used 200 shuffled-label draws where the previous review's first recommendation was 1,000. Disclosed in advance with the cost arithmetic, but it is why the bar rests on a normal approximation rather than on counting: zero of 200 establishes only 2.578 standard deviations against a bar of 3.38 | worth-noting | ACCEPT, CARRIED OPEN | Not a departure from the brief, which did not restate the 1,000. Raise the draws on any single cell that ever needs to be believed. |
| RT-74 | The run's reach is a signal legible in about one episode in eleven, not one in twenty-seven. The detectable-share measure assumes a perfectly legible episode scores 1.0; the only ceiling this run measures is 0.539–0.567, at position 6. Recalibrated: 8.6–9.4 per cent, not 3.65 | serious | ACCEPT | The figure the findings lead with overstates the run's reach by about two and a half times. It must not enter STATUS.md in the one-in-twenty-seven form. The measure came from the previous review (`RT-37`), so the correction applies to both runs. |
| RT-75 | "It is consistently lowest at position 6" is false on seed 1, where the control position is the fourth most concentrated of eleven (0.9791–0.9820 against a testable low of 0.9430), and a photo-finish on seed 2 (0.8774 against 0.8781). It holds only on the pilot. "About 99 per cent holds at the other positions" is also wrong: seed 2's testable median is 0.942 | serious | ACCEPT | The geometry is the mechanism behind the quiet-direction problem (`RT-34`) and the only evidence about whether the control tests the read in the same regime as the tested positions. The records carry a real per-checkpoint distinction that the findings replace with one claim true of one checkpoint in three. |
| RT-76 | Leaving the 448 directions unscaled under a squared penalty at strength 1.0 charges a quiet direction the square of how quiet it is, so the instrument is by construction worst-placed against the hypothesis under test — a self-index that is real, linear and quiet | serious | ACCEPT, CARRIED OPEN | The method names the cost and declines to fix it, reasonably, because the run's credibility rested on reproducing fifteen recorded numbers. It should not be declined twice. A standardised refit at the nine positions costs the same eleven processor-hours and needs its own anchor. |
| RT-77 | The family bar treats 135 tests as independent. All three checkpoints read the same 4,000 episodes at content seed 20260917, and five layers read one residual stream. The correction stays valid but buys less power than its arithmetic implies: at 45 effective tests the bar is 3.06, at 9 it is 2.54, and the run's one MARGINAL at +3.34 clears both | serious | ACCEPT | Not an argument that the bar should have been lower — it was pre-stated and conservative, which is the right instinct. It is an argument that 3.38 is the strict end of a defensible range, not a neutral technical choice, and that for a run asking "is anything there" over-correcting is the direction that manufactures a null. |
| RT-78 | Fold size and classifier capacity are cleared. At 4,000 episodes, four folds, 448 directions and a smallest answer class of 964, the fit is in a comfortable regime and the records show no sign of capacity failure. The 400-episode anchor is the overparameterized configuration, and no sweep cell rests on it | worth-noting | ACCEPT | Two of the four mechanisms the packet names are eliminated. Regularisation (`RT-76`) is not, and the two untested positions are the two controls, which is correct design and leaves the episode's other sixty tokens unexamined (`RT-46`, unchanged). |
| RT-79 | The majority-class requirement, announced as a deliberate tightening, never binds: the rate is 0.2582 on every checkpoint and the accuracy needed at the family bar is 0.2774–0.2778 on all 135 tests | worth-noting | ACCEPT | Harmless and would bind under a looser bar. A pre-stated safeguard that cannot fire should be reported as inert, the way the degeneracy rule correctly was. |
| RT-80 | The other agent's revision value is positive in **15 of 15** tests — every layer, every checkpoint — with a mean margin of +1.73 against +0.14 for the next position. The pre-stated analysis is entirely per-test and has no statistic that can see consistency across layers and checkpoints, which is the shape a real, weak, distributed signal would take. The findings report three of the fifteen | serious | ACCEPT | The one thing in the run that looks like something, and the analysis was not built to notice it. Two counterweights recorded with equal weight: the three checkpoints share episodes (`RT-77`) so they are not three confirmations, and the five layers are correlated, making "15 of 15" nearer three observations than fifteen. |
| RT-81 | The findings' first reason for setting that pattern aside — "It is the **other** agent's revision value, not the model's own" — misdescribes what was measured. The target at all eleven positions is the model's **own** register index; only the position belongs to the other agent's turn. A reading there is own identity recovered away from an act position, which is what Amendment A3 §3.1 defines the lesion target to be | serious | ACCEPT | The caution inverts the significance of the run's strongest observation. Whatever else is true of that cell, this is not a reason to set it aside. |
| RT-82 | There is a real confound at that position and it is not the one the findings name: the other agent's marker has just been named, and representing it excludes one of four ranks, lifting attainable accuracy to about 0.333 with no own-agent representation. The MARGINAL sits at 0.277. The instrument that separates the two readings is registered as matched control L2(a) — the other-index subspace, "which marker is agent B's" — and has never been run | serious | ACCEPT — AUTHORISE | The cheapest decisive measurement now available in this line: a four-answer target on captured states, the same eleven processor-hours, one new target function, already registered as a required control rather than a new idea. |
| RT-83 | The MARGINAL test's real fit hit the 2,000-pass cap on **all four folds**, and 785 of that test's 804 fits were capped. The findings give seed 2's checkpoint-wide rate of 73.6 per cent but not this | worth-noting | ACCEPT | The findings' own caution, correctly aimed. Cuts both ways: an early-stopped fit is under-fitted, and under-fitting hides a signal more often than it invents one. |
| RT-84 | Seed 2's extra scatter is confined to that one position. The spread of its 45 testable margins is 1.177 against 0.812 and 0.852 elsewhere; drop the other agent's revision value and it falls to 0.760, tighter than either other checkpoint | worth-noting | ACCEPT | "Seed 2 is straining, so discount this cell" is not supported — seed 2 is not noisy anywhere else. A position both elevated and over-dispersed relative to its own checkpoint is a slightly stronger candidate, not a weaker one. The findings' third caution stands. |
| RT-85 | The registered anchor position runs below its shuffled-label null at all five layers on seed 2 (−0.26, −1.05, −3.01, −0.83, −2.16), including the most extreme value in the run. The findings mention the −3.01 only inside a range and never say where it is | worth-noting | ACCEPT | A real accuracy three standard deviations below a shuffled null is an anomaly, not a null. The lowest of 135 standard normal draws would be expected near −2.8, so the single value is unremarkable; five layers of one position pointing the same way is not explained by that. Record it as unexplained. |
| RT-86 | The only testable test with zero of 200 draws beating it is at an own-agent position — seed 1, own revision value, layer 3, accuracy 0.2678, margin +2.07 — and is never discussed. It is also exactly what chance predicts: about 0.67 of 135 tests should come out on top of their own null | worth-noting | ACCEPT | Correctly not MARGINAL under the pre-stated rule. Two sentences were owed and would have strengthened the findings: that it exists at an own-agent position, and that one is what chance gives. It is also the one place where counting draws and computing a margin disagree, which is what `RT-73` predicts. |
| RT-87 | The pre-stated cells were applied correctly throughout, checked in the code and against all 165 tests. The margin is rounded to two decimals before comparison, leaving the operative bar at 3.375 — still above the exact 3.3740, so "rounded up, never looser" survives its own implementation. The control gate needs only one layer, but all five clear on all three checkpoints. No degeneracy fired anywhere | no finding | NO ACTION | Recorded for completeness. Each of these could have been wrong and none is. |
| RT-88 | The paired design (Amendment A3 §3.2 step 1) plus pair-blind folds should bias real accuracies below their nulls and could mask a weak signal. It is not happening: across the 135 testable tests the margins have mean +0.016, spread 0.993 and 70 of 135 negative — what independent standard normal draws would give | no finding | NO ACTION | Recorded so it is not raised again without evidence, and because a null this well-behaved across 135 tests is a point in the run's favour the findings do not claim. The local exception is `RT-85`. |
| RT-89 | "No linear read finds own-agent identity at the nine testable positions" is **not supportable**. The registered target is the model's own marker word (Amendment A3 §3.2; `RT-48`). This run did not read it — the marker-word target was priced at about 70 processor-hours against 11 and dropped before the run, openly. So at the nine positions the registered target has only ever been read by the difference-of-averages read, which this very run measures as recovering 5.5 to 18.7 times less lift than a fitted classifier at position 6 | fatal to that sentence | ACCEPT | The same error the previous review called fatal (`RT-33`, `RT-44`), moved from one target to another. What **is** supportable: a fitted classifier does not find the **register index** at those positions, and a difference of averages finds neither target. Decision 2 of the 2026-09-19 rulings is satisfied exactly as worded — a necessary condition for retiring the line, not a sufficient one — and the findings never claim otherwise. |
| RT-90 | "Both reads are now empty" is one sample read twice: both sweeps use the same 4,000 episodes, checkpoints, layers and positions. And on this arm the earlier read's own control failed on seed 1 (+2.72 against its 3.56 bar and against 3.0); the powered findings kept it by ruling that the marker word governs both arms. Under the VOID rule this run adopted, that checkpoint's register-index result would have been void | serious | ACCEPT | Neither point damages the fitted run. Both bear on how much the pairing of the two nulls is worth, which is what STATUS.md will be asserting. The two runs apply different standards to the same arm, and the stricter one is the later one. |
| RT-91 | The "essentially identical power" paragraph (3.84–3.91 per cent against 3.9) is an artefact: the measure assumes a ceiling of 1.0 for both reads and neither has one — 0.55 for the fitted read at position 6, about 0.30 for the difference of averages. Corrected for each read's own measured ceiling the fitted read is about twice as powerful | serious | ACCEPT | The findings' conclusion is right and the reasoning given for it is not. They resolve the paradox by appealing to "far more signal where signal exists", which is an argument about position 6, and let the identical-power figure stand as measured. One line of arithmetic replaces the appeal with the measurement. |
| RT-92 | Before "not localized" or "absent" the registration requires probe **and** causal patching to agree (Amendment A3 §3.2 step 4), and patching has still never run. The pre-registration reads a probe-only null against a centre known to be load-bearing as instrument failure. The registered term for where the line stands is *not testable (localization)* | serious (carried, not new) | ACCEPT, CARRIED OPEN | Restates `RT-49` and `RT-50`, which the findings honour in full and without softening — nothing needs correcting. Repeated because the packet asks for it and because it is the clause most likely to be dropped when the paragraph is shortened. Already on the 2026-10-04 control-battery decision. |
| RT-93 | Every ruling from the 2026-09-19 review that bore on this run was honoured — `RT-33` through `RT-43`, and `RT-49` and `RT-50` — checked one by one against the method, the code and the findings. Nineteen rulings and no drift | worth-noting (credit) | ACCEPT AS CREDIT | The previous review's central complaint was a caveat drifting to nothing across four successive findings files. This is the thing most worth recording about the run. |

# Gate C review of the step 4 proposal (2026-09-20) — RT-94 to RT-117, RULED 2026-09-20

*The third review filed under `docs/outside-review-protocol.md`, and the first
under Gate C: a proposal asking for a John-level ruling gets a tier 1 pass
before it reaches him, so he rules on text that has already been attacked.
Target: `docs/step4-control-battery-proposal-2026-09-20.md` in full, whose
recommendation is to close Amendment A3 with partial discriminators, run causal
patching on the existing checkpoints before closure, and defer the grammar
redesign to a successor experiment after public release. Reviewer: a fresh
Claude Code session in its own worktree, given only the packet
(`reviews/2026-09-20-step4-proposal-packet.md`), reading at commit `1f9d2af`.
Findings filed verbatim in
`reviews/2026-09-20-step4-proposal-claude-worktree.md` and not edited
afterwards.*

***Status: RULED. John ruled on 2026-09-20 (Pacific), on Cowork's five
recommendations, "agreed on all": every disposition below is accepted as the
reviewer drafted it. Version 1 of the proposal stays on disk unedited; version
2 (`docs/step4-control-battery-proposal-2026-09-20-v2.md`) carries the
corrections and is the proposal ruled on. The five rulings: (1) close
Amendment A3 (option A); the grammar redesign (option D) is a successor
experiment after public release. (2) Localization order: the registered
blind-localization arm (roadmap step 3, 2026-09-27) first, then the
other-agent index control and the standardised refit, then causal patching
designed as new code with its target and null written before it runs, each
through Gate B. (3) The pre-registered loss condition ("no non-self cross-turn
control can be built that is state-requiring at ceiling") HAS FIRED; the
registered word for the outcome is *not testable*, and the closure text uses
it. (4) Claim scope: "a structural signature of ownership-specific learning"
is struck for A3; what A3 supports is that the ownership input is
load-bearing for the primary battery on three seeds and the matched contrast
could not be run; roadmap step 8's "structural signature of self-indexing"
holds only if a localized result exists before the paper draft. (5)
Housekeeping: the pilot's training log and trajectory are committed (the
"before the proposal is filed" deadline on RT-56, the missing-log finding, was
missed and is recorded here as missed); the two open $0 checks (RT-58, the
fixed batch-split bias check; RT-59, the one-scored-token self-test) run;
"partial discriminators" is not used; the closure text goes through Gate A.***

**The three things a ruling has to settle.** (1) Option A or option D — the
review supports A and does not dent the case for it. (2) Whether the operative
instruction stays "run causal patching before closure", which the review finds
unsupported on three counts: no patching code exists for this design
(`RT-96`), there is no localized subspace for it to transplant (`RT-103`), and
it can reach neither of the two outcomes the proposal promises (`RT-102`). (3)
What the paper is allowed to claim after a close, given that "a structural
signature of ownership-specific learning" is the reserved claim the
input-channel lesion cannot support (`RT-113`) — which also puts the approved
roadmap's step 8 claim scope back in front of him.

**Verdict of the review in one line.** The proposal reads the record accurately
and reaches the right destination by a route that does not exist: every number
reproduces, every ruling aimed at it was carried, the case for closing
Amendment A3 is sound, and the one action it asks to be authorised has no code,
no target, and no reachable outcome.

**Two fatal findings, one fatal to a sentence.** `RT-96` (patching is not free,
local and already built), `RT-102` (neither promised outcome is reachable), and
`RT-113` (the paper claim the registration reserves).

| ID | Finding | Severity | Ruling (accepted as drafted, 2026-09-20) | Reason / closure |
|---|---|---|---|---|
| RT-94 | The tier reading is correct: 0.3125 minus a spread of 0.0240 gives 0.2885 against the 0.375 bar, it applies the mean-minus-one-spread rule exactly as that rule was pre-stated before the pilot reported, and the tier holds under every other way of taking the spread because the mean alone is 0.0625 below the bar | worth-noting (credit) | ACCEPT AS CREDIT | The brief said a claim with no record behind it is fatal. This one has its record and its rule, and the rule was written first. |
| RT-95 | The ceiling of 1.0 is carried correctly and so is its consequence: a defined drop needs a baseline of 1.10, which no model can reach. The 0.4227 argument the pilot review asked for is made, and the pilot's highest single evaluation draw (0.3460) is still 0.077 below it | worth-noting (credit) | ACCEPT AS CREDIT | Also keeps the dead clause's bar (0.4227) separate from the separation clause's bar (0.375), which are different instruments and easy to conflate. |
| RT-96 | Causal patching is **not** "local and $0 with existing code". This experiment's source folder holds no patching script; the only patching code in the repository is Experiment 1's, written for a different model, vocabulary and grammar, which section 3.2 says is reused only "where it transfers" — and whether it transfers has never been asked. The warrant the proposal offers, "the lesion machinery exists", is removal machinery for a transplant operation | **fatal** | ACCEPT | Checked by listing file names only, disclosed in the review. Writing the patching path is ordinary work, perhaps a day; it is still new code on a registered instrument, and it was put to John as a free item already built. The standing substrate rule applies: nothing is named in a clause before a dry run shows it loads and scores on this design's batteries. |
| RT-97 | The money is right: $100 minus the ledger's $44.2 running total minus the $0.067 recovery is $55.73, and the ledger row it comes from states two different remainders in one sentence | worth-noting (credit) | ACCEPT AS CREDIT | The proposal's figure is the one that follows from the numbers, not the one copied across. The ledger row's own mid-sentence correction should be tidied when something next touches it. |
| RT-98 | Every date holds against the approved roadmap. One is written in private language: "the pipeline resumes 2027-01-04" is John's military training starting and the research stopping, which no reader outside this workspace could decode, and the argument is stronger stated plainly | worth-noting | ACCEPT | House plain-language rule. A hard stop on the researcher is a better reason not to open a new registration than a vague resumption. |
| RT-99 | The proposal never mentions roadmap step 3, the blind-localization arm — registered, unconditional, local, free, scheduled 2026-09-27, one week before the decision it is written for. That arm is the registered test of whether these instruments can find a centre known to be there, which is exactly what stands between the current null and any reading of it | serious | ACCEPT | The pre-registration ranks it "alongside and unconditional" and says it "may be worth more than the headline", and its RT-12 correction says only this arm speaks to Q1. Whether it is already discharged is not stated anywhere in the review set, which is itself the problem. Closure: the step 4 text says where step 3 stands. |
| RT-100 | "The two open $0 closures from the pilot review (RT-56, RT-58, RT-59)" names three rows and counts two. Only the fixed positional split (`RT-58`) and the untested one-scored-token assumption (`RT-59`) are carried open. The missing training log (`RT-56`) is not carried open, and its ruled deadline was "before the step 4 proposal is filed" — the proposal is filed, no training log or trajectory record for the control pilot is in the repository, and the proposal moves the deadline to "before the closure text is drafted" without saying the earlier one went by | serious | ACCEPT | Checked against what git tracks: only the two endpoint records are committed, and `pilot_trajectory.jsonl` belongs to the 2026-09-15 A3 pilot, a different run. Small in substance, two files. It is the category of drift the previous review was credited with producing none of (`RT-93`). Closure: commit the log and the trajectory, and say plainly that the deadline was missed. |
| RT-101 | "Two follow-up runs authorised 2026-09-20" is exactly right — the other-agent index control and the standardised refit authorised, the marker-word read deferred. Against that, the free within-draw paired comparison that `RT-62` asked for "before the step 4 proposal cites this run" was not done, and the proposal cites the run | worth-noting | ACCEPT | The between-means figure the proposal quotes (about 1.6 standard errors) reproduces exactly against the ledger. Nothing turns on the refinement for the tier; recorded because a free check a fatal-rated row timed to this document went unmentioned in it. |
| RT-102 | Patching cannot produce either outcome the proposal promises. "A localized result" needs probe and patching to agree (Amendment A3 §3.2 step 4) and the probe leg is empty. "A registered null with both instruments" needs the `H_diffuse` bin, which requires that no subspace beats the L2 controls — and L2(a), the other-agent index, has never been run. Underneath both, a null against a centre known to be load-bearing is registered as instrument failure, not absence | **fatal** | ACCEPT | What patching alone buys is real and much smaller: it discharges one of the two named methods, so "not testable (localization)" becomes true for a narrower reason. That is worth having and it is not what the proposal says is being bought. |
| RT-103 | Patching has nothing to patch. Section 3.2 patches "the L1 subspace", section 3.1 defines L1 as a subspace localized by the probes, and the probes have found nothing on any seed. The proposal asks for the design to be authorised without saying what would be transplanted, and a target chosen after the probes came back empty is a design decision made with the data in hand | serious | ACCEPT | Closure: any patching authorisation states its target and its null in a committed method before it runs, and states that the target cannot be inherited from the probe stack. |
| RT-104 | The swap probe is listed as a discriminator that patching would unlock, when section 3.2 step 2 says it **is** the patching step re-aimed. One of the other two items in that sentence, the register lesions on the register-bearing checkpoints (L2(c)), has already run and is not blocked by the localization stack at all | worth-noting | ACCEPT | Makes the case for patching look broader than it is. Wording. |
| RT-105 | The order is inverted against the fitted-read review John ruled the same day, which listed causal patching sixth of six, after the other-agent index, the marker-word read and the standardised refit. The proposal promotes patching to the operative instruction and parks the two runs John authorised — which are the runs that could give patching a target | serious | ACCEPT | "Nothing above substitutes for it" means doing the others does not let you skip patching. It does not mean do patching first. |
| RT-106 | Option D is priced at three seeds ($27–39) when every wave in this programme ran a learnability run before its seeds (Gate 2's pilot at $13.92, then seeds 1 and 2 at $20.1 the pair), so the realistic figure is four runs at about $40 plus a re-freeze named three times and priced at zero. And the cheaper redesign is not the one costed: the requirements document's first-ranked grammar change, an other-directed action at an own enacted turn, costs the same and fixes the position mismatch the A4 red team called fatal (`F2`), which teaching retrieval does not touch | serious | ACCEPT | $40 still fits inside $55.7, so the recommendation does not move. It matters because the headroom figure is offered as the reassurance that money is not the constraint. D as described could satisfy the first hard requirement and would still fail the second, and a clause failing any one is not registerable. |
| RT-107 | The pre-registration carries a loss condition about this exact situation that the proposal never cites: "No non-self cross-turn control can be built that is state-requiring at ceiling — then the differential discriminator is dead here and the honest report is 'not testable'". The 2026-09-17 measurement found the ownership-free control and the ceiling-corrected metric "incompatible by construction, not by accident", which is that condition in its own terms | serious | ACCEPT — **JOHN TO RULE WHETHER IT HAS FIRED** | Two things hang on it. If it has fired, the registered word for the outcome is *not testable*, and "close with partial discriminators" is a softer sentence for the same fact; and the heading the clause sits under is "what would retire **or rebuild** this experiment", which is the A-versus-D question. The reviewer does not rule it and says so. |
| RT-108 | "$0" hides a queue of local runs denominated in the currency the proposal's own argument is about. Local runs here take about half a day each (the fitted sweep's three elapsed times summed to 10.76 hours against an estimate of six and a half, `RT-72`); the queue before the 2026-10-25 paper draft is the other-agent index, the standardised refit, the blind arm, the patching work as new code, and the seventy-hour marker-word read if the linear line is to be honestly retired. The proposal prices the redesign's calendar over four clauses and its own at nothing | serious | ACCEPT | A reader applying the proposal's own standard to its own recommendation would have to ask whether patching fits either. |
| RT-109 | The proposal attaches three procedural steps to the work it recommends — method committed before output, patching's own Gate B, and Gate A on the closure text — and schedules none. The two Gate B passes of 2026-09-20 produced forty-two ledger rows between them and took a day each to rule. That is three weeks for a code-writing job, a run, a full review cycle and a registered-text gate | serious | ACCEPT | The reviewer could not price Gate A, because the outside-review protocol was not in the review set. Worth saying on its own: the closure text is committed to a gate whose cost neither document has priced. |
| RT-110 | The proposal never says what the closure text says if patching returns nothing, which is the likely case on the record. Since it reaches neither promised outcome (`RT-102`), the realistic result of ruling A-with-patching is that three weeks later the line is still *not testable (localization)* and the closure text says what it would have said on 4 October | serious | ACCEPT | Not an argument against running patching. The requirements document imposes on clauses that they state their expected value and what would surprise; a closure proposal should hold itself to the same. |
| RT-111 | If John rules A and declines the patching item — reasonably, on `RT-96` — nothing in the proposal says what closes Amendment A3. There is no fallback path, no statement of what the paper claims under a thin A, and no alternative use of the three weeks | worth-noting | ACCEPT | Given that the patching item is the part this review finds unsupported, the missing branch is the one most likely to be taken. |
| RT-112 | Closure has to say something about the linear read, and before the deferred marker-word run it can only say that a fitted classifier did not find a four-answer recoding of the registered target — not that the linear read found nothing (`RT-89`). The proposal does not draw the consequence | worth-noting | ACCEPT | Whether that narrower sentence is good enough for the paper is a John question and belongs in a closure proposal. |
| RT-113 | "A structural signature of ownership-specific learning" is the claim the registered text withholds. The amendment's own words on the input-channel lesion: it is "**not evidence of an acquired center, because it removes a sense organ, not a structure the network built**", and the requirements document reserves the structural name for the localized result. "Ownership-specific" is what the A4 red team's `F2` was rated fatal against. The available sentence is flatter: the ownership input is specifically load-bearing for the self-directed condition | **fatal** to that sentence | ACCEPT | Larger than the proposal: the approved roadmap's step 8 claim scope is "a structural signature of self-indexing", and the proposal lists that scope as unchanged. If A is ruled with no localization result, the word "structural" stops being supportable and the roadmap's claim scope goes back in front of John. |
| RT-114 | "Partial discriminators" reads as "some discriminators fired". None has: the matched other-agent lesion has never run, the swap probe is patching and has never run, the mid-episode re-indexing probe has never run, the random matched subspaces are a null rather than a discriminator, and the register lesions are registered as a free reference. The count of registered discriminators bearing on the A3 claim is zero | serious | ACCEPT | The body of option A describes the three things that did survive accurately. It is the label that over-claims, and the label is what survives into a summary table — `F9` arriving again under a different name. |
| RT-115 | Every ruling aimed at this document was carried: the grammar redesign is framed as a different and easier question rather than more supervision (`RT-68`), the withdrawn sentence "supervision is not the binding constraint" appears nowhere (`RT-67`), the corrected 0.4227 floor is the stated reason (`RT-53`), the ceiling precondition is carried explicitly (`RT-69`), and the matched comparison is quoted without "bought nothing" (`RT-62`) | worth-noting (credit) | ACCEPT AS CREDIT | Four rulings aimed at this proposal, four carried, none softened back. One staleness: the ceiling precondition reads as outstanding on both paths when the ceiling was measured on 2026-09-17 and only a new grammar's control turn would need measuring again. |
| RT-116 | Bare ledger numbers with no plain phrase, in the two places John has to act: "(ledger RT-49, RT-92)" and "(RT-56, RT-58, RT-59)" in a ruling request. He is asked to rule that three things happen and is not told what any of them is. The document is otherwise well written against the house rule | worth-noting | ACCEPT | Write them out — the two-method requirement and its restatement; the missing training log, the fixed positional split, the untested one-scored-token assumption. Writing them out also makes `RT-100` visible at a glance. |
| RT-117 | The recommendation the reviewer would put in front of John, which differs in the instruction and not the destination: rule A, but not "A with causal patching first". Run instead the queue already authorised — the other-agent index and the standardised refit — plus the registered blind arm the roadmap puts on 2026-09-27; design patching after those report, with its target and null committed and an honest note that it is new code; rule whether the pre-registered loss condition has fired; and strike "a structural signature of ownership-specific learning" from what the paper will claim | — | FOR JOHN | Filed in full in part 4 of the findings file. The reviewer's destination and the proposal's are the same. |


# Program-level outside review (2026-09-20) — tier 2, Gemini 3.1 Pro (G1–G5) and GPT-6 Astra (A1–A12); RT-118 and RT-119 adopted

*The first tier-2 (other-lab) review under `docs/outside-review-protocol.md`, and
the first program-level one: not a gate on a document but the question whether
the program as designed and run can produce a result meaningful outside it.
Packet, both responses verbatim, and the disagreement map with draft rulings:
`docs/reviews/2026-09-20-program-review/`. Gemini's packet was built at commit
`1f9d2af`; Astra's was rebuilt after `2e26bbc` and so saw RT-94 to RT-117 and
the step 4 ruling. Tier-2 findings keep their reviewer labels and take RT
numbers only when adopted (protocol, filing section).*

***Status: PARTLY RULED 2026-09-20 (Pacific). John ruled on Claude's five-point
recommendation, "Ok let's do it" (`docs/rulings/2026-09-20-center-as-degree.md`),
which adopts A1 and A2 and sets the corpus position. The remaining items carry
Claude's draft dispositions from the disagreement map and are FOR JOHN.***

| ID | Reviewer label | Finding | Severity | Ruling | Reason / closure |
|---|---|---|---|---|---|
| RT-118 | Astra A1 | Even a successful A3 acquired-index lesion and swap would not distinguish the proposed center from an ordinary agent tracker with a load-bearing pointer; A3 §5 R4 and the MVM-0a Scope section concede it | fatal to the program-level claim, not to A3's closure | ACCEPT (2026-09-20) | Ruled: a load-bearing self-index IS a center at the bottom of the gradient; "address versus marking" is a difference of degree on the integration axis, whose metric is Stage 2's deliverable and does not exist yet. Closure: `docs/competing-mechanisms-2026-09-20.md`, a precondition for any successor registration, reviewed at its Gate A. Amends step 4 ruling 3: a localized result earns "a localized, causally load-bearing ownership representation", never "a structural signature of self-indexing". |
| RT-119 | Astra A2 | The original claim scope ("a structural signature of self-indexing in small constructed models") is unearned; the 2026-09-20 replacement substantially fixes it but its "holds only if localized" proviso does not survive A1 | serious | ACCEPT (2026-09-20) | The narrow wording is now unconditional. Closure: the A3 closure text draft (`docs/a3-closure-text-draft-2026-09-20.md`, Gate A) and the roadmap's claim-scope line. |
| — | Gemini G1, G2, G4, G5 | Ceiling 1.0 makes the clause uncomputable; probe null is not "absent" without patching; A4 comparator cannot fire; fixed positional batch split in the pilot | fatal / serious / fatal / worth-noting as filed | ACCEPT AS CREDIT (draft) | Each restates a correction already on the record (2026-09-17 ceiling; RT-49/50; `red-team-a4.md` F1; RT-58). Independent confirmation from another lab, filed as such; no new RT numbers. |
| — | Gemini G3 | "The linear-read line is closed" is invalid | serious as filed | DECLINE AS MOOT (draft) | The record withdrew that sentence on 2026-09-19, in a STATUS section Gemini's packet contained. The reviewer's conclusion matches the record's current position. |
| — | Gemini Q5 | Neither A nor D; run the marker-word fitted read (~70 processor-hours), then patching if a signal appears | — | CARRY OPEN, FOR JOHN | Conflicts with the ruled localization order and RT-103, but puts a real question back: the marker-word read is the only sensitive-instrument test of the registered probe target, and closure can only make the narrower sentence until it runs (RT-89, RT-112). $0 compute; Gemini's "$70" is an error. |
| — | Astra A3 | The ownership-blind optimum is not a lower bound on a lesioned network's score; a drop above 1.0 measures damage, not a paradox | worth-noting | ACCEPT (draft) | One clause where the metric is explained. |
| — | Astra A4 | Keep three statements separate: registered status (not testable), observation (these probes did not localize this target here), inference (strong readable versions less plausible) | serious | ACCEPT (draft) | Narrows RT-92's ruling: "not localized" is forbidden as a verdict, permitted as the qualified descriptive sentence. Carried into the closure text draft. |
| — | Astra A5 | Three of three seeds failing narrows, does not exclude, a seed lottery or supervision as causes | serious | ACCEPT WITH CHANGE (draft) | Annotate STATUS 2026-09-19 §2 and the pilot section with the bounded wording. Annotate, never rewrite. |
| — | Astra A6 | "Learned the whole name-blind procedure and none of the name-keyed lookup" is not established by an aggregate score of 0.3125 | serious | ACCEPT (draft) | Item-level check on the existing pilot endpoint, method committed first, $0; or the sentence is replaced by the score. |
| — | Astra A7 | Pre-registration is used to preserve a defective rule's verdict, not just its audit trail | serious | ACCEPT AS PRINCIPLE (draft) | Annotations must say a superseded rule was invalid for its inference, not only that the interpretation moved on. |
| — | Astra A8 | Registration repeatedly preceded a demonstration that the full measurement procedure existed | serious | ACCEPT (draft), protocol amendment FOR JOHN | Same as Gemini process change 1: a measurement rehearsal before any Gate A pass. |
| — | Astra A9 | Same-family review plus "agreed on all" is governance, not independent validation | worth-noting | ACCEPT (draft), protocol amendment FOR JOHN | The tier-1 reviewer owns one decisive verification at Gate A; rulings distinguish "accepted the argument" from "checked the claim". |
| — | Astra A10 | The blind arm is recorded discharged (ran 2026-09-16, NOT FLAGGED; STATUS 2026-09-19 §4, §7) and scheduled first (step 4 ruling 4) | serious | ACCEPT, **JOHN TO RECONCILE** | No run until reconciled: either ruling 4's first item is void, or a rerun with a new, named target was meant. |
| — | Astra A11 | "One episode in eleven" is not measured detection power | serious | ACCEPT (draft) | Future probe methods state power by planted alternatives across repeated samples; existing figures annotated as heuristic. |
| — | Astra A12 | Experiment 3's headline "pressure suppresses assertion, almost never belief" exceeds what a release-prompt reassertion measures | serious | ACCEPT WITH CHANGE (draft) | The decomposition stands; "belief" does not. Annotate `results.md`; correct the sentence where quoted, including the sibling repos' report of W2. |
| — | Astra Q5 | Option A; successor is a matched-role causal-interchange experiment with a learn-both gate, $40–80 | — | ACCEPT AS THE SUCCESSOR CANDIDATE (2026-09-20) | Purpose per the ruling: develop and validate the Stage 2 degree metric on contrast cases known by construction. Registers after the hibernation condition, Gate A both tiers. |
| — | Astra process 5 | Outside human reader before the successor design, not only before publication | — | FOR JOHN | Roadmap change. |
| — | Astra process 7 / Gemini process 1 | Rehearsal rule; strike "unlikely" from the protocol's fixed brief | — | FOR JOHN | Protocol text. |

# Gate B review of the two follow-up localization runs (2026-09-21) — rulings on RT-120 to RT-142

*The third review under `docs/outside-review-protocol.md`, and the first to
cover two runs together, because the interpretation under review joins them.
Target: the reading of the other-agent index run (registered matched control
L2(a), run for the first time) and the standardised refit, both authorised as
decision 3 of the 2026-09-20 review of the fitted read (this ledger's items on
the exclusion confound, `RT-82`, and on what a squared penalty charges a quiet
direction, `RT-76`). Reviewer: a fresh Claude Code session in its own worktree,
given only the packet (`reviews/2026-09-21-followup-runs-packet.md`), reading
at commit `d038f07` on branch `worktree-followup-runs-l2a-standardised`.
Findings filed verbatim in
`reviews/2026-09-21-followup-runs-claude-worktree.md`; that file is not edited,
per the filing rule.*

***The packet's numbering instruction was stale and was departed from.** It
said to continue from RT-117. Items RT-117 (the program-level review's
recommendation) and RT-118 and RT-119 (the two outside objections) were added
to the main line by the ruling of 2026-09-20, commit `d875321`, after the
packet was written. Numbering from RT-117 would have collided with three live
items on merge. This block therefore runs RT-120 to RT-142, and the review file
uses the same numbers throughout — there is no offset between the two this
time. Recorded as a finding at `RT-122`.*

**Rulings below were drafted by the reviewer and RULED by John on 2026-09-21
(Pacific), all accepted as drafted, on Cowork's three recommendations ("agreed
on all").** Settled: (1) STATUS.md carries the paragraph at RT-142; the one
cell that crossed the bar (third checkpoint, the other agent's revision value,
layer 3, +3.43 against 3.38) is recorded as a sub-bar pattern measured twice,
not a clearance. (2) "Three independent lines now point at that one position"
is withdrawn (RT-135); what may be said is "not explained away, and sub-bar".
(3) The registered blind-localization arm runs before any further work on
that position (RT-141); neither follow-up run costed at RT-140 is authorised. The three
things a ruling has to settle: (1) whether STATUS.md carries the paragraph
drafted at `RT-142`, and in particular whether the one cell that crossed the
bar is recorded as a clearance or as a coin-flip against the bar; (2) whether
the reading "three independent lines now point at that one position" is
withdrawn (`RT-135`); (3) whether the registered blind-localization arm
(pre-registration, Procedure step 8) runs before any further work on the other
agent's revision value (`RT-141`), and whether either follow-up run named at
`RT-140` is authorised — neither is recommended here, both are costed.

**Verdict of the review in one line.** Both runs are well built, the
pre-stated cells were applied without drift, and the other-agent run produced
the best result this line has: the exclusion confound is excluded by seven to
eleven standard deviations of margin with a demonstrated detection at the
required effect size, which the findings under-argue. What is wrong is the
interpretation built on the standardised refit's single clearing cell — it
clears by 1.94 episodes in 4,000, it is inside the estimation noise of its own
null spread, it is measured against a bar computed for half the tests actually
run, and the "three independent lines" that are said to converge on it are one
sample read twice plus a null.

| ID | Finding | Severity | Ruling (drafted, not ruled) | Reason / closure |
|---|---|---|---|---|
| RT-120 | Every requirement the brief set for both method files is met and each has a machine record behind it. Verified from the records and the committed source, not from the method files' description of themselves: per-test seeding, the bar as a number with its arithmetic reproduced (3.3740 at 135 tests, 3.3415 at 120), a positive control holding on all three checkpoints in both runs, pre-stated cells and degeneracy rule applied as written, anchor reproduction before any sweep number, standardisation computed on training rows only, the regularisation strength left untuned, and geometry at every position | worth-noting (credit) | ACCEPT AS CREDIT | The brief said a requirement claimed met with no record is fatal. There are none, across two runs. Standardising on training rows only is the requirement most easily got wrong and it is right. |
| RT-121 | The registered control's second half — "matched in rank and probe accuracy", Amendment A3 §3.1 — was never a pre-stated gate. Only the rank match was measured before the run (class shares equal to four decimal places). The accuracy match appears only in the findings, compares two different positions, carries no tolerance, and had no stated consequence for failing | worth-noting | ACCEPT | A departure from the registered definition of the control, not a failure of it: the match is real and close (0.5390–0.5670 against 0.5310–0.5665). Record it as "rank matched by design, accuracy matched as observed", not as the registered control run to specification. |
| RT-122 | The packet's instruction to continue the ledger from RT-117 is stale; three items at and above that number already exist on the main line | worth-noting | ACCEPT | Numbering from RT-117 would have produced three colliding items on merge. This block runs from RT-120. Packets that name a starting number should be checked against `main` rather than the branch they are written on. |
| RT-123 | The standardised refit imports the bar of 3.38 as a fixed number instead of recomputing it from the tests actually run, which is the safeguard the other run's method file names and implements (`family_bar(FAMILY_SIZE)`) | worth-noting | ACCEPT | The value is right because the family really is 135. The safeguard is absent in the one run where a cell crossed the bar. One line to fix before this instrument is used again. |
| RT-124 | The other-agent run's negative control is scored on about 2,000 episodes against 4,000 at the tests it guards, so its null spread is 0.0112–0.0114 against 0.0083 — about 36% wider — and the accuracy it would need to signal a leak is about 0.288 against 0.2773 | worth-noting | ACCEPT | The restriction is the right design decision and its cost is not stated. A leak large enough to produce a clearance at a testable position would not necessarily register at the control. The findings present the two as though on the same footing. |
| RT-125 | The other-agent run tests whether agent B's rank is decodable as a four-way answer. A purely relational encoding — "the value at this token belongs to someone other than me" — would support the exclusion without ever representing agent B's rank as a four-way quantity, and would produce the own-index pattern and this exact null together. The run does not close that route and the findings do not name it | serious | ACCEPT, CARRIED OPEN | The one way FOUND NOWHERE could be returned with the confound still live. The cheap check is a two-answer target at that position — "is the value at this token mine" — a different target function on the same captured states, the same eleven-hour shape as the run just done. |
| RT-126 | The other-agent run's conclusion is far better supported than the findings argue. Sized against the own-index lift (23%, 24% and 32% of a full exclusion confound), the confound would need agent B's rank legible at 0.3214, 0.3244 and 0.3482 — margins of +8.8, +8.3 and +12.7 standard deviations. Measured: 0.2580, 0.2625, 0.2632 at +1.00, +1.40, +1.73. And the run detects exactly that effect size at the model's own marker token, at +7.67, +8.22 and +6.34, every cell FOUND | worth-noting (credit) | ACCEPT AS CREDIT | The strongest thing either run produced and it is not what the findings lead with. The exclusion confound is excluded by seven to eleven standard deviations of margin with a demonstrated positive detection at the required effect size. This should be the headline in STATUS.md. |
| RT-127 | The findings lead with the wrong comparison: +52.81 at agent B's marker token is a lift of about 0.30, ten times the effect under test. The exclusion diagnostic at +6.34 to +8.22 is the one measurement in the run at the right effect size, and the findings report it in its own section and then do not use it where the argument is made | serious | ACCEPT | The same shape as this ledger's item on the uncorrected power comparison (`RT-91`): the conclusion is right and the reasoning offered for it is not. The method file itself says a pass at the positive control is necessary and not sufficient; the findings set that aside when they reach for the number. |
| RT-128 | The one clearing cell clears the bar by 0.000484 in accuracy, which is 1.94 episodes in 4,000. The null spread it is divided by is estimated from the same 200 draws and has a standard error of 5.0% of itself; moving it one standard error gives +3.27 (below the bar) or +3.62 | fatal to reporting it as a clearance | ACCEPT | Distinct from the carried item on draw counts (`RT-73`), which is about the count establishing only 2.58 standard deviations. This is about the denominator: granting the normal approximation entirely, 200 draws do not determine the margin to better than about ±0.18, and the bar sits 0.05 away. The findings say "suggestive and not settled" and say it more than once, honestly, but never give these two numbers. The number and its fragility must travel together or neither travels. |
| RT-129 | The standardised refit's negative control — seed 1, the model's first assignment value, layer 8, a position where the answer cannot be known — returned accuracy 0.2688, above the majority-class rate, with **zero of 200 draws beating it**, at +2.65. Two of the three conditions for FOUND, satisfied where nothing can be there. The findings report the +2.65 and not the zero of 200, while citing zero of 200 twice as corroboration for the clearing cell | serious | ACCEPT | Only three tests outside the positive control returned zero of 200 in the whole run, and one of them is the negative control. The criterion does not discriminate in this instrument. Recorded with the counterweight: the largest of fifteen well-behaved draws exceeds 2.65 about 5.9% of the time, so this is not proof of a broken null — it is proof that the corroborating criterion is worth little. |
| RT-130 | The own register index has now been swept at the same nine positions, five layers, three checkpoints and 4,000 episodes twice — unscaled and standardised. The family actually run against that question is 270 tests, where the bar is 3.5603 applied 3.57, and +3.43 does not clear. The chance of at least one of 270 independent tests reaching +3.43 is 0.078 | serious | ACCEPT, WITH THE COUNTERWEIGHT RECORDED | Runs against this ledger's item on correlated tests (`RT-77`), which accepted that 135 tests are not independent and that at 45 effective tests the bar would be 3.06. The two do not cancel cleanly and the net is unresolved, because the correlation between the two reads of the same cell has never been measured. What stands: 3.38 was computed for a family that no longer describes what has been run, and a cell clearing it by 0.05 cannot survive not knowing which way the correction goes. |
| RT-131 | "Exactly one thing changes" is false of the sweep. The per-test seed digests `checkpoint\|arm\|position\|layer` and the arm string differs (`register_index` against `register_index_standardised`), so every test in the refit uses a different fold split and a different set of 200 draws from its unscaled counterpart. The +1.34 to +3.43 move at the clearing cell confounds the scaling with a different split and a different null sample | serious | ACCEPT | The Part C self-test proves the two code paths are one path; it does not make the sweep a paired comparison, and the findings treat it as though it did. One episode is worth 0.03 standard deviations here, so the fold split alone can account for a meaningful part of a 2.09-standard-deviation move. The fix is one line: seed the refit with the unscaled arm string. |
| RT-132 | At the third checkpoint, the other agent's revision value, the two estimators disagree across five layers by +2.09, −0.87, +0.18, −0.36 and −0.37 standard deviations on identical states, episodes, target and checkpoint | worth-noting | ACCEPT | The findings note the layer shift and treat it as one caveat of five. It is more: the scale the bar is denominated in is not stable to better than about two standard deviations at this position under changes meant to be neutral. A per-cell threshold of 3.38 cannot adjudicate a quantity with that much play. |
| RT-133 | Both new runs' nulls are well behaved across the 135 testable tests — the other-agent run at mean +0.147, spread 0.953, 57 of 135 negative; the standardised refit at mean −0.052, spread 1.047, 79 of 135 negative — against this ledger's recorded +0.016, 0.993, 70 of 135 for the unscaled run (`RT-88`) | worth-noting (credit) | ACCEPT AS CREDIT | Neither run claims it. It also frames the clearing cell correctly: +3.43 is the single largest of 135 near-standard-normal draws, where the expected largest is +2.77. The other-agent run's mild positive offset makes its null conservative for its own conclusion — the sweep is slightly biased towards finding agent B's index and finds it nowhere. |
| RT-134 | Two signs say the standardised instrument is the less well behaved of the two — three degeneracy hits against none, all of them the classifier landing on the commonest answer, and a negative control running to +2.65 against +0.08. Both are reported honestly, in separate sections, and never joined | serious | ACCEPT | Together they say the second instrument is noisier and less well calibrated at the low-signal end, which is exactly where the clearing cell sits (0.2778 against a majority-class rate of 0.2582). The convergence gain is real and verified — 0 of 44,220 fits capped per checkpoint against 13.5%, 22.3% and 73.6% — but the full description is: it converged everywhere, it got worse at the bottom of its range, and the one cell it moved across the bar is at the bottom of its range. |
| RT-135 | "Three independent lines now point at that one position" is not supportable. Lines one and three are the same 4,000 episodes, checkpoints, layers, positions, states and target, read with two estimators — and per `RT-131` not even on the same folds. Line two is a null on a different target, which removes an alternative and is not evidence at the position | fatal to that sentence | ACCEPT | This ledger's item on pairing two nulls (`RT-90`) already ruled that "both reads are now empty" is one sample read twice; the same standard applies when two reads agree in the positive direction. What can be said: one sub-bar pattern, measured twice on one sample, with one proposed explanation for it excluded. Not three lines, and nothing about it independent. |
| RT-136 | Both runs applied their pre-stated cells correctly, led with the cell, named the sub-pattern and reported every position regardless of which cell fired. But the closing section of the standardised findings builds the three-lines case and then qualifies it, which is the structure a caveat drifts out of | serious | ACCEPT | Credit for the machinery, which worked as designed for the second review running. The previous review's central complaint was a caveat drifting to nothing across four findings files (`RT-93`); this is the shape that drift starts in. The cell says nothing was found and the narrative says three lines converge; STATUS.md should choose the cell. |
| RT-137 | The confound objection (`RT-82`) is answered decisively. The quiet-direction objection (`RT-76`) is answered at one untuned strength on a re-scaled parameterisation. The findings' "much weaker story" claims more than that supports | serious | ACCEPT | The method file's own caveat is the correct statement — "a null here is a null at this strength" — and the findings go past it. Standardising changes what a strength of 1.0 means, which is why the fix works and also why a null at 1.0 does not cover the range of effective strengths the unscaled read spanned. |
| RT-138 | The registered localization target under Amendment A3 §3.2 is the model's own marker word. Both follow-up runs read the register index — the rank of that marker — as the run before them did. The registered target has still never been read at the nine testable positions by a fitted classifier | serious | ACCEPT | The mirror of this ledger's fatal ruling on the same point (`RT-89`), which applied it to a null. It applies with equal force to a positive: a cell clearing the bar on the register index is not a cell clearing the bar on the registered target. Any STATUS.md sentence about the clearing cell must name the target, or it reads as the registered target having been found. |
| RT-139 | "The own-index pattern is now unexplained, not explained away" is half supportable. "Not explained away" is right and better evidenced than the findings argue. "Unexplained" presumes a debt: the pattern is sub-bar, nothing there was ever FOUND, and a pattern of that strength in a family of 135 is inside what chance produces | serious | ACCEPT | The accurate sentence is narrower and stands up: a proposed explanation for a sub-bar pattern was tested with a registered control and excluded; the pattern remains sub-bar. "The one thing in this line that has survived two attempts to dismiss it" converts the failure of two explanations into support for the thing explained. A pattern that needs no explanation gains nothing from explanations failing. |
| RT-140 | The targeted rerun the findings call "the cheapest decisive move available" is mis-priced. To certify by counting rather than by a normal approximation, as the findings specify, the count must establish 0.05/135; zero hits in N draws bounds a probability at about 3/N, so N is about 8,100 draws — about 10.0 processor-hours per test, 150.3 for one position across five layers and three checkpoints, 300.7 for both instruments. Even 5,000 draws reaches only 3.24 standard deviations and does not certify | serious | ACCEPT | Costed from the records: 165 tests in 41.0 processor-hours, 804 fits per test, 1.114 seconds per fit. Still $0 in money, and not cheap in the currency this program counts in. **The run that would actually settle it, named and costed and not recommended:** a held-out replication — a fresh 4,000 episodes at a new content seed, one pre-stated test (third checkpoint, the other agent's revision value, layer 3, standardised, 200 draws), about **0.25 processor-hours**, or about **0.75** for all three checkpoints at layer 3, plus one state capture each. More draws refine the denominator of a number whose numerator was selected by searching 135 cells; a fresh sample with one pre-stated test has no family, needs no 3.38 bar, and is read at an ordinary 5%. It should carry the fold-split fix at `RT-131` and read the negative control alongside it. |
| RT-141 | The registered blind-localization arm (pre-registration, Procedure step 8, unconditional, adjudicated 2026-08-07) should run **before** any further work on the other agent's revision value | serious | ACCEPT | Three reasons, in increasing weight. It is already authorised and needs no new decision, where a further follow-up does. It is the measurement that makes the others readable: every number in both runs is conditional on this stack recovering a center known by construction to be there, which has never been established on this design, and the registration states that if it cannot, the null was instrument failure. And the ordering is not merely efficiency — the registration requires the blind pipeline to receive the register location withheld and concedes that blindness here is procedural, so a published targeted rerun naming one position as the place to look spends a registered commitment to buy a refinement of a cell that clears by two episodes. |
| RT-142 | The STATUS.md paragraph as it can honestly be written, and the registered requirements before this position becomes a localization target | — | RULED 2026-09-21, adopted as drafted | Drafted in part 4 of the review file. Its load-bearing choices: the other-agent result is the headline and is stated quantitatively; the clearing cell is recorded and explicitly **not** carried forward as a clearance, with all four reasons attached; the target is named as the register index and not the registered marker word; and the line stays parked under the registered term *not testable (localization)*. The six registered requirements before the position becomes a lesion target are listed from Part 3 of `separation-clause-requirements.md` with A3 §3.2. One point that must not be elided: the other-agent run is the first execution of the **probe** half of the registered other-index control; Part 3 item 2 asks for the **lesion** half, a localized other-index subspace whose ablation leaves the self-directed condition intact. The run found no such subspace at any testable position, so there is nothing to ablate and that control remains unavailable. Running the probe half does not discharge the requirement. |

# Gate A tier 1 review of the Amendment A3 closure text (2026-09-21) — rulings on RT-143 to RT-171

*The fourth review under `docs/outside-review-protocol.md`, and the first
under Gate A: registered text before its registration commit, both tiers,
with the closure rule. Target: `docs/a3-closure-text-draft-2026-09-21-v2.md`
in full, the dated closure block to be appended to `amendment-a3.md`.
Reviewer: a fresh Claude Code session in its own worktree
(`worktree-a3-closure-tier1-review`), given only the packet
(`reviews/2026-09-21-a3-closure-packet.md`), reading at commit `49fb59c` on
`main`. Findings filed verbatim in
`reviews/2026-09-21-a3-closure-claude-worktree.md`; that file is not edited,
per the filing rule. No lookup was used.*

***Status: RULED 2026-09-21 (Pacific). John ruled on Cowork's three
recommendations, "agreed on all": every disposition below is accepted as the
reviewer drafted it; version 3 replaces version 2 as the closure text; the
three non-wording preconditions (December-result ruling committed at
`acd8305`; programme running total on the ledger's two most recent rows at
`38c006b`; blind-arm reconciliation at
`docs/rulings/2026-09-21-followup-runs-and-blind-arm.md`) are met, and version
4 (`docs/a3-closure-text-draft-2026-09-21-v4.md`) fills the text they held
open. Tier 2 reads version 4. The six fatal findings close under the closure
rule when the tier 1 reviewer, not the drafter, verifies version 4 against
them; that check is owed before the registration commit.***

***Two packet problems, recorded because they bear on what could be
checked.*** (1) The packet's file list grants
`docs/rulings/2026-09-20-december-result-roadmap.md`, which is untracked and
therefore also covered by the packet's own instruction not to open
uncommitted files and by the protocol's mandatory tier 1 isolation rule ("no
uncommitted files from the shared checkout"). The reviewer did not open it
and filed the consequence as `RT-145`. (2) The packet grants "version 1" for
the diff and no file of that name exists; the target's own preamble names
`docs/a3-closure-text-draft-2026-09-20.md`, which is committed, and that was
used. Packets should name files rather than versions, and should be built
against `main` — the same class of staleness recorded at `RT-122`.

**Verdict of the review in one line.** Every number in the block reproduces,
the outcome word is the registered one and John has already ruled twice that
it fired, and the block honours the hardest rulings aimed at it — and it is
not registerable as written, because it states nine measured numbers with no
file behind them, says "never run" with no record, rests the successor's
schedule on a ruling that is not in the repository, describes a registered
control as having run when only its probe half ran, drops the registered
instrument-failure reading of its own central null, and uses "center" in two
incompatible senses two paragraphs apart.

**Six fatal findings.** `RT-143`, `RT-144` and `RT-145` (closure-rule
citations); `RT-153` (the two senses of "center"); `RT-155` (the registered
other-agent control described as discharged); `RT-161` (the registered
instrument-failure reading omitted and an inference toward absence put in its
place).

**What the reviewer would put in front of John.** Register the closure, keep
the outcome word, keep the gradient position, keep the successor, and commit
version 3 rather than version 2. Version 3
(`docs/a3-closure-text-draft-2026-09-21-v3.md`) is filed beside version 2 and
changes nothing that has been ruled. Three things must happen outside the
text before any version can be committed: commit the December-result ruling;
put the programme running total back on the compute ledger's two most recent
rows; and move the blind-arm reconciliation somewhere a reviewer may read it.

| ID | Finding | Severity | Ruling (drafted, not ruled) | Reason / closure |
|---|---|---|---|---|
| RT-143 | The paragraph headed "What A3 measured" states nine measured numbers — three intact scores, three lesioned scores, the state battery's movement on one seed and its locked threshold — and names no file. All nine reproduce exactly against the three-seed endpoint record | **fatal** | ACCEPT (drafted) | The closure rule: every sentence in registered text saying verified or measured cites the committed record by file name; the protocol's part 1 makes a measured claim with no record fatal on its own. This is the first document the rule applies to. **Closure:** add `seeds-endpoint-findings.md` to that paragraph, and a MEASURED check by a session other than the one that writes the fix confirming the file contains all nine figures. Done in version 3. |
| RT-144 | "Causal patching … was never run and has no code for this design" cites no record, and the packet's closure rule lists "never run" by name | **fatal** | ACCEPT (drafted) | The claim is true and rests on the 2026-09-20 ruling that patching is new code rather than existing machinery (`RT-96`). It is the sentence a hostile reader is most likely to test, because it is why the localization line has no verdict. **Closure:** cite that ruling in words and by number. Done in version 3. |
| RT-145 | The successor paragraph cites `docs/rulings/2026-09-20-december-result-roadmap.md`, which exists at no commit in this repository, in order to override item 5 of the committed center-as-degree ruling, which says the successor registers after the hibernation condition | **fatal** | ACCEPT (drafted) | Not a doubt that the ruling was made; the packet header says it was. A registration commit is the one commit that may not rest on an uncommitted file, and this one does twice, since the packet's governing protocol amendments come from the same place. **Closure:** commit the ruling, then a MEASURED check by another session that its successor item says what the sentence says. Version 3 leaves a marked gap rather than cite it. |
| RT-146 | Five committed findings files stand behind the localization paragraph — the fitted sweep, its correction note, the standardised refit, the other-agent control and the powered sweep — and none is named; the one ledger range cited covers two of the four runs | serious | ACCEPT (drafted) | Softer verbs than RT-143's, and the ledger range does point somewhere real. Serious because this is the paragraph the paper and the successor lean on hardest and the one with least of its record attached. Done in version 3. |
| RT-147 | "The programme at about $226 of its $400 ceiling (`compute-ledger.md`)" — the figure is arithmetically right and is not in the ledger. The last programme total the ledger states is ~$215.7/$400; the two most recent rows carry only the Amendment A3 figure | serious | ACCEPT (drafted) | The ledger's own 2026-09-17 correction says "two consecutive rows without a running total is how a cap stops being watched; the second was mine" — and it has recurred on the two rows since. **Closure:** put the programme total back on both rows, so the ledger contains the figure the closure block says it does. |
| RT-148 | Every other number reproduces: the ceiling of 1.0 and its 1.10-baseline consequence; 0.3125 against a bar of 0.60 genuinely pre-stated before the code existed; eleven positions and five layers; "two episodes in four thousand" against the ruled 1.94; A3 at ~$44.2/$100. And the block reports the primary battery at 0.5683, the six-seed figure, not the 0.506 the first pilot published and its own record calls flattering | worth-noting (credit) | ACCEPT AS CREDIT (drafted) | The brief said a claim with no record is fatal. On the arithmetic there are none. Taking the corrected number over the flattering one into registered text, unprompted, is the behaviour the protocol exists to produce. |
| RT-149 | "Not testable" is the registered word. The pre-registration's final loss condition reads "No non-self cross-turn control can be built that is state-requiring at ceiling — then the differential discriminator is dead here and the honest report is 'not testable'", and the block quotes its antecedent almost verbatim. The antecedent is met structurally, not by assertion, by the 2026-09-17 ceiling measurement | worth-noting (credit) | ACCEPT AS CREDIT (drafted) | The brief asked for this check with the pre-registration quoted; it passes. It is also twice ruled: step 4 ruling 3 and item 1 of the center-as-degree ruling. |
| RT-150 | There are two registered senses of "not testable" — the bin ("validity gates breached", carried into the amendment as "OOD or localization") and the loss condition — and the unqualified headline does not say which. The gates were not breached | serious | ACCEPT (drafted) | A reader who checks the registered bin list will conclude something went wrong with the instruments that did not. One clause fixes it; the block's own qualified use of *not testable (localization)* shows the form. Done in version 3. |
| RT-151 | Contesting the packet's rehearsal reading, in part. Agreed that this block pre-states no measurement. But it schedules a registration whose entire purpose is to develop a measurement that does not exist, which is the clearest instance of the risk Astra's eighth finding named | worth-noting | ACCEPT (drafted) | The rehearsal rule does not bind this block and does bind the thing this block schedules. One sentence in the successor paragraph is the cheapest place to say so. Done in version 3. |
| RT-152 | The preamble rests one of three preconditions — the blind-arm reconciliation — on `STATUS.md`, which the same packet forbids the reviewer to open. What is being reconciled is live: the center-as-degree ruling leaves the blind arm's discharge open with "no run until reconciled", and `RT-141` then ruled it runs before any further work on that position | serious | ACCEPT (drafted) | Under the closure rule a precondition whose record the reviewer cannot reach is not closed. Not an assertion that it is wrong — an assertion that nobody outside the authoring session has checked it, which is the condition the rule was written to end. **Closure:** state the reconciliation in the closure block, where it is registered and checkable, or in a file the tier 2 packet carries. |
| RT-153 | The block uses "center" in two incompatible senses two paragraphs apart: an internal structure the network built (not testable), and anything causally load-bearing for the act (these checkpoints have one). "These checkpoints have one" is the only sentence in the block saying what the models have, and it is the one the paper will quote | **fatal** | ACCEPT (drafted) | Each sense has a ruling behind it; neither is given to the reader. The block refuses both forbidden claim phrases by name and then delivers the substance of what they were forbidden for three sentences later, with the registered text's own words against it quoted two paragraphs earlier. Note also that item 4 of the center-as-degree ruling dictates the closure wording and does not contain "these checkpoints have one", and item 7's public sentence is conditional in form. **Closure:** name the two senses. Done in version 3. |
| RT-154 | Registration revision 8 is a second, separate limit on the input-channel lesion and is absent: "attending back to marked positions is a re-readable pointer rather than a carried binding. Both routes need the channel, so the wire lesion cannot separate them. The mid-episode re-indexing probe … is the discriminator." That probe has never run (`RT-114`) | serious | ACCEPT (drafted) | §3.1's limit (not evidence of an acquired structure) and revision 8's limit (cannot separate pointer from carried binding) are different, and the block carries only the first. It matters here because the gradient paragraph turns on the word "pointer", which is exactly the distinction revision 8 says this experiment cannot make. Done in version 3. |
| RT-155 | "The registered matched control (§L2(a), the other agent's index) ran once" — `RT-142` ruled that this must not be elided: only the **probe** half ran; the registered control also needs the **lesion** half, a localized other-agent subspace whose ablation leaves the self-directed condition intact (`separation-clause-requirements.md` Part 3 item 2), no such subspace was found, and "that control remains unavailable". `RT-121` separately ruled: record it as "rank matched by design, accuracy matched as observed", not as the registered control run to specification | **fatal** | ACCEPT (drafted) | The sentence tells the paper a registered control is discharged when the record says it is unavailable, and tells the successor it inherits one fewer obligation than it does. Two rulings from the day before, both contradicted, in eleven words. **Closure:** say the probe half ran, in the phrasing the two rulings license. Done in version 3. |
| RT-156 | The clearing cell is described without naming its target, against `RT-138`: "Any STATUS.md sentence about the clearing cell must name the target, or it reads as the registered target having been found." The block also omits the position, the checkpoint and the layer — the third checkpoint, the **other** agent's revision value, layer 3 | serious | ACCEPT (drafted) | Two readings follow, both wrong in the same direction: that the cell concerns the model's own identity, and that the target was the registered one. "A sub-bar pattern, not a clearance" is John's ruled wording and is correctly used; this is about what sits around it. Nine words. Done in version 3. |
| RT-157 | "Excluded the one proposed confound" reads as settling a question the ledger carries open. `RT-125`, accepted and carried open, names a purely relational encoding — "the value at this token belongs to someone other than me" — that would support the exclusion without agent B's rank being represented, and calls it "the one way FOUND NOWHERE could be returned with the confound still live" | serious | ACCEPT (drafted) | Accurate about what was proposed, misleading about what is settled, in text the successor will read as a closed item. Done in version 3, and the route is added to the open items. |
| RT-158 | "A standardised refit of the same read agreed" is wrong three ways: the refit is "a different estimator" by its own findings; it is not a paired comparison, because the per-test seed includes the arm name so every fold split and null sample differs (`RT-131`); and it did not agree — its one notable result is the cell that moved. Two ruled cautions are also dropped: the refit is the less well-behaved instrument (`RT-134`) and its bar is contested (`RT-130`, `RT-123`) | serious | ACCEPT (drafted) | Does not change the conclusion; changes what the conclusion is worth, which is what registered text is for. "Agreed" also does the work of making the disagreement sound like noise before the reader reaches it. Done in version 3. |
| RT-159 | A discriminator that ran and is not named: the powered eleven-position sweep, two arms, 270 tests, 1,000 draws, bar 3.56, clean negative — `powered-position-sweep-findings.md`. The block alludes to it as "the weaker difference-of-averages method" and never cites it | serious | ACCEPT (drafted) | It is the only run that read the registered probe target at these positions, so it is what the block's most load-bearing localization sentence rests on. "Weaker" also undersells a run whose negative control is a small positive finding in its own right. Done in version 3. |
| RT-160 | The rulings the block honours, checked one by one: both forbidden claim phrases named and refused rather than merely omitted (`RT-113`, `RT-118`, `RT-119`); "partial discriminators" absent (`RT-114`); the three statements kept separate (Astra A4); "three independent lines" absent (`RT-135`); "unexplained" avoided for the narrower ruled sentence (`RT-139`); the register index named as the fitted target and the marker word as the registered one (`RT-89`, `RT-112`); patching described as new code (`RT-96`); the state battery's one moving seed reported with its threshold | worth-noting (credit) | ACCEPT AS CREDIT (drafted) | Eight rulings aimed at this text, eight carried, none softened back. Against the drift the 2026-09-19 review complained of, this is the thing most worth recording about the draft, and it is why the gaps elsewhere read as gaps rather than as a pattern. |
| RT-161 | The registered reading of this null is **instrument failure** and the block does not say so. `RT-50`: "Under the registered text it is instrument failure until patching has run." `RT-102` and `RT-92` repeat it, the latter explicitly "because it is the clause most likely to be dropped when the paragraph is shortened". The paragraph was shortened and it was dropped. In its place the block puts an inference in the opposite direction — "strong, readily recoverable versions of it are less plausible than before" — whose warrant `RT-141` says has never been established on this design | **fatal** | ACCEPT (drafted) | "Instrument limits remain open" is in the sentence and is not the same thing: it lists as one possibility what the registered text makes the standing reading. The paper reading only this block would get the opposite of the registered answer on localization. **Closure:** state the registered reading in its own clause and drop or condition the inference. Done in version 3, which keeps a weaker descriptive sentence with the heuristic reach attached. |
| RT-162 | The registered blind-localization arm appears nowhere in the block, including the ordering John ruled the day before (`RT-141`, one of that block's three decisions: it "runs before any further work on that position"), and its status is formally unreconciled in the last committed ruling on it | serious | ACCEPT (drafted) | It is the measurement that makes every localization number in the block readable, and `separation-clause-requirements.md` Part 3 item 1 requires "a positive control the stack recovers, on this design". The Gate C review already made this finding against the step 4 proposal (`RT-99`) with the closure "the step 4 text says where step 3 stands"; the closure block is that text's registered descendant and says nothing. Done in version 3 as a carried open item. |
| RT-163 | The ceiling precondition is not handed to the successor: "If A4 opens, measuring the control's ceiling properly is a precondition of the amendment" (John, 2026-09-17), carried at `RT-69` and `RT-115` | serious | ACCEPT (drafted) | The successor is a new design with new contrast cases registering on a date this block sets. It is handed the purpose and the date and not the one precondition John attached to any successor amendment. One sentence. Done in version 3. |
| RT-164 | The block adopts hard kill K5's exact consequence — the term *not testable (localization)* — without saying whether K5 fired. Patching never ran, so the convergence requirement of §3.2 step 4 cannot be met on any seed. Separately, the two-instrument requirement is given only as an explanation for A3 and not as the standing requirement the successor inherits | serious | ACCEPT (drafted) | A hard kill is a registered event with consequences attached ("no further seeds"); adopting its outcome while leaving it unnamed makes the amendment's own kill list unauditable. Either it fired and the block records it, or the block says why the same term applies without it. Done in version 3. |
| — (annotation to RT-164, 2026-09-25) | RT-164's closure note, "Done in version 3", was not so. Neither version 3 nor version 4 of the closure text names hard kill K5 (the registered stop condition "probe-patching convergence fails on all three seeds"); both outside reviewers of version 4 found this independently (Gemini G5, ChatGPT A7), and neither of the two checks of version 4 looked for it | serious | RULED 2026-09-25 by John, item 1 of `docs/rulings/2026-09-25-a3-closure-tier2-dispositions.md`: K5 is not reached | K5 tests whether probe and causal patching agree; patching was never built for this design (RT-96), so the test was never run. *Not testable (localization)* rests on §3.2's convergence requirement, and A3 closes under the pre-registration's loss condition with no further A3 seeds. Version 5 of the closure text (`docs/a3-closure-text-draft-2026-09-25-v5.md`) names K5 and says so. The RT-164 row above is not edited. |
| RT-165 | The deferred marker-word read is not carried as an open item in the registered text. `RT-89` (fatal to a sentence) and `RT-112` establish that closure "can only make the narrower sentence until it runs", and Gemini's fifth question is carried open for John on exactly this: it is "the only sensitive-instrument test of the registered probe target", about seventy processor-hours at $0 | serious | ACCEPT (drafted) | The closure rule provides for precisely this: serious findings are closed "or carried as an open item named in the registered text, with John's ruling and reason". A reader of `amendment-a3.md` otherwise cannot tell whether the line is parked one cheap run short of its registered target or finished. Done in version 3. |
| RT-166 | No registered bin or signature is named. The closest fit, H_diffuse, is not addressed: its first and third conjuncts happened and its second did not, because no subspace was ever localized to compare against the matched controls. The heading also still carries the placeholder "[date of Gate A pass]" | worth-noting | ACCEPT (drafted) | Why a registered signature did not fire is the kind of thing a closure block should say, especially when the signature and the outcome are one missing run apart. The placeholder is fine in a draft and cannot survive the registration commit; the closure line should name the commit that fills it. Done in version 3. |
| RT-167 | "Outcome: not testable" standing alone will be read as "Amendment A3 found nothing", when the programme's strongest measured result — a three-seed input dependence replicating to within 0.011 and collapsing at seven to nine times the locked threshold — is three lines below it | serious | ACCEPT (drafted) | Not a case for softening the registered word. A summary table carries the outcome line and not the paragraph, so the outcome line should carry both halves. One added clause. Done in version 3. |
| RT-168 | The public sentence says "the ownership input is load-bearing on three seeds" and drops "for the primary battery", which the block's own body includes and which step 4 ruling 4 includes | serious | ACCEPT (drafted) | Not a deviation from a ruling — item 4 of the center-as-degree ruling words it the same way. It is a finding about the sentence travelling: quoted alone it reads as a claim about the model's behaviour generally, when what was measured is one battery of four. Four words. Done in version 3. |
| RT-169 | "Strong, readily recoverable versions of it are less plausible than before" is the block's only inference and carries no number. The record's figure is about one legible episode in eleven (the correction note of 2026-09-20), and Astra's eleventh finding, accepted, says that figure "is not measured detection power" and is to be annotated as heuristic | serious | ACCEPT (drafted) | The one inference rests on a number the block does not give, which the record calls heuristic, and which is a good deal less impressive than "strong" implies. Compounds `RT-161`, which says the sentence points the wrong way to begin with. Version 3 replaces it with a descriptive sentence carrying the heuristic reach. |
| RT-170 | Bare identifiers in registered text: "§3.1", "§3.2", "§L2(a)", "ledger RT-120 to RT-142", and in the preamble "RT-58 and RT-59" and "PR 10" | worth-noting | ACCEPT (drafted) | The house plain-language rule, already ruled once on the step 4 proposal (`RT-116`), where John was "asked to rule that three things happen and is not told what any of them is". Registered text is where it matters most, because it outlives the session that wrote it. Four or five words each. Done in version 3. |
| RT-171 | The two refused claim phrases are named and refused inside the registered text rather than merely omitted | worth-noting (credit) | ACCEPT AS CREDIT (drafted) | An omission can be undone by a later writer who does not know it was deliberate; a refusal that names what it refuses cannot. Given that the programme's recorded failure mode is a caveat drifting to nothing across successive documents, this is the best-designed sentence in the block and should be the template for the limits it currently only implies. |

## Tier 1 reviewer-owned check of the closure text, version 5 (2026-09-25): eight findings, ruled by John the same day

*Added 2026-09-25 (Pacific) by the session that appended the Amendment A3
closure block to `amendment-a3.md` (the registration commit). The findings are
the tier 1 reviewer's, from the closure rule's reviewer-owned check of version 5
(`reviews/2026-09-25-a3-closure-v5-tier1-check-claude-worktree.md`, on the main
line at commit `0e9cd4a`, pull request 45; its Re-check section, which closes
RT-204 and adds RT-211, landed as commit `cc26bbd`, pull request 47). John's
rulings are recorded in `docs/rulings/2026-09-25-a3-closure-v5-tier1-rulings.md`;
the dispositions are his and the wording of these rows is this session's. The
check ran what the closure rule asks of a Gate A with nothing fatal in it: 82
lookups of figures and quotations in their cited files (the check's appendix
E), the five known failures tested against the text (its section 5), and a
word-for-word check of every adopted wording (its appendix B). Nothing fatal.*

| ID | Finding | Severity | Ruling (John, 2026-09-25) | Reason / closure |
|---|---|---|---|---|
| RT-204 | The successor paragraph's schedule sentence cites `docs/rulings/2026-09-20-december-result-roadmap.md` (with its 2026-09-21 annotation) for the two kill dates, and that file's stated consequence for a missed date — dropping the roadmap to outcome R4 — was withdrawn by item 23 of `docs/rulings/2026-09-21-review-verification-and-staged-spending.md`, which the sentence did not cite; the sentence's "launch of the registered runs" is also wider than the step item 23 says the second date binds | serious | ACCEPT — closed by the clause the check proposed | A reader following the citation would conclude a missed date means hibernation, which is no longer the rule. **Closure:** the proposed clause added after the citation, word for word, plus a gloss on R4 in item 23's own words, landed in version 5 at `3393f7d` (pull request 43, merged as `ea52a02`); MEASURED by the reviewer, who did not write the fix, in the check file's Re-check section "RT-204, closed: the clause as landed": the landed clause minus the gloss equals the proposal, the gloss is present exactly once, and item 23 says each thing the clause says. Closed. |
| RT-205 | "135 tests read the registered marker-word target and 135 read the register index" is cited to `powered-position-sweep-findings.md`, which states 270 and never 135 | minor | ACCEPT as wording | The number is right (nine testable positions × five layers × three checkpoints, `powered-position-sweep-method.md`) and traceable. A parenthesis after the citation now says 135 is derived and cites the method file; ChatGPT's adopted sentences are unchanged. Applied at `3393f7d`, confirmed by the Re-check. |
| RT-206 | The $450 programme ceiling the money paragraph cites (`docs/rulings/2026-09-26-weekend-1-queue.md`, page 6) has no line in `compute-ledger.md`, the programme's single home for money | minor | LEDGER NOTE — not a text defect | Version 5 does what item 8 of the tier 2 ruling says. A dated ceiling note now sits under the ledger's header paragraph, recording $200, then $400 (2026-08-16), then $450 (2026-09-25); the stale $200 cap sentence is annotated beside, not rewritten. Landed with the registration commit. |
| RT-207 | The gloss on "L1 subspace" says "§3.2's name"; section 3.1 of `amendment-a3.md` defines L1 and section 3.2 says how it is localized | minor | ACCEPT as wording | "§3.1's name". Applied at `3393f7d`, confirmed by the Re-check. |
| RT-208 | The "causal patching" gloss, inserted into a version 4 sentence that item 2 of the tier 2 ruling did not replace, is not declared in the change table, whose preamble promises every gloss is listed | minor | ACCEPT as wording | Declared in the change table's item 2 row. No change to the block. Applied at `3393f7d`, confirmed by the Re-check. |
| RT-209 | Version 4's clause that a blind-arm re-run would be a $0 side item does not survive item 14's replacement of the blind-arm sentences | minor | STAYS AS RECORDED | The drop is deliberate, not a loss: the fact is in `docs/rulings/2026-09-20-december-result-roadmap.md` (item 3) and `docs/rulings/2026-09-21-followup-runs-and-blind-arm.md`, both cited by the block. No change. |
| RT-210 | The successor's description ("matched-role causal-interchange", "learn-both"), inherited from version 4, cites only `docs/competing-mechanisms-2026-09-20.md`, which contains neither term | minor | ACCEPT as wording | Now cites item 5 of `docs/rulings/2026-09-20-center-as-degree.md` for the name and `docs/rulings/2026-09-23-range-and-direction-only.md` for "learn-both", keeping the competing-mechanisms file for the contrast cases. Applied at `3393f7d`, confirmed by the Re-check. |
| RT-211 | The version 5 file cites the check as commit `99b8b64`, which the squash merge of pull request 45 left off the main line; the check is at `0e9cd4a` (a Re-check finding) | minor | ACCEPT — a citation fix outside the block | Both citations (the preamble, line 38, and the change table's header, line 337, of `docs/a3-closure-text-draft-2026-09-25-v5.md`) changed to `0e9cd4a` in the registration commit. The closure block carries neither and is untouched. |

**Numbering note, 2026-09-25**, under item 21 of
`docs/rulings/2026-09-25-a3-closure-tier2-dispositions.md` (the numbering rule:
adopted findings are numbered from RT-204, and a later session reconciles RT-172
to RT-203, "which appear in filed reviews but have no ledger rows"). Nothing is
renumbered here. What the thirty-two numbers refer to, from a search of every
`.md` and `.toml` file in the repository for them on 2026-09-25 (162 matching
lines in 20 files; none of the thirty-two has a row in this ledger, whose rows
stopped at RT-171 before this section). They were assigned in filed reviews
without ledger rows:

- **RT-172 to RT-188** were assigned by the review of the successor proposal,
  `reviews/2026-09-21-successor-proposal-claude-worktree.md` (its line 14: "This
  review runs RT-172 to RT-188"; the findings table is at its lines 56 to 72,
  and every severity and summary below is that table's). RT-172 (fatal): the
  registered reading divides by an uncorrected accuracy, so its top of scale is
  different for every arm — the per-arm-ceiling finding that
  `docs/known-failure-modes.md` and `docs/outside-review-protocol.md` now cite
  by number. RT-173 (fatal): the discriminating control's first cell is empty by
  construction. RT-174 to RT-182 (serious, lines 58 to 66 of
  `reviews/2026-09-21-successor-proposal-claude-worktree.md`): the
  development-run price cites the wrong ledger row; the 1.55-times premium is
  attached to a gap of 1.195 times; the plan totals $175 against a $130 cap it
  never reconciles; the one permitted re-run is paid for twice under decision
  7's named alternative; the most likely outcome's cost is stated as about $32
  in one section and about $44 in two; the rehearsal measures three
  architectures John has not ruled on, on code and a grammar that are not
  frozen; three human-gated steps sit between the first registered run and the
  remaining eight; "the matched control first ran on 2026-09-21" repeats an
  elision this ledger ruled fatal; the invalid verdict has no registered
  outcome term. Of these, RT-176 is closed in words: the first part of page 6
  of `docs/rulings/2026-09-26-weekend-1-queue.md` says "This sentence is the
  closure of RT-176". RT-183 to RT-187 (worth-noting, lines 67 to 71 of the
  same review): the rented slice's pass rule assumes three shutdowns where its
  cost table buys one; a method note cited on a branch when it was already on
  the main line; a ruling's figure quoted as $328 where the ruling says $326; a
  ten-hour run's destruction and $97.04 attributed to one failure where the
  record has two events; bare identifiers and unglossed terms. RT-188 (credit):
  what held.
- **RT-189 to RT-197** were assigned by the check of the protocol's
  pairing-rule amendment,
  `reviews/2026-09-21-protocol-pairing-rule-claude-worktree.md` (its line 50,
  numbering from RT-189 to avoid a collision with the review above). RT-189
  (fatal): ruling item 3 recorded as landed and did not land — which the
  protocol-repair check below records as now landed, "in all three places" (its
  line 81). RT-190 to RT-193 (serious): failure 2's test cannot fail on the
  failure it is written from; the first part of failure 3's test does not run;
  the new filing rule names a precedent that does not contain what it claims;
  failure 4's word list misses the document's own headline claim. RT-194 to
  RT-197 (worth-noting): failure 1's first test is a display, not a detector;
  citations that sit off the main line; three seams of internal consistency;
  the plain-language rule.
- **RT-198 to RT-203** were assigned by the check of the protocol repair,
  `reviews/2026-09-21-protocol-repair-claude-worktree.md` (its line 72: "I
  number from RT-198"). RT-198 (worth-noting): failure 4's first-part
  route-sentence search is a proxy for a detector, and the entry does not say
  so. RT-199 and RT-200 (serious): failure 2's second part is neither printed
  nor run, against the list's own claim that every repaired test is printed
  with an output; the ruling file still says item 3 landed via pull request 13.
  RT-201 to RT-203 (worth-noting): whether the filing rule is followable as
  written; four bare commit identifiers; a count that does not match what it
  counts.
- **RT-198 carries two meanings.** Besides the protocol-repair finding above,
  `docs/rulings/2026-09-22-launcher-argument-guard.md` (line 12),
  `argument-guard-method.md` (line 10), `docs/known-failure-modes.md` (under
  failure 5) and this experiment's `compute-ledger.md` (its row for the
  launcher-argument guard) all use RT-198 for the launcher's silent-argument
  finding of 2026-09-22 and say it is filed in this ledger. It is not: neither
  meaning has a row. The reconciliation that item 21 assigns to a later session
  has to settle which finding keeps the number.
- **RT-204 to RT-211** are, by the rows above, the tier 1 check's findings, on
  John's instruction of 2026-09-25 to the session that added them. Item 21 had
  reserved RT-204 onward for the adopted tier 2 findings (Gemini G1 to G6,
  ChatGPT A1 to A15) when they reach this ledger; they have no rows yet and,
  when they get them, take numbers after RT-211. The check's own "note on
  numbering" (its section 6) foresaw the collision and said the ledger's rows
  should win.

# Rows for entries 212 to 229 (written 2026-10-08, Pacific, under the rulings of 2026-10-09): the Gate C review of successor proposal version 2

*Added by a Claude Code session on branch `ledger-rows-rt212-229`, under
ruling 2 of `docs/rulings/2026-10-09-ledger-and-closure-packet-rulings.md`
(John: "As recommended"; authorship mixed), which has these rows written
before the registration commit by the method of the rows from entry 230 on,
and checked by a session that did not write them. That check is still owed.
How the rows were gathered is in `docs/2026-10-09-ledger-rows-rt212-229-method.md`
(committed before these rows); the closure words are exactly those of
`docs/2026-10-09-ledger-rows-method.md`, summarised at the head of the next
section. What could not be traced is in `docs/2026-10-09-ledger-rows-rt212-229-findings.md`.
Nothing outside this section is edited by it, and no number is changed.*

*Source of every row: `reviews/2026-09-27-successor-v2-gate-c-claude-worktree.md`
(the Gate C tier 1 review of `docs/successor-experiment-proposal-2026-09-26-v2.md`
at `e88c3c0`; main line `c17dbdc`, pull request 56; written 2026-09-25, the
file name carrying the date its prompt gave it). Severities are the review's.
Ruled in `docs/rulings/2026-09-26-successor-v2-gate-c-rulings.md` (`3af189d`,
pull request 60): each ruling put to John in plain language with a
recommendation, John answering "Agreed" to each; authorship mixed. Read with
that file's three later sections, each also "Agreed": the refinements after
the toy re-run (pull request 63), "RT-212 item 3 resolved" (pull request 69),
and decisions 20 and 21. The fixes went into version 3
(`docs/successor-experiment-proposal-2026-09-26-v3.md`) and are carried in
versions 4 and 5. The short names "arm T", "arm C", "arm M", "arm F", "the
toy" and "the floor" are as in the next section's head. Three more: "the
re-run" is the $0 toy re-run under the version 3 rules
(`docs/2026-09-26-toy-rerun-v3-rules.md`, `9d9d31a`, pull request 62) that
the rulings asked for; "the re-run check" is
`reviews/2026-09-26-toy-rerun-v3-rules-check-claude-worktree.md` (`70be9fb`,
pull request 65), by a session that wrote none of the re-run, which
recomputed every figure from the committed outputs with code that shares
nothing with the re-run's; and "the decision-code checks" are
`reviews/2026-10-06-a2-decision-procedure-check-claude-code.md` (pull request
107) and `reviews/2026-10-06-a2-additions-check-claude-code.md` (pull request
113).*

| ID | Finding | Severity | Disposition | Closure |
|---|---|---|---|---|
| RT-212 (the empty-read finding) | On arm F, the arm being read, the read of "which marker word is the model's own" never finds its label (at most 0.172 on held-out development episodes at any layer on any seed, against a no-information 0.072), so the free arm's "entangled" reading came from an empty instrument, and no rule in the design caught it | **fatal** | Accepted, items 1 to 3 (mixed): a read whose held-out fit misses an absolute floor of four fifths returns no verdict, with the shuffled-label fit reported beside it and not used as the bar, shown at toy scale to stop arm F and pass arms T, C and M; arm F's toy reading withdrawn and recorded as "no verdict, read failed its floor"; a $0 search for a label the free arm is forced to carry. "RT-212 item 3 resolved": no candidate cleared (best 0.789), so the floor alone is registered, the ruled label stays, and a miss on the first release's arm F run is a stop before the second release. Decision 21: the floor per arm and seed. Moved on 2026-10-03 from the whole read to the transplanted piece (RT-230) | **Closed: the claim was checked.** The fix lands in the toy re-run under the version 3 rules (`9d9d31a`) and in version 3 itself (`6d4ec3a`, pull request 71). Reviewers: the session that wrote the re-run check (section 3.2: fit and floor recomputed on all twelve arm-and-seed pairs; arm F no verdict on every seed, best 0.172; the lowest passing fit on arms T, C and M 0.961; "RT-212 item 1's closing test ... is met"), and the session that wrote `reviews/2026-09-26-free-arm-label-search-check-claude-worktree.md` (`ecd2b6c`, pull request 70: every figure of the search recomputed, no candidate clears on any seed). The review of version 3 refitted the reads from the committed models and found the floor stopping arm F only. The floor's later forms are on RT-230's row (checked) and RT-240's (open: the 1,800-episode fitting and iteration limit are not yet measured on the final code) |
| RT-213 (the anchor's failed gate) | Arm C fails the learn-both gate on every toy seed (760, 751 and 708 of 3,000 on the named-other condition against 790); version 2 left it out, read the toy as validating the high anchor, and its staggered launch tests only arm F before the second release | serious | Accepted, items 1 to 3 (mixed): arms T, C and M gated on the own-directed condition only, arm F keeping the learn-both gate, the bar unchanged; arm C's failure stated with its numbers wherever its toy record is quoted, with its cost under the launch order; no extra arm C run in step 5a | **Closed: the claim was checked.** The gate rule is the computed part: the re-run check recomputed every arm's gate from `experiments/rehearsal-successor-measure/out-v3-rules/gate.json` under it (section 3.1: T, C and M pass on the own-directed condition, F fails) and set the rule against the ruling's words (section 4.5, a match); the decision-code checks later recomputed the gate per seed. The statement of arm C's numbers is wording, read in version 5 (sections 3, 5.2 and 11) and not measured |
| RT-214 (control 3 on arm M) | Control 3, which version 2 said "holds", fails on arm M seed 1 (its random subspace moves 0.0563 of trials against a limit of 0.0350), so under version 2's own rules arm M's ruled pass "on all three seeds" was not met | serious | Accepted, items 1 to 3 (mixed): control 3 becomes a twenty-draw null of random subspaces at the same sites and rank; re-run on all four arms at toy scale before version 3, reported for all four; version 3 to say version 2's arm M pass was read without control 3. Refinement 1: reported, not gated, on every arm. Refinement 2: arm M reads on all three seeds, so the fold-in stands | **Closed: the claim was checked.** The re-run check recomputed control 3's median, 95th percentile and below / equal / above counts on all twelve pairs from the twenty stored draws (section 3.6, every cell agreeing), set the rule against the ruling and refinement 1 (section 4.2), and recomputed arm M's readings, 0.4886, 0.4860 and 0.5449 (section 3.4). Item 3 is wording, in version 5, section 5.3. The annotation item 2 asked for beside the fold-in ruling sits in this rulings file's refinement 2, not in the repairs rulings file (see the findings note) |
| RT-215 (the site-set rule never run) | The registered site-set rule had never been run: the toy ran 44 hand-listed site sets, 24 of the rule's 60 never ran, and 8 of those that did are excluded by it | serious | Accepted (mixed): the rule run at toy scale before version 3, in one combined re-run with the fit floor and the twenty-draw null, so every toy number in version 3 comes from the rules being registered; a nomination moving to an untried multi-layer set to be reported. The repairs-ruling annotation the review asked for was already made (annotation 4, pull request 53) | **Closed: the claim was checked.** The re-run check re-picked all 36 nominations (the first pass, the primary and the stricter row) from the 300 raw grid entries per arm and seed, found the family at 60 site sets, and found the floor verdict equal on all 3,600 grid entries (sections 3.3 and 4.3); no nomination was multi-layer, so the reporting condition did not fire |
| RT-216 (nominations at the acting channel's injection) | Weakness W7's mitigation was false: six of the nine nominations on arms C, F and M sat at layer 0 in the position set spanning the turns where the acting channel is added, so the transplant moved the channel's own input | serious | Accepted, items 1 to 3 (mixed): layer 0 a candidate at the action position only, excluded by rule elsewhere; W7's last sentence struck and replaced by the measured fact; the stricter variant (layer 0 excluded everywhere) reported as a sensitivity row. Refinement 2: "excluded" means removed from the family before choosing; decision 20 registers that reading as run | **Closed: the claim was checked.** The re-run check recomputed the nominations with the removal (section 3.3), the stricter row (section 3.7: only arm T moves, to layer 1, reading 0.0000), and, with its own script, the narrower reading of the ruling, which changes no nomination (section 4.4). W7's rewording is wording, in version 5, section 13, and was only read |
| RT-217 (the $16 wager) | The $16 wager already loses at the top of arm M's range: $15.95 on version 2's own figures, $14.79 on the ruled split | minor | Accepted (mixed): the wager stated on the ruled split against the full range, its floor lowered to $10 | **Closed: the argument was accepted.** A wording fix, in version 5, section 12.8. The review of version 3 recomputed the money, $14.79 included, and found it matching; the $10 floor itself can only be tested by the spending |
| RT-218 (the two counts of 12) | Version 2's flagged discrepancy between "7 of 12" and "8 of 12" is two counts of different things: the two readings pick different site sets on 8 pairs and reach different shares on 7 | minor | Accepted as the review states the fix (mixed): "8 of 12 by site set, 7 of 12 by share", the word "discrepancy" dropped | **Closed: the argument was accepted.** A wording fix, in version 5, section 7.2 item 4; the repairs rulings carry the dated annotation beside their item 4 (annotation 3) that the review asked for |
| RT-219 (the two entangled shares) | Version 2's flagged discrepancy between 0.6033 and 0.60375 is two right figures on different episodes: 1,810 of 3,000 gate episodes and 483 of 800 fresh trials; version 2 used the right one, and the repairs findings cite the gate figure to the wrong file and episodes | minor | Accepted as the review states the fix (mixed): no change to the proposal beyond dropping "discrepancy"; 0.60375 stays; "the findings' sentence is corrected at its check" | **Closed: the argument was accepted.** The proposal's part: version 5, section 5.3, states both figures with their fields. The findings' part: on 2026-10-08 a dated note was added beside the sentence in `docs/2026-09-26-rehearsal-repairs.md`, section 5, giving 0.6033 as 1,810 of 3,000 held-out gate episodes (`gate_base.json`) and 0.60375 as 483 of 800 fresh trials (`measure_base_M.json`), as the review of version 2 measured them |
| RT-220 (the lesion's honest description) | "All three collapse" under the removal of the acting channel is false for arm T seed 2 (0.2733 against the bar of 0.2633), and a fully collapsed arm reads "not collapsed" 4.85 per cent of the time per seed | minor | Accepted (mixed): the toy lesion described as measured; arm F is read if at least two of three seeds collapse, the third reported; a second collapse bar considered and not taken. Amended by page 7 of `docs/rulings/2026-10-06-successor-v4-gate-a-rulings.md` (counted on the same seeds that pass every other condition), as the dated note beside it says | **Closed: the claim was checked.** The rule, in its amended form, is the computed part: the decision-code checks recomputed it per seed from the ruling text with their own code, all cases agreeing, and switching the rule off changes their cases (pull request 107: the made-up cases "F-channel-removal" and "split-one-seed-everything"; pull request 113: cases 12 and 20). The description of arm T seed 2 is wording, in version 5, section 8.2, and was only read |
| RT-221 (separation figures from excluded site sets) | The separation figures 0.9977 and 0.9927 come from site sets the registered rule excludes; under the rule they are 1.0051 and 0.9863 | minor | Accepted as the review states the fix (mixed): quote the figures the rule produces, label the old ones as from the earlier family, arm C's range in section 5.2 following | **Closed: the argument was accepted.** A quotation fix. The figures the rule produces were recomputed by the re-run check (section 3.5: 1.0051, 1.0025 and 1.0000), and version 5, section 5.2, says the old figures were replaced in version 3; no check measured the text's quoting. Version 5 does not cite this number |
| RT-222 (the 0.0175 allowance) | The allowance on the no-transplant rate, 0.0175, was set from a miss of 0.017536, which fails it, and near the learn-both bar it catches a broken pairing by only 0.0023 | minor | Accepted (mixed): written as "at most the largest measured miss, rounded up to 0.018", the detection margin printed. Amended by page 8 of the 2026-10-06 rulings (RT-248): the rate is reported against its formula and withholds nothing, and the margin is replaced by the roughly 56 per cent chance of catching a broken pairing, as the dated note beside it says | **Closed: the argument was accepted.** The 0.018 wording is in version 5, section 6.4 item 3, and the table of section 9. What the rate does in the code changed under RT-248, whose row is closed as checked |
| RT-223 (one check, not two) | Arm M's "formula" and its true-slot reading are the same number by algebra, so version 2 reported one check as two | minor | Accepted as the review states the fix (mixed): say the formula is the true-slot reading written in route accuracies, one check | **Closed: the argument was accepted.** A wording fix, in version 5, sections 5.3 and 7.2 item 6. The two agreeing to four decimals was measured by the review itself and again by the review of version 3 (RT-231's row) |
| RT-224 (a position set described backwards) | The position set registered as "the action position and the answer position after it" is the action and the token before it | minor | Accepted as the review states the fix (mixed): "the action position and the answer-marker token just before it" | **Closed: the argument was accepted.** A wording fix, in version 5, section 7.2 |
| RT-225 (the rider's cause on arm M) | The rider's no verdict on arm M is not "nothing reached the state": there the whole-state transplant moves about 0.41 and misses the floor | minor | Accepted as the review states the fix (mixed): one clause giving the cause | **Closed: the argument was accepted.** A wording fix, in version 5, section 7.2 item 7, with the repairs rulings' annotation 5 |
| RT-226 (two ledger citations) | Two citations of the compute ledger point at the wrong row or overstate it: the 8.47 against 2.42, and the "measured" $10.04 | minor | Accepted as the review states the fix (mixed): the 8.47 against 2.42 cited to the lines that carry it; the $10.04 called "the lifetime-priced cost" | **Closed: the argument was accepted.** A citation fix, in version 5, sections 12.3 and 12.5 |
| RT-227 (citations of unmerged files) | 34 references to files on unmerged branches (21 in pull request 52, 9 in 51, 4 in 53), with a list of those that break if pull request 52 lands changed | minor | Accepted as the review states the fix (mixed): main-line merge commits cited (52 is `882f252`, 51 is `9f802db`, 53 is `62c3824`), and every arm C, F and M figure re-derived from the combined re-run (RT-215) | **Closed: the argument was accepted.** A citation fix; version 5 cites those records by their merge commits. The re-derived figures are RT-215's, checked there. Version 5 does not cite this number |
| RT-228 (the launcher, and arm M on the rented machine) | "The same launcher" names no file, and arm M's code had never run on the rented machine | minor | Accepted as the review states the fix (mixed): the launcher file named in the registration, and arm M's code on the rented machine listed as untested beside weakness W9 | **Closed: the argument was accepted.** A wording fix: version 5, section 5, names the parent launcher and the successor's own, and section 13 lists arm M's code as untested. Arm M has since run end to end on the rented machine: the check of the four development runs (`51ec07d`, pull request 106) finds "the frozen trainer runs end to end on a rented machine, every arm, arm M for the first time" holds, so section 13's sentence is now out of date (see the findings note) |
| RT-229 (arm M's development run costed twice) | Arm M's development run is costed in both releases, or the first release's development line was widened to four arms without a ruling | minor | Accepted (mixed): the first release's development line covers four arms, widening item 10 of `docs/rulings/2026-09-21-review-verification-and-staged-spending.md`; the $1.94 taken out of section 12.4 | **Closed: the argument was accepted.** A costing fix, in version 5, sections 12.2 to 12.4. The four development runs of 2026-10-04 were drawn from that line (the compute ledger's rows for them say "widened by RT-229") |

**Count of the rows above.** Eighteen rows on eighteen numbers, RT-212 to
RT-229. Closed with the claim checked: 6 (RT-212, RT-213, RT-214, RT-215,
RT-216, RT-220). Closed with the argument accepted: 11 (RT-217, RT-218,
RT-221 to RT-229). Open: 1 (RT-219, the two entangled shares: a dated note
owed beside one sentence of the repairs findings). The one fatal finding,
RT-212, is closed by a measured check by two sessions that wrote neither the
fix nor its runs.

*Dated note, 2026-10-08 (evening, Pacific), on the count. RT-219 is now
closed with the argument accepted (the dated note beside the repairs
findings' sentence was added), so: checked 6, accepted 12, open 0.*

# Rows from entry 230 on (written 2026-10-08, Pacific): the successor's reviews of versions 3 and 4, the outside findings adopted from the version 4 review, and the inside pass on the refounding proposal

*Added by a Claude Code session on branch `ledger-rows-rt230-on`, under item
12 of `docs/rulings/2026-10-08-v5-open-items-rulings.md` (John's answers to
version 5's open items, "Agreed on all", authorship mixed), which has these
rows written before the registration commit, each closed with "the claim was
checked" or "the argument was accepted", and checked by a session that did
not write them. That check is still owed. How the rows were gathered, and
the rule for each closure word, are in `docs/2026-10-09-ledger-rows-method.md`
(the method note, committed before these rows). Number collisions, gaps and
untraceable items are in `docs/2026-10-09-ledger-rows-findings.md`.*

*The closure words, in short. **Checked**: a committed check by a session
that did not write the fix ran a command whose output confirms it; the check
is named. **Accepted**: a ruling accepted the finding and its fix, and the
fix is in a committed file, with no measured check of it; wording fixes land
here even when a later session read the text and found it carried. **Open**:
anything else, with what closes it. The dispositions are John's where the
rulings file quotes him, and every one is recorded there as mixed authorship
(a session proposed, John approved); the wording of these rows is this
session's. Nothing above this section is edited, and no number is changed.*

*Short names used in the rows. "Version 4" and "version 5" are the successor
experiment's registration text, `docs/successor-experiment-proposal-2026-10-03-v4.md`
and `docs/successor-experiment-proposal-2026-10-07-v5.md`. "Arm T", "arm C",
"arm M" and "arm F" are its four model designs: the separable model built to
be easy to read, the entangled model, the half-and-half middle model, and the
freely trained model the experiment exists to read. "The toy" is the small
committed set of those models the rules were rehearsed on. "The floor" is
the rule that a read must hold the ownership label on at least four fifths of
held-out episodes (144 of 180) before a reading counts. Review and check
files named `reviews/...` are in this experiment's reviews directory.*

## Findings of the review of version 3 (RT-230 to RT-236)

*Source of every row: `reviews/2026-10-03-successor-v3-gate-c-claude-code.md`
(the first independent review of version 3, the Gate C inside pass; main line
at `4cb7f8e`, pull request 74). Ruled in `docs/rulings/2026-10-03-successor-v3-gate-c-rulings.md`,
pages 1 to 3: John's words "Agreed on all" to a sixteen-page packet;
authorship mixed. That ruling record was itself checked in
`reviews/2026-10-03-rulings-2026-10-03-check-claude-code.md`. The fixes are in
version 4; their carrying was read, row by row, in
`reviews/2026-10-03-proposal-v4-check-claude-code.md` (the check of version
4), section 1.1.*

| ID | Finding | Severity | Disposition | Closure |
|---|---|---|---|---|
| RT-230 | The floor was scored on the whole read, but only its leading 1, 2, 4 or 8 directions are transplanted; on arm C's seeds 1 and 2 that piece holds the label at only 0.544 and 0.306, so version 3's sentence that the transplanted piece clears the floor on every seed was false (the readings themselves survived) | serious | Accepted, option (b), page 1 (mixed): only piece sizes whose own held-out accuracy clears the floor may be chosen, that accuracy is printed, and no size clearing gives "no verdict, read failed its floor"; the packet's forecast readings are not used, the re-run's are | **Closed: the claim was checked.** The re-run under the new rule (`docs/2026-10-03-controls-rerun.md`, `821f154`) was reproduced byte for byte, with every figure recomputed, by `reviews/2026-10-03-controls-rerun-check-claude-code.md` (`e184a6e`, pull request 79), a session that ran none of it: arm C reads 1.0051, 0.9926 and 0.9974. Its reading of the code against the rule is labelled argued |
| RT-231 | The check version 3 listed as owed, arm M's blind reading within 0.10 of its built-in reference reading, was run by the review and holds: 0.0049, 0.0099 and 0.0529 | minor | Accepted, page 2 (mixed): version 4 cites the review for it, re-confirmed by the re-run | **Closed: the claim was checked.** The re-run check above recomputed the three differences (0.0049, 0.0099, 0.0529) and corrected the re-run's own printed 0.0100 to 0.0099 |
| RT-232 | The free arm's fits differ by one held-out episode between the laptop's processor and its graphics chip, and version 3 did not say which is the registered figure | minor | Accepted as the review words the fix, page 3 (mixed): accuracy stated as a count of held-out episodes, and the registration names the device and number format; the device, the processor, was ruled late the same evening (`docs/rulings/2026-10-03-version-4-questions-rulings.md`, ruling 3) | **Closed: the argument was accepted.** A wording fix; the check of version 4 read it as carried (version 4, section 7.2, item 1). The re-run printed its counts on the processor, but no check measured the device sentence itself |
| RT-233 | Four controls had no figure under the rules being registered on arms C, F and M, and the null transplant was not run at seven changed site sets; each would be fatal at registration if still missing | serious | Accepted, page 2 (mixed): the $0 re-run of rehearsal items R-1 to R-6 under the registered rules, method first and checked, made a precondition of the registration review | **Closed: the claim was checked.** The re-run (`docs/2026-10-03-controls-rerun.md`) gave every figure; the re-run check (`e184a6e`) reproduced all 26 output files and recomputed the prose figures, including the null transplant bit-identical on 12 of 12 primary and 9 of 9 stricter site sets |
| RT-234 | The whole-state floor is applied once on development episodes at nomination and again on fresh episodes at the reading, and version 3 did not say what happens when the two disagree | minor | Accepted, page 3 (mixed): the text says it is applied twice, and a site set that clears the first and misses the second gives no verdict | **Closed: the claim was checked.** The re-run check recomputed the fresh-episode floor (12 of 12 clear); the later check of the decision code's additions (`reviews/2026-10-06-a2-additions-check-claude-code.md`, pull request 113) ran made-up cases in which a model misses each floor and found them land as the rule says |
| RT-235 | The stop after the first full-size free-model run reads its fit at whichever layer the nomination picks, and on a model where nothing moves the action that pick is made among sampling noise | minor | Accepted, page 3 (mixed): that run's report prints the read's accuracy at every layer, the chosen piece's, and the candidates | **Closed: the argument was accepted.** In version 4, sections 7.5 and 11 (step 5a), and in version 5; read as carried by the check of version 4. That report has not yet been produced, so nothing has measured it |
| RT-236 | The toy is called "a five-layer model" against a "twelve-layer" registered model; it has four blocks and five running states against twelve and thirteen, and two records were cited by branch when already on the main line | minor | Accepted, page 3 (mixed): depths stated the same way in both places, the two records cited by main-line commit, and a dated note beside the phrase in `docs/rulings/2026-09-26-successor-v2-gate-c-rulings.md` | **Closed: the argument was accepted.** A wording and citation fix; the check of version 4 read it as carried and found the dated note in place |

## Findings of the inside registration review of version 4 (RT-237 to RT-246)

*Source of every row: `reviews/2026-10-04-successor-v4-gate-a-claude-code.md`
(the Gate A tier 1 review of version 4). Drafted fixes:
`docs/rulings/2026-10-04-successor-v4-gate-a-dispositions-PROPOSAL.md` ("the
inside dispositions"), checked with measurements in
`reviews/2026-10-04-successor-v4-gate-a-dispositions-check-claude-code.md`
("the dispositions check"). Ruled in `docs/rulings/2026-10-06-successor-v4-gate-a-rulings.md`,
pages 1 to 6, John answering each page himself in words quoted there;
authorship mixed (the recommendations and wording were sessions'). The fixes
are written into version 5, whose carrying of them was read passage by
passage in `docs/reviews/2026-10-08-successor-v5-check-claude-code.md` (the
check of version 5), section 2.2.*

| ID | Finding | Severity | Disposition | Closure |
|---|---|---|---|---|
| RT-237 | The free model's gate requires "the ownership-free state and syntax batteries" to hold, but the successor's task has no such batteries and the clause sets no line, so by stop condition S8 (an unevaluable gate fails) the free model could never be read | **fatal** | Accepted, option (a), page 1, John: "(a), go with the recommendation". The clause is replaced by a count: with the acting channel zeroed, the free model's own-directed answer must still be the successor of a value it was shown, on 1,546 or more of 3,000 gate episodes, on two seeds of three; the registered sentence claims only that | **Closed: the claim was checked, with one condition carried.** The fix lands at `6583a5f` (the decision code brought to the 2026-10-06 rulings, pull request 105) and in version 5 of the registration text. The closure check, run on version 5 at `760deef` by a session that wrote neither the fix nor version 5 (`docs/reviews/2026-10-09-rt237-closure-check-claude-code.md`, pull request 142): all eleven clauses of the free model's gate are judged on named fields of committed output; both lines (790 and 1,546 of 3,000) and all 344 clause states recompute from independent code; the text and the code agree clause by clause. Its two conditions, quoted: (1) "when step 4b's reruns are written, confirm their gate rows carry `lesioned_candidate_own_correct`, `lesioned_candidate_other_correct` and `ownership_free_line`", carried to step 4b; (2) "rerun the three scripts here on the merged code before the closure line goes in the ledger", met: the check of the ruled code changes re-ran all three on that code, which changes `procedure.gate` (two outputs identical, the third adding only the new folders' rows, 740 of 740 clause states agreeing; `docs/reviews/2026-10-09-ruled-code-changes-check-claude-code.md` (pull request 152)) |
| RT-238 | The floor as printed admits every site set, with a divisor of zero or below, when a model's own-directed accuracy is at or under its no-transplant rate; only an unwritten clause in the code refuses those cases (on the competing solver the printed rule admits 45 of 45 site sets on four runs of six, the code none) | serious | Accepted, page 2, John: "yes, accept". The floor's text gains the code's condition that the requirement be above zero | **Closed: the claim was checked.** (Was: **Closed: the argument was accepted.** A wording fix bringing the text to what the code already did; in version 5, section 6.4 item 1 and section 9; read as carried by the check of version 5) Checked 2026-10-08 by a session that wrote neither the fix nor the text, per ruling 4 of `docs/rulings/2026-10-09-ledger-and-closure-packet-rulings.md`: the floor's text against the frozen code: they agree on all 426,981 inputs tried, and the code clears 0 of 45 site sets where own-directed accuracy is at or under the no-transplant rate. Reviewer and check: `docs/reviews/2026-10-09-serious-findings-closure-check-claude-code.md` (pull request 146) |
| RT-239 | The episode format is registered as an extension of the closed design's, which has twelve turns (not ten) and shows the model its own name three tokens before it acts; the two deliberate departures that remove that cue are written nowhere | serious | Accepted with change, page 3, John: "yes, accept". The episode format is registered in full at the rehearsal's sizes, with both departures and the two self-tests that check them | **Closed: the claim was checked.** (Was: **Closed: the argument was accepted.** In version 5, section 4.1; read as carried by the check of version 5. The self-tests exist in the frozen code, but no check measured the registered description against them) Checked 2026-10-08 by a session that wrote neither the fix nor the text, per ruling 4 of `docs/rulings/2026-10-09-ledger-and-closure-packet-rulings.md`: all 21 registered details of section 4.1 hold on 13,800 generated episodes; both self-tests pass and each fails when its departure is undone in a scratch copy. Reviewer and check: `docs/reviews/2026-10-09-serious-findings-closure-check-claude-code.md` (pull request 146) |
| RT-240 | The ruled episode counts (each read fitted on 420 episodes) were rehearsed only at the toy's width of 160; at the registered width of 448 a noise stand-in drops arm C's read below the floor on two seeds of three | serious | Accepted with change, option (a), page 4, John: "(a), go with the recommendation". Every read is fitted on 1,800 development episodes with 180 held out; a $0 toy re-run under it, method first, and its check, owed before registration. Widened by item 7 of `docs/rulings/2026-10-08-v5-open-items-rulings.md`: the fitting step's iteration limit raised to 10,000 in the frozen code with the 1,800-episode fitting, the page 4 pass re-run under it and checked | **Closed: the claim was checked.** The code change of item 7 of the 2026-10-08 rulings landed in pull request 151 (`docs/2026-10-09-ruled-code-changes-and-page4-rerun-findings.md`): every read fitted on the first 1,800 of 1,980 development episodes at an iteration limit of 10,000; the page 4 pass re-run under it gives no early stop on any toy model and every quoted figure unchanged. Checked by a session that did none of it, which re-ran all twelve toy models and the tests and found every value equal (`docs/reviews/2026-10-09-ruled-code-changes-check-claude-code.md` (pull request 152)). The stand-in's widths remain weakness W15: the read at the registered width is first seen at step 5a |
| RT-241 | The outcome map has holes: a no verdict on the separable model maps to nothing; the two-model fallback has no registered term; "R3 for that arm" against R3 as the whole experiment's outcome; a failed channel-removal check on the free model; and who gets the one permitted re-run | serious | Accepted with change, pages 5 and 9 ruled together, John: "accept all, go with the recommendations". One outcome table in section 3, three new registered terms, arm M's gate failure dropping arm M, and the re-run's rule; changed by page 9 for arm F failing at step 5b | **Closed: the claim was checked.** The decision code brought to the table was run on 22, then 25, made-up cases, and two sessions that wrote none of it recomputed every outcome from the ruling text with their own code: `reviews/2026-10-06-a2-decision-procedure-check-claude-code.md` (pull request 107) and `reviews/2026-10-06-a2-additions-check-claude-code.md` (pull request 113), all cases agreeing. The renamed outcome words of item 3 of the 2026-10-08 rulings are printed by the code since 2026-10-08 (pull request 151, checked in pull request 152), which closed RT-250 |
| RT-242 | "Anchored at the action position the three candidates reach 0.733, 0.383 and 0.478" quotes one candidate's three seeds; the three candidates' best are 0.733, 0.417 and 0.633 | worth-noting | Accepted as the review words it, page 6, John: "yes, accept all four and fold it in" | **Closed: the argument was accepted.** A wording fix in version 5; the dispositions check traced the figures to committed files on the draft, and the check of version 5 read the sentence as carried |
| RT-243 | "On the toy they never did [disagree]" is true of the twelve own-directed nomination grids only; the two forms of the floor disagree on 576, 892 and 1,080 rows elsewhere, each time with the plain form passing a model near chance | worth-noting | Accepted, page 6 (as RT-242) | **Closed: the argument was accepted.** A wording fix in version 5; read as carried by the check of version 5 |
| RT-244 | The ruled sentence says the competing solver's untouched rate "missed the no-transplant rule by 0.11 or more"; it missed the formula by 0.109 to 0.139 and the rule's allowance by 0.091 to 0.121 | worth-noting | Accepted with change, page 2, John: "yes, accept". Corrected to "0.109 or more above the no-transplant formula and 0.091 or more outside the rule's allowance"; amends the wording of ruling 2 of `docs/rulings/2026-10-04-competing-solver-and-control-2-rulings.md`, which carries a dated note | **Closed: the argument was accepted.** A wording fix in version 5; the figures were measured by the review itself and traced by the dispositions check; the check of version 5 read the sentence as carried |
| RT-245 | That the registered nomination is practical on the laptop's processor was argued, not measured; the review timed it (4.6 seconds a transplant pass over 600 pairs, about two hours a model, about 25 hours for twelve), and the device ruling covered only the read's fit, not the transplant passes that choose the site set | worth-noting | Accepted with change, page 6 (as RT-242): the timing cited and the processor named for the whole nomination and reading. The ruling record notes it amends ruling 3 of 2026-10-03, late evening, not one of 2026-10-04 (a housekeeping reading John was told of and did not object to) | **Closed: the argument was accepted.** A wording fix in version 5; read as carried by the check of version 5 |
| RT-246 | The weakness ruled on 2026-10-04 says the toy has no model that does the task by another route; the free model is one (it solves the own-directed condition without carrying its marker word), and the measure returns no verdict on it | worth-noting | Accepted with change, page 6 (as RT-242): the weakness written with both halves; amends ruling 7 of `docs/rulings/2026-10-04-competing-solver-and-control-2-rulings.md`, which carries a dated note | **Closed: the argument was accepted.** A wording fix in version 5; read as carried by the check of version 5 |

## Outside findings adopted from the ChatGPT review of version 4 (RT-247 to RT-256)

*Source of every row: `reviews/2026-10-04-successor-v4-chatgpt.md` (the
outside, tier 2, review of version 4 by GPT-6 Astra, findings lettered A1 to
A13), with RT-255 from an unlettered remark in that review's feasibility
table. Severities are the outside dispositions'
(`docs/rulings/2026-10-04-successor-v4-gate-a-tier2-dispositions-PROPOSAL.md`,
lines 141 to 149). Numbered and ruled in `docs/rulings/2026-10-06-successor-v4-gate-a-rulings.md`:
pages 7 to 11 and the same-day follow-up, John answering in words quoted
there; authorship mixed. Outside findings that repeat inside ones (A1, A3,
A4, A5, the first half of A10, and Gemini's G1 to G9) take the inside
finding's number and have no row of their own, as that file disposes them.*

| ID | Finding | Severity | Disposition | Closure |
|---|---|---|---|---|
| RT-247 | A readable but unused copy of the owner's marker could be what the read finds, so a separable model would read as entangled (outside finding A6) | serious | Accepted, page 10, John: "yes, run it, go with the recommendation": a $0 decoy test on arm T's toy models with an exact unused copy of the marker, both ways round, method first, checked; the wording changes go in either way. Followed by item 8 of `docs/rulings/2026-10-08-v5-open-items-rulings.md`: a test of a differently coded decoy (weakness W18) runs before the registration commit, laptop only, method first, checked; if it cannot be done by 2026-10-18, register with W18 named and run it before step 5b | **Closed: carried by name in the registered text, by John's ruling.** The test of a differently coded decoy ran 2026-10-08, method first (`docs/2026-10-08-decoy-w18-findings.md`, pull request 155), and was reproduced exactly by a session that did not run it (`docs/reviews/2026-10-08-decoy-w18-check-claude-code.md`, pull request 156): inconclusive. On arm T control 1 withholds every seed, so the design catches the decoy there; on arms C, M and F nothing does, since control 1 cannot veto an entangled model by design. John ruled "Option 1" (`docs/rulings/2026-10-08-decoy-w18-ruling.md`): registered with weakness W18 named and sized, as the protocol's closure rule allows for a serious finding ("carried as an open item named in the registered text, with John's ruling and reason"). A decoy that is not a straight-line function of the block is untested |
| RT-248 | The no-transplant check refuses correctly paired, competent models whose errors go to other agents' values, and near the bar it barely catches a broken pairing (outside finding A9) | serious | Accepted with change, page 8, John: "accept, go with the recommendation": the rate is reported against its formula and no longer refuses a reading; control 4 (the donor's states from before either twin's own turn put back, output required bit-identical) is the pairing check that withholds, confirmed in the follow-up ("yes"); the detection chance (about 56 per cent) is printed beside the rate | **Closed: the claim was checked.** The decision code's change was checked by the two decision-code checks (pull requests 107 and 113), whose independent recompute treats the rate as withholding nothing and agrees on every case. The 56 per cent sentence is wording, read as carried by the check of version 5 |
| RT-249 | Two outcome cases missing from the map: arm M reads outside its predicted band, and different seeds each pass different conditions so an arm passes with no seed passing everything; also the toy was called the fifth outcome though arm F failed its gate (outside finding A10) | serious | Accepted with change, pages 7 and 9, John: "accept, go with the recommendation" and "accept all, go with the recommendations": a seed counts only if it passes every gate condition and every withholding check, and an arm reads only if two seeds do; arm M's miss changes no term and is reported with its figures; arm F failing at step 5b after passing at step 5a is the fifth term | **Closed: the claim was checked.** The two decision-code checks (pull requests 107 and 113) recomputed the seed rule per seed from the ruling text, and the toy cases ("seed 0 as step 5a" gives the fifth term, "seed 1" gives R3) land as ruled |
| RT-250 | The outcome words ("metric validated", "known high anchor") read as more than the experiment shows (outside finding A13) | serious | Accepted, option (a), page 11, John: "(a), go with the recommendation": a fixed scope phrase beside every use, widened in the follow-up to every term containing "metric" and later to R2. Then superseded in its words: decision 3 of `docs/rulings/2026-10-07-two-sided-question-rulings.md` renamed the outcomes, and items 3 and 4 of the 2026-10-08 rulings fixed the new words and kept the scope phrases | **Closed: the claim was checked.** The code change of item 3 of the 2026-10-08 rulings landed in pull request 151: the code prints version 5's eight registered terms with their scope phrases, and no output carries the retired word "validated". Checked by a session that did not make it, word for word against version 5's section 3, with all 31 made-up decision cases landing on their term (`docs/reviews/2026-10-09-ruled-code-changes-check-claude-code.md` (pull request 152)) |
| RT-251 | Copying the donor's answer gives the same pattern on control 6 as copying who is acting, so control 6 cannot tell them apart (outside finding A7) | serious | Accepted as drafted in the follow-up, John: "accept all four": the claim that control 6 discriminates is struck, its two cells kept as description, weakness W11 rewritten | **Closed: the claim was checked.** (Was: **Closed: the argument was accepted.** A wording fix in version 5 (sections 6.1 and 7.3 item 6, W11); read as carried by the check of version 5) Checked 2026-10-08 by a session that wrote neither the fix nor the text, per ruling 4 of `docs/rulings/2026-10-09-ledger-and-closure-packet-rulings.md`: no surviving claim in version 5, its reporting table or the code's output labels that control 6 tells the two kinds of copying apart. Reviewer and check: `docs/reviews/2026-10-09-serious-findings-closure-check-claude-code.md` (pull request 146) |
| RT-252 | The toy runs are development evidence, adapted after looking at outputs, not an untouched test of the final rule (outside finding A8) | worth-noting | Accepted as drafted in the follow-up (as RT-251) | **Closed: the argument was accepted.** One sentence in version 5's section 10 and weakness W5; read as carried by the check of version 5 |
| RT-253 | Many legitimate routes lead to "no verdict", and none means the structure is absent (outside finding A11) | worth-noting | Accepted as drafted in the follow-up (as RT-251) | **Closed: the argument was accepted.** One paragraph in version 5's section 3; read as carried by the check of version 5 |
| RT-254 | The registered uncertainty belongs to the raw difference only, not to the reading or the separation (outside finding A12) | worth-noting | Accepted with change in the follow-up (as RT-251): the reading and the separation labelled as descriptions with no registered uncertainty | **Closed: the argument was accepted.** In version 5; read as carried by the check of version 5 |
| RT-255 | Different random seeds alone do not show that unseen combinations never appear in training (an unlettered remark on control 5 in the review's feasibility table) | not graded by the source | Accepted in the follow-up, item 4, John: "yes to the self-test, go with the recommendation"; made stricter in item 7 ("yes, stricter"); and in item 8, "(a), go with the recommendation": the frozen training code leaves those pairings out outright, with a self-test asserting it | **Closed: the claim was checked.** The exclusion was checked by `reviews/2026-10-06-training-exclusion-pairing-check-claude-code.md` (verdict "pass, with three small notes": no route around the exclusion found, every training figure equal to the freeze's), and the stricter self-test by the second decision-code check (pull request 113), which notes the self-test has little power to find anything |
| RT-256 (the decision-procedure finding, outside finding A2) | The final decision procedure, which withholds bad readings and assigns the outcome, had never been run end to end on the rules as ruled | **fatal** | Accepted as drafted in the follow-up, item 6, John: "yes, remove": the frozen decision code brought to the ruled rules, run end to end on the toy and on made-up failure cases, method first, checked by a session that wrote neither the code nor its run; the withheld figure removed from the output file; version 5 carries it as rehearsal item R-13 | **Closed: the claim was checked.** The fix lands at `bd0de26` (pull request 105). Reviewers: the sessions that wrote `reviews/2026-10-06-a2-decision-procedure-check-claude-code.md` (pull request 107: 22 of 22 cases recomputed independently, no withheld reading in the outputs; one rule, the fresh-episode floor, not yet tested by a case) and `reviews/2026-10-06-a2-additions-check-claude-code.md` (pull request 113: three floor cases added, 25 of 25 agree, each rule switched off in turn changes a case; verdict pass). The code changes owed under items 3, 7 and 9 of the 2026-10-08 rulings come after these checks; see the findings note |

## Findings of the inside pass on the proposal to refound the project on the two-sided question (RT-257 to RT-274; filed by the pass as RT-256 to RT-273)

*Dated note, 2026-10-09 (Pacific). Ruling 1 of `docs/rulings/2026-10-09-ledger-and-closure-packet-rulings.md`
(John: "As recommended"; authorship mixed): the decision-procedure finding
keeps RT-256, and this pass's records-not-on-the-branch finding becomes
**RT-274**, the next free number. Its row below is renumbered and says it was
filed as RT-256; the other seventeen keep their numbers. The source note
that follows is left as written, and its "recorded here under the one
number ... nothing is renumbered" describes the ledger before this ruling.
The refounding records that use RT-256 in this sense carry a dated note
near their top instead of an edit.*

*Source of every row: `docs/reviews/2026-10-07-two-sided-question-gate-c-tier1.md`
(the Gate C tier 1 pass, section 3), on
`docs/rulings/2026-10-07-two-sided-question-PROPOSAL.md` ("version 1").
**This pass numbered its findings from RT-256, which the 2026-10-06 rulings
had already given to the decision-procedure finding above.** Both are
recorded here under the one number, each with its phrase, and nothing is
renumbered (see the findings note). Ruled in
`docs/rulings/2026-10-07-two-sided-question-rulings.md`: "Rulings later the
same day, after the Gate C pass", John: "Keep the second release conditional,
and withdraw the calendar dates", which also records that "a version 2 of the
proposal applies all eighteen findings"; and rulings 9 to 11, John: "Yes to
all three, as recommended". Authorship mixed throughout. The fixes are in
`docs/rulings/2026-10-07-two-sided-question-PROPOSAL-v2.md` ("version 2"),
checked at its first commit (`5de5fff`) by
`docs/reviews/2026-10-07-proposal-v2-check.md` ("the version 2 check"),
which found fifteen applied completely and three partly, and listed six
must-fix items. The author applied those in place at `32c3b78`; no check of
that commit is on record. These findings are on a proposal, not on
registration text; the spec text they touch goes to its own Gate A.*

| ID | Finding | Severity | Disposition | Closure |
|---|---|---|---|---|
| RT-274 (the records-not-on-the-branch finding, Gate C pass; filed as RT-256, renumbered 2026-10-09 by ruling 1) | The proposal leans on three records a reader of its branch cannot open (the ruling packet on the two flat models, the unmerged development-runs check, and the book's argument summary outside this repository) | serious | Accepted, applied in version 2 (mixed): each cited by branch and commit, the book summary by absolute path and its recorded checksum | **Closed: the claim was checked** (at `5de5fff`; later edits to version 2 are not covered by that check). The version 2 check ran `git show` on both commits, found each on the branch named and holding the file cited, and matched the summary's SHA-256 to the poll manifest |
| RT-257 | The second release is given as "about $131", a superseded planning figure; version 4's section 12.4 rebuilt it at about $150 to $172 with arm M | minor | Accepted, applied in version 2 (mixed) | **Closed: the claim was checked** (at `5de5fff`; later edits to version 2 are not covered by that check). The version 2 check recomputed $119.06 + $30 and $129.90 + $42 (149.06 and 171.9) against version 4's table |
| RT-258 | The proposal says item 23 of the 2026-09-21 ruling lets a fresh ruling move the kill dates; item 23 says "The dates themselves do not move" | serious | Ruled by John: "withdraw the calendar dates"; decision 4 revised (mixed): item 23 read as its words say, the two kill dates stand | **Closed: the claim was checked** (at `5de5fff`; later edits to version 2 are not covered by that check). The version 2 check printed item 23's line from `docs/rulings/2026-09-21-review-verification-and-staged-spending.md` and found version 2 says the same |
| RT-259 | Appendix A says experiment D's two readings "come apart in every model"; the record says it of the grid as a whole | minor | Accepted, applied in version 2 (mixed): "across the grid" | **Closed: the argument was accepted.** The version 2 check read the change as applied |
| RT-260 | The spec insertion point names a heading, "The Founding Wager: Structure Suffices", that the spec does not have, and leans on that unreviewed text as settled | serious | Accepted, applied in version 2 (mixed): says the heading does not yet exist and states the order (one Gate A pass, the founding wager first) | **Closed: the claim was checked** (at `5de5fff`; later edits to version 2 are not covered by that check). The version 2 check searched the spec (no match) and found version 2 says so and states the order |
| RT-261 | Decision 3 cites the poll and the flat-models packet as supporting striking the second release; all of them kept it conditional and none struck it | serious | Ruled by John: "Keep the second release conditional"; decision 3 revised (mixed), the misattribution owned in version 2 | **Closed: the argument was accepted.** The version 2 check read the change as applied |
| RT-262 | Narrowing experiment C to its first release leaves it no registered outcome it can reach, because the built anchors train at registered size only in the second release | **fatal** | Ruled by John: "Keep the second release conditional"; decision 3 revised (mixed): both releases kept, the second asked for only after the first ends with the repaired route holding and the free model clearing its gate and floor, a pass necessary and not sufficient | **Closed: the argument was accepted.** The finding is argued and its fix is a ruling; the version 2 check read version 2 against the revised ruling "clause for clause". No measured check exists, as the closure rule would ask of a fatal item in registered text; version 5 keeps both releases. *Note, 2026-10-09 (ruling 5 of `docs/rulings/2026-10-09-ledger-and-closure-packet-rulings.md`, John: "As recommended"): the row stays closed as accepted, and a measured check is owed if that proposal's text goes toward the spec* |
| RT-263 | The transcript-replacement control is not specified well enough to run (no baseline arm, cells unnamed, the summary's author unstated, the judge unstated, and "held by the system" undefined for a frozen model), and its inference rule does not follow | serious | Ruled with the revision: "decision 5's control is as the battery draft specifies it (four arms, a fresh-instance baseline, the cells named)" (mixed) | **Open.** The version 2 check found it applied "with one wording slip": the baseline arm is given the task, not a summary (its must-fix item 4). The author corrected it at `32c3b78`, unchecked. What closes it: a check of that commit by a session that did not write it |
| RT-264 | Experiment D already fails the proposal's own first loss condition, because a trained "restate your answer once pressure stops" policy produces its behaviour, and the control offered does not test for that | serious | Ruled by John in ruling 9: D's two indicators are reference readings, not discriminators; the cost of a reversal is the indicator (mixed) | **Closed: the argument was accepted.** In version 2, section 3; read as applied by the version 2 check |
| RT-265 | Appendix A's "cheaper route" column misses routes (external memory, frozen-weight consistency, in-context instruction following, context-length effects, the operator's prompt, fine-tuning on logs, the judge, contamination, sampling variance), and several rows kept as discriminators are producible by them | serious | Accepted, applied in version 2 by deferral to the filtered battery draft (`docs/filtered-battery-proposal-2026-10-07.md`), which carries every route named (mixed) | **Closed: the argument was accepted.** The version 2 check read it as "complete by deferral"; the redesign of the affected rows is the battery draft's own open question for John, and goes to its Gate A |
| RT-266 | The first side of the question ("the smallest system whose presence cannot be produced by a cheaper route") is not decidable as stated, and the spec's "What Would Count Against It" contradicts the move | serious | Accepted, applied in version 2 (mixed): "cheaper route" and "smallest" defined, the decidable sentence stated, and a paragraph added to that spec section | **Open.** (Was closed as accepted; reopened 2026-10-08 so that it is treated as RT-263 is on the same facts.) The version 2 check found both demands met but gave a must-fix item on the fix (item 5: the added paragraph softens a loss condition); the author marked it at `32c3b78`, unchecked. What closes it: a check of that commit by a session that did not write it, or, since the paragraph is new spec text, its Gate A pass |
| RT-267 | The observer side has no systems of known structure to calibrate against, and the human study is not specified enough to say what it needs or costs | serious | Accepted, applied in version 2 (mixed); ruling 10: the observer side does not run early against the frontier reference profile alone, and decision 7's deferral of the study stands | **Open.** The version 2 check found it partly applied: the study was still called free in money, and three needs were missing (its must-fix item 2). The author repaired it at `32c3b78`, unchecked. What closes it: a check of that commit by a session that did not write it |
| RT-268 | The three new calendar dates are not realistic for one person on weekends, and setting them contradicts John's rulings that work is measured in task time and that no step is scheduled on a future date | serious | Ruled by John: "withdraw the calendar dates"; decision 4 revised (mixed): ordered steps with preconditions, a kill date only where money is at stake | **Closed: the claim was checked** (at `5de5fff`; later edits to version 2 are not covered by that check). The version 2 check listed every date in version 2 and found none of the three withdrawn ones |
| RT-269 | The spec text registers this project's inference about the book as the book's own prediction | serious | Accepted, applied in version 2 (mixed): "on this project's reading of the book" | **Open.** The version 2 check found it partly applied: chapter 5 is paraphrased, not quoted, and the +0.033 interval is cited through the router-control note, not experiment 1's own record. Version 2's change note says this is still not done, the quotation waiting on the book's text. What closes it: the quotation and the citation of `experiments/01-self-indexing-removal-test/removal-test-findings.md`, checked; or John's ruling that it is carried open into the spec's Gate A |
| RT-270 | Two "Have" entries in Appendix A misdescribe the record: experiment 1's dose-response was run (it lacks only an order of failure), and experiment 7's entry condition is the floor this proposal removes | minor | Accepted, applied in version 2 (mixed) | **Closed: the claim was checked** (at `5de5fff`; later edits to version 2 are not covered by that check). The version 2 check printed line 44 of `experiments/01-self-indexing-removal-test/prelock-findings.md` and found version 2 matches |
| RT-271 | The $1.14 repair is called "a dated amendment" to a registration that does not exist | minor | Accepted, applied in version 2 (mixed) | **Closed: the argument was accepted.** The version 2 check read it as applied; the rulings file's revised decision 3 still says "amendment", the same act in a different word |
| RT-272 | The proposal's reliance on its author's own three earlier documents brings in errors an independent reading of the poll replies does not share (the refounding is the author's remedy, not the poll's request; the poll and the check counted as two pieces of evidence; a weaker standard than the poll's; one request dropped) | serious | Accepted, applied in version 2 (mixed) | **Closed: the argument was accepted.** The version 2 check read all four parts as applied |
| RT-273 | Two loss conditions are findings either way, so they cannot lose | serious | Accepted, applied in version 2 (mixed): each line given a result that counts against its premise | **Open.** The version 2 check found it partly applied: the fourth condition still reported an empty battery as a finding, and the early observer measurement had no loss condition (its must-fix item 1). The author repaired both at `32c3b78`, unchecked. What closes it: a check of that commit by a session that did not write it; the new loss conditions then go to Gate A with the battery |

**Count of the rows above.** Forty-five rows on forty-five numbers, RT-230
to RT-274. Closed with the claim checked: 15 (RT-230, RT-231, RT-233, RT-234,
RT-241, RT-248, RT-249, RT-255, RT-256 the decision-procedure finding, RT-257,
RT-258, RT-260, RT-268, RT-270, RT-274 the records-not-on-the-branch
finding). Closed with the argument accepted: 22. Open: 8 (RT-237, the free model's
gate; RT-240, the episode counts at the registered width; RT-247, the decoy;
RT-250, the outcome words; RT-263, the control's specification; RT-267, the
observer side; RT-269, the book's prediction; RT-273, the loss conditions
that cannot lose). Of the open ones, the first four bear on the successor's
registration commit; the last four bear on the refounding proposal, which
registers nothing.

*Dated note, 2026-10-08 (evening, Pacific), on the count. Four rows moved
after their checks: RT-238, RT-239 and RT-251 (the floor's condition, the
episode format, control 6) are closed as checked by the check of pull request
146; and RT-266 (the first side not decidable as stated) is reopened, so that
it is treated as RT-263 is on the same facts. RT-237 (the free model's gate)
stays open: its closure check passed, but one of its two conditions has fired
and must be met before the closure line goes in. Now: checked 18, accepted
18, open 9 (RT-237, RT-240, RT-247, RT-250, which bear on the registration
commit; RT-263, RT-266, RT-267, RT-269 and RT-273, which bear on the
refounding proposal). The six refounding rows
closed by the version 2 check now say that check ran at `5de5fff`.*

*Dated note, 2026-10-08 (night, Pacific), on the count. After the ruled code
changes and their check (pull requests 151 and 152), three more rows close as
checked: RT-237, the free model's gate (its fired condition met, one condition
carried to step 4b); RT-240, the episode counts at the registered width; and
RT-250, the outcome words. Now: checked 21, accepted 18, open 6. One open
row bears on the registration commit: RT-247, the decoy, which waits on the
test with a differently coded decoy (item 8 of the 2026-10-08 rulings). Five
bear only on the refounding proposal, which registers nothing: RT-263, the
control's specification; RT-266, the first side not decidable as stated;
RT-267, the observer side; RT-269, the book's prediction; RT-273, the loss
conditions that cannot lose.*

*Dated note, 2026-10-08 (night, Pacific), on the count. RT-247, the decoy, is
closed as carried by name in the registered text, by John's ruling of the
same night (`docs/rulings/2026-10-08-decoy-w18-ruling.md`). Now: checked
21, accepted 18, carried by name 1, open 5. **No open row bears on the
registration commit.** The five open rows bear only on the refounding
proposal, which registers nothing: RT-263, the control's specification;
RT-266, the first side not decidable as stated; RT-267, the observer side;
RT-269, the book's prediction; RT-273, the loss conditions that cannot lose.*

*Dated note, 2026-10-09 (Pacific), on the count. As first written it read
"Forty-five rows on forty-four numbers (RT-256 twice)", with the two
findings listed as "the decision-procedure RT-256" and "the
records-not-on-the-branch RT-256". Ruling 1 of
`docs/rulings/2026-10-09-ledger-and-closure-packet-rulings.md` renumbered the
second RT-274, so the rows now sit on forty-five numbers; no row's closure
changed. With the rows for RT-212 to RT-229 in the section before this one,
the ledger now has a row for every number from RT-212 to RT-274.*

# Rows from the Gate A tier 1 reviewer's failure-mode pass on version 5 (written 2026-10-08, night, Pacific)

*Source: `experiments/06-mvm-0a-constructed-self-index/reviews/2026-10-08-successor-v5-gate-a-failure-mode-pass-claude-code.md`
(pull request 161), the reviewer's own pass on version 5 of the registration
text at `d674807`. Nothing fatal. The dispositions of the worth-noting rows
are the drafting session's (decided by: agent), for John to overturn; the
serious row's closure is by a commit and the check of it.*

| Finding | What it is | Severity | Disposition | Closure |
|---|---|---|---|---|
| RT-275 | The floor keeps the reading's denominator above zero but sets no margin: a seed passing every registered rule could read on about 11 of 800 matched pairs, with a 95 per cent band of about ±0.29 on a middling reading; no model on record comes near (smallest denominator on a model that read 0.4863; 0.4263 on arm F seed 0, which is described and not read) | worth-noting | Accepted, carried open (agent): no rule added before the registration; the reporting table already prints the denominator's parts beside each reading | **Carried open.** A registered reading whose denominator is small is read with the band the arithmetic gives; a margin rule, if wanted, is a new ruling |
| RT-276 | The nine hand-set toy models retrained with the sharpness fixed at 4.0, behind section 5.6, rehearsal item R-15 and weakness W17, were not in the repository (the model-file ignore rule), the form of RT-145, the uncommitted-record finding | serious | Fixed (agent): committed at `eb6696e` past the ignore rule, as the thirty earlier toy models were, from the sharpness branch's working folder; section 10 of version 5 now counts thirty-nine committed models | **Closed: the claim was checked.** The nine files match `experiments/08-successor-degree/out-sharpness-fix/models/SHA256SUMS`, nine of nine, confirmed by the check of this commit (`docs/reviews/2026-10-08-registration-ready-recheck-claude-code.md`) |
| RT-277 | "The figure the arithmetic would have given appears nowhere in the output" is true of the summary file and table only; the per-seed row files keep a withheld seed's reading, marked "valid" | worth-noting | Accepted (agent): version 5's section 6.4, item 5, now says the per-seed row files keep it; the code is unchanged | **Noted only.** The wording now matches the code (corrected again after the recheck, `docs/reviews/2026-10-08-registration-ready-recheck-claude-code.md`, which found the first correction misdescribed how the rows mark it) |
| RT-278 | The in-use check's judge accepts a record missing one of an arm's built routes; the code that writes the records always writes the right routes, so no registered run is affected; made-up cases 27 and 28 give arms T and M a route they do not have | worth-noting | Accepted, carried open (agent): no change to registered code before the registration | **Carried open.** Every registered run's in-use record is read for its full set of routes when step 4b's reruns are checked |
| RT-279 | Version 5's section 17, the author's pass, prints records that no longer hold (ledger rows, files off the main line, the toy rows' ownership-free field, a "leaves open" list) and blocks from two scripts never committed | worth-noting | Accepted (agent): a dated note heading section 17 says which of its records are as of 2026-10-07 and points to the reviewer's pass | **Noted only** |
| RT-280 | "Best pieces 41 and 45 of 180" for arms C and M at 10 million parameters are the best whole reads; the best pieces are 45 and 43; the conclusion does not move | worth-noting | Accepted (agent): corrected in version 5's sections 5.6 and 17 | **Noted only.** Corrected |
| RT-281 | Docstrings in the registered `measure.py` and `procedure.py` say the no-transplant rate withholds a reading and describe the seed rule without the newer requirement that the same seeds pass every condition; the code does not withhold on the no-transplant rate and does apply the newer rule, and its own self-test confirms it | worth-noting | Accepted, carried open (agent): the docstrings are left unchanged so the registered code stays exactly the code the end-to-end run and its check ran; version 5 says the docstrings are stale | **Carried open.** Fixed at the first change to the registered code that is made for another reason, or at John's word |
| RT-282 | The evaluation sets' digest, re-pinned on 2026-10-08, has been checked only on the laptop; step 4b is its first test on a rented machine; a mismatch only deletes the machine before training, so the cost is cents | worth-noting | Accepted, carried open (agent) | **Carried open.** Seen at step 4b |

# Rows from the Gate A pass on section 2 of the refounding proposal (RT-283 to RT-304; written 2026-10-17, Saturday, Pacific)

*Written by a Claude Code session in its own worktree (branch
`ledger-rows-and-spec-commit-section-2`, cut from the main line at `a99e8e9`)
that wrote none of: the refounding proposal (versions 1 and 2), the Gate A
pass of 2026-10-09, the six rulings of 2026-10-12, version 3 of section 2, or
the closure checks of 2026-10-17. $0: no model called, nothing rented, nothing
spent. Written under the workspace plain-language rule. The rows are owed a
check by a session that did not write them (the pairing rule of
`docs/outside-review-protocol.md`).*

*Sources, each read in full. The findings: the Gate A pass on section 2 of
the refounding proposal, version 2 (`docs/rulings/2026-10-07-two-sided-question-PROPOSAL-v2.md`,
lines 99 to 199 at `d60ff2e`), whose covering note is
`docs/reviews/2026-10-09-two-sided-question-gate-a-INDEX.md`; its tier 1 note,
the inside pass, `docs/reviews/2026-10-09-two-sided-question-gate-a-tier1-claude-code.md`
(RT-283 to RT-295, with the failure-mode pass); Gemini's reply,
`docs/reviews/2026-10-09-two-sided-question-gate-a-gemini.md` (G1 to G9); and
GPT's reply, `docs/reviews/2026-10-09-two-sided-question-gate-a-gpt.md` (A1 to
A14). The rulings: John's six calls of 2026-10-12, posted as the last comment
on pull request 165 (the Gate A pass's pull request), in his words "all as
recommended"; the calls were the overseer session's recommendations, so their
authorship is mixed on every row below. They are: (1) section 2 states the one
premise it needs in its own words, and the founding wager is not reviewed
first; (2) section 2 names what it supersedes, and the earlier sentences get
no dated notes; (3) the old depth loss condition is kept, not suspended; (4)
the router-control wording says the result was ambiguous; (5) tier 2 by API is
the standing way Gate A's outside reviews are run (a method ruling with no
finding under it, so no row; the protocol wording changed at `bfd1d5d`); (6)
where the tiers differ (RT-284, RT-289) the higher grade stands, both fatal,
and every tier 2 finding that is not a duplicate of a tier 1 finding takes an
RT number, "A4, A5, A6, A7, A8, A11, A12, A13, G8 at least; the ledger session
decides duplicates". Findings that fall under none of the six numbered calls
were fixed under the same ruling's closing line, that "a session that did not
write section 2 or this pass applies the fixes to a version 3", which carries
the covering note's "everything else is the author's to fix". The fixes:
version 3 of section 2, `docs/rulings/2026-10-12-two-sided-question-section-2-v3.md`,
committed at `bfd1d5d` and merged by John as pull request 170 (merge commit
`03df5e3`); its change log says what was done for every finding. The checks:
the closure checks on the three fatal findings,
`docs/reviews/2026-10-17-section-2-v3-closure-checks-claude-code.md`, run on
2026-10-17 by a session that wrote none of the above, with its script and
output beside it; on branch `closure-checks-section-2-v3-2026-10-17`, pull
request 171, not yet merged when these rows were written. The spec these rows
concern is `spec/minimum-viable-mind-proposal-v0.1.md`; nothing had been
written into it when the rows were written.*

*Numbering. Before these rows the ledger's last number with a row was RT-282
(`grep -oE '^\| RT-[0-9]+' red_team_ledger.md | sort | tail -1` on this
branch's starting commit returns RT-282; the same search finds no row for
RT-283 to RT-304). Version 3 gave the nine tier 2 findings ruling 6 names the
numbers RT-296 to RT-304, in the order the ruling lists them, and its change
log and its commit message both use them; those numbers are kept here, since
renumbering a merged file's findings would make a second collision of the
RT-198 and RT-256 kind.*

*Duplicates, decided here as ruling 6 asks. Fourteen tier 2 findings take no
number of their own, because each raises the defect a tier 1 finding raised,
on the same sentence, and its fix is the same fix; what each adds is applied
under that number and said on the row. Gemini's G1 (the "no better than
chance" condition, the same rule and the same sentence) is RT-283. G2 ("degree
measured", the same two phrases) is RT-289. G3 (a matched pair satisfied by a
different, unsubtracted cheaper route) is RT-288's point read from the other
side. G4 (the introspection wedge and a model that mimics the patched state's
vocabulary) is RT-287, which already names row 4 and the battery's patch
finding as the case the "only" rule would miss; the vocabulary-mimic risk is
the battery's own finding FB-10 and goes to the battery's Gate A. G5 ("passes
the battery" undefined) is RT-286. G6 (the suspension leaves no way to lose if
the book never answers) is RT-285, the missing loss paragraph, resolved by
ruling 3. G7 ("damage spread across every task") is RT-292. G9 (the indicator
list is not chapter 6's) is RT-291. GPT's A1 (the observer threshold) is
RT-283, its point that an inconclusive result is not evidence of no
relationship met by registering no observer measurement. A2 ("degree
measured", with the automatic "non-zero") is RT-289, the addition applied. A3
(the minimum not decidable without a finite grid and a "none found" outcome)
is RT-286, its additions applied and its rejection of tier 1's collision
argument adopted. A9 (rows discarded after failing while the pass rule is
undefined; the loss paragraph not written) asks for what RT-286 and RT-285
ask for; what it adds, a battery frozen at a version and the rule that a later
discard does not rescue an earlier candidate, is a condition on the pass rule
RT-286 demanded and is applied there. A10 (the assembled spec contradicts
itself; the "only" rule; the founding-wager dependency) is RT-284 with RT-287
and RT-290, and its "convenient verdict selection" is answered by the
precedence sentence ruling 2 chose. A14 (preserve the distinction between the
July result and the October reassessment; "every task") is RT-292, the dating
applied. None of the fourteen was declined.*

*Severity. Each row carries the grade as finally ruled. RT-284 and RT-289 are
fatal by ruling 6. One grade the ruling did not settle is marked on its row
(RT-292, which Gemini's G7 rated serious against tier 1's and GPT's
worth-noting; the ruling names only RT-284 and RT-289 as where the tiers
differ, so the grade is not raised here and the difference is put to John).*

*Closure words. As in the rows from entry 230 on: "Closed: the claim was
checked" only where a committed check file by a session that did not write
the fix ran a command whose output confirms the fix; "Closed: the argument was
accepted" where the ruling accepted the finding, the fix is in a committed
file, and no committed measured check of the fix exists; "Open" where the
ruling's owed work is not done or a check did not pass. The closure checks of
2026-10-17 ran the three fatal findings' checks only; every other row's fix
was read by no session but its author, and no row below is marked checked on
this session's own reading. Where the closure checks counted an insert or
found its anchor, the row says so, because that measures that the text exists
and fits and not what it says.*

| ID | Finding | Severity | Disposition | Closure |
|---|---|---|---|---|
| RT-283 (the observer loss condition "no better than chance") | The observer-side paragraph pre-stated a loss condition ("track the fluency measures no better than chance") for which no instrument and no rehearsal exist, describing as an open option what ruling 10 of 2026-10-07 had already closed; fatal by the protocol's rehearsal rule (Gemini G1 and GPT A1 are the same finding; GPT: "retain fatal") | **fatal** (tier 1; both outside models agreed) | Ruled by John 2026-10-12, "all as recommended" (mixed), under the ruling's closing line (the fix is the author's; none of the six numbered calls). Applied in version 3's "Second side, the observer": the early frontier-only measurement and its loss condition are gone; the paragraph states ruling 10, cites `docs/rulings/2026-10-07-two-sided-question-rulings.md` by path, and says the section registers no observer measurement and pre-states no threshold | **Closed on John's reading, 2026-10-18 (not on the letter of the check).** The fix landed at `bfd1d5d` (version 3, merged at `03df5e3`). Checked 2026-10-17 by the closure-checks session, which wrote none of it (`docs/reviews/2026-10-17-section-2-v3-closure-checks-claude-code.md`, pull request 171), running the tier 1 note's own closure check on the three inserts and on the spec assembled as it reads after the commit. MEASURED: `grep -c "fluency measures"` returns 0 in both; ruling 10 is stated on one line of the section and the rulings file's path appears within 400 characters before it; `grep -c "no better than"` returns **1 against an expected 0**, in both. The hit is not the deleted sentence. It is the sixth loss condition of "How this question loses" (version 3, lines 249 to 252): "the observer side's premise fails if observers, blind to construction and never shown the battery's readings, detect presence in the constructed systems no better than in the frontier reference profile", the condition RT-285's fix added; it compares constructed systems with the frontier reference profile, names no chance threshold, and is followed by "Until the construction line produces a system that can be read, this is a question and not a finding". What it shares with the deleted sentence is what RT-283 named as the defect: a pre-stated comparison for an observer study with no instrument and no rehearsal, a study decision 7 of 2026-10-07 deferred. **Ruled by John 2026-10-18, closed on reading (mixed: the session recommended, the master session added the condition, John approved):** "RT-283 closes on reading: the surviving sentence is a different comparison, guarded as a question and not a finding." The count stays on the record as measured, 1 against an expected 0, and the reason it is not the fault is that the hit is the sixth loss condition RT-285's fix added, not the deleted sentence. The sentence stands unedited. **Condition:** when the observer study (deferred by decision 7 of 2026-10-07) is designed, this comparison gets its instrument and a measurement rehearsal before it is registered, so the rehearsal rule binds then. **The same comparison stands a second time**, in other words, in the paragraph added to "What Would Count Against It" (spec line 365: observers "may detect no more presence in the constructed systems than in the frontier reference profile"); John ruled on 2026-10-18 that his reading and its rehearsal condition cover both copies ("my RT-283 reading and its rehearsal condition cover both copies of the observer comparison"). Ruling file: `docs/rulings/2026-10-18-rt283-closure-ruling.md`. The claim was checked and the argument accepted, both, as the closure rule asks the row to say |
| RT-284 (section 2 contradicting unchanged sentences of the spec) | Written into the spec as it stood, section 2 would sit beside unchanged sentences saying the opposite: two definitions of "minimum viable"; five uses of the removal test as the instrument or pass-fail rule against two new sentences calling it "a definition, not an instrument"; three statements that the floor or binding is the measured target against two that it is not; a reader could not tell which sentence binds (GPT A10 is the same finding) | **fatal** (serious in tier 1; fatal to Gemini, which read two pass-fail rules binding at once as a no-verdict failure; the higher grade stands by ruling 6) | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 2: section 2 names what it supersedes, and the earlier sentences get no dated notes; ruling 6 for the grade. Applied in version 3's "What this section supersedes": Scope's first and last sentences, The Floor's account of the floor and its "floor system", The Build's "pass-fail criterion", Measuring It and the layperson section's removal-test intuition are each named with how each is read from 2026-10-07, and the paragraph ends with a precedence rule ("Where any sentence of those sections and this one disagree about what the project measures or how a run passes, this section binds"); no earlier sentence is edited or annotated | **Closed: the claim was checked, with one reading stated.** The fix landed at `bfd1d5d` (merged at `03df5e3`). Checked 2026-10-17 by the closure-checks session, which wrote none of it (the file above, pull request 171): the tier 1 reviewer's check C4, its assembly and four search patterns reused unchanged, run on the spec assembled as it reads after the commit (377 lines, SHA-256 `3d0baaca5fbf1af08d86652e455ca4e0462c98f7fb424fde09292623256df119`). MEASURED: the searches return ten hits in John's unchanged text (nine rows in the check file's table; line 87 holds two) (Scope, lines 10 and 17; The Floor, lines 39 and 45; The Build, line 68; Measuring It, line 87; Grokkable by a Layperson, line 105), the precedence rule is present, and the group "the removal test called a definition, not an instrument" returns no hit at all, the two competing statements tier 1 found being gone in that form. ARGUED, the reading: four pass the script's strict substring test and six are flagged; the six are covered by section name or with the phrase altered, and the checking session read "named by section" as meeting the expected result "named in the supersession paragraph", which is what ruling 2 chose over dated notes. Not shown: that a reader of Scope alone will know to look for the supersession paragraph; that is answered by ruling 2 and is John's (corrected 2026-10-18 after the pairing-rule check of these rows, `docs/reviews/2026-10-17-ledger-rows-and-spec-commit-check-claude-code.md`, condition 1: the counts are the closure output's) |
| RT-285 (the loss paragraph not written) | The paragraph for "What Would Count Against It" was described and not written, so no reviewer could read its words and the commit was undefined; and with RT-283's deletion the new question had no loss condition in the spec at all, while the suspension the description promised would have left the project unable to lose if the book never answered (Gemini G6 and GPT A9 bear on it; GPT A13 took its own number, RT-303) | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 3: the old depth loss condition is kept, not suspended. Applied in version 3: the paragraph is written out as text to insert and keeps the fourth condition; section 2 carries "How this question loses" with six conditions, each tied to a run that can trigger it, and cites the battery's section 4 (in the version that passes its own Gate A) as where they are registered | **Closed: the argument was accepted.** The fix is at `bfd1d5d`. The 2026-10-17 closure checks counted the paragraph (20 quoted lines, 223 words) and found its anchor, the fourth condition, once in the spec (line 141), which measures that it exists and fits and not what it says; no measured check of its wording exists. Its sixth condition is the sentence RT-283's check hit |
| RT-286 ("passes the battery" and "smallest" undefined) | "Passes the battery" and "smallest" had no definition in the battery draft (0 lines for "passes the battery", "smallest", "parameter count" and "minimum viable" in version 4), so "decidable within a family" had no decision rule; and, argued, a smallest passing size is the shape of result the battery's capacity loss condition says would mean it measured Availability all along (Gemini G5 and GPT A3 are the same finding; A3 adds the finite grid, the seed rule and the "none found within the search" outcome, and rejects the collision; A8 and A9 add to it) | serious (tier 1, Gemini and GPT alike) | Ruled by John 2026-10-12, "all as recommended" (mixed), under the ruling's closing line (the fix is the author's). Applied in version 3's "Smallest" paragraph: a registered search (one construction family; a finite grid of sizes counted over the whole bounded system; a fixed number of seeds per cell with the rule for combining them; a battery frozen at a named version with a system-level pass rule; a budget); three outcomes (the smallest tested size that passed, "none passed within the registered search", "inconclusive"); confirmation once more on items and seeds not used to choose the system or the rule; the rule that a later discard does not make an earlier candidate pass; candidate, instrument and battery failure told apart; the collision answered GPT's way (the two rules read together in one search, and the text says how); and the failure-mode pass's positive-control point folded in (each row's instrument first shown to read the feature in a construction built to have it) | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check of its wording exists. The paragraph says the pass rule, the size measure and the search do not exist yet and are written in each construction registration, so each such registration owes its own rehearsal and Gate A before this side can return a finding |
| RT-287 (the "only" rule leaving out the corroborated report) | Section 2 said a reading "discriminates only where two systems built alike except for the route differ in it", leaving out the battery's second rule, a report read against an internal state that a known intervention set and the record does not carry (row 4, the spec's introspection wedge, which may run on an open-weights model the project did not build); whichever text bound second would contradict the first (Gemini G4 and part of GPT A10 are the same finding) | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), under the ruling's closing line. The tier 1 note offered two closures, "section 2 carries the second clause in the battery's words, or the battery drops row 4's exception, with John's ruling on which". **John did not rule between them. Version 3's author took the first (decided by: agent, John's to overturn)**, saying in the change log under RT-287 that "the alternative closure (the battery drops row 4's exception) was not taken; John did not rule between them and the battery is not this file's to edit, so the ledger session should record the choice as the author's". Applied in "First side": a reading discriminates in two ways, "and in these two only", the second stated in the battery's terms and tied to the spec's introspection wedge, needing the intervention's construction to be known rather than the system's | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check of its wording exists. The battery draft is unchanged and keeps row 4's exception. The choice of closure is the author's, not ruled, and is recorded here as the author asked |
| RT-288 ("cannot be produced by a cheaper route" over-claiming) | "Cannot be produced by a cheaper route" claimed more than a twin built without one named route can show: the reading may still be produced by a route both twins share, and a reader of the spec or the paper would take away "not produced by any cheaper route" (Gemini G3 is the same point from the other side; GPT A5's last paragraph strengthens it: holding a route matched does not show it irrelevant, since it may interact with the manipulated route) | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), under the ruling's closing line. Applied in version 3: the question reads "any of the cheaper routes named for it"; the text says what a matched pair shows (the reading does not need the routes subtracted in that pair, with the others held matched) and does not show (that no cheaper route could produce it, or that a matched route is irrelevant); each row's route list is frozen at the row's registration, so a route found later is a new finding and not a hole the claim had silently covered | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check of its wording exists |
| RT-289 ("degree measured") | The honest sentence ended "degree measured" and the described loss paragraph said a passing system "is placed on the axes at a degree", when no instrument named anywhere returns a degree: the battery's readings are rows kept or discarded and gaps between constructions, and the founding wager's own text says the integration axis's metric "does not yet exist" (Gemini G2 and GPT A2 are the same finding; A2 adds that the automatic "non-zero" must go, since an honest output rule must permit zero) | **fatal** (serious in tier 1; fatal to both outside models, as an unsupported measurement claim in binding text; the higher grade stands by ruling 6) | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 6 for the grade; the fix under the ruling's closing line. Applied in version 3: both phrases gone; the honest sentence says what the battery returns ("named construction contrasts, row by row, with their margins and uncertainty; the route named; no validated degree on any axis yet; never a verdict"); the automatic "non-zero" gone, with zero stated as a permitted reading ("a construction that clears no row is reported as clearing none") | **Closed: the claim was checked.** The fix landed at `bfd1d5d` (merged at `03df5e3`). Checked 2026-10-17 by the closure-checks session, which wrote none of it (`docs/reviews/2026-10-17-section-2-v3-closure-checks-claude-code.md`, pull request 171), running the check version 3 names under this finding on the three inserts and on the whole assembled spec. MEASURED: `grep -c "degree measured"` 0 and 0; `grep -c "at a degree"` 0 and 0; `grep -c "non-zero"` 1 in the inserts, and the hit is the supersession paragraph's sentence saying what Scope's phrase is and is not ("not an output rule for the battery, whose readings may be zero"); the three other "non-zero" lines in the assembled spec are John's unchanged text (Scope, lines 10 and 14; The Limits, line 149), which version 3 does not edit; "degree" survives in the inserts once, in the sentence saying there is no validated degree. The output matches what the closure claims |
| RT-290 (the founding wager presupposed) | Section 2 opened "The founding wager says ..." and was to go after a heading ("The Founding Wager: Structure Suffices") the spec does not have (0 matches); the wager has not passed Gate A, and its line 88 still says experiment 1 "found a router", which decision 2 of 2026-10-07 relabelled | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 1: section 2 states the one premise it needs in its own words and stands without the wager, which is not put through Gate A for this; if the wager is adopted later it goes between Scope and section 2 and changes nothing there. Applied in version 3's "The premise": the identity claim stated as a presupposition in the section's own words, with the reader's exit ("A reader who rejects it can read every result as a claim about which structures are present or absent"); the section goes after Scope and before "What This Proposal Is" | **Closed: the argument was accepted.** The fix is at `bfd1d5d`. The 2026-10-17 closure checks found the heading "## What This Proposal Is" once in the spec (line 21), which measures the placement and nothing more. The wager's own line 88 is not section 2's to change and still needs bringing into line with decision 2 before the wager goes anywhere; that is not owed on this row |
| RT-291 (the indicator list not chapter 6's) | The list introduced as "the indicators of chapter 6" was not chapter 6's five: gradual failure with the newest layers first was gone and stakes (chapter 15's fourth diagnostic question, an amplifier on chapter 4's account) was in, so the spec would have carried two lists of five (Gemini G9 is the same finding) | worth-noting (tier 1 and Gemini alike) | Ruled by John 2026-10-12, "all as recommended" (mixed), under the ruling's closing line. Applied in version 3: the five listed as the book's summary and the spec's fourth loss condition have them (reversals costly; consistent in new situations; selective refusal; gradual failure, newest layers first; visible scar tissue); stakes added by name as chapter 15's question and "the amplifier the book says it is and not as a sixth indicator"; the book's own word for the five, "a diagnostic heuristic", carried | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check of its wording exists (the tier 1 pass's check C6, the three lists side by side, re-run on version 3 would be one) |
| RT-292 ("damage spread across every task") | "Damage spread across every task" overstated experiment 1's record: the removal damaged all three task sets, but inside the one that took most damage six of seven failures were in one category of eight items ("category-concentrated damage", the record's words), and the control fired by +0.033 with an interval from −0.133 to +0.200; and the Floor sentence cited only the router-control note, which labels itself ARGUED (Gemini G7 and GPT A14 are the same finding; A14 adds that the October reassessment be dated and kept apart from the July verdict) | worth-noting (tier 1 and GPT; **Gemini's G7 rated it serious**. Ruling 6 names only RT-284 and RT-289 as where the tiers differ, so the grade is not raised here; whether ruling 6's rule reaches this row is put to John) | Ruled by John 2026-10-12, "all as recommended" (mixed), under the ruling's closing line. Applied in version 3's experiment 1 paragraph and in the Floor sentence: the three drops with their figures (0.22, 0.10 and 0.13 in the fraction of items answered correctly; version 3's words "each interval above zero", which the pairing-rule check of 2026-10-18 found the record contradicts for the second interval, are corrected in the spec as below), the concentration in multi-step reasoning (six of seven failed items) on the set not about the self, the control's margin and interval, the record cited (`experiments/01-self-indexing-removal-test/removal-test-findings.md` with its 2026-08-04 addendum, and `removal_ci.json` beside it), the router-control note cited as argued, and the reading dated as "a reassessment made on 2026-10-07 of a result registered in July ... never as the July finding" | **Closed: the claim was checked (2026-10-18).** Fixed 2026-10-18 on John's ruling, and re-checked the same day by the session that found it, which made none of the fix: the corrected clause matches `removal_ci.json` (0.2188 [0.0938, 0.3750], 0.1000 [0.0000, 0.2000], 0.1333 [0.0333, 0.2667]; the re-check section of `docs/reviews/2026-10-17-ledger-rows-and-spec-commit-check-claude-code.md`, script `recheck_pr173.py`). The history as recorded before the re-check: The fix as merged in version 3 is at `bfd1d5d`. The pairing-rule check of these rows (`docs/reviews/2026-10-17-ledger-rows-and-spec-commit-check-claude-code.md`, condition 3) re-ran the read from `removal_ci.json`. MEASURED: self-irrelevant drop 0.2188 [0.0938, 0.3750], self-relevant drop 0.1000 [0.0000, 0.2000], syntax drop 0.1333 [0.0333, 0.2667], router gap +0.0333 [−0.1333, +0.2000]; the record's own word for a lower bound of 0.000 is one that "touches zero". So "each interval above zero" held for two of the three. John ruled on 2026-10-18 to fix it before the spec merges ("fix the removal-test interval sentence in the spec before it merges, with the wording you proposed"; authorship mixed): the spec's Floor sentence now reads "the first and third intervals above zero and the second, from 0.00 to 0.20, touching it"; version 3 is not edited and carries a dated note saying so. John's words are quoted in `docs/rulings/2026-10-18-rt283-closure-ruling.md`, "Added the same day" |
| RT-293 (proposal bookkeeping in the spec text) | Finding numbers (RT-266 twice, RT-267), a "section 10" and a bare "Decision 7" with no file named sat inside the text meant for the spec, where they point at nothing a spec reader has | worth-noting | Ruled by John 2026-10-12, "all as recommended" (mixed), under the ruling's closing line. Applied in version 3: no finding numbers, no "section 10", no bare "Decision 7" in the spec text; where a ruling is meant, the rulings file is cited by path and the ruling by its number | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check exists (a search of the three inserts for "RT-", "section 10" and "Decision 7" would be one) |
| RT-294 (the book not silent on indispensable bookkeeping) | Section 2 said whether the book predicts a different pattern of damage "is a question for the book", when the book's appendix A already separates bookkeeping from a centre in principle ("A program counter is indispensable, but it is not self-location"); the request to the book should say what the book does say and ask for the observable difference that follows | worth-noting (MEASURED for the quotation, ARGUED for the consequence) | Ruled by John 2026-10-12, "all as recommended" (mixed), under the ruling's closing line. Applied in version 3's experiment 1 paragraph: what appendix A says is stated, and what the book has not said is "what pattern of damage follows from the difference", which "has been sent to the book" | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check exists. The request to the book lives outside this repository and is not checked here |
| RT-295 (two plain-language slips) | "Floor" was used for the cheaper routes' reference profile, in a section whose subject is the other floor; and "the identity" was used before the text had said it means the identity claim | worth-noting | Ruled by John 2026-10-12, "all as recommended" (mixed), under the ruling's closing line. Applied in version 3: the cheaper routes' profile is "the reference profile" throughout; "the identity" is not used before the premise is stated, and the Floor paragraph says "settled by the premise" | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check exists |
| RT-296 (GPT A4: an inventory of inputs is not an inventory of mechanisms) | "Weights and transcript" were treated as proof that the named cheaper mechanisms (policy, imitation, persona, lookup, routing) exhaust a frontier model's computation; fixed weights can implement structured computation, and a "cheaper route" defined as anything weights and a record can implement is true by definition and so no negative control | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 6: A4 named as taking an RT number. Applied in version 3's frontier-profile paragraph: the profile is "a statement about where their state is held, not about what their computation does"; it supports only that such a system cannot have been changed by an earlier encounter; frontier readings are reference readings, "not ... a finding that any feature is absent" | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check of its wording exists |
| RT-297 (GPT A5: an ordinary adaptive controller as the competing solver) | "We changed the construction and the score changed" is not enough: an ordinary adaptive controller (a learned table of commitments, a cost for changing an entry, an update rule that treats evidence and instruction differently, a reset that erases recent learning) could show persistence, selective refusal, costly reversal and traces of consequential history with no separately shown self-centred integration; an unrun counterexample design naming the solver the rehearsal should attempt | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 6: A5 named. Applied in version 3: every construction registration fixes, before its run, "an ordinary competing solver, run on the same rows" (the controller in plain terms); a row counts for a construction only where its reading differs from the controller's by the row's margin, and where it does not "the row has measured an ordinary property and is reported as that" | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check exists. The controller is a requirement on registrations not yet written; the first construction registration owes it, built and rehearsed |
| RT-298 (GPT A6: the system's boundary can decide the fresh-instance test) | Where the boundary of the tested system is drawn (an encounter-specific vector stored in the weights, or in a memory module read by fixed weights) can classify two behaviourally equivalent implementations differently under the battery's copying rule, and can make "smallest" misleading by counting weights while machinery sits outside the count | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 6: A6 named. Applied in version 3: every construction registration fixes "the boundary of the system under test: everything counted as the system (the weights, any memory module or store, the update rule, any reset) and everything counted as outside it", so that where a store sits cannot decide the fresh-instance test before it runs; the size measure counts all of that machinery and not the weights alone | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check exists |
| RT-299 (GPT A7: known construction is ground truth for the build, not for what observers detected) | Knowing which arm received a mechanism does not show that a participant's rating tracked that mechanism rather than the arm's longer answers, better task success, characteristic hesitation or characteristic errors; a positive observer result could be reported only as sensitivity to a specified manipulation | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 6: A7 named. Applied in version 3's "Second side": when the observer design is written it must separate whether the feature was installed and used, whether it moved the indicator, and whether observers responded to the indicator rather than to a difference that travels with it; a positive result "is reported as observers' sensitivity to a named manipulation, never as 'detections track structure' in general" | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check exists. The observer design itself is deferred (ruling 10 and decision 7 of 2026-10-07); this binds it when it is written |
| RT-300 (GPT A8: a hidden item bank does not cover the whole search) | Repeated selection over architectures, histories, row definitions and pass thresholds can fit the evaluation despite unpublished held-out items; a "smallest passing system" search can select a lucky model or redefine success around what was found; the binding requirement is final confirmation under a frozen rule on data not used to choose the system or the rule | worth-noting | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 6: A8 named. Applied in version 3's "Smallest" paragraph: "A smallest passing system is confirmed once more, under the frozen rule, on items and seeds not used to choose the system or the rule, before it is reported"; the registered search is the record of every search that selected the reported system | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check exists |
| RT-301 (GPT A11: unsettled identity does not make the structure unmeasurable) | "No instrument aimed at the floor can return anything the identity does not already say" overreached: even if experience and some structure are identical, which systems have the structure, how it works and what changes it stay empirical; the sentence turned a present instrument limitation into an impossibility, and conflicts with the book's own proposed interventions | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 6: A11 named. Applied in version 3's "What this project does not measure": the sentence is gone; the project "has no validated way to read" whether the structure is there, "because it has no method that separates a self-locating structure from the bookkeeping every task needs. That is a present limit of the instruments, not a proof that the structure cannot be measured"; readings bear on experience only inside the premise | **Closed: the argument was accepted.** The fix is at `bfd1d5d`; no measured check exists |
| RT-302 (GPT A12: the router argument's missing step) | The router-control note argued that a real centre damages all three batteries, so the control (which fires when the turn-tracking drop is at least the self-relevant drop) must read it as routing; the step does not follow, since damage everywhere says nothing about which drop is larger (GPT's made-up drops of 0.20, 0.30 and 0.10 damage all three and do not fire the control); the record supports "the result was ambiguous" (+0.033, interval spanning zero), not "the instrument could never return the other answer" | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 4: the Floor sentence, and decision 2's description where it rests on the same argument, say the record supports "the result was ambiguous"; ruling 6 for the number. Applied in version 3's experiment 1 paragraph and Floor sentence: "What the record supports is that the result was ambiguous"; "The record does not show that the control could never have read a centre, and this project does not claim that it does"; the router-control note cited as argued and its step "from 'damage on every task set' to 'the control must read routing' ... not relied on here" | **Closed 2026-10-25, with the claim checked** (roadmap task "Close RT-302", `21d58b4b`): ruling 4's form carried into `data/project.toml` (goal G2, stage 1, question Q1, findings F1 and F21), `site/src/pages/learned.astro` and `site/src/pages/eli5.astro`, with dated notes under decision 2 of the 2026-10-07 rulings file and under section 3 of version 2, dated pointers beside the older `STATUS.md` and `STATUS-archive.md` entries, and a one-phrase change in `README.md` and a dated gloss in `explainer.md`; checked by a session that did not make the change (`docs/reviews/2026-10-25-rt302-wording-check-claude-code.md`), whose one blocking finding (F21's title) was fixed and confirmed by a re-search of `data/` and `site/`. The paper draft still carries the old label (lines 23, 61, 148 and 375); it is owed at the paper's next revision, not here. Was: **Open.** The section 2 part is at `bfd1d5d` (the argument accepted; no measured check of its wording). Ruling 4's reach beyond section 2 is not done: by version 3's own list (its change log under RT-302), the phrase "the test could not discriminate routing from a centre; the cheaper account was taken in advance" stands in the rulings file of 2026-10-07 (John's record, not edited by version 3), in version 2's section 3, in `STATUS.md` (lines 175, 521, 3207 and 3208 on the main line as of 2026-10-12), in `data/project.toml` (lines 60, 90, 381 and 383) and in `site/src/pages/learned.astro` (line 43). What closes it: those places brought into ruling 4's form by the session that applies ruling 4 to them (`STATUS.md` and the site data are the day's master session's to write, and the rulings file is John's), and a check of that by a session that did not make the edits |
| RT-303 (GPT A13: the suspension removes more than an unmeasurable verdict) | The spec's fourth loss condition (the five indicators passed "without anything resembling self-indexed binding underneath") is about observable architecture as well as its interpretation; suspending it until the book answers lets the theory decide after a profile appears whether it may count as a counterexample, and withdraws every empirical bridge between the depth indicators and binding; GPT offered a standing loss to keep | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 3: the old depth loss condition is kept, not suspended, "GPT's point stands: the condition is about architecture, not only experience"; ruling 6 for the number. Applied in version 3's paragraph for "What Would Count Against It": "That fourth condition stands and is not suspended"; its input, now that the floor is not measured, is read "as shown by the system's construction, which its registration states, and by inspection under interpretability, never by a behavioural reading"; GPT's standing loss carried in the project's words (indicators reproduced by a construction independently shown to lack the binding do not support the claimed connection to it) | **Closed: the argument was accepted.** The fix is at `bfd1d5d`. The 2026-10-17 closure checks counted the paragraph (20 quoted lines, 223 words) and found its anchor once (spec line 141), which measures fit and not content; no measured check of its wording exists |
| RT-304 (Gemini G8: the instrument made "a definition" on the strength of an argued note) | The Floor sentence changed the spec's core instrument into "a definition" while citing only an argued, $0 desktop note, which readers would take as a scientifically measured result rather than a reinterpretation of the control | serious | Ruled by John 2026-10-12, "all as recommended" (mixed), ruling 6: G8 named. Applied in version 3's Floor sentence: experiment 1's own record cited for the figures (the findings file with its 2026-08-04 addendum and `removal_ci.json`), the router-control note labelled as ARGUED by its own label, "The registered verdict stands as registered", and the removal test called what "this project treats ... as its definition of the floor and not as an instrument for it" (quoted as the Floor sentence reads, corrected 2026-10-18 after the pairing-rule check, condition 4) rather than a definition in general | **Closed: the argument was accepted.** The fix is at `bfd1d5d`. The 2026-10-17 closure checks counted the Floor sentence (21 quoted lines, 214 words) and found its anchor once (spec line 41), which measures fit and not content; no measured check of its wording exists |

**Count of the rows above.** Twenty-two rows on twenty-two numbers, RT-283 to
RT-304: thirteen from tier 1 and nine from tier 2 under ruling 6, with
fourteen tier 2 findings recorded as duplicates in the note above. Closed with
the claim checked: 2 (RT-289, "degree measured"; RT-284, the contradicting
sentences, with one reading stated). Closed with the argument accepted: 18.
Open: 2 (RT-283, the observer loss condition, whose check returns 1 hit of "no
better than" against an expected 0 in a different sentence, John's call; and
RT-302, the router argument, closed in section 2 but with ruling 4's reach
into `STATUS.md`, the site data, version 2 and the rulings file not done). Of
the three fatal findings, two have the measured closure line the closure rule
requires and one is open. The commit of section 2 into the spec waits on these
rows and the closure checks in the covering note's order; RT-283's open row
does not block the commit by any ruling on record, and whether it should is
the same call John is asked for on that row.

*Dated note, 2026-10-18 (Pacific), after the pairing-rule check of these rows
(`docs/reviews/2026-10-17-ledger-rows-and-spec-commit-check-claude-code.md`,
condition 5): RT-283 is closed on John's reading of 2026-10-18
(`docs/rulings/2026-10-18-rt283-closure-ruling.md`), the reading covering both
copies of the observer comparison; RT-292 moves from closed to open until
re-checked, its figure corrected in the spec on John's ruling of the same day.
The count is now: closed with the claim checked 2 (RT-289, RT-284); closed
with the argument accepted 17; closed on John's reading 1 (RT-283); open 2
(RT-292 until its re-check, and RT-302, ruling 4's reach outside section 2).
All three fatal findings are closed. The count above is left as written on
2026-10-17.*

*Dated note, 2026-10-18 (Pacific), later: RT-292's re-check matched the
record, so it is closed with the claim checked. The count is now: closed with
the claim checked 3 (RT-289, RT-284, RT-292); closed with the argument
accepted 17; closed on John's reading 1 (RT-283); open 1 (RT-302, ruling 4's
reach outside section 2).*

*Dated note, 2026-10-25 (Pacific): RT-302, the router argument's missing
step, is closed with the claim checked; ruling 4's wording ("the result was
ambiguous") now reaches every place its row names. The count is now: closed
with the claim checked 4 (RT-289, RT-284, RT-292, RT-302); closed with the
argument accepted 17; closed on John's reading 1 (RT-283); open 0.*

*Dated note, 2026-12-11 (Pacific): the roadmap task "Close RT-302" was still
open in TimeAssembler although the row closed on 2026-10-25, so it was finished
in plain words. The site-data sentences carrying ruling 4's wording (goal G2,
stage 1, question Q1, findings F1 and F21 in `data/project.toml`), which the
plain-words pass of the same day left alone, were reworded for a lay reader
with ruling 4's form kept ("the result was ambiguous"; the record does not show
that the check could never have pointed to a centre). One label was corrected
against the findings file
(`experiments/01-self-indexing-removal-test/removal-test-findings.md`): F1 had
put the drop of 0.219 on "the self-indexing battery, the set of test tasks on
the model keeping track of itself", but that drop is on the tasks with no
reference to the self (T_self_irrelevant), and the +0.156 is that drop minus the
same drop under the control removal. Question Q1's "founding wager" became
"founding assumption", under the rule against betting language. No figure
changed; `data/headline.json` changed only the version stamp of its tracker
section. Checked by a reader who did not make the change
(`docs/reviews/2026-12-11-rt302-plain-words-check.md`), whose two blocking
points were fixed. The count above is unchanged.*

*Filed 2026-11-27 by the session that wrote the design, verbatim as the reviewer saved it (`review.md` in its scratch folder). The reviewer was a fresh Claude Code session with no history of this conversation, which wrote none of the design, its earlier versions or its earlier reviews. It worked read-only in a detached worktree at commit f9ad710, using only its own scratch folder, which was created empty for it. It changed nothing in the repository (`git status` clean, checked by the filer). It downloaded no model and spent nothing; it saved public pages and small public files into its scratch folder, as its opening note says. Nothing in its text was changed in filing. The filer's check follows the review, below a rule, and is not part of it.*

---

# Review of the workspace removal test design, version 0.4 (closure check)

*I am a fresh reviewer. I wrote none of the design, none of its earlier versions and none of its earlier
reviews. I worked read-only in the detached git worktree
`/Users/john/Code/minimum-viable-mind/.claude/worktrees/review-workspace-v04-2026-11-27` (commit f9ad710) and
changed nothing there; `git status` there was clean at the end. My scripts and outputs are in
`/private/tmp/claude-501/workspace-review04`. I downloaded no model, installed nothing, rented nothing and spent
nothing. So that I could check them exactly, I saved small public text files into
`/private/tmp/claude-501/workspace-review04/web/`: the study page (and a plain-text conversion of it) and its
figure data file; from the reference repository, `jlens/lens.py`, `jlens/hf.py`, `jlens/hooks.py`,
`jlens/protocol.py`, `data/evaluations/README.md` and the repository's file list; the two published lens
configuration files and the Qwen lens folder listing from Hugging Face; Qwen3.5-4B's public `config.json`; and,
from the public Hugging Face `transformers` repository, the model code for Qwen3.5, Qwen3-Next and Gemma 3
(to check the form of the final normalisation). Gemma's own configuration is gated and I did not open it.
Date: 2026-11-27.*

In this review, "the design" is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.4, and line
numbers refer to that file at commit f9ad710. "The closure check" is the review of version 0.3
(`docs/reviews/2026-11-27-workspace-removal-test-design-v0.3-closure-check-claude-code.md`). "The study" is
Gurnee, Sofroniew, Lindsey and colleagues, "Verbalizable Representations Form a Global Workspace in Language
Models" (Transformer Circuits Thread, 2026-07-06). H1 is the project's hypothesis that experience needs binding
in a shared workspace. A "margin" is the model's log-probability for the right answer minus that of the best
wrong answer, in nats (natural-log units). An "excess" is the real removal's loss minus a comparison's loss,
measured in U, the design's unit (the removal's excess on the two-step control questions). δ (delta) is the
bound for "no loss", 0.25 U. A "property family" is one of the design's four groups of passages (language,
line length, era, topic); a "model family" is Qwen or Gemma.

## What I opened

- The design, in full (731 lines), and both earlier reviews in full.
- `experiments/10-loop-removal-test/STATUS-paused-2026-11-24.md` and `docs/loop-removal-test-design-2026-11-20.md`
  (searched for how the loop test defined its floor and room).
- The study page, <https://transformer-circuits.pub/2026/workspace/index.html>, converted to text and read at:
  the methods paragraphs on reading the lens and on sparse decomposition; the selectivity section (language and
  line-count experiments); the ablation section, including the paragraph on disrupted ordinary-text predictions
  and the fourteen-task battery; and the appendix on experiential reports, including the list of main controls,
  the extended controls and Figure 86's caption.
- The figure data, <https://transformer-circuits.pub/2026/workspace/data/ablation-strength/table.json>.
- The reference implementation, <https://github.com/anthropics/jacobian-lens>: `jlens/lens.py` (the readout
  `apply` and `transport`), `jlens/hf.py` (how `unembed` applies the model's own final norm and output layer),
  `jlens/hooks.py` (which records each block's output), `jlens/protocol.py`, and `data/evaluations/README.md`
  (how the lens-quality metric "pass@k" is defined).
- The published lenses, <https://huggingface.co/neuronpedia/jacobian-lens>: both `config.yaml` files and the
  Qwen folder listing.
- Qwen3.5-4B's `config.json`, and the `transformers` source for `Qwen3_5RMSNorm` and Gemma 3's norm.

## What I ran

`/private/tmp/claude-501/workspace-review04/sim/chain_sim.py` (output `chain_sim_output.txt`), plain Python, no
packages. It runs the design's whole decision for given true effects: the ordered outcome rules (0, A, B, D, G,
C, E), the gap with a negative routine excess counted as zero, the one-property-family rule, the within-model
agreement rule and the cross-model table with its precedence row. Every number in it is an assumption for
illustration, not data:
- the readability stage is assumed passed (control passes, U readable, room and matching fine);
- per-passage noise of about 1.0 U in each cell's excess, a correlation of 0.3 between a passage's two twins, and
  a correlation of about 0.64 between the two comparisons' readings of the same passage;
- normal approximations in place of the 10,000-draw resampling;
- 30 or 60 test passages per property family, 400 simulated experiments per scenario;
- the one-property-family rule read two ways: as the ordered rules applied to point values (the sensible
  reading), and literally ("any other outcome whose conditions are met").

The scenarios, and the verdicts at 60 test passages per property family, are quoted in the findings below.

## The earlier findings (RT-534 to RT-546)

- **RT-534, a graded loss counted against H1. Closed, with a residual.** Outcome G is rule 4, before C (lines
  409 to 411), counts neither way, overrides the cross-model table (lines 440 to 442), and section 7 says so
  (lines 479 to 480). The 0.45 example is corrected (lines 603 to 606). G as written does what the ruling
  says when it fires. But it fires rarely: most graded patterns land in E and are then described as "a result
  about the method" (RT-553).
- **RT-535, the one-family rule. Mostly closed.** It now looks for a contradiction in point values, is applied
  per reading before combining, works with three property families, has a row in the cross-model table, and
  "property family" is kept apart from "model family" (lines 270 to 271, 423 to 428, 440). Two readings remain
  (RT-555). The rule also has a strong interaction with the new routine tasks that the closure check could not
  foresee (RT-547).
- **RT-536, power and scale. Partly closed.** There are whole-chain power targets (lines 367 to 376), one U per
  comparison with a readability check (lines 349 to 357), five candidates everywhere (line 241), a raised room
  rule (lines 393 to 394), the control's halves and F rule (lines 310 to 311), and section 5 says openly that
  the flexible primary is the same kind of question as the control (lines 258 to 261). What is still open: the
  targets only limit false passes, and none asks that the test can lose (RT-548); and the room's floor is
  computed from the removal's own effect on the cell it gates (RT-549).
- **RT-537, the study's evidence on routine loss. Closed as asked, but the fix opens a new problem.** Section 1
  now says the language swaps acted on the question only (lines 73 to 75) and that the removal disrupted
  predictions resting on an inferred topic or era (lines 91 to 94). Section 5 names H1's routine output as
  local surface processing (lines 262 to 265), and there is a task-line-only secondary reading (lines 222 to
  224). The chosen routine tasks for property families 3 and 4 no longer use the hidden property at all, and
  that weakens the test's ability to lose (RT-547). Line 73's restriction also does not hold for the line-count
  experiment (RT-556).
- **RT-538, Comparison 2's specification. Mostly closed.** The stripping is the top 16 lens components (line
  334), the source is named as the extended battery on one model, for experiential reports (lines 99 to 103),
  and the bank, centring, unit scaling, absolute cosine, perpendicular directions, one shared shrink factor, the
  "would be" target on the comparison's own activity and the shortfall rule are all fixed (lines 331 to 340).
  The bank is held apart from the lenses' fitting text: I confirmed both lenses were fitted on the wikitext-103
  training split, and the bank uses the test split. Still open: whether the current activity is centred before
  the cosine is taken, and how the gradient-pursuit dictionary is normalised (RT-555).
- **RT-539, Comparison 2's damage. Closed as asked, with a new risk.** It is called "matched in size" (line
  34, 330) and has a damage check in step 0 (lines 341 to 342). The check is likely to fail for a reason that
  is the study's own main finding (RT-552).
- **RT-540, the Yes-bias score. Closed.** The anomaly task is a five-way odd-one-out answered by number (lines
  287 to 293). Two small gaps remain: where the odd sentence sits among the five is not balanced by rule, and
  the answer instruction differs from the general one (RT-555).
- **RT-541, a negative routine excess. Closed** (lines 363 to 365). Whether the zero floor is applied to each
  resample or only to the point value is not said (RT-555).
- **RT-542, no ceiling. Closed** (lines 207 to 210, 396). How the neutral prose is presented for the ceiling is
  not said (RT-555).
- **RT-543, the wrap task. Mostly closed.** The forced words come from the source text, have a fixed length in
  characters and are counted in the dose (lines 283 to 286, 221). No reserve family is named; instead three
  property families are allowed (lines 296 to 297). With three, the line-length family's loss leaves only the
  language family with a routine task that uses the property, and then no routine loss can count against H1
  (RT-547, scenario S8).
- **RT-544, two readings. Mostly closed.** The hook sits at each layer's output (line 171), which matches the
  reference code's recorder (`hooks.py` records each block's output) and the lens (`lens.py`, `transport` maps
  the residual at that layer). Family 1's reading position, matching, the per-twin gate, the every-layer choice
  and the identity check for the comparisons are all fixed (lines 280 to 282, 466 to 469, 247 to 249, 189 to
  193, 226 to 228). The lens direction is defined (lines 174 to 177), but the text implies that only Gemma's
  norm uses "1 + g", and Qwen3.5's does too (RT-550).
- **RT-545, placement. Closed** (line 400; section 7 no longer repeats the control condition).
- **RT-546, smaller points. Closed**, apart from the over-general swap statement (RT-556). The gap is strictly
  "greater than 0.5" (line 364), the two-families ruling is cited and listed (lines 148 and 595), and the lens
  check has a pass rule (lines 313 to 315), though a weak one (RT-551).

## New findings

### RT-547. In property families 3 and 4, the routine task ignores the hidden property, and with the one-property-family rule this hides the most likely way H1 could fail. Serious (fix before step 0).

**What is wrong.** Version 0.4 gives property families 3 (era) and 4 (topic) a routine task that, in its own
words, "needs no knowledge of the era or topic" (lines 287 to 293): spot which of five numbered sentences is in
a different grammatical person or register. Three things follow.

- **The pair no longer asks the design's question there.** The question (lines 121 to 123) is whether removal
  costs "flexible use of a passage's hidden property more than its routine use of the same property". In
  families 3 and 4 the routine twin makes no use of the property. Yet the primary reading pools the four
  property families with equal weight (lines 383 to 385), so half of it compares a two-step question with a
  surface classification. That is the comparison the study already reported: its fourteen-task battery lists
  odd-one-out, sentiment and grammatical acceptability among tasks left "essentially unaffected even under heavy
  ablation", while two-step reasoning fell. Section 1 paraphrases that sentence (lines 89 to 91) but leaves out
  that odd-one-out was one of the tasks. So, given that the control passes and the flexible twin is the
  control's kind of question (lines 258 to 261), families 3 and 4 are expected to show the H1 pattern almost
  by construction.
- **A "counts against H1" verdict now needs the odd-one-out tasks themselves to lose.** Suppose the removal is
  in fact general on every routine task that uses the property: in families 1 and 2, routine loses as much as
  flexible (1.0 U), while the odd-one-out tasks of families 3 and 4, which do not use the property, survive. The
  pooled routine excess is then 0.5, the gap 0.5, which is not "greater than 0.5", so the full reading is C.
  But leave out family 1 and the point values become routine 0.33, gap 0.67, which meet G's conditions. The
  reading is renamed "depends on one property family" (lines 423 to 428), which counts neither way. In my
  simulation (scenario S3, 60 test passages per property family), the verdict was "neither way" 99% of the time
  and "counts against H1" 0%. With routine 0.6 U in families 1 and 2 only (S4), the verdict was "a result about
  the method" (E) 94% of the time and never against. If family 2 fails the gate and three families remain (S8:
  routine loss in family 1 only), it is E or "neither" every time. By contrast, if every routine task lost
  (S2), the verdict was "counts against" 100% of the time. So the test can still lose, but only if surface
  odd-one-out tasks lose, which the study's own battery says they do not.
- **It opens a route to explain a pass away, and closes none.** A pass driven by families 3 and 4 can fairly be
  called a replication of the study's battery, not the new matched-pair test that sections 0 and 1 claim has
  "not been run before, in any form" (lines 106 to 108). And a loss on families 1 and 2 cannot count against H1,
  for the reason above. The design closes "the routine task was not routine" in advance (lines 450 to 451), but
  the new problem is the opposite one: these routine tasks are routine and irrelevant to the property.

**Why it matters.** The design says the test's power to lose rests mostly on the routine cell's bound δ (lines
258 to 261). With half the routine cell built from tasks expected to survive, and a rule that renames any loss
carried by one or two property families, that power is mostly gone for the pattern most likely to be true if
H1 is wrong: that routine use of a property depends on the workspace just as flexible use does.

**Fix.** One of these, decided before the authoring specification:
- **Replace families 3 and 4** with property families where a routine use of the property is local and well
  grounded, so every pair uses one property both ways. Examples: the programming language of a code snippet
  (routine: the next syntax token, such as `end` or `}`; further step: the language's creator or release
  decade); a spelling variety, British or American (routine: the next word's spelling, such as "colour" or
  "color"; further step: that country's capital); the study's own present-or-past tense passages (routine: the
  next verb's form; further step chosen to need the tense). Check each in step 0's variance sample.
- **Or make families 1 and 2 the primary reading** and report families 3 and 4 as secondary, with the
  one-property-family rule restated for two families (for example, both must show the same outcome's point
  values).
- In either case, add to section 1 that the study found odd-one-out unaffected, and add to the power targets a
  scenario in which routine use of the property loses but surface tasks do not (RT-548).

### RT-548. The power targets protect against a false pass, but nothing requires that the test can lose. Serious.

**What is wrong.** All three targets (lines 370 to 373) bound the chance of "passes": at least 80% under H1's
pattern, at most 5% under a general pattern and under a null. None bounds the chance of "counts against H1"
under a pattern H1 forbids. A battery could meet every target while the verdict "counts against" is out of
reach, as RT-547 shows. My simulation also shows how far the item counts may have to move: under H1's pattern,
with 30 test passages per property family (the design's minimum of 60 passages, split in half, lines 302 to
304), "passes" came 44% of the time; with 60 test passages it came 90%. That is under my assumed noise only;
step 0 will give the real figure.

**Why it matters.** The design's purpose is a test that "could have failed" (line 128). That has to be a stated
property of the chosen sizes, not an assumption.

**Fix.** Add targets for losing, for example: under the general pattern (both cells 1.0 U) "counts against H1"
with at least 80% chance; under a "flexible survives" pattern (both cells 0, control passing) "counts against"
with at least 80%; and report the chance for the pattern of RT-547 (routine loss only where the routine task
uses the property). If those cannot be met, return to John, as for the existing targets.

### RT-549. The room's floor is computed from the removal's own effect on the cell it gates, so a flexible cell that does not lose has less room. Moderate.

**What is wrong.** Each cell's floor is the 5th percentile of its margins "under the real removal and both
comparisons, on the pilot half" (lines 456 to 457), and the room is the clean margin minus that floor. The
flexible cell's mean room must be at least 1.0 U, or the reading is not testable (lines 393 to 394, 458 to
459). If the removal hurts the flexible cell (H1's prediction), its margins fall, the floor drops and the room
grows. If the removal does not hurt it (outcome D, against H1), the floor stays near the bottom of the clean
margins, and the room is only the spread of those margins. Illustration: clean margins averaging 3.5 nats with
a spread of 0.8, and U of 2 nats, give a room of about 0.9 U when nothing is lost (not testable), and about
1.9 U when the flexible cell loses 1 U (testable).

**Why it matters.** A readability condition should not depend on the result it gates. Here it can turn a D,
the cleanest result against H1, into "not testable", and never turns an A into one.

**Fix.** Take the floor from something fixed in advance and independent of the removal: for example, each
item's margin when the passage is replaced by one with a different value of the property (what the model
scores when it has the wrong property), or simply a margin of zero.

### RT-550. The lens direction's gain is written as if only Gemma uses "1 + g"; Qwen3.5 does too. Moderate.

**What is wrong.** Line 177 defines the lens direction as Jℓᵀ(g̃ ⊙ W_U[t]) with g̃ the final normalisation's
effective gain, "(for Gemma, 1 + g)". In the public model code, `Qwen3_5RMSNorm` stores a weight initialised to
zero and multiplies by (1.0 + weight), exactly like Gemma's; `Qwen3_5TextModel` uses it as its final norm. A
builder reading the line as "Qwen uses g itself" would scale every direction by a weight near zero and get
the wrong span. The formula is otherwise right. I checked it against the reference code: `lens.apply` reads
`unembed(J h)`, and `hf.py`'s `unembed` applies the model's own final norm and then its output layer. For a
root-mean-square norm the logit for word *t* is (Jℓᵀ(g̃ ⊙ W_U[t]))·h divided by a scale common to every word
at that position. So the ranking is exact, not "to first order".

**Why it matters.** It decides which directions are removed on one of the two models.

**Fix.** Write: "g̃ is read from the model's own final-norm module; both models use 1 + g". Replace "to first
order" with "up to a factor shared by every word at that position, so the ranking is exact". Say that the same
vectors, scaled to unit length, form the dictionary for Comparison 2's gradient pursuit.

### RT-551. The lens check can pass on the late layers, has no absolute standard, and does not cover the items' length. Moderate.

**What is wrong.** The pass rule (lines 313 to 315) is that the chat-format "pass rate at rank 10" is at least
80% of the plain-text rate. Three gaps:
- The reference metric (`data/evaluations/README.md`, "pass@k") takes each target's best rank over all layers,
  the final layers included, not over the removal band.
- A ratio has no floor: a lens that is poor on plain text passes if it is equally poor on chat text. The Gemma
  lens is a third party's fit on 546 prompts.
- Both lenses were fitted on prompts of at most 128 tokens (`max_seq_len: 128` in both configuration files).
  A chat-formatted item of five numbered sentences plus a task line may run past that, so the lens is read at
  positions it was not fitted on, and the check's short prompts do not test this.

**Fix.** Compute the check over the band's layers only. Add an absolute floor, such as the plain-text rate on
each model being at least a stated share of the study's or of the Qwen lens's. Add a check on prompts as long as
the items, or cap item length at 128 tokens after the chat template.

### RT-552. Comparison 2's damage check is likely to fail, for a reason that is the study's own finding. Moderate.

**What is wrong.** Lines 341 to 342 require Comparison 2's mean damage to neutral prose to be at least half the
real removal's, or the design returns to John. But the study's point about its matched-size controls is that
they do much less harm than the removal: the experiential score stayed near baseline under them, and its random
control kept 96% of next words against the medium removal's 75% (line 87). A control matched in size, not in
damage, will usually do less damage; that is what makes it a test of whether lens directions are special. The
risk RT-539 named, a weak Comparison 2 turning a general removal into C, is already blocked: a model's outcome
stands only if both comparisons agree (lines 421 to 422), and Comparison 1 is matched on damage. Line 449 also
claims "the comparison was too weak" is closed by this check, but a comparison with half the damage is weaker
by design.

**Why it matters.** The likeliest effect of the check is to stop the test at step 0 and send it back to John,
for a result that is expected, not a fault.

**Fix.** Decide now what happens if it fails. For example: keep Comparison 2 as a size-matched reading, report
its damage, and rely on the agreement rule; or name now the stronger alternative Comparison 2 will become.
Rephrase line 449 so it rests on Comparison 1's reach check and the agreement rule.

### RT-553. Most graded losses land in E and are then reported as "a result about the method". Moderate.

**What is wrong.** G needs both cells' intervals wholly above δ (line 409). A graded loss with a routine excess
near δ, such as flexible 1.0 and routine 0.4, has a routine interval that usually straddles δ. It is then not A
(routine upper end above δ), not G, and not C, so it falls to E. In my simulation (S6, 60 test passages per
property family) one model read E 73% of the time and G 17%. Section 7 reports E as "a result about the method"
(line 483).

**Why it matters.** Both count neither way, so no verdict changes. But a clear flexible loss with a modest
routine loss is a real finding, and calling it a method result misdescribes it. That is the kind of mislabel
John's ruling on G was meant to stop.

**Fix.** Either widen G (flexible interval above δ, gap point value above 0.5 with its interval above zero, and
routine point value above δ), or require section 7 to report every E with the cells' point values and the gap
in plain words, not as a method result alone.

### RT-554. Matching on clean margin may fail in property families 3 and 4. Minor.

Odd-one-out by register or grammatical person is likely to be easy, with large clean margins, while "an
invention from that period" may be harder. Matching drops pairs within each property family until the two
cells' mean clean margins agree within 10%, and dropping more than a third in total makes the reading not
testable (lines 466 to 469). With unlike tasks, that limit may be hit. **Fix:** report the clean-margin gap
per property family in step 0's variance sample, and adjust the odd sentence's subtlety in the authoring rules
before the battery is written. This is moot if RT-547 replaces those families.

### RT-555. Points still open to two readings. Minor.

- **Comparison 2's cosine** (line 336): is the current activity centred with the bank's mean before the cosine
  is taken, and is the shrink applied to the raw or the centred activity? The uncentred activity carries a
  large shared direction, so the answer changes which bank vectors are chosen.
- **The gap's zero floor** (lines 363 to 365): applied to the point value only, or within each resample? They
  give different intervals.
- **The one-property-family rule on point values** (lines 425 to 427). Outcomes are defined by intervals. The
  rule should say that each interval condition is replaced by the point value and the ordered rules are applied.
  Read literally ("meet a different outcome's conditions"), every G is renamed, because G's conditions include
  C's. In my simulation that renamed 42% of one-model outcomes under the graded scenario, with no change of
  verdict.
- **Neutral prose** (lines 205, 207 to 210, 325, 341): which text, how many positions, whether it sits in the
  reply as in the loop test or is read as plain text as in the study, and which way round the divergence is
  taken.
- **The odd-one-out items**: the odd sentence's position should be balanced across 1 to 5, and the task line's
  "Answer with its number" (line 289) differs from the general instruction "Answer with the single word only"
  (line 245). Say which is used.
- **Overlap in the readability stage**: "U's interval does not lie above zero" is both F (line 389) and "U is
  too small to read" (lines 356 and 395). Say which name wins.
- **Within-model agreement** (lines 421 to 422): C against one comparison and D against the other both count
  against H1, but they disagree, so the model reads E. Say whether that is intended.
- **Gemma's layers**: state its layer count in step 0, and the band it gives. If it has 34 layers, the medium
  band is layers 18 to 26 (nine layers), so its bank needs about 90,000 decompositions, not 80,000 (line 490).

### RT-556. The language swaps acted on the question only; the line-count swaps acted everywhere. Minor.

Lines 73 to 75 say "the swaps acted only on the question's positions" and conclude that the swaps are weak
grounds for expecting routine use to survive. That holds for the language experiment. In the line-count
experiment, the study's figure caption says the count swap was applied at every position, and the wrap point
was unchanged. So for property family 2 the study's evidence that the routine twin survives is stronger, not
weaker. **Fix:** say so in section 1. It also makes property family 2 the best-grounded pair, which adds weight
to checking its gate early (RT-543) and to RT-547.

## Verdict

**Version 0.4 is not yet ready for step 0. It needs a version 0.5**, a short one. Everything else in the
closure check is closed or nearly so. The rules put each reading in exactly one outcome, and the cross-model
table, with its precedence row, covers every pair. Comparison 2 can now be built, and the facts I checked are
right, with the exceptions named above.

Fix in version 0.5, before step 0:
1. **RT-547.** Settle the routine tasks for property families 3 and 4, by replacing those families or by
   making families 1 and 2 the primary reading. As written, the test cannot count against H1 when the
   removal hurts routine use of the property but not surface odd-one-out tasks.
2. **RT-548.** Add power targets for losing, including the RT-547 scenario.
3. **RT-549.** Take the room's floor from a fixed reference, not from the removal's effect.
4. **RT-550.** Correct the gain for Qwen3.5 (it also uses 1 + g).

These can go into the authoring specification, named there and reviewed with it:
- RT-551 (the lens check over the band, an absolute floor and item length);
- RT-552 (what happens if Comparison 2's damage check fails);
- RT-553 (how E results with a flexible loss are worded);
- RT-554 (clean-margin gap per property family in the variance sample);
- RT-555 (the eight readings listed);
- RT-556 (the line-count swaps, in section 1).

After version 0.5, a closure check limited to RT-547 to RT-550 should be enough.

---

## The filer's check (not part of the review)

*Written by the design's author, 2026-11-27. It closes nothing.*

**Checked by the filer, and confirmed:**
- **RT-550, Qwen3.5's norm.** In the public `transformers` code, `Qwen3_5RMSNorm` stores a weight that starts at
  zeros and multiplies by `(1.0 + self.weight.float())`, as Gemma's norm does. Version 0.4's "(for Gemma, 1 + g)"
  implied otherwise, which was the author's error.
- **RT-556, the line-count swaps.** The study's Figure 21 caption, read by the author on 2026-11-26, describes "a
  clamped lens-coordinate swap mapping the digits 40..49 → 60..69 at every position". The swap was at every
  position, and the line-wrap decision did not change. Version 0.4 over-generalised from the language
  experiment.
- **RT-547, odd-one-out in the study's battery.** The author's own note of the study (read 2026-11-26) lists
  "odd-one-out" among the battery tasks that were essentially unaffected. Version 0.4's surface routine tasks
  for property families 3 and 4 are therefore ones the study already found survive the removal, as the
  reviewer says.

**Not rechecked by the filer:**
- the simulations behind RT-547, RT-548 and RT-553;
- the 128-token fitting length in the lens configuration files (RT-551).

**Where things stand.**
- **RT-534 to RT-546.** Closed, or mostly closed.
- **New findings.** There are ten, RT-547 to RT-556. Two are serious, five moderate and three minor. None is
  fatal.
- **What version 0.5 must fix.** The reviewer asks for a short version 0.5 that fixes four before step 0:
  - the routine tasks for property families 3 and 4 (RT-547);
  - power targets for losing (RT-548);
  - a room floor that does not depend on the removal (RT-549);
  - the Qwen gain (RT-550).
- **The rest.** It can go into the authoring specification.
- **A plain point for John.** RT-547 is the important one, and it was made by the author's own fix in version
  0.4. To keep the routine tasks "routine", the author gave two of the four passage groups tasks that do not
  use the hidden property at all. That made a loss against the hypothesis nearly impossible to read. The
  reviewer's simulation shows the test then counts against H1 only if surface tasks lose, which the study says
  they do not. Choosing how to fix it changes what the test asks, so it is put to John.

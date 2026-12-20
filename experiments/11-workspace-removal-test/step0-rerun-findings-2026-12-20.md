# The workspace removal test, step 0 run again with the reading fault fixed (2026-12-20)

**In one paragraph.** On 2026-12-20 John chose to fix the fault in how step 0 read the models' next-word scores and
to run step 0 again on both models, about $3 with a ceiling of $6 (TimeAssembler worklog decision "End-of-year push",
`67fb2dae`). That is done. The run took one hour on one rented card and cost **$2.72**. With the scores now read
correctly, the same four stops fire as on 2026-12-13, so the test again goes back to John. Gemma's numbers are now
readable for the first time, and they are much less extreme than before: removing ten directions costs Gemma 5.7
nats a word, not 67. That is still enough to change Gemma's top next word at 72% of positions, so Gemma still fails
the rule that the removal must leave the model working. A new diagnostic shows why Gemma is so fragile, in part:
almost all of the length of Gemma's internal activity sits in ten fixed dimensions shared by every position, and any
removal disturbs them. That explains about a third to a half of the damage, not all of it.

**What this says about the models' structure.** Nothing either way. Step 0 checks whether the instrument can be
trusted before it is used, and on these two models, as specified, it still can't be. So this run neither shows nor
rules out a shared workspace in Qwen3.5-4B or Gemma 3 4B. It is not a test of John's account either way: the account
does not say these models have a workspace, and a pass would have been a finding about model structure only (John's
ruling of 2026-12-20).

No pre-registered rule, cut-off or item was changed. The design document and the project file were not touched.

*A nat is the unit step 0 uses for how far two sets of next-word probabilities are apart. A model guessing evenly
over its whole vocabulary is about 12.5 nats from a model that is certain.*

## What was changed before the run

1. **The reading fault was fixed.** The program read next-word scores by applying the model's final scaling step to
   an output that had already been through it, so the step was applied twice (`free-steps-findings-2026-12-13.md`,
   section 2). It now applies the output layer directly, which is what the models themselves do
   (`src/step0_collect.py`, `Hooked.logits`). The test that found the fault (`src/test_final_reading.py`, part A)
   was turned round: it now fails on the old program (5 of 6 checks) and passes on the fixed one. Step 0's nine
   earlier tests (`src/test_step0.py`) still pass on both stand-in models.
2. **The run now checks its own reading on the real model and stops if it is wrong.** Before anything else, the
   program compares its reading with the model's own on the same words. On the card the two agreed exactly (a
   difference of 0.0) on both models, in the quick try and in the full run (`out/*/basics.json`).
3. **A diagnostic was added, outside the pre-registered step 0.** It runs after every pre-registered part has
   finished, decides nothing, and cannot stop the measured run if it fails. It saves a sample of each model's activity
   in the band of layers the removal works on, measures its shape, measures the removal's damage one layer at a time,
   and repeats the removal while leaving the shared part of the activity untouched (section 3 below).
4. **The launcher takes this run's go and ceiling.** It refuses to start without the spending record's row for this
   rerun, and RunPod's own stop is now set at the ceiling ($6 at the card's rate, 2 hours 13 minutes) instead of a fixed
   5.5 hours.

**The independent check.** A fresh session that did not write the change read it against the library's own source
(transformers 5.14.1) and ran the tests. It found no fault that should stop the run and confirmed that both models
apply their final scaling before handing back their output, that the fix matches how the models compute their own
scores, and that every pre-registered part runs exactly as before apart from the fixed reading. It raised five
smaller points. Three were acted on before the run: a comment that wrongly described a soft cap on Gemma's scores (the
code for it was removed, since neither model uses one), a resumed run that could have skipped the reading check, and
the diagnostic's ability to stop the measured run if it crashed. The other two were noted: the launcher's defaults
still name the first run's go, so the rerun's ceiling holds only when the documented command is used (it was); and
the time margin under a $6 ceiling would be thin at a higher card rate (the rate was the priced $2.69).

## 1. The four stops, again

| Stop | 2026-12-13 (reading fault) | 2026-12-20 (reading fixed) | Fires? |
|---|---|---|---|
| **1. The lens rarely shows the expected words** (floor 0.5) | Qwen 0.06, Gemma 0.12 | Qwen 0.06, Gemma 0.12 | Yes, on both |
| **2. The positive control** | failed on both; Gemma unreadable | failed on both; Gemma readable | Yes |
| **3. At least three families pass their rules** | none | none | Yes |
| **4. The removal leaves the model working** (top word kept at half of positions) | Qwen 0.58, Gemma 0.13 | Qwen 0.59, Gemma 0.28 | Yes, on Gemma |

The identity checks passed on both models: with nothing removed, the hooked model gives the same answers as the
untouched one. The reach check passed on both: random directions matched the removal's damage with 402 directions on
Qwen and 13 on Gemma, against a cap of 640. (Gemma needed 79 on 2026-12-13; with the reading fixed, its random-direction
damage and its removal damage both shrank, and the match now comes much sooner.)

### Stop 1: the lens check fails again, as expected

The fix does not touch the lens, and the rates are the same to two decimals: 0.06 on Qwen and 0.12 on Gemma, against a
floor of 0.5. The free steps of 2026-12-13 showed why this will keep happening. Under the rule as written (each
prompt's expected word counted at each of the band's layers, and averaged), no published lens for Qwen3.5-4B reaches
the floor; the best one reaches 0.21. **So this stop fires on any rerun of these models with any published lens,
unless John changes the rule or the lens.** That was known before the run and was not a reason to change the rule.

### Stop 4: Gemma's breakage is real, but far smaller than first read

| | Removal's damage (nats a word) | Top next word kept | Ten directions one at a time |
|---|---|---|---|
| Qwen, 2026-12-13 | 1.13 | 0.58 | |
| Qwen, 2026-12-20 | 1.11 | 0.59 | 1.33 nats; 0.56 kept |
| Gemma, 2026-12-13 | 66.8 | 0.13 | |
| Gemma, 2026-12-20 | **5.7** | **0.28** | 6.5 nats; 0.25 kept |

Qwen barely moved, as the free steps predicted, because its final scaling is nearly even across dimensions. Gemma's
67 nats was almost all the reading fault. But with the fault gone, the removal still changes Gemma's top next word at
72% of ordinary prose positions, which fails the rule that it should change it at no more than half. The reason is in
section 3.

### Stop 2: the positive control fails on both models

The rule: on 50 control questions, the removal must take at least half of the clean model's preference for the right
answer, and must hurt more than each of the two comparison removals does (the difference between them, called U, must
be above zero with its range readable).
- **Qwen:** 42 of 50 questions pass the clean model's gate. The clean margin is 6.2 nats on average; the removal takes
  2.2 of it, less than half. U against random directions is −1.5 (range −3.4 to 0.3) and against the comparison built
  from ordinary text is 1.0 (range −0.5 to 2.4); neither is above zero. Much the same as before the fix.
- **Gemma, readable for the first time:** 41 of 50 pass the gate (27 before). The removal takes 22.6 nats of a clean
  margin of 20.7, more than half. It hurts the control more than the comparison built from ordinary text does (U = 20.3,
  range 16.0 to 24.8: above zero and readable). But it hurts *less* than random directions that cost ordinary prose the
  same amount (U = −5.6, range −9.7 to −1.5). So on Gemma the removal's effect on the control questions is not specific
  to what the lens points at: thirteen random directions do as much or more.

### Stop 3: no family passes

The clean models must tell each pair of near-identical passages apart by 2.2 nats before a removal can be read.
Too few pairs pass this gate in every family, on both models:

| Family | Qwen: pairs passing the gate | Gemma: pairs passing the gate (before the fix) |
|---|---|---|
| 1, language named | 5 of 30 | 8 of 30 (4) |
| 2, line length | 0 of 40 | 5 of 40 (6) |
| 3, code | 5 of 40 | 7 of 40 (0) |
| 4, author | 8 of 20 | 9 of 20 (4) |

Gemma's counts rose with the fix but stay far short. The per-family lens check also fails everywhere, as before.

## 2. What changed because of the fix, in one line each

- Gemma's removal damage: 66.8 → 5.7 nats a word. Its top word kept: 0.13 → 0.28.
- Gemma's control questions passing the clean gate: 27 → 41 of 50.
- Gemma's random directions needed to match the removal: 79 → 13.
- Qwen: every figure within a few hundredths of 2026-12-13, as predicted.
- The lens rates: unchanged, as expected.

## 3. Why removing directions costs Gemma so much

The free steps left one candidate standing: most of Gemma's activity is one large part shared by every position, and
taking out any direction disturbs that shared part. The diagnostic measured this on 12 prose passages (about 2,100
positions per layer), and saved a sample of the activity (section 5).

**The shape is as suspected, and extreme.** In the band of layers the removal works on:

| | Qwen3.5-4B | Gemma 3 4B |
|---|---|---|
| Length of the average activity (the part shared by every position) | 6 to 14 | 29,000 to 46,000 |
| Length of what varies around it (typical position) | 9 to 26 | 4,600 to 11,500 |
| Share of a position's squared length lying along the shared part | 0.25 to 0.33 | **0.96 to 0.99** |
| Share of the shared part's squared length in its ten largest dimensions | 0.56 to 0.80 | **0.995 to 0.999** |

So in Gemma almost all of every position's activity is one fixed pattern, and almost all of that pattern sits in the
same ten of its 2,560 dimensions. Gemma's shared part is nearly identical across text: its direction on the prose and
on the Wikipedia text used to build the comparisons agrees to a cosine of 0.997 or more. Qwen has nothing like it.
When a direction is removed from Gemma's activity, most of what is taken away comes from the shared part: for a
random direction, a typical change of about 460 on the whole activity against about 70 on the part that varies.

**Leaving the shared part alone removes some of the damage, not most of it.** The same removals were repeated with the
shared part (the average activity of the comparison text) subtracted first and added back unchanged afterwards.

| | Damage, as run (nats a word) | Damage, shared part kept | Top word kept, as run → shared part kept |
|---|---|---|---|
| Gemma, the removal | 5.6 | 4.0 | 0.27 → 0.36 |
| Gemma, one random direction at every band layer | 0.69 | 0.38 | 0.72 → 0.81 |
| Qwen, the removal | 1.06 | 0.66 | 0.58 → 0.66 |
| Qwen, one random direction at every band layer | 0.0019 | 0.0018 | 0.98 → 0.98 |

(On these 12 passages; the full 40-passage figures in section 1 are close to the first column.)

Keeping the shared part cuts Gemma's damage by about 30% for the removal and 45% for a random direction. It also
cuts Qwen's removal damage by about 40%, which was not expected and is not explained. But Gemma stays far more fragile
than Qwen even then: one random direction, with the shared part kept, still costs Gemma 0.38 nats, about 200 times
what it costs Qwen. And the part of Gemma's activity that varies is itself concentrated: its ten main directions hold
60% to 86% of its spread, against 26% to 29% on Qwen.

**No single layer does the damage.** Removing at one band layer at a time costs Gemma 0.9 nats at the first band
layer, rising to 1.8 at the last; Qwen goes from 0.13 to 0.43, also rising with depth. On both models the
one-layer costs add up to more than removing at all layers together (Gemma 12.6 against 5.6; Qwen 1.8 against 1.1).

**So, on why Gemma breaks.** Sure: the shape is real (almost all of Gemma's activity is one fixed pattern in ten
dimensions), and disturbing that pattern accounts for about a third of the removal's damage. Not settled: the rest.
Gemma is many times more sensitive than Qwen to small changes in the part of its activity that does vary, and this
run does not show why. What this means for the test: on Gemma, a removal of ten directions per layer cannot leave the
model working, whatever directions are chosen, so Gemma cannot carry this test as designed.

## 4. The cost

| What | Machine | Time | Cost |
|---|---|---|---|
| The quick try, the full run and the diagnostic, both models | `xkqjo54mylxw31`, one RTX PRO 6000 Blackwell (96 GB), secure cloud, $2.69 an hour | 17:01:39 to 18:02:01 UTC | about $2.71 from the time |
| **Balance** | | $39.18 before, $36.46 after (`runpodctl me`) | **$2.72** |

The test has now spent $6.02 in all ($3.30 on 2026-12-13 and $2.72 on this rerun), inside the $6 ceiling John set for
the rerun. The pod was deleted by the launcher's watcher when the run ended; the laptop's own deadline then stood down,
and RunPod's list of pods read empty afterwards. The full run took 51 minutes (Qwen 31, Gemma 20); the quick try's
check projected 48 minutes of scoring, under the 60 allowed.

**One fault in the launcher, again.** As on 2026-12-13, the command that starts the job on the card kept its
connection open, so the launcher waited on it. The connection was closed by hand after about 10 minutes, and the
watcher then started. The laptop's deadline was armed from the start, so no money was at risk. The fix (starting the
job fully detached from the connection) is listed below and was not made here.

## 5. What the run kept

`step0-rerun-2026-12-20/` holds every file the run wrote that git keeps: the full run (`out/`), the quick try
(`out-quick/`), the analysis (`out/analysis.json`, written by `src/step0_analyse.py`, and its printout `analysis-printout.txt`), the run log,
the package list, the checksums (all 44 match), the pod's creation record, and the watcher's and deadline's logs.
The raw activity samples (`out/<model>/activity_sample.pt`, 512 positions per band layer, 16-bit, about 21 MB each)
are not in git, which ignores such files. They are kept in the main checkout's ignored `artifacts/` folder,
`artifacts/workspace-removal-test/step0-rerun-2026-12-20/<model>/activity_sample.pt`; their SHA-256 sums are
`7de0cbf4…ed0fa` for Qwen and `3de7fa0d…e758` for Gemma, also listed in `sums.txt`. No passage text is kept in the
item files.

## 6. John's choices when he returns

Nothing here is decided or started. The program pauses on 2027-01-04. Each choice that rents a machine needs its own go.

1. **Change the lens rule.** The lens floor of 0.5 was set without a published rate to anchor it, and under the rule
   as written no published lens for these models can reach it. Changing it is a change to a pre-registered cut-off,
   which needs John's ruling, recorded with its reason before any further run. It would not, on its own, clear the
   other three stops.
2. **Use a better lens.** The published J++ lens for Qwen3.5-4B would raise Qwen's lens rate from about 0.06 to about
   0.21 under the same rule (free-steps findings, section 1). Still short of the floor, and a change to the design.
3. **Move to larger models** (9 to 27 billion parameters, which have published lenses). Not priced; a rough estimate
   is $6 to $10 for one step 0 run on 9 to 12 billion parameter models. Published lens rates for larger models are
   about the same as for the 4B ones, so it is not shown to help the lens stop. It might help the clean models tell
   the twins apart (stop 3), which is untested. Gemma 3's larger models may share Gemma 3 4B's shape (section 3);
   that should be checked for free from their published weights before choosing them.
4. **Close the test.** Close the workspace removal test with step 0, the free steps and this rerun as its record,
   $6.02 spent. The record would say: on two 4B models with published lenses, the instrument could not be shown to
   work. The lenses do not show the expected words often enough; the models only weakly tell the test passages apart;
   and on Gemma any removal of this size breaks the model, partly because of the shape of its activity. It would say
   nothing about whether these models have a shared workspace.

## Follow-ups that are not John's

- Start the job on the card fully detached, so the launcher does not wait on the connection (both runs hit this).
- Make the launcher's defaults refuse to run without a named go, instead of falling back to the first run's.

## Where every number comes from

| Numbers | File |
|---|---|
| The four stops, the control, the families, the lens rates | `step0-rerun-2026-12-20/out/analysis.json` and `step0-rerun-2026-12-20/analysis-printout.txt` |
| The removal's damage, the top word kept, one at a time | `step0-rerun-2026-12-20/out/<model>/prose.json` |
| The reach check | `step0-rerun-2026-12-20/out/<model>/comp1.json` and `bank.json` |
| The reading check and the identity checks | `step0-rerun-2026-12-20/out/<model>/basics.json` |
| The shape, the shared-part-kept removals, the one-layer damage | `step0-rerun-2026-12-20/out/<model>/activity.json` |
| The 2026-12-13 figures | `step0-run-2026-12-13/out/analysis.json`; `step0-findings-2026-12-13.md` |
| The cost | `docs/spending-record.md`, the row of 2026-12-20; the watcher's log, `step0-rerun-2026-12-20/watch-log.txt` |

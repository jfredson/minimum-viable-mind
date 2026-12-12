# The workspace removal test, step 0: priced proposal

*Written 2026-12-11, after John's "Start the workspace test rented run". Step 0 is the test's first rented run
(design, `docs/workspace-removal-test-design-2026-11-26.md`, version 0.7.2, section 9, step 2; item authoring
specification, sections 10 and 11). Nothing is rented until John gives his go in his own words, on this estimate
and this ceiling.*

## In short

- **The estimate:** about **$8** for both models, within about $5.50 to $11.
- **The proposed ceiling:** **$15**. At that point a timer on the Mac deletes the machine, whatever it is doing.
- **How long:** about 3 hours on the rented card, within 2 to 4. After that comes about an hour of analysis on the
  Mac, which is free.
- **One thing is not ready.** The program that runs step 0 on the card has not been written yet (below). Until it
  is written and tested on the Mac, a go would have nothing to run. The estimate is checked again against that
  program before anything is rented.

## What step 0 does

Step 0 runs each model, first Qwen3.5-4B and then Gemma 3 4B instruction-tuned, with its published lens. It
checks that everything works before most of the battery is written, and it measures the spreads that the
sample-size simulation needs. In order:
- **The basics.** Load each model and its lens, and check that a removal of zero changes nothing (the identity
  check). Confirm the layer count, and the chat template with "thinking" switched off.
- **The lens checks.** Does the lens read plain prompts, chat-formatted prompts and prompts as long as the items?
  And, for each family, does the lens see the hidden property in the passage?
- **The removal.** Measure how far removing directions one at a time differs from removing their span together.
  Then run the positive control's 50 half-A questions at the study's medium strength. Then the ceiling: does the
  removal leave the model's top next word in place at least half the time on plain prose?
- **The two comparisons.** Build Comparison 2's bank. Then search for the number of random directions that
  matches the removal's damage: this is the reach check for Comparison 1.
- **The variance sample, committed with this proposal.** Each item is scored clean, with the removal and with
  each comparison. It also gets the floor prompt, and in families 1, 3 and 4 the local-cue prompt. From these come
  the routine room rule, the local-cue check, the matching dropout and the spreads.

The design's stopping rules are read on the Mac afterwards, not on the card. The design returns to John if any of
these happens:
- the reach check fails;
- the lens-quality check fails;
- the positive control fails on both models;
- fewer than three families remain.

## What is ready

- **The variance sample,** `batteries/step0-sample/`, generated from the reserve slice with seed 1 (specification,
  section 10):
  - 30 passages in family 1 and 20 in family 4, as John's ruling of 2026-12-11 foresaw (specification, section 19);
  - 40 each in family 2 (line length) and family 3 (code);
  - 20 of family 1's anomaly items;
  - half A's 50 control questions.

  That is 200 items, with 474 question versions and 2,370 answers to score. A second run with the same seed gives
  identical files.
- **The sample's separate check passes** (`src/check_battery.py`):
  - no FLORES+ text in any committed file (all 20,051 sentence openings searched for);
  - the 70 full items for families 1 and 4 match their checksums;
  - every answer passes the copy rule, the different-first-piece rule and the reply-boundary check.
- **Gemma's licence is accepted.** John said so on 2026-12-11: "I accepted the Gemma licence". Confirmed the same
  day at 17:40 Pacific, with a check that cost nothing and downloaded nothing:
  - Hugging Face's access check on the gated `google/gemma-3-4b-it` repository answered that this account's token
    has access;
  - a request for one weight file's details (not the file itself) returned its size, 4.96 GB.

  The token was not printed. John has nothing more to do here.
- **Both models and both lenses are reachable.**
  - The two models: 9.3 GB (Qwen) and 8.6 GB (Gemma).
  - The two lens files, named in design section 3, in `neuronpedia/jacobian-lens`: 0.41 GB and 0.43 GB.
- **The keys are where the tools expect them.** Names and files only:
  - the Hugging Face token in `~/.cache/huggingface/token`, readable by John's account only;
  - RunPod's command-line settings in `~/.runpod/config.toml`;
  - the reaper key in `~/.runpod/reaper-key`, readable by John's account only.

  One point for John: `config.toml` holds the RunPod key, and it is readable by other accounts on this Mac
  (mode 644, where the reaper key is 600). Making it 600 is his call, and it does not block the run.
- **The RunPod balance is $45.16** (2026-12-11), above the ceiling. The account's own spending limit is $80. The
  only standing charge is the storage volume, at $0.013 an hour.
- **The safeguard is tested.** The laptop's machine deadline (`experiments/06-mvm-0a-constructed-self-index/src/machine_deadline.sh`)
  deletes a machine when its money runs out, whatever the run is doing. Its self-test passed all 20 cases on
  2026-12-11, using stand-ins and renting nothing. It does not depend on RunPod's own terminate-after setting,
  which an earlier run found did not fire on its own.

## What is not ready

**The step 0 program.** Experiment 11 has the item generator, but not yet the program that runs on the card. The
loop test's collection script does not carry over, because its hooks are different. The program must:
- load each model with its lens, in the format the lens files use;
- hook the residual stream at every layer of the band;
- rank the lens directions, spare the clean model's ten likeliest words, and remove the span of the top ten;
- build Comparison 1's random directions and Comparison 2's bank, including the gradient pursuit;
- score every answer as a whole, under specification section 18;
- write each phase's results to disk as soon as that phase finishes.

It also needs a small launch script. That script creates one pod, arms the machine deadline at the ceiling,
copies the code and the sample, runs a quick try and then the full run, fetches the results, and deletes the pod.

**Writing and testing the program is free.** It can be tested on the Mac on a small open model, as the loop test's
code was, before any rental. Then it gets an independent check, as every step of this test has. A fair guess is
one working session for the program and one for its check.

## The price

- **The card.** One RTX PRO 6000 (96 GB), RunPod secure cloud, $2.69 an hour. That was the rate on the loop test's
  last machine, on 2026-11-24. It is read again from the creation record, and the deadline uses whichever rate is
  higher, as its self-test shows. The card holds either model at 16-bit (about 9 GB) with room for one layer's lens
  dictionary (about 1.3 GB) and the work. A 48 GB card would also do. If one is cheaper on the day, it may be used
  under the same dollar ceiling.
- **Where the time goes:**

  | Part | Time |
  |---|---|
  | Create the pod, copy, install, download two models and two lenses (about 19 GB) | about 20 minutes |
  | A quick try on a few items of each family | about 15 minutes |
  | Qwen: the basics, lens checks, control, ceiling, bank, reach search, variance sample | about 60 to 75 minutes |
  | Gemma: the same | about 60 to 75 minutes |
  | Fetch the results and delete the pod | about 10 minutes |
  | **Total** | **about 3 hours, within 2 to 4** |

- **Comparison 2's bank, the largest single piece.** 10,000 positions for each layer of the band:
  - Qwen: 8 layers, 17 to 24 of 32, so 80,000 vectors;
  - Gemma: about 9 layers of 34, so about 90,000.

  Each vector's 16 strongest lens components are found by 16 rounds of searching a dictionary the size of the
  vocabulary, about 248,000 directions for Qwen. That is about 2 × 10¹⁵ arithmetic operations per model. The card
  does that in a few minutes of compute, and well under half an hour per model with the overheads. So it is the
  largest single piece of work, but not the largest part of the time. The forward passes over the 200 items, each
  scored under four or more conditions, take most of the time.
- **Storage.** The pod's own disk is billed with the card, at a few cents for the run. The standing storage volume
  costs $0.013 an hour whether or not step 0 runs, so it is not counted here.
- **The estimate:** 3 hours at $2.69 is about **$8**. Between 2 and 4 hours it is $5.40 to $10.80.

## The ceiling: $15, and why

- **What happens.** At $15, 5.5 hours at $2.69, the laptop's machine deadline deletes the pod. A fetch is
  scheduled half an hour earlier, at 5 hours, so the results written by then come home first. RunPod's own
  terminate-after setting is also set for 5.5 hours, as a second stop.
- **Why $15.** It is the design's own figure ("probably under $15 for both models"). It is nearly twice the
  estimate, which leaves room for a slow first try or one fix on the card. A run still going past 5 hours is
  stuck, not slow, and more money would not buy the answer.
- **What is lost if it stops at the ceiling.** Up to $15 is spent. Each phase writes its results as it finishes,
  and the fetch at 5 hours copies them home, so only the phase in progress is lost. If that phase is the Gemma half,
  Qwen's results stand, and Gemma needs a second go with its own estimate. Nothing about the test's outcome can be
  lost, because step 0 decides no outcome: it checks the tools and measures spreads.

## The run, once John has given his go

1. Record John's go in his words, with the estimate and the ceiling, in `docs/spending-record.md` and the
   worklog. Note the balance.
2. Create one pod. Arm the machine deadline at once, from the creation time and the higher of the two rates. Set
   RunPod's terminate-after setting. Schedule the fetch.
3. Copy the program, the sample and the ignored full items for families 1 and 4. The FLORES+ text is deleted from
   the pod with the pod.
4. Pass the Hugging Face token to the pod for Gemma's download only. It is never printed or written to a file that
   comes home.
5. Run the quick try, then the full run. Fetch the results, delete the pod, and note the balance.
6. On the Mac: the analysis, the stopping rules and the findings. Then the sample-size simulation (design, section
   9, step 3).

## What John is asked to decide

1. **Go, up to $15, once the step 0 program is written and checked.** Recommended. The next free step is writing
   the program. The rental waits for its check, and for the estimate to be confirmed against it.
2. **Change the ceiling.** For example $10, to keep the spend tighter. At that level a slow first try could stop the
   run before Gemma's half is done.
3. **Wait.** The free work stands as it is. The project pauses on 2027-01-04.

## Addendum, 2026-12-11: the step 0 program, its check, and two readings fixed before the run

*Added after John's go ("Yes, up to $15", to "Approve step 0 at up to $15, once its program is written and
checked?"), once the program existed.*

**The program.**
- `src/step0_collect.py` runs on the card; `src/step0_analyse.py` reads the pass rules on the Mac.
- `src/step0_launch.sh` creates the pod, and `src/step0_watch.sh` fetches the results and deletes it.

**Its tests** were run on the Mac, at no cost:
- **Nine checks of the core operations** pass on tiny random stand-ins of both models (`src/test_step0.py`). They cover the removal and its sparing of the ten likeliest words, the lens ranking, both comparisons, the bank, whole-answer scoring and the identity check.
- **The whole collection** runs end to end on the stand-ins.
- **Twelve checks of the launcher's money safeguards** pass against a stand-in for RunPod's tool (`src/test_step0_launch.sh`):
  - it refuses without a go row;
  - it stops at a rate above $3.23;
  - it arms the deadline at 5.5 hours and $15;
  - it deletes the pod if SSH never comes up, or if the creation output can't be read.

**Its independent check** (`docs/reviews/2026-12-11-workspace-test-step0-program-check-claude-code.md`) found
three faults that would have blocked the launch, and nine smaller ones. All are fixed. None changes the price or the
design.

**Two readings, fixed here before any result exists.**
1. **The lens-quality check's "target word" (specification section 11).** It is read as each prompt's
   *intermediates*, the words the lens is meant to show part-way through the model. For the association, typo and
   poetry sets that is a single word. For the multilingual set it is four words, and a prompt's score at a layer is
   the share of them in the top 10. The multilingual set's separate "target" field only marks where the reading is
   taken, as the reference repository's own README says. A reading on that field is computed from the saved hits
   and reported beside it, deciding nothing.
2. **The local-cue check's "ratio of mean margins" (design section 5).** It is read as the share of the room that
   the local-cue prompt recovers above the floor: (mean local-cue margin minus mean floor) divided by the mean room.
   The family fails at 0.5 or more. The plain ratio of the mean local-cue margin to the mean room is reported beside
   it, deciding nothing.

**One thing for John during the run:** keep this Mac on power with its lid open. The deadline and the watcher run on
it. A closed lid sends it to sleep, and RunPod's own stop would then be the only one left.

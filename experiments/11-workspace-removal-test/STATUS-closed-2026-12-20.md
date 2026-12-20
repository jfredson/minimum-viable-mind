# The workspace removal test (experiment 11): closed, and what it found

*Written 2026-12-20, after step 0 was run a second time with a fault in its reading fixed. Later the same day John
closed the test ("Close the workspace test"), choosing the last of the four options that were left. This note is
the test's closing record.*

## What the test is for

Minimum Viable Mind's first hypothesis (H1, open question Q10) is about a shared workspace: one limited space whose
contents many processes in a system read and write. The test removes the most active workspace contents from an open
model, in a band of middle layers fixed in advance, and asks whether that costs the model's flexible use of a
passage's hidden property more than its routine use of the same property, beyond two comparisons matched on damage.
The design is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.7.3.

Since John's ruling of 2026-12-20 (design version 0.7.3), every outcome is reported as a finding about the models'
structure: a shared workspace shown present, or not shown. It is not a test of the Sentient Horizons account, because
anyone who thinks a system has a shared workspace expects the loss whatever they think about experience.

## Where it stopped, and why it was closed

Step 0 checks whether the instrument can be trusted before the test itself is run. It has now run twice on
Qwen3.5-4B and Gemma 3 4B, and the same four of its stopping conditions fired both times:

1. **The lens check.** The lens (the published tool that reads which words a middle layer is leaning towards) shows the
   expected words at a rate of 0.06 on Qwen and 0.12 on Gemma, against a floor of 0.5 fixed in advance. Under the rule
   as written, no published lens for Qwen3.5-4B reaches the floor; the best reaches 0.21. **This stop fires on any
   rerun of these models with any published lens, unless the rule or the lens changes.**
2. **The positive control** fails on both models. On Gemma the removal hurts the control questions less than random
   directions of the same damage do, so its effect is not specific to what the lens points at.
3. **No family of test items passes** its gate: too few pairs of near-identical passages are told apart by the clean
   models.
4. **The removal must leave the model working.** Gemma fails: the removal changes its top next word at 72% of ordinary
   positions, against a limit of half.

What the second run added:
- **A fault was fixed.** The first run applied each model's final scaling step twice when it read next-word scores.
  That made Gemma's damage look like 67 nats a word; read correctly, it is 5.7. Qwen barely changed.
- **Part of why Gemma is fragile.** In Gemma, 96 to 99% of each position's activity lies along one fixed pattern, held
  almost entirely in 10 of its 2,560 dimensions, and any removal disturbs it. Leaving that pattern untouched removes
  about a third to a half of the damage. The rest is not explained.
- **Nothing is shown either way** about whether these models have a shared workspace.

## The decision

Four options were left after the second run: change the lens rule, use a better lens, move to larger models, or
close the test. John closed it on 2026-12-20. The reasons given to him:
- **Changing the lens floor after seeing it fail twice** would be the same fault the paper's mock peer review found
  in experiment 1, where a check was rewritten after its result was known. A cut-off set in advance is only worth
  something because it is not moved once the data is in.
- **The lens is one of four failed checks.** The positive control, the item families and Gemma's breakage fail
  whatever the lens rule says.
- **Even a pass** would have shown only whether these models have a shared workspace, not anything about
  experience (design version 0.7.3).

Open question Q10 stays open. This test does not answer it either way.

## If the question is taken up again

Run it as a new, separately registered test, not as a rescue of this one:
- a lens rule taken from the published evaluations (for example, each expected word at its best layer) and fixed
  before any data is collected;
- models for which a published lens is already shown to work;
- a check, before anything is built on it, that the removal leaves each model working.

The settled parts can be reused: the step 0 program with its reading fixed (`src/step0_collect.py`, and the test
that guards the fix, `src/test_final_reading.py`), the launcher with its deadline and watcher, the item families
and the authoring specification.

## Where the records are

The step 0 work came in on three pull requests, each on top of the one before, merged together when the test closed:
- **Pull request 259**, branch `claude/workspace-step0-run-2026-12-11`: the step 0 program and the first run
  (`step0-findings-2026-12-13.md`).
- **Pull request 260**, branch `claude/workspace-free-first-steps-2026-12-13`: the free checks after the first run
  (`free-steps-findings-2026-12-13.md`).
- **Pull request 268**, branch `claude/workspace-rerun-2026-12-20`: the fix and the second run
  (`step0-rerun-findings-2026-12-20.md`).

The raw activity samples from the second run (about 21 MB each) are kept outside git, in the ignored folder
`artifacts/workspace-removal-test/step0-rerun-2026-12-20/`, with their checksums in the run record.

## What it cost

| Run | Cost |
|---|---|
| Step 0, 2026-12-13 | $3.30 |
| Step 0 again, reading fixed, 2026-12-20 | $2.72 |
| **Total** | **$6.02** |

Each run was within the ceiling John set for it. No rented machine is running.

## What a new test would also need

- The launcher hung on the connection that starts the job, on both runs, and was closed by hand each time (the
  deadline that deletes the machine was armed throughout). Fixing it needs no ruling.
- The launcher's defaults still name the first run's go; any new run needs its own spending-record row and ceiling.
- The self-model half of H1, and the split test (Q11), are not designed, and nothing here depends on them. The split test's planned route, taking the
  speaker cue out of the input, risks removing incoming information rather than the split itself; the Working
  Position on the split says those two losses must be told apart.

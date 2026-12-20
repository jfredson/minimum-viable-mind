# The workspace removal test (experiment 11): paused, and where it stopped

*Written 2026-12-20, after step 0 was run a second time with a fault in its reading fixed. This is the place to
start if the test is taken up again. The test is not closed: what happens next is John's decision, and the four
options are below.*

## What the test is for

Minimum Viable Mind's first hypothesis (H1, open question Q10) is about a shared workspace: one limited space whose
contents many processes in a system read and write. The test removes the most active workspace contents from an open
model, in a band of middle layers fixed in advance, and asks whether that costs the model's flexible use of a
passage's hidden property more than its routine use of the same property, beyond two comparisons matched on damage.
The design is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.7.3.

Since John's ruling of 2026-12-20 (design version 0.7.3), every outcome is reported as a finding about the models'
structure: a shared workspace shown present, or not shown. It is not a test of the Sentient Horizons account, because
anyone who thinks a system has a shared workspace expects the loss whatever they think about experience.

## Where it stopped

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

## The four choices for taking it up again

- **Change the lens rule.** For example, count each expected word at its best layer rather than averaging over the
  band, as the published evaluations do. Only John can change a cut-off, recorded with its reason before any further
  run.
- **Use a better lens.** None published for these models reaches the floor under the current rule.
- **Move to larger models.** Not priced; roughly $6 to $10 a step 0 run at 9 to 12 billion parameters. Published lens
  rates for larger models are about the same as for the 4B models, so this may not clear stop 1 on its own.
- **Close the test,** with what it found about the instrument and about Gemma recorded as results.

## Where the records are

The step 0 work sits on three pull requests, each on top of the one before, none merged:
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

## What is still owed if the test is taken up again

- The launcher hung on the connection that starts the job, on both runs, and was closed by hand each time (the
  deadline that deletes the machine was armed throughout). Fixing it needs no ruling.
- The launcher's defaults still name the first run's go; a new run needs its own spending-record row and ceiling.
- The self-model half of H1, and the split test (Q11), are not designed. The split test's planned route, taking the
  speaker cue out of the input, risks removing incoming information rather than the split itself; the Working
  Position on the split says those two losses must be told apart.

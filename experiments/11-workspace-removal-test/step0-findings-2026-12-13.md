# The workspace removal test, step 0: what the rented run found (2026-12-13)

**In one paragraph.** Step 0 ran in full on one rented RTX PRO 6000 (96 GB) for 58 minutes, on both models (Qwen3.5-4B and
Gemma 3 4B), and cost **$3.30** in all, inside John's go of "Yes, up to $15". Four of the stops fixed before the run
fired, so the test goes back to John before anything else is built or rented:
- the lens-quality check failed on both models;
- the positive control failed on both models;
- no family is left that passes its rules, where at least three were needed;
- on Gemma, the removal breaks the model outright, so the ceiling rule fails.

The reach check passed on both models. The identity checks passed. Nothing here is a finding about the workspace
account; step 0 measures whether the instrument can be trusted, and on these two models, as specified, it can't yet.

The analysis is `step0-run-2026-12-13/out/analysis.json`, written by `src/step0_analyse.py` from the files the run
fetched. The go request is `step0-priced-proposal-2026-12-11.md`; its pass rules and the two readings fixed before the
run are unchanged.

## The cost

| What | Machine | Time | Cost |
|---|---|---|---|
| Try 1: no way in (see below); deleted by hand | `4khoxhy0ooe0ee` | 17:30 to about 17:40 UTC | together about $0.63 |
| Try 2: no way in; deleted by the launcher | `596hec6kqyzwrx` | 17:41 to 17:50 UTC | |
| Try 3: the run | `xqu6crt9bk5o65` | 17:50 to 18:49 UTC | about $2.67 |
| **All three** | | | **$3.30** |

The balance read $44.66 before try 1 and $41.36 after try 3 (`runpodctl me`), a fall of $3.30, which includes about
two cents of the standing storage charge. Each machine ran at $2.69 an hour, the priced rate. The pricing estimate was
about $8 for 3 hours; the run took one hour, because the scoring ran faster than the conservative budget.

**Why the first two tries failed, and what changed.** Both were faults in the launcher that the free tests on the Mac
could not show, because those tests run against a stand-in for RunPod:
1. **No connection port.** A machine created straight from a software image, as this launcher creates it, opens no
   ports unless asked. Earlier experiments created machines from a RunPod template, which opens the SSH port by
   itself. The launcher now asks for it (`--ports "22/tcp"`).
2. **RunPod's main address vanished.** Minutes after try 1 was created, `rest.runpod.io` stopped existing in RunPod's
   own address records ("no such host"), so the launcher's delete failed. Try 1 was deleted by hand through RunPod's
   older address (`api.runpod.io/graphql`), which still answered. A new wrapper, `src/runpod_cli.sh`, now falls back
   to that older address for looking up, listing and deleting machines and for reading the balance. The launcher,
   the watcher and the laptop deadline all use it; it deleted try 2 on its own.

A third fault was found during the run. The command that starts the job on the machine kept the connection open, so
the launcher waited on it and the watcher did not start for 12 minutes; the connection was closed by hand and the
launcher went on. The start command now detaches properly (`ssh -n` and input from `/dev/null`). The launcher's
twelve free tests still pass with all three changes.

The ceiling was lowered for each retry ($14.50, then $14) so that the three machines together could not pass $15.

## What each check found

### The identity checks: passed on both models
With nothing removed (10 directions set to 0, and Comparison 1 with no random directions), the hooked model gives the
same answers as the untouched one.

### The lens-quality check: failed on both models
The rule (specification section 11): a prompt passes at a layer if its expected word is in the lens readout's top 10
words; the pooled rate over the four reference prompt sets must be at least 0.5 on the plain reading, and the chat
readings must keep at least 0.8 of it.

| | Plain | Chat | Chat at item length |
|---|---|---|---|
| Qwen3.5-4B | **0.06** | 0.08 | 0.12 |
| Gemma 3 4B | **0.12** | 0.13 | 0.12 |

The ratio part of the rule passes; the floor of 0.5 fails badly on both. By set, the typo set does best (Qwen 0.16,
Gemma 0.31); the association and poetry sets are close to zero on both models. The second reading, on the
multilingual set's "target" field, gives nearly the same pooled rates (0.05 and 0.12).

**Is the low rate a fault in the program?** It was checked during the run, on the same machine, with a separate
script (`src/lens_probe.py`; results in `step0-run-2026-12-13/lens-probe/`). On the first 40 prompts of each set it
read four ways: the lens as the program applies it to each layer's output; the lens turned the other way round; the
lens applied to each layer's input; and no lens at all. The program's way did as well as or better than every other on both
models, and it was the turned-round version that collapsed (to 0 on Gemma). On association and poetry, no layer of
either model, inside the band or outside it, put the word in the top 10 for more than a few prompts in 40. So the
program applies the lens the way that works best; the low rate belongs to the lens and these prompts at this
reading position, unless the reference repository scores them in a way the program does not copy. That last
possibility is open: the reference's own published rates were not compared here, and they should be before anything
is decided.

### The ceiling: passed on Qwen, failed on Gemma
The removal of 10 directions must leave the model's top next word unchanged on at least half of ordinary prose
positions.
- **Qwen:** keeps the top word at 0.58 of positions; the removal costs 1.13 nats a token. Passes.
- **Gemma:** keeps it at 0.13; the removal costs **67 nats a token**, far more than a model guessing at random over
  its whole vocabulary would lose (about 12.5). Removing ten directions breaks Gemma outright, and removing 79 random
  directions (Comparison 1 at matched damage) does the same. This is not explained yet. A free look at Gemma's layer
  activity before any rerun should come first: one candidate is that Gemma carries a few very large values in its
  layer activity which any projection disturbs; another is a fault in how the hook handles Gemma.

### The reach check: passed on both models
Comparison 1 matched the removal's damage with 398 random directions on Qwen and 79 on Gemma, both under the cap of
640. Comparison 2 fell short of the removal's damage at 0.51 of positions on Qwen, and reached it everywhere on
Gemma only because Gemma's removal damage is so large that the comparison's own (0.93 nats) never had to match it.

### The positive control: failed on both models
On half A's 50 control questions, the removal must cut the clean margin by at least half, and the gap between the
removal and each comparison (U) must be above zero with its interval readable.
- **Qwen:** 42 of 50 pass the gate. The clean mean margin is 6.5 nats and the removal takes 2.4 nats off it, less
  than the half (3.25) the rule asks for. U is not above zero for either comparison (Comparison 1: −1.06, interval
  −2.68 to 0.49; Comparison 2: 1.26, interval −0.25 to 2.72). Fails.
- **Gemma:** 27 of 50 pass the gate. The clean mean margin is 22.6 nats and the removal takes 31.0 off it, more
  than half, but only because the removal breaks Gemma (see the ceiling). Against
  Comparison 2, U is 31.1 (interval 15.4 to 52.0), above zero; against Comparison 1, it is −18.0. Neither is readable
  by the rule. Fails.

### The four families: none passes
The 2.2-nat gate (the clean model must tell each pair of twins apart by at least 2.2 nats) passes on too few pairs in
every family, so every family fails at its first rule:

| Family | Qwen: pairs passing the gate | Gemma: pairs passing the gate |
|---|---|---|
| 1, language named | 6 of 30 | 4 of 30 |
| 2, line length | 0 of 40 | 6 of 40 |
| 3, code | 5 of 40 | 0 of 40 |
| 4, author | 8 of 20 | 4 of 20 |

The per-family lens check also fails in every family on both models, and in family 1 the lens shows the language's
name in the passage body only rarely (for example 2% to 5% of positions for French on Qwen). The local-cue rule
passes wherever it can be read, so the twins do not give their answer away locally; the trouble is upstream, in the
clean models' weak grip on the property in the first place.

## What this means, and what goes back to John

The stops fired as written; the go request said that when one fires, the test returns to John before anything more
is spent. In plain terms: on these two models, with these items, (1) the lens rarely shows the words it is meant to
show, (2) the models only weakly hold the properties the items test, and (3) on Gemma the removal itself breaks the
model. Any of the three is enough to make a removal result unreadable.

Questions for John, none of which this run can settle:
1. **The lens.** Compare the program's lens rates with the reference repository's own published ones on the same
   prompt sets (free). If they match, the floor of 0.5 (stated as unanchored when it was set) may be wrong for 4B
   models, or these lenses may not be good enough for the test at all.
2. **Gemma's breakage.** A free look at Gemma's layer activity, to find why removing a few directions costs 67 nats.
3. **The gate.** Whether the items need stronger properties, longer passages or larger models for the clean model to
   tell the twins apart.

## What the run kept

`step0-run-2026-12-13/` holds every file the run wrote: the full run (`out/`), the quick try (`out-quick/`), the run log,
the package list, the checksums (all match), the lens probe, the machine's creation record, and the logs of the
watcher and the laptop deadline. No passage text is in them: the item files carry ids and scores only. FLORES+ text
stays in the ignored `batteries-local/` folder.

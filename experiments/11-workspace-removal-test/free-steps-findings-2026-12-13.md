# The workspace removal test: the free first steps after step 0's four stops (2026-12-13)

**In one paragraph.** John agreed on 2026-12-13 to do the free first steps before changing any rule or model
(the decision is TimeAssembler worklog entry `95c2bca4`; the task that holds it is `aaec2748`). They are done, and
nothing was spent. Three things came out of them.
1. **The program's lens is not doing worse than published lenses.** On Qwen3.5-4B, scored by step 0's own rule on
   the same prompts, the lens step 0 used reads about as well as the two published lenses of its kind. But no
   published lens for this model comes near the 0.5 floor under that rule: the best one reaches 0.21.
2. **The step 0 program has a fault in how it reads the models' next-word probabilities.** It applies each model's
   final scaling step twice. On Qwen the effect is small. On Gemma it is large: it roughly doubles the spread of
   the scores and bends them. Every clean and altered score in step 0 was read this way, so Gemma's 67 nats, both
   models' positive control and every family's gate were measured on a distorted reading. The lens checks were not.
3. **Why Gemma breaks is narrowed but not settled.** The removal's own arithmetic is sound, and the choice of
   directions is not the cause, because random directions break Gemma too. The reading fault inflates the number.
   Whether Gemma would still break with the reading fixed cannot be found without running Gemma, and Gemma's
   weights are not on this Mac.

No rule, cut-off or item was changed, the pre-registered documents are untouched, and `src/step0_collect.py` is
unchanged. The choice at the end is John's.

*A nat is the unit step 0 used for how far two sets of probabilities are apart. A model guessing evenly over its
whole vocabulary is about 12.5 nats from a model that is certain.*

## What was done, and what could not be

- **Read:** the reference repository (https://github.com/anthropics/jacobian-lens, commit `581d3986`), the study's
  page, the card of the lens files step 0 used (https://huggingface.co/neuronpedia/jacobian-lens), and a published
  evaluation of lenses on Qwen3.5-4B (https://huggingface.co/bubskee/qwen3.5-4b-r-jpp-lenses). That evaluation's
  small result tables are copied into `free-steps-2026-12-13/published-qwen3.5-4b-lens-eval/`.
- **Computed** from files already in this repository: `src/free_steps_analyse.py` writes
  `free-steps-2026-12-13/analysis.json`.
- **Tested** on the Mac, on tiny random stand-in models: `src/test_final_reading.py`, all checks pass
  (`free-steps-2026-12-13/test-final-reading-printout.txt`).
- **Not done: any run of the real models.** Neither model's weights are on this Mac. Gemma 3 4B is about 9 GB; the
  Mac has 12 GB of disk free and 16 GB of memory, and John's standing instruction is that model runs go to a rented
  machine, not the Mac. So the "free look at Gemma's layer activity" that step 0's findings asked for was not
  possible at no cost. What it would cost is in the last section.

## 1. The lens: is the program's lens doing worse than the published one?

**No published rate exists for the lens files step 0 used.** The study reports its lens comparisons for Claude
models, as charts. The reference repository holds prompts and code, with no rates. The lens files' card gives no
rate for the plain Jacobian lens on either model (`free-steps-2026-12-13/published-lens-card-rates.json`).

**What does exist** is a published evaluation of three other readings of Qwen3.5-4B, at the same model revision
step 0 ran, on the same prompt sets: no lens at all, the R lens, and the J++ lens (two later variants of the
Jacobian lens). It gives every word's rank at every layer, so step 0's rule can be applied to it exactly. The table
gives the share of readings with the expected word in the top 10, on the 241 prompts of the four sets that the
published evaluation scored.

| Prompt set | No lens (published) | R lens (published) | J++ lens (published) | **Step 0's lens** |
|---|---|---|---|---|
| Multilingual | 0.041 | 0.085 | 0.206 | **0.075** |
| Association | 0.000 | 0.006 | 0.030 | **0.006** |
| Typo | 0.104 | 0.321 | 0.610 | **0.151** |
| Poetry | 0.000 | 0.003 | 0.013 | **0.000** |
| **The four sets, step 0's rule** (mean over layers 17 to 24) | 0.036 | 0.104 | 0.215 | **0.058** |
| The four sets, the word's best layer within 17 to 24 | 0.114 | 0.244 | 0.383 | **0.182** |
| The four sets, the word's best layer of all 31 | 0.326 | 0.311 | 0.476 | not recorded by step 0 |

(Source: `analysis.json`, `part1_lens_rates`. On all 403 prompts step 0's rate for Qwen is 0.062, the figure step 0
reported as 0.06.)

**So the answer is no.** Step 0's lens sits between "no lens" and the R lens on every set, where a plain Jacobian
lens would be expected to sit. I am fairly sure of this for Qwen. For Gemma 3 4B no published evaluation was found,
so nothing can be compared; Gemma's own rate (0.12) is twice Qwen's.

**A check that the two measurements agree.** A reading with no lens at all depends only on the model, the prompts,
the reading position and the scoring. Step 0's probe took that reading on the first 40 prompts of each set, and the
published evaluation took it on its own items. They agree: on the multilingual set 0.041 against 0.041 over the
band, with the best layer at 27 in both (0.22 and 0.25); on the typo set 0.12 against 0.10, with the best layer at
3 in both (0.80 and 0.78) (`part3_no_lens_cross_check_qwen`). So the model revision, the prompts, the positions and
the scoring are the same in both, and a fault in any of them would have shown here.

**Where step 0's figure and the published headline differ.** The J++ lens for Qwen3.5-4B is published at 57%. Step
0 measured 6%. The whole gap is accounted for by four differences, none of them a fault:

| Difference | Published headline | Step 0 |
|---|---|---|
| **Scoring** | each word is given its best layer out of all 31 | the mean over the band's 8 layers (specification, section 11) |
| **Layers** | all 31 | 17 to 24 only |
| **Lens** | J++ | the plain Jacobian lens |
| **Prompt sets** | five, including the two-hop set, where the rate is 0.96 | four, without the two-hop set |
| Model version | Qwen3.5-4B at `851bf6e8` | the same |

The specification says the sets are "scored the repository's way". They are not quite: the repository's rule
(`data/evaluations/README.md` there) gives each word its best layer over all layers, and the specification's rule
averages over the band. The specification's rule is the stricter of the two by a wide margin. Applied to the
published J++ lens it turns 0.48 into 0.21 on the same four sets.

**What this means for the 0.5 floor.** The floor was set without any published rate to anchor it, and the
specification says so. Under the rule as written, the best published lens for Qwen3.5-4B scores 0.21. Even with
each word given its best layer of all, it scores 0.48 on these four sets. So no lens published for this model can
pass the floor as written. Larger models do not obviously read better: the J++ lens's published headline is 57%
on Qwen3.5-4B, 55% on Qwen3.5-9B, 55% on Qwen3.6-27B, 61% on Gemma 3 12B and 59% on Gemma 3 27B
(`published-lens-card-rates.json`). Those are other people's reported figures and were not rerun here.

**The language's name.** Step 0 found that the lens almost never shows the language's name. The published
evaluation finds the same on the multilingual set. With no lens and with the R lens, the name is in the top 10 at
no layer for any of 42 prompts. With the J++ lens it is there at some layer for 40% of prompts, and at 1.5% of the
band's readings. Step 0's lens shows it at 0% on Qwen and 0.2% on Gemma (`part2_multilingual_by_word`). What these
lenses show most is the answer the model is about to give, then the input word, then the relation. The per-family
lens check asks for the name at 25% of a passage's readings in the band.

## 2. Why does removing ten directions cost Gemma 67 nats?

The task named four candidates: the choice of directions, their scale, the layer, or a fault in the removal code.
The evidence on each, then a fifth cause that the work turned up.

**The choice of directions: not the cause.** Removing random directions breaks Gemma as well. One random direction
at each position and layer costs Gemma 2.75 nats and costs Qwen 0.002, about 1,400 times less. 79 random directions
cost Gemma as much as the ten lens directions (`part5_random_directions`). So the damage does not come from which
directions the lens picks. I am sure of this.

**A fault in the removal code: not found.** Four separate lines of evidence:
- Qwen runs through the same code and behaves: its damage rises smoothly from 0.002 nats for one random direction
  to 1.1 for 398.
- Comparison 1 (random directions) and the removal use different arithmetic, written separately, and both break
  Gemma.
- Comparison 2 goes through the same hook and writes changed activity back in the same way. It changes the activity
  by as much as the removal does, along directions taken from ordinary text, and costs Gemma only 0.93 nats.
- A new test (`src/test_final_reading.py`, part B) runs both projections on made-up activity of length 10 and of
  length 30,000, Gemma's size. Both match the textbook projection to seven digits at both sizes, nothing is left
  along the removed directions, and writing the result back in the model's 16-bit format loses 0.2% to 0.3% at
  either size.

I am fairly sure the removal code is sound.

**The scale: partly ruled out, partly open.** Gemma's mean activity in the band has a length of 28,000 to 44,000,
against 7 to 14 on Qwen. Size alone cannot be the cause, because the arithmetic is the same at any size (the test
above) and the model's final step rescales everything. What can matter is the shape: if most of that length is one
large part shared by every position, then projecting out any direction smears a little of the shared part across
the small part that varies, and can swamp it. That would explain why random directions break Gemma and why
Comparison 2, which moves along directions the model's activity really varies in, does not. It is a candidate and
no more. Testing it needs Gemma's activity, which step 0 did not keep.

**The layer: not testable from what step 0 kept.** Step 0 removed at all nine band layers (18 to 26) together and
recorded only the total. Nothing shows which layers do the damage.

**A fifth cause, found on the way: the program reads the model's output wrongly.**
- **The fault.** `step0_collect.py` reads next-word scores as `lm_head(norm(last_hidden_state))`. In the library
  version the rented run used (transformers 5.14.1), both models already apply their final scaling step, the
  "final norm", before they hand back `last_hidden_state`. So the program applies it twice.
- **Why the earlier tests missed it.** Applying this step twice changes nothing when it multiplies every dimension
  by the same amount. That is true of a freshly made stand-in model, so step 0's nine stand-in tests passed. The
  new test gives the stand-in an uneven multiplier and compares the program's reading with the model's own. They
  differ, and the reading with the step applied once matches the model's own exactly (part A).
- **How uneven the real models are** (`final-norm-gain-stats.json`). Qwen's multiplier is nearly even: mean 3.2,
  from 0.7 to 4.7. Applied twice to random input, it moves the result's direction by a cosine of 0.997 and its
  length by 2%. Gemma's is very uneven: mean 11.0, from −0.05 to 54.5, with 244 of its 2,560 dimensions above three
  times the median. Applied twice, it doubles the length and moves the direction to a cosine of 0.89.
- **What it does to Gemma's numbers.** Doubling the scores squares the probabilities, more or less, so the
  model's distribution becomes far more peaked than Gemma's really is. The clean Gemma in step 0 gives the best of
  the five offered answers to a control question a median log-probability of −44 nats, where Qwen gives −0.6
  (`part4_probability_on_offered_answers`). A working Gemma answering "Portuguese" to a simple question would not
  put that answer 44 nats down.
- **What it does to the 67.** The 67 nats is an average: at the 87% of positions where the removal changed the top
  word, the cost was about 77 nats each (66.8 ÷ 0.87). On Qwen the same figure is 2.7. So the number's size comes
  largely from how peaked the distorted reading is. The fact underneath it, that the top word changed at 87% of
  positions, may or may not survive a correct reading.

**So, on Gemma's 67 nats:** it is not the choice of directions and, as far as can be tested, not the removal code.
The size of the number is inflated by the reading fault. Whether Gemma truly breaks, and whether the shape of its
activity is why, are open, and both need Gemma itself. I am sure the fault exists; I am not sure how much of
Gemma's breakage it explains.

## 3. The four stops, one by one

| Stop | What the evidence shows about its cause | How sure |
|---|---|---|
| **1. The lens rarely shows the expected words** (0.06 on Qwen, 0.12 on Gemma, against a floor of 0.5) | Real, and not a fault. The reading fault does not touch it. Step 0's lens matches published lenses of its kind on Qwen. The floor, under the rule as written, is above anything a published lens reaches on this model (the best is 0.21). | Sure for Qwen. Fairly sure for Gemma, where there is nothing published to compare with. |
| **2. The positive control failed** | **Qwen:** probably real. The reading fault is small on Qwen, and Qwen's clean answers look healthy (right answer first on 92% of control questions). The removal took 2.4 of 6.5 nats, and random directions with the same damage took more. A likely reason is stop 1: on two-hop questions, published lenses of this kind show the linking word in the top 10 at about a quarter to a third of the band's readings (0.26 for the R lens, 0.32 for J++), and a removal that takes the top ten directions misses what the lens does not show. **Gemma:** not readable. Only 27 of 50 questions passed the gate, on a distorted reading. | Qwen: fairly sure it would fail again; the reason given is an inference, not a test. Gemma: sure it is unreadable as measured. |
| **3. No family passes its gate** | **Qwen:** probably real. The clean model ranks the right answer first on most routine items in families 1, 3 and 4 (65% to 97%), but seldom by 2.2 nats on both twins at once. On line length (family 2) it is right on 38% of routine items and 20% of further ones, which is no grip at all. The five offered answers usually hold little of the model's probability (a median of 0.2% to 11% on routine and further tasks, against about 95% on the naming tasks of families 1, 3 and 4), so the margins are differences between unlikely answers. **Gemma:** not readable, for the same reason as the control. | Qwen: fairly sure. Gemma: sure it is unreadable as measured. |
| **4. Removing ten directions breaks Gemma** (67 nats; top word kept at 13% of positions) | Section 2. Not the choice of directions, not the removal's arithmetic. The number is inflated by the reading fault. Whether a correctly read Gemma keeps its top word at half of positions is unknown. | Sure about what is ruled out. Not sure about the cause. |

One more thing follows from the fault. The removal spares the ten words the clean model finds likeliest at each
position, and that list was taken from the distorted reading too. On Qwen this should change little. On Gemma the
spared words were probably not Gemma's real ten.

## 4. The choice left for John

Nothing below is decided or started. The costs for rented runs are worked from step 0's own figures: the run
itself took 59 minutes on one card at $2.69 an hour, $2.67, and the whole of step 0 cost $3.30. The test has spent
$3.30 so far. The program pauses on 2027-01-04.

**One thing applies to every option that runs again: the reading fault needs fixing first.** It is a fault in the
program, not a pre-registered rule: the design means the model's own probabilities. It is a one-line change plus a
test that compares the program's reading with the model's own. The fix is free. It is not made here because the
step 0 program was checked and frozen for its run, and changing it is part of the choice.

**And one thing no option below is shown to clear: the lens floor.** Under the rule as written, the floor fires
again on any rerun with any published lens for Qwen3.5-4B. The specification says a cut-off can only be changed by
John's ruling, recorded with its reason before the pilot. That ruling is not asked for here; it is named so that
the costs below are read with it in mind.

| Option | What it would be | What it costs | What the evidence says it would and would not settle |
|---|---|---|---|
| **A. Stronger item properties** | Rewrite the items so that the clean models tell the twins apart by more: plainer properties, longer passages, answers the model would actually give. | Writing and checking: session time, no money. Seeing whether it worked: one step 0 rerun, about $3. | Aims at stop 3. Line length looks out of reach of these models whatever the items. Does nothing for stops 1 and 4. |
| **B. Larger models** | Move to models of 9 to 27 billion parameters that have published lenses (Qwen3.5-9B, Qwen3.6-27B, Gemma 3 12B and 27B). | Not priced. My rough estimate is $6 to $10 for a step 0 run on models of 9 to 12 billion parameters; the 27-billion models would not fit the program as written on the same card. Each run would need its own go. | Might help stops 2 and 3, since larger models hold properties more firmly; that is untested. Published lens rates for larger models are about the same as for the 4B (55% to 61% by the looser rule), so it is not shown to help stop 1. |
| **C. A fix to the program** | Fix the reading fault and rerun step 0 as it stands. A smaller version: rerun only Gemma's ceiling and keep a sample of its layer activity, to settle section 2. | The fix: free. The full rerun: about $3. The Gemma-only look: about 20 minutes on the card, about $1. | Makes Gemma's stops 2, 3 and 4 readable for the first time, and tells whether Gemma truly breaks. Qwen's results should barely move. Stop 1 fires again. A further step, moving Qwen to the published J++ lens, is a change to the design and would need its own ruling; by the published tables it would raise Qwen's lens rate from 0.06 to about 0.21. |
| **D. Stop the test** | Close the workspace removal test with step 0's result and this note as its record. | Nothing more. $3.30 spent in all. | The record would say: on two 4B models with published lenses, the instrument could not be shown to work, mainly because the lenses do not show the expected words often enough in the band; and Gemma's part was never read correctly. |

The options are not exclusive. C's small version answers the question section 2 leaves open, for about $1, whatever
else is chosen. Rented spending needs John's go each time.

## Where every number comes from

| Numbers | File |
|---|---|
| Step 0's rates, damages, margins and gates | `step0-run-2026-12-13/out/analysis.json` and the files beside it |
| Every comparison with the published evaluation; the by-word table; the no-lens check; the probability on the offered answers; the per-direction costs | `free-steps-2026-12-13/analysis.json`, written by `src/free_steps_analyse.py`; printed in `free-steps-2026-12-13/analysis-printout.txt` |
| The published evaluation's own tables | `free-steps-2026-12-13/published-qwen3.5-4b-lens-eval/` (source and checksums inside) |
| The published headline rates for other models | `free-steps-2026-12-13/published-lens-card-rates.json` |
| How uneven each model's final multiplier is | `free-steps-2026-12-13/final-norm-gain-stats.json` (source in `final-norm-SOURCE.md`; read with `src/read_final_norm_weight.py`) |
| The reading fault and the removal's arithmetic | `src/test_final_reading.py`; results in `free-steps-2026-12-13/test-final-reading.json` and its printout |
| The costs | `step0-findings-2026-12-13.md`, "The cost" |

Two limits on these numbers. The published evaluation is one person's release, read here and not rerun. And
Gemma's final multiplier was read from an open copy of the model, because the original needs a signed-in token; its
mean matches the mean step 0 recorded from the real model to every printed digit.

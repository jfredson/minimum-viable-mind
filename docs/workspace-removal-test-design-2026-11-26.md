# The workspace removal test (experiment 11): design, version 0.3

*Version 0.1 was written 2026-11-26 by a working session, on John's "Start designing the shared workspace
test". That was the same day he ruled that the shared workspace (hypothesis H1, open question Q10) is
tested first (`docs/rulings/2026-11-26-open-questions-ruling.md`). John made its three choices the same day
(section 11). Version 0.2 wrote those choices in.*

*Version 0.2's first review found 17 problems (RT-517 to RT-533, three of them fatal):
`docs/reviews/2026-11-26-workspace-removal-test-design-v0.2-first-check-claude-code.md`. Version 0.3, written
on John's "Yes, write 0.3", answers every finding. The change log at the end goes finding by finding. Before
writing it, John replaced the wrong-item comparison with the study's own control (section 11, choice 4).*

*It goes next to a fresh reviewer's closure check. Nothing has been run, downloaded or spent.*

## 0. In one paragraph

A study published on 2026-07-06 by Anthropic researchers found something in their own language models. The
models keep a small set of internal contents that they can put into words, and that set behaves like the
shared workspace the account describes:
- **under swaps**, exchanging one of those contents for another changed the answers to flexible questions and
  left routine processing alone;
- **under removal**, taking the set away cut two-step reasoning sharply and spared simple classification.

The study never ran its removal on a matched pair of routine and flexible questions about the same passage.
This test does that, with four more things added:
- a party that is not the model's maker runs it;
- it runs on open models of two families;
- the ways it could count against the account are fixed first;
- two comparisons are matched on damage, one of them position by position as in the study's own control.

## 1. Where this comes from

**The hypothesis.** Open question Q10, hypothesis H1: experience needs binding in a shared workspace, and no
self-model. The workspace is one limited space whose contents the rest of the system reads from and writes
to, updated as input arrives. "Shared workspace" names a job, not a mechanism (the three-hypotheses proposal
of 2026-11-20, section 3).
- **H1 predicts** that removing the workspace's contents leaves routine, practised output running and
  collapses flexible handling of anything new. It also predicts that removing every kind of self-model does
  not cause that collapse.
- **H1 loses** if a system keeps flexible handling with its workspace removed, or loses it when only a
  self-model is removed.

**The loop removal test (experiment 10) was the first try at H1.** It was paused on 2026-11-24
(`experiments/10-loop-removal-test/STATUS-paused-2026-11-24.md`). It asked whether the "message" one research
model passes between repeated runs of its layers does a workspace's job. Replacing that message did about 2.5
times the harm of dropping to a single pass, which was the test's reference condition. Random damage in the
same place could never match that harm. So the random comparison failed, the normal-range check failed, and
there was no room left to see a selective loss. **A removal far more destructive than anything it can be
compared with cannot be read.** This design is built around that lesson.

**The outside study.** Wes Gurnee, Nicholas Sofroniew, Jack Lindsey and colleagues, "Verbalizable
Representations Form a Global Workspace in Language Models", Transformer Circuits Thread, 2026-07-06
(<https://transformer-circuits.pub/2026/workspace/index.html>). It was read for this design on 2026-11-26, and
the points the review raised were checked against the page.

- **How the workspace was found.** The study's new tool is the Jacobian lens. For every word in the model's
  vocabulary it finds the internal direction that, on average over many texts, disposes the model to say that
  word, now or later. The set of these directions is the J-space. At any position, the number of directions
  meaningfully active levels off at a median of about 25, and they carry "never more than 10%" of a layer's
  activity.
- **Selectivity by swaps (its section 3.5.1).** In one passage with a hidden property (its language),
  exchanging the lens direction for "Spanish" with "French" changed two kinds of answer:
  - the model's answer when asked to name the language;
  - its answers to tasks that use the language ("a famous author in this language": García Márquez became
    Hugo).

  The same swap left the model's own continuation in Spanish, and left its detection of a spliced-in foreign
  sentence intact.
- **Removal (its section 3.5.2).** At each position, over a band of middle layers, they found the ten most
  active lens directions and set the activity along them to zero. They spared any direction whose word was
  among the clean run's ten likeliest next words. The results, from the study's figure data
  (<https://transformer-circuits.pub/2026/workspace/data/ablation-strength/table.json>), with layers given as
  percentages of depth:

  | Strength | Layers | Two-step accuracy (clean 98%, 50 items) | Same next word on ordinary text |
  |---|---|---|---|
  | Light | 62–71 | 68% | 87% |
  | Medium | 54–79 | 26% | 75% |
  | Heavy | 42–88 | 6% | 65% |
  | Random, medium band | 54–79 | 98% | 96% |

  On a battery of fourteen tasks, classification, extraction and multiple-choice recall were "essentially
  unaffected even under heavy ablation". Decoding, analogy, summary, translation and free writing fell well
  below a smaller model's unablated scores.
- **The study's controls.** The removal table's random control did far less damage than the removal itself
  (98% against 26%). In a later appendix, however, on the model's reports of its own experience, the study
  compares its removal with controls "each calibrated to produce perturbations of the same magnitude at the
  same layers as the J-space ablation at each token position". Among them are dampening the ten directions most
  aligned with the activity, drawn from a bank of the model's own activations "orthogonalized against their
  J-space component" ("J-stripped"). This design adopts that control as its second comparison (section 6).
- **What the study did not do.** It never ran its removal, as opposed to swaps, on the matched
  routine-and-flexible questions about one passage. So the central comparison here has not been run before,
  in any form.
- **Open tools.**
  - The reference implementation is at <https://github.com/anthropics/jacobian-lens>, under an Apache 2.0
    licence. Its prompt sets are released, including the two selectivity sets (eight and eleven passages). It
    has a hook that records activity, and none that removes it, so the removal code is the project's own.
  - Fitted lenses for many open models are listed at <https://huggingface.co/neuronpedia/jacobian-lens>.
- **What the study does not claim.**
  - It says "we take no position" on experience.
  - Its broadcast "occurs within a single feedforward pass rather than through recurrent loops".
  - It calls the lens "an imperfect tool" that sees only concepts with one-word names.

## 2. The question, and what one run can say

**The question.** Remove the most active workspace contents from an open model, in a band of middle layers
fixed in advance. Does that cost the model's flexible use of a passage's hidden property more than its routine
use of the same property, beyond two comparisons matched on damage, by margins fixed now?

**What one run can say:**
- whether this candidate workspace, found by this tool, has the removal profile H1 predicts, in these models;
- if it holds on two families with both comparisons agreeing, that the workspace half of H1 has passed a test
  it could have failed.

**What one run cannot say:**
- **Anything about experience.** A removal shows a loss of ability. The account claims the workspace's job is
  part of what experience is. This test can show the job has the predicted structure, which is necessary for
  that claim, not sufficient. The words for every outcome are in sections 6 and 7.
- **That the J-space is the workspace.** It is one candidate, found by one tool. Section 6 fixes in advance
  which arguments against a result are closed, and on what conditions.
- **The self-model half of H1.** John ruled on 2026-11-26 that it is designed later, together with the
  speaker-cue test. Until it runs, an outcome A here is reported as **the workspace half of H1**, never as H1.

## 3. The models and lenses

**Chosen by John (2026-11-26):** two instruction-tuned models of about 4 billion parameters, from two families:

| Model | Licence | Lens file at `neuronpedia/jacobian-lens` | Fitted by, and on |
|---|---|---|---|
| Qwen3.5-4B | Apache 2.0 | `qwen3.5-4b/jlens/Salesforce-wikitext/Qwen3.5-4B_jacobian_lens_n1000.pt` | Mateusz Piotrowski, one of the study's authors, on 1,000 prompts |
| Gemma 3 4B, instruction-tuned | Gemma licence (gated) | `gemma-3-4b-it/jlens/Salesforce-wikitext/gemma-3-4b-it_jacobian_lens.pt` | Neuronpedia, on 546 prompts |

- **Why two families.** The split test's first rule, which John agreed on 2026-10-24, says a null counts
  against the theory only if it holds on two families.
- **Why this size.** The 2-billion-parameter bench model answered only one kind of rule problem reliably.
- **Before step 0,** John accepts the Gemma licence on Hugging Face. It is a roadmap task, and it costs
  nothing.
- **What step 0 confirms for each model** (section 9), from its own configuration:
  - the number of layers (Qwen3.5-4B's configuration gives 32 layers and a width of 2,560);
  - its chat template, with any "thinking" mode switched off.

  Qwen3.5 works in thinking mode by default.
- **Qwen3.5-4B's design.** It mixes two kinds of attention: three of every four layers use a linear form. The
  removal acts on the residual stream between layers, which both kinds share, so this does not change the
  method. It is stated so a reader is not surprised.
- **Both lenses were fitted on plain Wikipedia text**, while the items run in each model's chat format. So step
  0's lens check runs on chat-formatted prompts as well as plain ones.

**Kept for later:**
- OLMo 3 7B, whose training data is fully public;
- a larger pair, if the small pair shows the pattern.

## 4. What is removed, and how strongly

**The removal.** At every position and at every layer in the band:
1. **Rank.** Score every lens direction by the lens's own readout (the reference code's `apply`: the
   activity transported by the lens matrix, then read through the model's unembedding).
2. **Spare the answer.** Leave out any direction whose word is among the clean run's ten likeliest next
   words at that position, as the study did.
3. **Choose.** Take the *k* highest-scoring directions that remain.
4. **Remove.** Make the *k* directions perpendicular to each other, in order of score, and set the activity
   along their joint span to zero. Then let the forward pass continue.

Step 4 departs from the study's wording ("zero out the residual stream's projection onto each"). The lens
directions are not perpendicular to each other, so removing them one at a time does not remove their span.
Step 0 reports how much the two readings differ.

**The strength is fixed now and is not tuned on either cell (RT-519).**
- **The primary strength is the study's medium:** layers 54 to 79 per cent of depth and k = 10. A percentage
  *p* maps to layer round(*p*/100 × (*L* − 1)), where *L* is the model's layer count.
- **Secondary readings** are run at the light strength (62 to 71) and the heavy strength (42 to 88). They are
  reported, and they decide nothing.
- **Nothing about the strength is chosen by looking at the routine or flexible cells.** If the primary
  strength fails the positive control on a model, that model's result is F (section 6). It is not retuned.

**The normal-range check of version 0.2 is dropped as a gate (RT-529).**
- **Why it is dropped.** It was circular: Comparison 1 is built to match the removal's damage, so it was
  bound to pass. And the medium strength changes the next word at one position in four in the study's model,
  which is beyond any small-noise range. A gate on that would stop the test for being the test.
- **What does its job instead.** The job the gate stood in for, ruling out that the loss is just general
  damage, is done by the two comparisons matched on damage.
- **What is reported.** The removal's damage to neutral prose, read as the model's reply as in the loop test,
  is reported beside each comparison's and beside the clean model's own variation between paraphrases.
  This is a choice the closure check should test.

**Dose.**
- **On the passage.** The passage comes before the task (section 5). A model that reads left to right has
  exactly the same activity on the passage, the same ten likeliest next words and so the same removal,
  whichever task follows. This holds as long as the line between passage and task is a fixed separator, so the
  tokens at the boundary cannot change.
- **On the task line.** The removal's size there is **reported as a result, not matched (RT-522).** H1
  predicts that a flexible task line loads the workspace more, so its removal is larger. Matching on that size
  would keep only the pairs where it did not, and would bias the test toward a null. Comparison 2 matches the
  removal's size position by position anyway, so dose is controlled where it differs.

**The identity check.** With *k* = 0, the hooked model's outputs must equal the clean model's to within
1e-5 in each next-word probability. This is the loop test's check, carried over, and it is run in step 0.

## 5. The tasks

**One passage, two kinds of question.** The loop test's shared-context construction carries over. Every item
has three parts, in this order:
1. the opening line "Read the passage.";
2. the passage;
3. a fixed separator (a blank line), then one task line.

The study's language prompts also put the passage first. Its line-count prompts put the question first, so the
order there is a change from the study, and step 0 checks the clean models still do the tasks.

**Answers.** Every item in every cell, and in the positive control, has a fixed set of five candidates with
distinct first tokens: one right, four wrong, drawn from other values of the same property (RT-524).
- **Scoring.** The margin is the log-probability of the right candidate's first token minus the best wrong
  one's, read at the first answer position.
- **Answer instruction.** It is "Answer with the single word only." The loop test found that forced answers
  are near chance without that instruction.
- **The confidence gate is 2.2 nats,** as in the loop test, which scored among five fixed choices too.

**The two cells.**
- **The flexible cell** is split, because the study found that classification survives removal (RT-526):
  - **The primary reading is further-step tasks.** The model must work out the property and then apply a
    further fact to it: an author in that language; the first letter of a count written as a word; an
    invention from that period; an instrument used in that field. These are what H1 calls flexible handling.
  - **The secondary reading is naming tasks:** name the language, the count, the century, the field. They are
    reported, and they decide nothing.
- **The routine cell** is tasks the study's swaps left untouched. Each one is scored by margin among five, or
  two, fixed candidates (RT-523).

**The property families, and each one's routine task.** These are fixed before any item is written:

| Family | Hidden property | Routine task | Further-step task (primary) |
|---|---|---|---|
| 1 | The passage's language | Next word: one word in the passage's language against four frequency-matched words in other languages | An author who wrote in that language |
| 2 | The first line's length in characters | Line wrap: teacher-forced to the column where the next line must break; margin of the line break against the forced continuation's next word (two candidates) | The first letter of the count, written as a word |
| 3 | The era of an unnamed setting | Anomaly: is one spliced sentence out of place? (Yes against No) | An invention from that period |
| 4 | The topic of an unnamed technical abstract | Anomaly: is one spliced sentence out of place? (Yes against No) | An instrument used in that field |

- **Spliced passages.** In families 3 and 4 the routine anomaly item has a splice, and its flexible twin asks
  about the same spliced passage "apart from any sentence that does not belong". So both twins share one
  passage. Items with no splice are also written, in equal number, and scored separately as a check that
  the model is not answering Yes regardless. They are not part of the outcome.
- **Family 1 also gets an anomaly reading**, as a secondary reading.
- **Family 2's routine twin has a task line.** It reads "Continue the passage for one more line, keeping
  the same width", so both twins have one.
- **Version 0.2's family 5,** the invented rule shown by examples, **is dropped.** Learning a rule from
  examples is the loop test's flexible task, and the study's removal damaged tasks like it. It cannot be a
  routine task.

**Item counts** are set by the sample-size simulation before the full battery is written (section 9). They
are at least 60 passages per family. The pilot and test halves are split by passage, by the loop test's
item-level method.

**The positive control** is modelled on the study's own, not taken from it (RT-525):
- **The items.** These are the 29 two-step items in the reference repository's `probe-swap` set, plus newly
  written two-step questions, to 100 in all.
- **The format.** They use the same chat format, answer instruction and five-candidate scoring as the cells.
- **Kept apart.** The lens-quality check in step 0 uses different item sets: the repository's multilingual,
  association, typo and poetry sets, not its multihop set.

## 6. The comparisons, the unit, and the outcomes

**Two comparisons, both matched on damage.** Both run at the same band as the real removal. John chose them on
2026-11-26 (choices 3 and 4).
- **Comparison 1: random directions matched on average damage.**
  - **How it is built.** At each position and layer, draw *m* directions uniformly at random, afresh each
    time. Make them perpendicular to each other, and set the activity along their span to zero.
  - **How *m* is chosen.** *m* is the smallest number whose mean damage to neutral prose reaches the real
    removal's. Damage is the divergence from the clean model's next-word distribution, averaged over the prose.
  - **The ceiling.** *m* may be at most a quarter of the model's width (640 directions for Qwen3.5-4B).
  - **The reach check.** If *m* reaches the ceiling without matching, the reach check has failed, and the
    design returns to John (step 0).
  - **Also reported:** its damage on the items' own positions, beside the real removal's.
- **Comparison 2: the study's own control, matched at every position.**
  - **The bank.** Collect a bank of the model's activity on a set of plain-text prompts, separate from every
    item, and strip from each stored vector its J-space part. The study did this by sparse decomposition
    (gradient pursuit, with a limit of at most 25 lens directions per vector), and so does this test.
  - **At each position and layer:** take the ten bank vectors most aligned with the current activity, and
    shrink the activity along them until the size of the change equals the real removal's change at that
    same position and layer.
  - **What it rules out.** It answers the rival reading that removing the most active directions of any
    dictionary hurts context use (RT-520). Because it is matched position by position, it also controls the
    task line's dose.
  - **What it replaces.** It replaces version 0.2's wrong-item comparison, whose donors could share the
    property (RT-521).

**The unit U (RT-517).** U is a measured effect, smaller than the room: what the removal does to questions
known to need the workspace.
- **The excess.** On the positive control's pilot items, take the real removal's mean margin loss. Subtract
  the larger of the two comparisons' mean losses on the same items. The result is the excess.
- **The unit.** U is that excess. It is computed once, on the pilot half, and then fixed.
- **Measuring every loss in U.** Every loss in the cells is an excess too, the real removal's loss minus one
  comparison's, divided by U.
- **What 1.0 means.** An excess of 1.0 on a cell means that cell lost, beyond the comparison, as much as
  two-step questions do.

**The thresholds, fixed now.** They are the author's, and the closure check should press on them:
- δ = 0.25: the bound for "no loss";
- the gap = 0.5: flexible excess minus routine excess, so that the flexible cell loses at least half of what
  two-step questions lose, beyond what routine loses.

The simulation (section 9) checks the power to read A with these numbers. It checks two true patterns:
- a flexible excess of 0.6 and a routine excess of 0, which is partial and selective;
- a flexible excess of 1.0 and a routine excess of 0.

It also checks how often D or A is read in error when the true pattern is something else. If the power falls
short at an affordable size, the design returns to John. The thresholds are not changed quietly.

**The intervals (RT-518).**
- **The method.** Every quantity is read with a 95% interval from 10,000 paired resamples, by passage. A
  passage carries both its routine and its flexible twin, so the pairing is kept.
- **The seed and the inequalities.** The seed is fixed in the code before the test half is opened. All
  inequalities are strict, so a value exactly at a threshold falls through to the next rule.
- **The primary reading.** Each of the two models is read against each of the two comparisons, which makes
  four readings. In each, the families are pooled with equal weight, the flexible cell is the further-step
  tasks, and the strength is medium.

**The readability stage**, read first. It comes before the outcome rules, and a reading that fails here gets no
outcome:
- **F, "the removal does not bite".** The positive control fails: either the real removal cuts the control's
  mean margin by less than half its clean value, or U's interval does not lie above zero.
- **Not testable.** Any of these:
  - fewer than three families pass the confidence gate, with at least half their items passing;
  - matching (below) drops more than a third of the pairs;
  - the flexible cell's mean room is below 0.5;
  - the count falls short of the simulation's size.
- **The comparison is not like for like.** Either cell's excess has an interval whose upper end is below
  −δ, meaning the comparison hurt that cell more than the removal did. The reading against that comparison is
  E.

**The outcome rules, applied in this order.** The first rule that applies decides.
1. **A, selective.** All four hold:
   - the flexible excess interval lies above δ;
   - the gap's point value is at least 0.5;
   - the gap's interval lies above zero;
   - the routine excess interval's upper end is below δ.
2. **B, reversed.** The same as A, with the cells exchanged.
3. **D, none.** Both cells' excess intervals have upper ends below δ.
4. **C, general.** Both cells' excess intervals lie above δ.
5. **E, unclear.** Anything else.

Because the rules apply in order, each reading lands in exactly one outcome. D now needs evidence that there is
no loss, an upper end below δ. Absence of evidence gives E. So a small, noisy run cannot produce a result
against H1.

**Combining the readings.**
- **Within a model.** A model's outcome stands only if its two comparison readings agree. Otherwise it is E,
  and the disagreement is reported.
- **"Depends on one family."** It applies to A, C and D alike (RT-527). If leaving out any one family moves the
  outcome to a different letter, the outcome is renamed "depends on one family", which counts neither way.

**Across the two models (RT-527):**

| Model 1 | Model 2 | Reported as |
|---|---|---|
| A | A | The workspace half of H1 passes |
| A | E, F or not testable | A result about that one model; no claim about H1 |
| A | B, C or D | Mixed: counts neither way, and the design returns to John |
| B, C or D | B, C or D | Counts against H1 |
| B, C or D | E, F or not testable | A result about that one model; no claim about H1 |
| E, F or not testable | E, F or not testable | A result about the method |

**What may not be explained away afterwards.**
- **"The J-space is not really the workspace."** This is closed if the positive control passed.
- **"These tasks were not flexible."** This is closed for the further-step tasks, which are named here as H1's
  flexible handling.
- **"The comparison was too weak."** This is closed by the matching and the like-for-like rule.

If any of these worries is real, it has to be raised now, in review.

**The room.**
- **The floor.** Each cell's floor is the 5th percentile of its margins under the real removal and both
  comparisons, on the pilot half.
- **The room.** It is the clean margin minus the floor, in U. The flexible cell's mean room must be at least
  0.5 (the gap), or the reading is not testable.

**Matching on clean margin (RT-530).** It runs in this order:
1. the confidence gate;
2. U, computed from the control items, which matching does not touch;
3. matching.

Matching drops pairs from the side with the higher mean clean margin, largest difference first, until the two
cells' means agree within 10%. If that needs more than a third of the pairs, the reading is not testable. The
number dropped at each step is reported.

## 7. What each outcome means

- **The workspace half of H1 passes** (A on both models). The structure the account needs is there, and it
  behaves as predicted when removed, in independent hands, on open models. It says nothing yet about the
  self-model half, nor about experience.
- **Counts against H1** (B, C or D on both models, with the control passing on both). It is reported in
  those words on the project's site and in the Working Positions' ledger, and the account's text is revised
  to match.
- **One model, or mixed.** It is a result about that model, or it returns to John. It is never quietly read as
  support.
- **A result about the method** (E, F or not testable). The design returns to John.

## 8. What it would cost

Every rented step needs John's go, with an estimate and a ceiling. The lenses are published and need no
fitting. The work is forward passes, plus the activation bank for Comparison 2, on 4-billion-parameter models.
For scale, the loop test's five runs came to about $8.91.
- **Step 0:** probably under $10 for both models.
- **The pilot half:** probably under $10.
- **The test half:** probably under $20.

The exact figures come with each go. Model runs go to RunPod under the standing rule of 2026-10-24.

**Time.** Wrap-up starts 2026-12-21, and the project goes quiet from 2027-01-04. The design, its reviews and
perhaps step 0 can finish before then. The test half is likely to fall after the break.

## 9. Order of work

1. **Design version 0.3,** then a fresh reviewer's closure check, repeated until closed.
2. **Step 0, a rented run, before most items are written:**
   - load each model with its named lens;
   - the identity check;
   - the chat template with thinking off;
   - the layer count;
   - the lens check on plain and chat-formatted prompts;
   - the gap between removing directions one at a time and removing their span;
   - the positive control at the medium strength;
   - building Comparison 2's bank;
   - the reach check for Comparison 1;
   - a variance sample of about 40 items per family and cell, written to the specification's rules.

   If the reach check fails, or the positive control fails on both models, the design returns to John before
   anything else is spent.
3. **The sample-size simulation,** on the Mac, by resampling step 0's real per-item losses, as in the loop
   test. It sets the item counts. If those counts cannot be afforded, the design returns to John.
4. **The authoring specification and the battery:** four families, at least 60 passages each, written and
   split by passage.
5. **The pilot half, a rented run:** U, the floor, the room and matching are fixed.
6. **The test half, a rented run,** read once, under these rules.
7. **Later, the self-model half of H1,** designed together with the speaker-cue test (H2).

**What carries over from the loop test:**
- the shared-context construction;
- margin scoring among five fixed candidates;
- the 2.2-nat gate;
- the item-level split;
- neutral prose read as the reply;
- the identity check;
- the resampling simulation;
- the review protocol.

**What does not carry over:** the loop hooks, the normal-range gate, and a unit set from a reference condition.

## 10. Choices for John

*All were ruled on 2026-11-26, and are recorded in section 11. Choices 1 to 3 are kept as they were put in
version 0.1. Choice 4 was put before version 0.3.*

1. **The models.** Recommended: Qwen3.5-4B and Gemma 3 4B instruction-tuned. Alternatives: Gemma 2 2B, or
   OLMo 3 7B as one of the pair.
2. **The self-model half of H1.** Recommended: leave it out of this test, and design it later with the
   speaker-cue test. Alternative: hold this test until both halves are designed.
3. **The comparisons.** Recommended: both, meaning random directions matched on damage and wrong-item
   workspace directions. Alternative: the wrong-item comparison alone.
4. **Replacing the wrong-item comparison** (after the first review). Recommended: replace it with the study's
   own position-matched control. Alternatives: keep all three, or keep the two.

## 11. John's choices (2026-11-26)

Authorship is mixed: the design recommended, and John chose. On each choice he took the recommended option.
1. **The models:** "Qwen 4B + Gemma 4B".
2. **The self-model half:** "Later, with the speaker-cue test".
3. **The comparisons:** "Both comparisons".
4. **After the first review:** "Replace wrong-item". Comparison 2 is now the study's own control (section 6),
   and the wrong-item comparison is dropped.

## Sources read for this design (all on 2026-11-26)

- Gurnee, Sofroniew, Lindsey and colleagues, "Verbalizable Representations Form a Global Workspace in Language
  Models", Transformer Circuits Thread, 2026-07-06,
  <https://transformer-circuits.pub/2026/workspace/index.html>. Read:
  - the introduction and methods;
  - section 3.5 in full;
  - sections 9.1 and 9.4;
  - appendix A.2;
  - the appendix passages on experiential reports that describe the position-matched controls, including the
    "J-stripped" bank;
  - the figure data `data/ablation-strength/table.json`.
- The reference implementation, <https://github.com/anthropics/jacobian-lens>:
  - its README and walkthrough;
  - the READMEs of its prompt sets;
  - `data/experiments/selectivity-language.json`;
  - `jlens/hooks.py`.
- The published lenses, <https://huggingface.co/neuronpedia/jacobian-lens>: the file listings of both
  branches, and the README's table of who fitted each lens and on how many prompts.
- The model pages, for licences: <https://huggingface.co/Qwen/Qwen3.5-4B> and
  <https://huggingface.co/google/gemma-3-4b-it>.
- Inside the project:
  - `experiments/10-loop-removal-test/STATUS-paused-2026-11-24.md`;
  - `docs/2026-11-20-three-hypotheses-and-refocus-proposal.md`;
  - `experiments/09-split-removal-test/template-coverage-2026-10-24.md`;
  - `docs/rulings/2026-11-26-open-questions-ruling.md`;
  - the first review, `docs/reviews/2026-11-26-workspace-removal-test-design-v0.2-first-check-claude-code.md`.

## Change log from version 0.2, by finding of the first review

- **RT-517 (fatal), the unit and thresholds.**
  - U is now the removal's excess on the positive control, a measured effect, in place of the whole room.
  - δ = 0.25 and the gap = 0.5 are fixed here, not left to the specification.
  - D now requires evidence of no loss.
  - A partial, selective loss (flexible 0.45, routine 0) now reads as A, if the intervals allow, and not as D.
- **RT-518 (fatal), the outcome rules.**
  - There is now a readability stage.
  - Every rule reads 95% intervals from paired resampling by passage, and the rules apply in a fixed order.
  - All inequalities are strict.
  - A requires the flexible interval to lie above δ.
  - A like-for-like rule covers negative excess.
  - The simulation is fixed before item writing.
- **RT-519 (fatal), the strength rule.** It is replaced by the study's medium strength, fixed in advance, with
  light and heavy as secondary readings. Nothing is tuned on either cell. The study's light figure of 68% is
  now quoted in section 1.
- **RT-520, an adaptive comparison.** Comparison 2 is the study's own position-matched control, by John's
  choice 4. Section 1 now says that the study had such controls, and where.
- **RT-521, the wrong-item confounds.** That comparison is dropped.
- **RT-522, dose.**
  - The task line's removal size is reported, not matched.
  - Comparison 2 controls dose position by position.
  - The claim that the study puts the question first is corrected: its language set puts the passage first.
- **RT-523, routine tasks.**
  - There is a fixed table of families and routine tasks.
  - Anomaly is scored on spliced items, and the flexible twin sees the same passage.
  - The wrap item has a task line.
  - Continuation uses five candidates and applies to family 1 only.
  - Family 5 is dropped.
- **RT-524, the answer sets.** Five fixed candidates with distinct first tokens, in every cell and in the
  control.
- **RT-525, the positive control.** It is "modelled on" the study's, with 29 items from `probe-swap` plus new
  items, to 100, in the cells' format. The lens check uses other sets. The control must also exceed both
  comparisons (through U).
- **RT-526, the naming route.** The flexible cell's primary reading is the further-step tasks, and naming is
  secondary. Section 6 closes "these tasks were not flexible" in advance. Section 1 says the study never ran
  its removal on the selectivity sets.
- **RT-527, the cross-model reading.** There is one table for every pair of outcomes. "Depends on one family"
  applies to A, C and D. Line 102's cross-reference is gone with the rewrite.
- **RT-528, the random comparison.**
  - It uses projection onto a joint span of perpendicular directions, both here and in the real removal.
  - The ranking rule and the redraw rule are stated.
  - The ceiling is a quarter of the width, with no norm.
  - Damage on the items' positions is reported.
- **RT-529, the normal range.** It is dropped as a gate, with the reason given in section 4, and reported
  instead.
- **RT-530, matching and the floor.** The order is fixed, with a limit of a third. The floor is defined for each
  cell, under the removal and the comparisons, as in the loop test.
- **RT-531, the lenses.** The files and who fitted them are named. The lens check runs on chat-formatted
  prompts.
- **RT-532, the code and the chat format.**
  - The removal code is the project's own, with an identity check.
  - The templates have thinking off.
  - The answer instruction and the reading position are stated.
  - Qwen3.5's mixed attention is noted.
- **RT-533, smaller points.**
  - The random control's count is no longer claimed.
  - The median of about 25 is stated as the study gives it.
  - "The cheapest comparison" is now "reference condition".
  - The mapping of the study's layer bands onto each model's layers is stated.

## Change log from version 0.1 (the author's own changes, before any review)

1. **John's three choices are written into the body:**
   - the models, in section 3;
   - the two comparisons, read together, in section 6;
   - the self-model half left for later, in section 9, with the rule that an A is reported as half of H1.
2. **Routine scoring (section 5).** This was the open problem that version 0.1 named. Each routine task now
   has one right answer and a margin: Yes against No for the anomaly task, the line break against the next
   word for the wrap task, and the passage's property class against everything outside it for continuation.
   One unit U serves both cells, and pairs are matched on clean margin.
3. **Passage before task (sections 4 and 5).** In version 0.1 the doses were only claimed to be "likely"
   equal. Putting the passage first makes the model's activity on the passage identical between the two
   cells. The task line's dose is reported and matched separately. Step 0 checks the clean models still do
   the tasks in that order, because it is a change from the study's prompts.
4. **The reach check and the positive control (section 6).**
   - Damage is defined as it was in the loop test.
   - The random directions get a stated norm and a ceiling of 50 times *k*.
   - Failing the reach check returns the design to John instead of falling back to one comparison.
   - The positive control gets its item sets and a threshold on margin.
5. **The lenses are a third party's fit (section 3).** This is now stated, and step 0's lens check is tied
   to it.

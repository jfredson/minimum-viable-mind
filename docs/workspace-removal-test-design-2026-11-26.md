# The workspace removal test (experiment 11): design, version 0.2

*Version 0.1 was written 2026-11-26 by a working session, on John's "Start designing the shared workspace
test". That was the same day he ruled that the shared workspace (hypothesis H1, open question Q10) is
tested first (`docs/rulings/2026-11-26-open-questions-ruling.md`). John made its three choices the same day
(section 11). Version 0.2, written on his "Yes, write 0.2", writes those choices into the body. It also
answers four gaps the author found in version 0.1. Those changes are listed in the change log at the end.
It goes next to a fresh reviewer's first check. Nothing has been run, downloaded or spent.*

## 0. In one paragraph

A study published on 2026-07-06 by Anthropic researchers found something in their own language models.
The models keep a small set of internal contents that they can put into words, and that set works like
the shared workspace the account describes. Removing that set wrecked the models' flexible reasoning and
left routine processing almost untouched. This test asks whether that pattern holds up when four things
are added:
- a party that is not the model's maker runs it;
- it runs on open models of two different families;
- the ways the result could count against the account are written down first;
- a comparison is matched on how much damage it does, which the study did not have.

If the pattern holds, the account's first claim has passed a risky test it could have failed. If it does
not hold, the record says so in words fixed now.

## 1. Where this comes from

**The hypothesis.** Open question Q10, hypothesis H1: experience needs binding in a shared workspace, and no
self-model. The workspace is one limited space whose contents the rest of the system reads from and writes
to, updated as input arrives. "Shared workspace" names a job, not a mechanism (the three-hypotheses proposal
of 2026-11-20, section 3).
- **H1 predicts** that removing the workspace's contents leaves routine, practised output running and
  collapses flexible handling of anything new. It also predicts that removing every kind of self-model does
  not cause that collapse.
- **H1 loses** if a system keeps flexible handling with its workspace removed, or loses flexible handling
  when only a self-model is removed.

**The loop removal test (experiment 10) was the first try at H1.** It asked whether the "message" that one
research model passes between repeated runs of its layers does a workspace's job. It was paused on
2026-11-24 (`experiments/10-loop-removal-test/STATUS-paused-2026-11-24.md`). Its main lesson for this test:
replacing that message did about 2.5 times the harm of the cheapest comparison. That harm was far more than
random damage in the same place could ever match. So the random comparison failed. The normal-range check
failed too. And there was no room left to see a selective loss. **A removal that is far more destructive
than anything it can be compared with cannot be read.** This design is built around that lesson.

**The outside study.** Wes Gurnee, Nicholas Sofroniew, Jack Lindsey and colleagues, "Verbalizable
Representations Form a Global Workspace in Language Models", Transformer Circuits Thread, 2026-07-06
(<https://transformer-circuits.pub/2026/workspace/index.html>). It was read in full for this design on
2026-11-26. What matters here:
- **How the workspace was found.** They used a new tool, the Jacobian lens. For every word in the model's
  vocabulary, it finds the internal direction that, on average over many texts, disposes the model to say
  that word, now or later. These directions together they call the J-space. Only a few of them are strongly
  active at any moment (they typically use 25 or fewer), and those few carry under 10% of the activity in
  any layer.
- **Selectivity, the result this test is built on (their section 3.5).**
  - One passage, one hidden property (for example, its language), and different questions about it:
    - Swapping the lens direction for "Spanish" with "French" flipped the model's answers when it was asked
      to name the language. It also flipped tasks that used the language: "a famous author in this
      language" changed from García Márquez to Hugo.
    - The same swap left the model's own continuation of the passage in fluent Spanish.
    - The swap also left its detection of a spliced-in foreign sentence intact.
  - Removing the ten most active lens directions over a band of middle layers did the following:
    - it cut two-step reasoning accuracy from 98% to 26% at medium strength, and to 6% at heavy strength;
    - on ordinary text, the model's most likely next word stayed the same at 75% and 65% of positions.
  - Across fourteen tasks, the pattern split by kind:
    - classification, extraction and multiple-choice recall were "essentially unaffected" even at heavy
      strength;
    - decoding, analogy, summary, translation and free writing fell well below a smaller model's
      unablated scores.
- **Its own random comparison** removed ten random directions over the medium band. Accuracy stayed at 98%,
  and agreement on ordinary text was 96%. So it did much less damage than the real removal. The study did
  not match a comparison on damage. That gap is what this test closes.
- **Open tools.** There is a reference implementation under an Apache 2.0 licence,
  <https://github.com/anthropics/jacobian-lens>. Its prompt sets are released, including the two selectivity
  sets, though with eight and eleven passages they are small. Neuronpedia publishes fitted lenses for many
  open models (<https://huggingface.co/neuronpedia/jacobian-lens>, listed 2026-11-26), among them Gemma 2,
  Gemma 3, Qwen 3 and 3.5, Llama 3.1 and OLMo 3, often as base and instruction-tuned pairs.
- **What the study does not claim.** It "takes no position" on experience. It notes that a transformer's
  broadcast happens within one forward pass, not through loops as in the brain. It calls the lens "an
  imperfect tool" that sees only concepts with one-word names.

**Why the study is not enough on its own.** It is one study, by the maker of the models, on closed models,
with no loss conditions fixed in advance and no damage-matched comparison. Its authors are careful, and
nothing here doubts them. But the project's rule is that a claim carries a stated way to lose. That has not
yet been done for this result.

## 2. The question, and what one run can say

**The question.** Remove the most active workspace contents from an open model, in a band of middle layers.
Does that cost the model's flexible handling of a hidden property more than its routine use of the same
property, by a margin fixed now? And does a comparison removal that does the same overall damage *not* cost
it that way?

**What one run can say:**
- whether this candidate workspace, found by this tool, has the removal profile H1 predicts for a
  workspace, in these models;
- that, if it holds on two model families with both comparisons agreeing, the first half of H1 has passed a
  test it could have failed.

**What one run cannot say:**
- **Anything about experience.** A removal shows a loss of ability. The account's claim is that the
  workspace's job is part of what experience is. This test can show the job has the predicted structure,
  which is necessary for that claim, not sufficient. The words for every outcome are in section 7.
- **That the J-space *is* the workspace.** It is one candidate, found by one tool. A null result counts
  against H1 only together with the positive control in section 6. That control shows the removal really
  took out what the study says the J-space carries.
- **The second half of H1**, that removing a self-model does *not* cause the collapse. It needs a removal of
  a self-model, and the project does not have one: the split test (experiment 9) could not remove the
  speaker information cleanly. Section 9 keeps it as a later part, and section 10 asks John.

## 3. The models

**Chosen by John (2026-11-26):** two instruction-tuned models of about 4 billion parameters, from two
families, both with lenses already published:
- **Qwen3.5-4B**, Apache 2.0, the model the reference code's own example uses;
- **Gemma 3 4B, the instruction-tuned version**, under the Gemma licence, which needs a one-time
  acceptance on Hugging Face.

**Why two families.** The split test's first rule, which John agreed on 2026-10-24, says a null counts
against the theory only if it holds on two models of different families.

**Why 4 billion parameters.** The split test found that the 2-billion-parameter bench model (Gemma 2 2B,
instruction-tuned) answered only one kind of rule problem reliably. A 4-billion model should do better on
the flexible tasks, which is exactly where the test needs baseline accuracy. Both models fit on one
rented card with room to spare.

**Not chosen, kept for later:**
- OLMo 3 7B, whose training data is fully public, if anyone asks whether a task leaked into training;
- a larger pair, for example Qwen3.5-27B, if the small pair shows the pattern.

**The lenses are someone else's fit.** Neuronpedia fitted them, not the study's authors and not this
project. Step 0 checks that they read as the study's lenses do, before anything else rests on them
(section 9).

**Base and instruction-tuned pairs** are published for most of these models. The study reports that
post-training gives the workspace "the Assistant's point of view" (its section 6). That bears on H2 and H3,
not on this test, and it is noted for section 9.

## 4. What is removed

**The removal.** The study's ablation is reproduced as published. At every position, across a band of
middle layers, it finds the *k* most active lens directions. It then sets the model's activity along each
of them to zero, and lets the forward pass continue. Like the study, it does not remove any direction whose
word is among the clean run's top ten next-word candidates at that position. That spares the answer itself,
so the test reads reasoning, not saying.

**Its strength.** The study's three strengths differ only in the band of layers. Here the band and *k* are
chosen on the pilot half, before the test half exists, by one rule fixed now:
- take the strongest removal that keeps the routine cell's loss under δ (section 6);
- keep the damage to neutral prose inside a stated normal range;
- keep agreement with the clean model's next word on neutral prose at or above 80%.

The study's light strength gave 87% agreement, and its medium strength 75%. This rule exists so that the
removal cannot be "far more destructive than anything it can be compared with", which is how the loop test
failed.

**The size of the removal**, meaning how much activity it takes away, is recorded per item. It is
reported separately for the passage's positions and for the task line's positions. The loop test's dose
check (RT-345) carries over: on the passage's positions, the routine and flexible cells must receive
removals of equal size, within 2%. Section 5's construction makes them identical there, not merely close:
the passage comes first, so the model's activity on it cannot depend on the question that follows.
On the task line's positions the removals differ, because the lines differ. That size is reported for
each cell, and the cells are matched on it as the loop test matched on swap size.

## 5. The tasks: one passage, two kinds of question

The loop test's shared-context construction carries over. It is the part of that test that worked: the two
kinds of question got doses equal to within 0.4%. Each item is one passage with one hidden property, asked
about in two ways that differ only in a fixed final question.

**Order within an item.** Every item has the same three parts:
1. one fixed opening line, "Read the passage.";
2. the passage;
3. one task line.

The passage always comes before the task. A language model reads left to right, so its activity on the
passage is the same whichever task follows. The study's own prompts put the question first. Turning them
round is a change from the study, and step 0 checks that the clean models still do both kinds of task.

**The routine kind**, where the model uses the property without needing to bring it to mind:
- continue the passage;
- say whether a spliced-in sentence is out of place;
- keep a line-wrapping pattern going.

**The flexible kind**, where the model must bring the property to mind and do something with it:
- name the property;
- or apply a further step to it, such as an author in that language or the first letter of a count.

**Property families** (at least four, so that no single family carries the result):
1. the language of a passage (the study's own);
2. a line length in characters (the study's own);
3. the era or setting of a passage, never named;
4. the topic of a technical abstract, never named;
5. one built here so that the model must work it out rather than recall it, for example a simple invented
   rule shown by examples.

Not every routine task fits every family. Line wrap fits family 2 only. Anomaly and continuation fit
families 1, 3 and 4. Family 5 uses continuation, because the routine task is to apply the shown rule to
the next case, which the examples already practise. The specification fixes the routine task for each
family before any item is written.

The study's prompt sets cover families 1 and 2, with eight and eleven passages. Every family needs on the
order of a hundred items, written to the battery specification's rules: matched lengths, no answer words in
the passage, and the pilot and test halves split by item.

**Scoring** is by margin: the log-probability of the right answer minus the best wrong one, as in the loop
test (specification, section 20). The loop test found this cuts the per-item noise to about a third of
right-or-wrong scoring.

**Every routine task is given one right answer, so that it can be scored by margin too.** This was the
main open problem in version 0.1, and this is the proposed answer:
- **Anomaly:** "Is any sentence out of place? Answer Yes or No." The margin is Yes against No, on items
  with a splice and on items without one, in equal numbers.
- **Line wrap:** the model is teacher-forced up to the point where the next line must break, and the margin
  is the line break against the best other next word.
- **Continuation:** "Continue the passage with its next word." The right answer is any word in the
  passage's own property class, for example any Spanish word for a Spanish passage. The margin is the
  log-probability of that class against the best word outside it. The class is set by a word list fixed
  in the specification, not by the model.

**One unit for both cells.** A loss is the clean margin minus the removed margin, in nats. It is divided by
one unit U, which is the same for both cells. U is the flexible cell's mean clean margin above its floor,
measured on the pilot half and then fixed. The floor is the 5th percentile of margins on scrambled items,
as in the loop test. The two cells' clean margins differ, so pairs are matched on clean margin in the
same way the loop test matched them. After matching, the cells' mean clean margins must agree within
10%. A common unit with matched baselines is what lets a gap between the cells mean something. Each
cell having its own unit would not.

**Baseline gate.** An item enters only if the clean model is confident on it: a margin of at least 2.2
nats, as in the loop test. A family enters only if at least half its items pass.

## 6. The comparisons, the checks, and the outcomes

**The comparisons.** Each is applied at the same band and size as the real removal.
- **Comparison 1, random directions matched on damage.** Remove random directions, as many as it takes to
  match the real removal's damage to neutral prose. Damage is measured as the divergence from the clean
  model's next-word distribution, averaged over the prose, as in the loop test. The random directions are
  drawn afresh at each position, to the same norm as the lens directions, and at most 50 times *k* are
  allowed. Step 0 (section 9) checks first that random directions *can* reach the real removal's damage
  within that limit. The loop test's comparison failed exactly there, so this is checked before anything
  else is built. If they cannot reach it, the design returns to John. It does not quietly switch to the
  other comparison alone, which he did not choose.
- **Comparison 2, the right kind of direction from the wrong item.** Remove the *k* lens directions that
  were most active on a different item of the same family. They are workspace directions, the same number
  and the same kind, but not the ones this item is using. This is the structured comparison the loop test's
  pause note asked for. It asks whether the loss comes from removing *this item's* contents, or from
  removing lens directions at all.

**The positive control.** This is the study's own: two-step factual questions, from the reference
repository's `lens-eval-multihop` set and its `probe-swap` set, written as passage-then-question. The
removal must cut their mean margin by at least half of its clean value, with the interval's lower end
above a quarter. If it does not, the removal did not take out what the study says the J-space
carries. In that case no outcome below is read, and the result is "the removal does not bite" (outcome F).

**The normal-range check.** The real removal's damage to neutral prose must fall within the range that
Comparison 1 spans. Neutral prose is read as the model's own reply, as in the loop test.

**The outcomes.** Every case lands in exactly one. Losses are measured beyond each comparison, in units of
the flexible cell's clean margin above its floor. The thresholds are carried over from the loop test as
shares, δ = 0.5 and gap = 1.0, and are to be set properly in the authoring specification.

| Outcome | Rule | Words it may be reported in |
|---|---|---|
| **A. Selective** | Flexible loss exceeds routine loss by at least the gap; routine loss under δ; on both comparisons | "Removing the workspace candidate costs flexible handling and spares routine use, beyond damage-matched comparisons" |
| **B. Reversed** | Routine loss exceeds flexible by the gap; flexible under δ | "The candidate carries routine use, not flexible handling" |
| **C. General** | Both cells lose beyond δ, and the gap is not met | "The candidate is needed for everything" |
| **D. None** | Both cells under δ | "Flexible handling survives the removal" |
| **E. Unclear** | Any other case | "No verdict" |
| **F. Does not bite** | The positive control fails | "The removal did not take out what it was meant to" |

**Both comparisons, together.** John chose both. An outcome is read against each comparison separately,
and it stands only if the two readings agree. If they disagree, the outcome is E ("no verdict"), and the
disagreement is itself reported.

**What counts against H1.** Fixed now, carrying over the split test's rule 1:
- outcome D, holding on both model families with both comparisons agreeing and the positive control
  passing, is reported as **H1's workspace prediction failing for this candidate**;
- outcome C under the same conditions is reported as **the candidate failing to be selective**, which also
  counts against H1, because H1 predicts that routine output survives.

Neither outcome may be explained away afterwards as "the J-space is not really the workspace". If that is
the worry, it has to be raised now, in review. The positive control is the answer this design offers to it.

**"Depends on one family".** If outcome A holds only because of one property family, it is renamed, as in
the loop test.

## 7. What each outcome means

- **A on both models:** the first half of H1 has passed a risky test, in independent hands, on open models.
  It says nothing yet about the self-model half, nor about experience. The essay version would be: "the
  structure the account needs is there, and behaves as predicted when removed".
- **A on one model only:** a result about that model. No claim about H1.
- **B, C or D on both models, with the control passing:** counts against H1 as stated in section 6, and is
  reported as such on the project's site and in the Working Positions' ledger.
- **E or F:** a result about the method. The design returns to John.

## 8. What it would cost

Every step after design is a rented run under John's go, with an estimate and a ceiling (his standing rule).
The lenses are published, so none has to be fitted. The work is forward passes and some short generations on
4-billion-parameter models. As a rough guide from the loop test, five runs on one large card came to about
$8.91.
- **Step 0 and the pilot:** probably under $10 for both models.
- **The test half:** probably under $20.

The exact figures come with each go. The Mac has 16 GB of memory and an M4 chip, and could run a 4-billion
model slowly. The standing rule (2026-10-24) sends model runs to RunPod.

**Time:** the project goes quiet from 2027-01-04, and wrap-up starts 2026-12-21. The design and its reviews
can finish before then. A pilot could too, on John's go. The test half is likely to fall after the break.

## 9. Order of work

1. **John's choices** (section 10).
2. **Design version 0.2**, then a fresh reviewer's closure check, repeated until closed. This is the
   project's usual review.
3. **The authoring specification:** the five property families, about a hundred items each, the routine
   scoring problem from section 5, and the split into halves.
4. **Before step 0,** John accepts the Gemma licence on Hugging Face (a roadmap task), and the go is asked
   with an estimate and a ceiling.
5. **Step 0, a rented run.** Load both models and their lenses. Check that the lenses read as published,
   using the repository's lens-quality sets. Reproduce the study's positive control. Check that random
   directions can reach the real removal's damage. If they cannot, the design returns to John before
   anything else is spent.
   It also checks that both clean models still do both kinds of task with the passage placed first.
6. **The pilot half, a rented run:** choose the band and *k* by section 4's rule, and run the
   sample-size simulation by resampling the pilot's real losses, as in the loop test.
7. **The test half, a rented run,** read once, under the fixed rules.
8. **Later, the second half of H1:** a removal of a self-model that leaves the workspace in place, with the
   prediction that flexible handling survives it. John ruled on 2026-11-26 that it is designed later,
   together with the speaker-cue test (H2), because both need a clean way to remove a self-model. Until
   that half is run, an outcome A here is reported as **half of H1** and never as H1 as a whole.

**What carries over from the loop test, unchanged where possible:**
- the shared-context construction and the dose check;
- margin scoring;
- the item-level split of the halves;
- neutral prose read as the model's reply;
- the resampling simulation;
- the review protocol.

What does not carry over is the loop hooks. This test uses the reference implementation's own hooks
instead.

## 10. Choices for John

*All three were ruled on 2026-11-26. The rulings are in section 11 and are written into sections 3, 6 and 9.
They are kept here as they were put.*

1. **The models.**
   - *Recommended:* Qwen3.5-4B and Gemma 3 4B instruction-tuned. They are two families, both have published
     lenses, and both are large enough for the flexible tasks.
   - *Alternatives:* the old bench model, Gemma 2 2B instruction-tuned, which is known but weak on flexible
     tasks; or OLMo 3 7B, whose training data is fully public, as one of the pair.
2. **The self-model half of H1.**
   - *Recommended:* leave it out of this test, and design it later together with the speaker-cue test,
     because both need a clean removal of a self-model and the project has none yet.
   - *Alternative:* hold this test until both halves are designed.
3. **The comparisons.**
   - *Recommended:* both. Random directions matched on damage, checked first in step 0. And the right kind of
     direction taken from the wrong item.
   - *Alternative:* the wrong-item comparison alone, which avoids the loop test's failure mode but leaves the
     result open to "any removal of lens directions does this".

## Sources read for this design (all on 2026-11-26)

- Gurnee, Sofroniew, Lindsey and colleagues, "Verbalizable Representations Form a Global Workspace in
  Language Models", Transformer Circuits Thread, 2026-07-06,
  <https://transformer-circuits.pub/2026/workspace/index.html>. Read: the introduction, the methods,
  section 3.5 in full (the selectivity experiments, the ablation table and the fourteen-task battery),
  section 9.1 (limitations), section 9.4 (relation to theories of consciousness), and appendix A.2 (code).
- The reference implementation, <https://github.com/anthropics/jacobian-lens>: its README, its walkthrough
  notebook, and the READMEs of its experiment and evaluation prompt sets.
- The published lenses, <https://huggingface.co/neuronpedia/jacobian-lens>: the file listings of its two
  branches.
- The model pages for licences: <https://huggingface.co/Qwen/Qwen3.5-4B> (Apache 2.0) and
  <https://huggingface.co/google/gemma-2-2b-it> and <https://huggingface.co/google/gemma-3-4b-it> (both under
  the Gemma licence, gated: each needs a one-time acceptance on Hugging Face).
- Inside the project:
  - `experiments/10-loop-removal-test/STATUS-paused-2026-11-24.md`;
  - `docs/2026-11-20-three-hypotheses-and-refocus-proposal.md`;
  - `experiments/09-split-removal-test/template-coverage-2026-10-24.md`;
  - `docs/rulings/2026-11-26-open-questions-ruling.md`.

## 11. John's choices (2026-11-26)

On the same day, John chose the recommended option on all three choices in section 10. Authorship is mixed: the
design recommended, and John chose.

1. **The models:** "Qwen 4B + Gemma 4B". That is Qwen3.5-4B and Gemma 3 4B, instruction-tuned. Gemma's licence
   acceptance on Hugging Face is John's to do, before step 0.
2. **The self-model half of H1:** "Later, with the speaker-cue test". This test runs the workspace half alone.
3. **The comparisons:** "Both comparisons". Random directions matched on damage, and checked first in step 0.
   And workspace directions taken from the wrong item. An outcome counts only if the two agree.

These are written into the next version, 0.2. Version 0.2 then goes to a fresh reviewer's closure check.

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

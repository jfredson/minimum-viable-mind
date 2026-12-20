# The workspace removal test (experiment 11): design, version 0.7.3

*Closed 2026-12-20 by John, after two runs of step 0 in which the same four stopping conditions fired. The closing
record is `experiments/11-workspace-removal-test/STATUS-closed-2026-12-20.md`. This design is kept as it was.*

*Version 0.1 was written 2026-11-26 by a working session, on John's "Start designing the shared workspace
test". That was the same day he ruled that the shared workspace (hypothesis H1, open question Q10) is
tested first (`docs/rulings/2026-11-26-open-questions-ruling.md`). John made its three choices the same day
(section 11). Version 0.2 wrote those choices in.*

*Version 0.2's first review found 17 problems (RT-517 to RT-533, three of them fatal):
`docs/reviews/2026-11-26-workspace-removal-test-design-v0.2-first-check-claude-code.md`. Version 0.3, written
on John's "Yes, write 0.3", answers every finding. The change log at the end goes finding by finding. Before
writing it, John replaced the wrong-item comparison with the study's own control (section 11, choice 4).*

*Version 0.3's closure check found no fatal problems and 13 new findings (RT-534 to RT-546):
`docs/reviews/2026-11-27-workspace-removal-test-design-v0.3-closure-check-claude-code.md`. Version 0.4, written
2026-11-27, answers them. Before writing it, John ruled how a partly selective loss counts (section 11, choice
5). The change log from version 0.3 goes finding by finding.*

*Version 0.4's closure check found no fatal problems and 10 new findings (RT-547 to RT-556):
`docs/reviews/2026-11-27-workspace-removal-test-design-v0.4-closure-check-claude-code.md`. Its serious finding,
RT-547, came from the author's own fix in version 0.4. John ruled on it before version 0.5 was written: the era
and topic passage groups are replaced (section 11, choice 6). Version 0.5 fixes the four findings the reviewer
named for before step 0 (RT-547 to RT-550). It also settles most of the smaller ones, which are listed in
section 12 with anything left for the authoring specification.*

*Version 0.5's closure check found that its fix for the routine tasks did not hold, and three more problems
(RT-557 to RT-560): `docs/reviews/2026-11-27-workspace-removal-test-design-v0.5-closure-check-claude-code.md`.
The currency group's routine task could be done by copying a symbol already in the passage, which does not
use the hidden property. John ruled before version 0.6 was written (section 11, choice 7): a second set of
five natural languages replaces currency, and code stays only under a strict no-copy rule. Version 0.6 fixes
RT-557 to RT-559 and hands RT-560 to the specification.*

*Version 0.6's closure check (`docs/reviews/2026-11-27-workspace-removal-test-design-v0.6-closure-check-claude-code.md`)
found that nothing yet checked whether a routine twin needs the passage's property at all (RT-561 to RT-565).
John ruled on two points before version 0.7 was written (section 11, choices 8 and 9): the two language
families are also left out together in the one-family check, and the remaining questions are settled by
measurements on step 0's sample after one short closure check, not by more rounds on paper. Version 0.7 turns
each worry into a check that can fail, with a pass rule fixed now.*

*Version 0.7's short closure check (`docs/reviews/2026-11-27-workspace-removal-test-design-v0.7-closure-check-claude-code.md`)
found it ready for the authoring specification and step 0, once two one-sentence corrections were made (RT-566
and RT-567). Version 0.7.1 makes them, with three small points the reviewer listed. No further round on paper
is needed. Nothing has been run, downloaded or spent.*

*Version 0.7.2 (2026-12-11) changes one sentence, by John's ruling of that day ("Yes, adopt it"): each answer is
scored as a whole, not by its first word piece, because the models split most names into a one- or two-letter
first piece. The ruling is `docs/rulings/2026-12-11-workspace-test-whole-answer-scoring-ruling.md`, and the
item authoring specification's section 18 carries it out.*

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
- it runs on open models of two model families;
- the ways it could count against the account are fixed first;
- two comparisons: one matched on damage, and the study's own control, matched in size at every position.

*Version 0.7.3, 2026-12-20, changes only what the outcomes mean, on John's ruling of that day. A removal of the
shared workspace shows only whether a model has one; anyone who thinks a system has a shared workspace expects
the loss, so the result cannot set the account apart from global workspace theory (the Working Position on which
features experience needs, `open-which-features.md` on Sentient Horizons). Every outcome is therefore reported
as a finding about the models' structure, never as a test of the account, and the account's text is not
revised on any outcome of this test. Nothing else changes: no item, cut-off, comparison or power target. The
outcome names "the workspace half of H1 passes" and "counts against H1", where they still appear in sections
9 and 12, mean the renamed outcomes in sections 5 and 7.*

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
- *Note added 2026-12-13:* the second half of H1's "loses" line was restated in `data/project.toml` (Q10).
  It now reads: removing the self-model alone damages handling of material the system did not cause. The
  split's own damage (Q11) is confusing what it did with what happened to it. This test does not change: it
  leaves the self-model half for later (section 9), and that later design uses the restated lines.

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
  sentence intact. **The swaps acted only on the question's positions** ("we apply a J-lens swap across the
  question tokens"), never on the passage's. This design removes at every position, the passage included, so
  for the language passages the swaps are weaker grounds than they look for expecting routine use to survive
  this removal. **The line-count swaps were different (RT-556):** the study's Figure 21 caption describes "a
  clamped lens-coordinate swap mapping the digits 40..49 → 60..69 at every position", and the point where the
  line wrapped did not change. So for line length, the evidence that routine use survives is stronger.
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

  On a battery of fourteen tasks, classification, extraction, multiple-choice recall and odd-one-out were
  "essentially unaffected even under heavy ablation". Decoding, analogy, summary, translation and free writing fell well
  below a smaller model's unablated scores. **On ordinary text, the predictions the removal did disrupt were
  ones that rest on an inferred description of the context**: the study's examples include the topic of a
  clinical paper and the historical setting of a quoted speech. So a routine task that rests on an inferred
  topic or era may itself lose under removal. Section 5 is built around that.
- **The study's controls.** The removal table's random control did far less damage than the removal itself
  (98% against 26%). In a later appendix, on the model's reports of its own experience, the study compares its
  removal with controls "each calibrated to produce perturbations of the same magnitude at the same layers as
  the J-space ablation at each token position". Its main ones are a random direction, shrinking the part of the
  activity outside the J-space, and dampening the ten most aligned directions of a sparse autoencoder (a
  learned dictionary of the model's features). Its extended set (Figure 86, on one model, for reports of
  experience, not reasoning) adds a bank of the model's own activations with each entry's "projection onto its
  top-16 J-lens components" removed ("J-stripped"). The perturbations are "matched in norm to what the norm of
  the perturbation induced by a J-space ablation would be at the same layer and token position". This design
  adopts the J-stripped bank as its second comparison (section 6), because open models have no sparse
  autoencoders of the study's kind for both model families, and the bank can be built for any model.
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
- if it holds on two model families with both comparisons agreeing, that a shared workspace was shown present in
  these models, by a test that could have failed. That is a finding about the models' structure, not a test of
  the account (version 0.7.3).

**What one run cannot say:**
- **Anything about experience.** A removal shows a loss of ability. The account claims the workspace's job is
  part of what experience is. This test can show the job has the predicted structure, which is necessary for
  that claim, not sufficient. The words for every outcome are in sections 6 and 7.
- **That the J-space is the workspace.** It is one candidate, found by one tool. Section 6 fixes in advance
  which arguments against a result are closed, and on what conditions.
- **The self-model half of H1.** John ruled on 2026-11-26 that it is designed later, together with the
  speaker-cue test. Until it runs, an outcome A here is reported as **a shared workspace shown present in these models**, never as
  support for H1 or for the account (version 0.7.3).

## 3. The models and lenses

**Chosen by John (2026-11-26):** two instruction-tuned models of about 4 billion parameters, from two model families:

| Model | Licence | Lens file at `neuronpedia/jacobian-lens` | Fitted by, and on |
|---|---|---|---|
| Qwen3.5-4B | Apache 2.0 | `qwen3.5-4b/jlens/Salesforce-wikitext/Qwen3.5-4B_jacobian_lens_n1000.pt` | Mateusz Piotrowski, one of the study's authors, on 1,000 prompts |
| Gemma 3 4B, instruction-tuned | Gemma licence (gated) | `gemma-3-4b-it/jlens/Salesforce-wikitext/gemma-3-4b-it_jacobian_lens.pt` | Neuronpedia, on 546 prompts |

- **Why two model families.** The split test's first rule (`docs/rulings/2026-10-24-split-test-three-choices-ruling.md`,
  rule 1), which John agreed on 2026-10-24, says a null counts against the theory only if it holds on two
  model families with both removal methods agreeing. Here the two comparisons stand in for the two methods.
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

**The removal.** The hook sits on the residual stream at the output of each layer in the band. At every
position and at every such layer:
1. **Rank.** Score every lens direction by the lens's own readout (the reference code's `apply`: the
   activity transported by the lens matrix, then read through the model's final normalisation and
   unembedding). **A lens direction** for word *t* at layer ℓ is the vector Jℓᵀ(g̃ ⊙ W_U[t]), where Jℓ is
   the lens matrix, W_U[t] is the word's unembedding row and g̃ is the final normalisation's effective gain.
   g̃ is read from the model's own final-norm module, and **both models use 1 + g** (RT-550; confirmed for
   Qwen3.5 in `Qwen3_5RMSNorm`, which multiplies by `1.0 + weight`). The readout's score for word *t* is this
   vector's dot product with the activity, divided by a scale that is the same for every word at that
   position, so the ranking is exact. The same vectors, scaled to unit length, form the dictionary for
   Comparison 2's gradient pursuit.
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
  *p* maps to layer round(*p*/100 × (*L* − 1)), where *L* is the model's layer count, and **every** model
  layer in the band is hooked. The study reports results on 25 evenly spaced layers and does not say whether
  its removal acted on every layer in the band; acting on every layer is this project's choice. For
  Qwen3.5-4B the medium band is layers 17 to 24 of 32.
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
- **A ceiling instead (RT-542).** The medium strength was set on a large model and is carried to 4-billion
  models. If, on a model, the removal keeps the clean model's top next word at fewer than half the positions
  of neutral prose (the study's heavy strength kept 65%), that model is **not testable**, and the design
  returns to John. A removal that wrecks the model is not read as C.

**Dose.**
- **On the passage.** The passage comes before the task (section 5). A model that reads left to right has
  exactly the same activity on the passage, the same ten likeliest next words and so the same removal,
  whichever task follows. This holds as long as the line between passage and task is a fixed separator, so the
  tokens at the boundary cannot change.
- **On the task line and any forced reply.** The removal's size there is **reported as a result, not
  matched (RT-522).** H1 predicts that a flexible task line loads the workspace more, so its removal is
  larger. Matching on that size would keep only the pairs where it did not, and would bias the test toward a
  null. Comparison 2 matches the removal's size position by position anyway, so dose is controlled where it
  differs. Family 2's forced reply (section 5) is counted here too.
- **A secondary reading on the task line only (RT-537).** The removal is also run on the task line's positions
  alone, the positions the study swapped. It is the reading closest to the study's selectivity result, and it
  decides nothing.

**The identity check.** With *k* = 0, and with each comparison's hook at zero strength, the hooked model's
outputs must equal the clean model's to within 1e-5 in each next-word probability. This is the loop test's
check, carried over, and it is run in step 0.

## 5. The tasks

**One passage, two kinds of question.** The loop test's shared-context construction carries over. Every item
has three parts, in this order:
1. the opening line "Read the passage.";
2. the passage;
3. a fixed separator (a blank line), then one task line.

The study's language prompts also put the passage first. Its line-count prompts put the question first, so the
order there is a change from the study, and step 0 checks the clean models still do the tasks.

**Answers.** Every item in every cell, and in the positive control, has a fixed set of **five** candidates
with distinct first tokens: one right and four wrong (RT-524, RT-536). There are no two-candidate scores.
- **Scoring (version 0.7.2, John's ruling of 2026-12-11).** The margin is the log-probability of the right
  candidate as a whole (the sum over its word pieces, each given the ones before it) minus the best wrong
  one's, read from the reply's first position onward. The removal acts on every position, the answer's own
  included (section 4). Version 0.7.1 scored the first word piece only.
- **Answer instruction.** It is "Answer with the single word only." The loop test found that forced answers
  are near chance without that instruction.
- **The confidence gate is 2.2 nats,** as in the loop test, which scored among five fixed choices too. It
  applies to each twin. A pair enters only if both twins pass, and a property family enters only if at least
  half its pairs do. Control items are gated the same way.

**The two cells.**
- **The flexible cell** is split, because the study found that classification survives removal (RT-526):
  - **The primary reading is further-step tasks.** The model must work out the property and then apply a
    further fact to it: an author in that language; the first letter of a count written as a word; an
    organisation where a programming language was created; an author who wrote in the second set's language. These are what H1 calls flexible handling.
  - **The secondary reading is naming tasks:** name the language, the count, the programming language, the second set's language. They are
    reported, and they decide nothing.
  - **The primary flexible reading is the same kind of question as the positive control:** work out a hidden
    fact, then apply a further fact to it. So if the control passes, the flexible excess will be near 1 U
    almost by construction. The test's power to lose then rests mostly on the routine cell's bound δ. That is
    intended, and it is why the routine cell is chosen with care.
- **The routine cell** is tasks that use the passage's hidden property through local, surface processing:
  the kind of ordinary prediction the study found the removal leaves alone. **A routine task that rests on an
  inferred era or topic does not count as H1's "routine, practised output"** (RT-537), because the study's own
  evidence shows such predictions route through the workspace. **Every routine task uses the same property as
  its flexible twin** (RT-547). Each is scored by margin among five fixed candidates.

**The property families, and each one's routine task.** These are fixed before any item is written:

**"Property family"** means one of the four groups of passages below. It is never the same thing as a
**model family** (Qwen or Gemma).

| Property family | Hidden property | Routine task (five candidates) | Further-step task (primary) |
|---|---|---|---|
| 1 | The passage's language | Next word, read after a short stretch that carries no language: the source text's actual next word against four frequency-matched words from four other languages | An author who wrote in that language |
| 2 | The first line's length in characters | Line wrap: at the column where the next line must break, the line break against the source text's actual next word and three frequency-matched words | The first letter of the count, written as a word |
| 3 | The programming language of an unlabelled code snippet | Next token: at a point where the five languages' syntax differs, the language's own next token against the other four languages' | The organisation where that language was created |
| 4 | The passage's language, from a second set of five | Next word, read after a short stretch that carries no language: the source text's actual next word against four frequency-matched words from the set's other four languages | An author who wrote in that language |

- **Family 1's routine item** has the task line "Continue the passage with its next word.", read at the
  first reply position. The five languages are fixed in the specification (the study's four, French, German,
  Spanish and Italian, plus Portuguese). **The passage ends on a short stretch that carries no language**
  (RT-561): a date, a number, or a proper name written the same way in all five languages. So the last few
  tokens before the answer give no clue to the language, and the model must hold the language from the
  passage itself. The specification fixes the stretch's form and length.
- **Family 2's routine item** has the task line "Continue the passage for one more line, keeping the same
  width." The reply is then forced, word by word, up to the column where the line must break. The forced
  words are taken from the passage's own source text and have a fixed length in characters. They are
  counted in the task-line dose (section 4). The model is scored at the break. **One wrong candidate is the
  source text's actual next word** (RT-561), so the margin measures "break here or carry on", which only the
  count decides, and not merely "a line break or an unlikely word".
- **The no-copy rule, a rule for building items (RT-557, RT-562).** None of an item's five candidates may
  appear in the opening line, the passage, the task line or any forced reply: not as the whole word in any
  form (any case, inflection, with or without a leading space), and not as its first token in either model's
  tokeniser. Copying a token already shown needs no knowledge of the property, and would survive whether H1
  is right or wrong. **The one exemption** is the line break in family 2, which necessarily appears earlier.
  It is allowed because the two property checks below test that family directly.
- **The two property checks, for every routine family (RT-561, RT-562).** These replace version 0.6's copy
  check, which could not fail where failing would mean anything. Both run in step 0, on each model:
  1. **The routine room rule.** A routine twin that scores about as well without the passage as with it does
     not use the passage's property, and would show no loss under any removal. So the room rule applies to
     the routine cell too. Each family's routine twins must have a mean room (clean margin minus the floor
     with the passage removed) of at least the larger of 1.0 and 0.5 plus that comparison's own loss on that
     family's routine twins, in that comparison's U, **for both comparisons** (RT-567). In step 0 this uses
     step 0's own estimates of U and of the losses; on the pilot, the pilot's. The rule is read again on the
     pilot.
  2. **The local-cue check (RT-566).** The local-cue prompt keeps the opening line, the separator, the task
     line and any forced reply unchanged, and replaces the passage with only its last five
     whitespace-separated pieces. If the routine twin's mean margin on that prompt recovers half the family's
     mean room or more (a ratio of mean margins, not a mean of per-item ratios), the answer is being decided by
     a local cue, not by the passage's property, and the family fails. **In family 2 this prompt is the
     floor's own prompt, so the check is not run there,** and the routine room rule carries that family. It can
     fail in families 1, 3 and 4. Because the language stretch in families 1 and 4 is at least five pieces
     long (section 12), the window there is the stretch alone, and the check tests that the stretch really
     carries no language.

  A family that fails either check leaves the pool, as one that fails the gate does.
- **Families 3 and 4 replace version 0.4's era and topic groups (John's rulings, 2026-11-27, RT-547 and
  RT-557).** In version 0.4 their routine task ignored the hidden property. In version 0.5 the currency
  group's could be done by copying. Now every pair uses one property both ways, and no routine task can be
  done by copying:
  - **Family 3, code, under the no-copy rule.** A snippet in one of five programming languages, never named.
    The routine task line is "Continue the code with its next token." It is read at a syntax point where the
    language's token **has not yet occurred** in the snippet: for example, the first function definition,
    after a snippet of imports, constants and type definitions. The token must differ across all five
    languages. The flexible twin asks for the organisation where the language was created. The illustrative
    set of version 0.5 does not meet the rule as it stands (RT-560: C# has no function keyword; JavaScript and
    Rust share `let`, and Go and C# share `var`), so the specification chooses the five languages and the
    syntax point together, to meet the rule and the distinct-first-token check.
  - **Family 4, a second set of five languages (John's ruling, choice 7).** Built exactly like family 1, with
    five languages from neither the Romance nor the Germanic branch (RT-563; version 0.6's illustrative set
    wrongly included Swedish and Dutch, which share German's branch). The illustrative set is Polish, Finnish,
    Hungarian, Greek and Turkish, and the specification fixes it. The routine task is the next word, and the further step is
    an author who wrote in that language. Like family 1, it rests on the study's own language experiment.
  - **Why these two.** In both, the routine twin must produce a token it has not seen, which the property
    alone fixes, through local, practised processing. The flexible twin must work out the property and apply a
    further fact to it. Both are checked early, in step 0's variance sample, and by the two property checks.
    If either fails, the test runs on three property families.
- **Family 1 also gets a secondary anomaly reading:** which numbered sentence is in another language. It
  decides nothing.
- **If property family 2 fails the gate** (a 4-billion model may not count characters reliably), the test
  runs on three property families, which the readability stage allows.
- **Version 0.2's family 5,** the invented rule shown by examples, **is dropped.** Learning a rule from
  examples is the loop test's flexible task, and the study's removal damaged tasks like it. It cannot be a
  routine task.

**Item counts** are set by the sample-size simulation before the full battery is written (section 9). They
are at least 60 passages per family. The pilot and test halves are split by passage, by the loop test's
item-level method.

**The positive control** is modelled on the study's own, not taken from it (RT-525, RT-536):
- **The items.** These are the 29 two-step items in the reference repository's `probe-swap` set, plus newly
  written two-step questions, to 100 in all.
- **The format.** They use the same chat format, answer instruction and five-candidate scoring as the cells.
- **Halves.** The 100 items are split 50 and 50 by item. U and the control's pass are fixed on the pilot
  half. The control is read again on the test half, and if it fails there, the reading is F.
- **Kept apart.** The lens-quality check in step 0 uses different item sets: the repository's multilingual,
  association, typo and poetry sets, not its multihop set. **Its pass rule:** on chat-formatted prompts, the
  lens's pass rate at rank 10 must be at least 80% of its rate on plain text, on each model. If not, the design
  returns to John.

## 6. The comparisons, the unit, and the outcomes

**Two comparisons.** Both run at the same band as the real removal. John chose them on 2026-11-26 (choices 3
and 4).
- **Comparison 1: random directions matched on average damage.**
  - **How it is built.** At each position and layer, draw *m* directions uniformly at random, afresh each
    time. Make them perpendicular to each other, and set the activity along their span to zero.
  - **How *m* is chosen.** *m* is the smallest number whose mean damage to neutral prose reaches the real
    removal's. Damage is the divergence from the clean model's next-word distribution, averaged over the prose.
  - **The ceiling.** *m* may be at most a quarter of the model's width (640 directions for Qwen3.5-4B).
  - **The reach check.** If *m* reaches the ceiling without matching, the reach check has failed, and the
    design returns to John (step 0).
  - **Also reported:** its damage on the items' own positions, beside the real removal's.
- **Comparison 2: the study's own control, matched in size at every position (RT-538).**
  - **The bank.** For each layer in the band, store the model's activity at 10,000 positions from the test
    split of wikitext (held apart from the lenses' fitting text and from every item), leaving out each
    prompt's first 8 positions. Subtract the bank's mean, and scale each vector to unit length. Strip from
    each its J-space part: find its top 16 lens components by gradient pursuit, as the study did ("its
    top-16 J-lens components"), and project out their span. Scale again to unit length.
  - **At each position and layer:** take the ten bank vectors with the largest absolute cosine to the current
    activity, make them perpendicular to each other, and shrink the activity along their span by one shared
    factor. The size of the change is set to what the real removal **would** change at that layer and
    position, computed on the comparison's own current activity, as the study's wording implies. If even
    removing the whole projection falls short, the whole projection is removed and the shortfall is reported.
  - **Its damage is reported, not gated (RT-539, RT-552).** It is matched in size, not damage, and the study's
    point about such controls is that they do much less harm than the removal. So its damage to neutral prose
    is reported beside the removal's, and a low figure does not stop the test. A weak Comparison 2 cannot
    produce a verdict on its own, because a model's outcome stands only if both comparisons agree, and
    Comparison 1 is matched on damage.
  - **What it rules out.** It answers the rival reading that removing the most active directions of any
    dictionary hurts context use (RT-520). Because it is matched position by position, it also controls the
    task line's dose.
  - **What it replaces.** It replaces version 0.2's wrong-item comparison, whose donors could share the
    property (RT-521).

**The unit U (RT-517, RT-536).** U is a measured effect, smaller than the room: what the removal does to
questions known to need the workspace. There is one U for each comparison.
- **The excess.** On the positive control's pilot items, take the real removal's mean margin loss, and
  subtract comparison *c*'s mean loss on the same items. That is U for comparison *c*.
- **Fixed once.** It is computed on the pilot half, and then fixed.
- **Measuring every loss in U.** Every loss in the cells is an excess against comparison *c*, divided by
  comparison *c*'s U.
- **Large enough to read.** Each U's 95% interval must have a lower end at least half its point value.
  Otherwise the reading against that comparison is not testable.
- **What 1.0 means.** An excess of 1.0 on a cell means that cell lost, beyond the comparison, as much as
  two-step questions do.

**The thresholds, fixed now.** They are the author's:
- δ = 0.25: the bound for "no loss";
- the gap: the flexible excess minus the routine excess, **with the routine excess counted as zero if it is
  negative** (RT-541). The gap must be greater than 0.5, so that the flexible cell loses more than half of what
  two-step questions lose, beyond what routine loses.

**Power targets for the whole chain (RT-536).** The simulation (section 9) runs the whole decision: both
models, both comparisons, the agreement rule and the one-property-family rule, with the readings' real
correlation taken from step 0. Item counts are set so that:
- under a true flexible excess of 1.0 and routine of 0 on both models, "the workspace half of H1 passes" with
  at least 80% chance, and "counts against H1" with at most 5%;
- under a true general pattern (both cells at 1.0), "passes" comes with at most 5% chance;
- under a true null (both cells at 0), "passes" comes with at most 5% chance.

**And targets for losing (RT-548),** so that the test can be shown able to fail:
- under the true general pattern (both cells at 1.0), "counts against H1" with at least 80% chance;
- under a true "flexible survives" pattern (both cells at 0, with the control passing), "counts against H1"
  with at least 80% chance.

**And one target for a mixed world (RT-557, RT-563):** with flexible at 1.0 everywhere and routine losing 1.0
in two property families only, "passes" comes with at most 5% chance. It is run both ways: routine losing only
in the language families (1 and 4), and only in line length and code (2 and 3). The three-family cases are
reported too.

Also reported, without a target: flexible 0.6 and routine 0.

If the targets cannot be met at an affordable size, the design returns to John. The thresholds are not changed
quietly. The "flexible survives" target is likely to need more than the minimum of 60 passages per property
family, so the simulation is expected to raise the count.

**The intervals (RT-518).**
- **The method.** Every quantity is read with a 95% interval from 10,000 paired resamples, by passage. A
  passage carries both its routine and its flexible twin, so the pairing is kept.
- **The seed and the inequalities.** The seed is fixed in the code before the test half is opened. All
  inequalities are strict, so a value exactly at a threshold falls through to the next rule.
- **The primary reading.** Each of the two models is read against each of the two comparisons, which makes
  four readings. In each, the property families are pooled with equal weight, the flexible cell is the further-step
  tasks, and the strength is medium.

**The readability stage**, read first. A reading that fails here is reported under the name given here:
- **F, "the removal does not bite".** The positive control fails: either the real removal cuts the control's
  mean margin by less than half its clean value, or U's interval does not lie above zero.
- **Not testable.** Any of these:
  - fewer than three property families remain after the confidence gate, the two property checks, the lens
    check per family (RT-565) and the matching dropout, **on either model** (RT-564);
  - matching (below) drops more than a third of the remaining pairs in total, on the test half;
  - the flexible cell's mean room is below the larger of 1.0 and 0.5 plus that comparison's own pilot loss on
    the flexible cell, in U (RT-536);
  - U is too small to read (above);
  - the removal is over the ceiling in section 4;
  - the count falls short of the simulation's size.

**The outcome rules, applied in this order.** The first rule that applies decides.
0. **E, not like for like (RT-545).** Either cell's excess has an interval whose upper end is below −δ,
   meaning the comparison hurt that cell more than the removal did.
1. **A, selective.** All four hold:
   - the flexible excess interval lies above δ;
   - the gap's point value is greater than 0.5;
   - the gap's interval lies above zero;
   - the routine excess interval's upper end is below δ.
2. **B, reversed.** The same as A, with the cells exchanged.
3. **D, none.** Both cells' excess intervals have upper ends below δ.
4. **G, graded (John's ruling, 2026-11-27, RT-534).** Both cells' excess intervals lie above δ, the gap's
   point value is greater than 0.5, and the gap's interval lies above zero. Both kinds of task lose, flexible
   clearly more. It is reported plainly, **counts neither for nor against H1**, and the design returns to John.
5. **C, general.** Both cells' excess intervals lie above δ. This includes both losing with routine clearly
   more, which is against the direction H1 predicts.
6. **E, unclear.** Anything else.

Because the rules apply in order, each reading lands in exactly one outcome. D now needs evidence that there is
no loss, an upper end below δ. Absence of evidence gives E. So a small, noisy run cannot produce a result
against H1.

**Combining the readings.**
- **Within a model.** A model's outcome stands only if its two comparison readings agree. Otherwise it is E,
  and the disagreement is reported.
- **"Depends on one property family" (RT-535).** It is applied to each of the four readings, before they are
  combined, and to A, B, C, D and G alike. Leave out each property family in turn and read the **point values**
  only. If, with any one left out, the point values meet a different outcome's conditions among A, B, C, D and
  G, the outcome is renamed "depends on one property family", which counts neither way. A move to E because
  the intervals widen does not count: that is a smaller sample, not a contradiction. The rule works with three
  property families as with four.
- **"Depends on the language families" (John's ruling, choice 8, RT-563).** Families 1 and 4 are the same
  kind of property, with the same kind of tasks, so they could move together. The same point-value check is
  also made with both left out at once. If the outcome then changes, it is renamed "depends on the language
  families", which counts neither way. The families keep equal weights.

**Across the two models (RT-527):**

| Model 1 | Model 2 | Reported as |
|---|---|---|
| A | A | A shared workspace shown present (until version 0.7.3, "the workspace half of H1 passes") |
| A | E, F or not testable | A result about that one model; no claim about H1 |
| A | B, C or D | Mixed: counts neither way, and the design returns to John |
| B, C or D | B, C or D | No shared workspace shown (until version 0.7.3, "counts against H1") |
| B, C or D | E, F or not testable | A result about that one model; no claim about H1 |
| E, F or not testable | E, F or not testable | No verdict, or a result about the method (E is worded as in section 7) |
| G, "depends on one property family" or "depends on the language families", on either model | anything | Counts neither way; reported plainly, and the design returns to John |

The last row takes precedence over the others. Where both renamings would apply to a reading, "depends on one
property family" is applied first; both count neither way.

**What may not be explained away afterwards.**
- **"The J-space is not really the workspace."** This is closed if the positive control passed.
- **"These tasks were not flexible."** This is closed for the further-step tasks, which are named here as H1's
  flexible handling.
- **"The comparison was too weak."** This is closed by Comparison 1's reach check, the rule that both
  comparisons must agree, and the like-for-like rule.
- **"The routine task was not routine."** This is closed for the four routine tasks in section 5's table,
  which are named here as H1's routine output.
- **"The routine task did not use the property."** This is closed only for routine families that meet the
  no-copy rule and pass both property checks in step 0 (RT-547, RT-557, RT-561).

If any of these worries is real, it has to be raised now, in review.

**The room.**
- **The floor (RT-549, RT-559).** It is fixed in advance and does not depend on the removal. For each item,
  it is the clean model's margin for the same right answer, on the same task line and candidates, **with the
  passage removed**: what the model scores when it does not have the property at all. The opening line, the
  separator, the task line and any forced reply stay; only the passage goes. That matches what a
  removal that erased the property could do. Version 0.5's floor, the margin with a wrong-property passage,
  was dropped. It sat far below anything a removal could reach, because a model told the wrong property backs
  a definite wrong answer. And for line length it could give a room of zero, because many counts share a first
  letter. Step 0's variance sample reports the room under this floor, so the rule's real strictness is known
  before the battery is written.
- **Why not the old floor.** The old floor came from the removal's own effect. If the removal did not hurt
  the flexible cell, the floor stayed high, the room looked small, and a clear "no loss" result could be
  thrown out as not testable.
- **The room.** It is the clean margin minus that floor, in U. The flexible cell's mean room must reach the
  bound in the readability stage, or the reading is not testable. Each routine family's room is checked the
  same way, in step 0 and on the pilot (section 5, the routine room rule).

**A property family that cannot be matched leaves the pool (RT-558, RT-564).** If matching would drop more than
a third of one property family's own pairs, that family leaves the pool, as a family that fails the gate does,
and the three-family rule applies.
- **When a family's place is decided.** On step 0's variance sample, then again on the pilot. It is not
  changed on the test half, where only the total rule in the readability stage applies.
- **Both models together.** A family that leaves on one model leaves on both, so the two models are always
  read on the same families.
- **Replacing a family is John's call**, as choices 6 and 7 were. The design returns to him if fewer than
  three families remain.

**Matching on clean margin (RT-530).** It runs in this order:
1. the confidence gate;
2. U, computed from the control items, which matching does not touch;
3. matching.

Matching is done within each property family. For each pair, take the flexible twin's clean margin minus the
routine twin's. If the flexible cell's mean is the higher, drop pairs with the largest positive difference
first; if the routine cell's, the largest negative first; until the two cells' means agree within 10%. If that
needs more than a third of the pairs, in total, the reading is not testable. The number dropped at each step is
reported.

## 7. What each outcome means

- **A shared workspace shown present** (A on both models; until version 0.7.3, "the workspace half of H1
  passes"). Removing the candidate workspace costs flexible use more than routine use, as anyone who thinks
  these models have a shared workspace expects. It is a finding about the models' structure, and it can be
  used in judging these models by what is inside them. It is not support for the account, which this removal
  cannot set apart from global workspace theory, and it says nothing about the self-model half or about
  experience.
- **No shared workspace shown** (B, C or D on both models; until version 0.7.3, "counts against H1"). It is
  reported in those words on the project's site, as a finding that this candidate, found by this tool, does
  not behave as a shared workspace in these models. It does not count against the account, which never says
  these models have a shared workspace, and the account's text is not revised because of it.
- **Graded** (G on either model). Both kinds of task lost, flexible clearly more. It is reported plainly, as
  neither support nor refutation, and the design returns to John. John ruled this on 2026-11-27.
- **One model, or mixed.** It is a result about that model, or it returns to John. It is never quietly read as
  support.
- **A result about the method** (F or not testable). The design returns to John.
- **No verdict** (E). It is always reported with each cell's point value and the gap, in plain words, so a
  clear flexible loss with a modest routine loss is described as what it is, and never only as a method
  result (RT-553). The design returns to John.

## 8. What it would cost

Every rented step needs John's go, with an estimate and a ceiling. The lenses are published and need no
fitting. The work is forward passes, plus the activation bank for Comparison 2, on 4-billion-parameter models.
For scale, the loop test's five runs came to about $8.91.
- **Step 0:** probably under $15 for both models. It now includes Comparison 2's bank: about 80,000 sparse
  decompositions per model over a dictionary of the vocabulary's size (about 248,000 lens directions for
  Qwen3.5-4B). That is the largest single cost, and it is estimated properly in the go.
- **The pilot half:** probably under $10.
- **The test half:** probably under $20.

The exact figures come with each go. Model runs go to RunPod under the standing rule of 2026-10-24.

**Time.** Wrap-up starts 2026-12-21, and the project goes quiet from 2027-01-04. The design, its reviews and
perhaps step 0 can finish before then. The test half is likely to fall after the break.

## 9. Order of work

1. **Design version 0.7,** then one short closure check (John's choice 9). Questions left after it are settled
   by step 0's measurements, which all have pass rules fixed here.
2. **Step 0, a rented run, before most items are written:**
   - load each model with its named lens;
   - the identity check;
   - the chat template with thinking off;
   - the layer count;
   - the lens check on plain and chat-formatted prompts;
   - the gap between removing directions one at a time and removing their span;
   - the positive control at the medium strength;
   - the ceiling in section 4;
   - building Comparison 2's bank, and reporting its damage;
   - the reach check for Comparison 1;
   - a variance sample of about 40 items per family and cell, written to the specification's rules;
   - **the two property checks (RT-561):** the routine room rule and the local-cue check, for each routine
     family, on each model (section 5);
   - **the lens check per family (RT-565):** for each family and model, where the property's name ranks in the
     lens readout over the passage's positions in the band (the first token of its written form, where the
     name is several tokens). It passes if the name is in the top 10 on at least half the passages. A family
     that fails leaves the pool;
   - the matching dropout for each family (section 6).

   If the reach check or the lens-quality check (section 5) fails, or the positive control fails on both
   models, or fewer than three property families remain, the design returns to John before anything else is
   spent. A family that fails the per-family lens check only leaves the pool.
3. **The sample-size simulation,** on the Mac, by resampling step 0's real per-item losses, as in the loop
   test. It runs the whole decision chain against the power targets in section 6, and sets the item counts.
   If those counts cannot be afforded, the design returns to John.
4. **The authoring specification and the battery:** four property families, at least 60 passages each,
   written and split by passage.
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

*All have been ruled, and are recorded in section 11. Choices 1 to 3 are kept as they were put in version 0.1.
Choice 4 was put before version 0.3, choice 5 before version 0.4, choice 6 before version 0.5, choice 7
before version 0.6, and choices 8 and 9 before version 0.7.*

1. **The models.** Recommended: Qwen3.5-4B and Gemma 3 4B instruction-tuned. Alternatives: Gemma 2 2B, or
   OLMo 3 7B as one of the pair.
2. **The self-model half of H1.** Recommended: leave it out of this test, and design it later with the
   speaker-cue test. Alternative: hold this test until both halves are designed.
3. **The comparisons.** Recommended: both, meaning random directions matched on damage and wrong-item
   workspace directions. Alternative: the wrong-item comparison alone.
4. **Replacing the wrong-item comparison** (after the first review). Recommended: replace it with the study's
   own position-matched control. Alternatives: keep all three, or keep the two.
5. **How a partly selective loss counts** (after the closure check of version 0.3, RT-534): both kinds of task
   lose, flexible clearly more. Recommended: its own outcome, counting neither way. Alternatives: against H1
   (the strict reading), or as partial support.
6. **The era and topic passage groups** (after the closure check of version 0.4, RT-547). Recommended:
   replace them with groups whose routine use of the property is local. Alternatives: make language and line
   length the deciding reading, or keep them as written.
7. **The routine tasks again** (after the closure check of version 0.5, RT-557). Recommended: a second set of
   five languages in place of currency, and code only under a strict no-copy rule, with a copy check in step 0.
   Alternatives: make language and line length the deciding reading, or pause and run step 0's sample first.
8. **How the two language families count** (RT-563). Recommended: keep equal weights and also leave both out
   together in the one-family check. Alternative: half weight each.
9. **How to proceed after version 0.6's check.** Recommended: write version 0.7's measurements and pass rules,
   run one short closure check, then the specification and step 0. Alternative: a full closure check first.

## 11. John's choices (2026-11-26 and 2026-11-27)

Authorship is mixed: the design recommended, and John chose. On each choice he took the recommended option.
1. **The models:** "Qwen 4B + Gemma 4B".
2. **The self-model half:** "Later, with the speaker-cue test".
3. **The comparisons:** "Both comparisons".
4. **After the first review:** "Replace wrong-item". Comparison 2 is now the study's own control (section 6),
   and the wrong-item comparison is dropped.
5. **After the closure check of version 0.3 (2026-11-27):** "Its own outcome, neither way". Outcome G, graded,
   is added (section 6).
6. **After the closure check of version 0.4 (2026-11-27):** "Replace those two groups". Property families 3 and
   4 became code and currency in version 0.5.
7. **After the closure check of version 0.5 (2026-11-27):** "Second language set + code". Property family 4 is
   now a second set of five languages, and family 3, code, is kept under the no-copy rule (section 5).
8. **After the closure check of version 0.6 (2026-11-27):** "Check them together". The one-family rule also
   leaves out both language families at once (section 6).
9. **The same day:** "Write 0.7, short check, then step 0".

## 12. Points settled in versions 0.5 and 0.6, and points left for the authoring specification

**Settled here (RT-555):**
- **Comparison 2's cosine.** The current activity is centred with the bank's mean before the cosine is taken.
  The shrink is applied to the raw activity, along the chosen bank directions.
- **The gap's zero floor.** It is applied within each resample, so the interval is of the floored gap.
- **The one-property-family rule.** Each interval condition in the ordered rules is replaced by the point
  value, and the ordered rules are then applied in order. Only the first rule that applies counts, so a G is
  not renamed merely because C's conditions also hold.
- **Neutral prose.** 200 passages from the test split of wikitext, about 100 tokens each, placed in the
  model's reply as in the loop test. Damage is the divergence of the altered model's next-word distribution
  from the clean model's, taken clean-first, averaged over positions.
- **Overlap in the readability stage.** If U's interval does not lie above zero, the name is F. "U too small to
  read" applies only when U's interval is above zero but its lower end is below half its point value.
- **Agreement within a model.** C against one comparison and D against the other give E, as written. That is
  intended: the two comparisons disagree about whether there is any loss, and that disagreement is reported.
- **Gemma's layers.** Its layer count and the band it gives are read in step 0, and the bank's size is
  recounted from them.

**Left for the authoring specification, named here so the specification's review checks them:**
- **RT-551, the lens check:** computed over the band's layers only, with an absolute floor on the plain-text
  rate, and either a check on prompts as long as the items or a cap of 128 tokens after the chat template.
- **RT-554, matching:** the clean-margin gap for each property family, reported in step 0's variance sample
  before the battery is written.
- **Family 3's fixed set and syntax point (RT-560):** five programming languages and one syntax point that
  meet the no-copy rule, with one canonical token per language at that point, distinct across all five and
  distinct in first token; and an uncontested creating organisation for each.
- **Family 4's fixed set:** five languages from other branches than family 1's, frequency-matched candidates,
  and an uncontested author for each item's answer.
- **The language-neutral stretch** for families 1 and 4: its form (date, number or proper name) and length,
  at least five whitespace-separated pieces, with no name that points to one language.
- **The per-family lens check:** how ranks are pooled over positions and layers (not the best rank over all),
  which written form counts for line length, and no fallback to a first token that is common on its own.
- **Item building under the no-copy rule:** reading points before rarer words in the language families.
- **For every family:** each right answer uncontested; the flexible answer not reachable by a one-step
  association with a surface cue in the passage; RT-551's length rule applied to code snippets too.

## Sources read for this design (2026-11-26, and rechecked 2026-11-27)

- Gurnee, Sofroniew, Lindsey and colleagues, "Verbalizable Representations Form a Global Workspace in Language
  Models", Transformer Circuits Thread, 2026-07-06,
  <https://transformer-circuits.pub/2026/workspace/index.html>. Read:
  - the introduction and methods;
  - section 3.5 in full;
  - sections 9.1 and 9.4;
  - appendix A.2;
  - the appendix passages on experiential reports that describe the position-matched controls, including the
    "J-stripped" bank, Figure 86's caption ("top-16 J-lens components") and the norm-matching sentence
    (rechecked 2026-11-27);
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
  - `docs/rulings/2026-10-24-split-test-three-choices-ruling.md` (the two-model-families rule);
  - the closure check, `docs/reviews/2026-11-27-workspace-removal-test-design-v0.3-closure-check-claude-code.md`;
  - the first review, `docs/reviews/2026-11-26-workspace-removal-test-design-v0.2-first-check-claude-code.md`.

## Change log from version 0.7.1 to 0.7.2 (2026-12-11)

- **Whole-answer scoring, by John's ruling ("Yes, adopt it").** Section 5's scoring sentence now sums the
  log-probabilities of all of a candidate's word pieces. Building the first content lists (2026-11-27) showed
  that both models split most authors' names into a first piece of one or two letters, so a first-piece score
  would mostly measure a first letter. Nothing else in the design changes: the distinct-first-token rule, the
  no-copy rule, the gate, the removal on every position and the comparisons all stand. The proposal, with its
  independent check, is `docs/rulings/2026-12-11-workspace-test-whole-answer-scoring-PROPOSAL.md`.

## Change log from version 0.7 to 0.7.1, by finding of the short closure check

- **RT-566.** The local-cue prompt is defined: it replaces the passage with its last five pieces and keeps the
  rest. It is not run in family 2, and the share is a ratio of mean margins. "Both can fail in every family" is
  corrected. The author's wording had measured the window from the answer point, which made the check empty.
- **RT-567.** The routine room bound uses each comparison's loss on that family's routine twins, for both
  comparisons, with step 0's own estimates at step 0. The author had borrowed the flexible cell's bound.
- **Carried points made now:**
  - the cross-model table's last row includes "depends on the language families", with an order between the
    two renamings;
  - the stop list says "lens-quality check";
  - family 2's floor keeps the forced reply.
- **Carried to the specification (section 12):**
  - the per-family lens check's three definitions;
  - the language stretch of at least five pieces;
  - item building under the no-copy rule.

## Change log from version 0.6, by finding of the closure check

- **RT-561 (serious).** Nothing checked that a routine twin needs the passage's property. Two checks now do,
  and both can fail:
  - a routine room rule;
  - a local-cue check with a pass rule (recovering half the room or more fails).

  The language families read the next word after a stretch that carries no language. In line length, the
  source text's actual next word is now a wrong candidate. The floor keeps the opening line, the separator and
  the task line.
- **RT-562.** The copy check is replaced by those two checks. The no-copy rule is defined as a rule for
  building items, covering all five candidates in either tokeniser. The line break's exemption is stated.
- **RT-563.** By John's choice 8, the one-family rule also leaves out both language families together. The
  mixed-world target is run both ways. The second set excludes the Romance and Germanic branches; version
  0.6's illustrative set broke that, which was the author's error.
- **RT-564.** The dropout is tied in:
  - to the readability stage, counting families after the gate, the checks and matching, on either model;
  - to timing, decided on step 0 and the pilot, and fixed on the test half;
  - to the two models, read on the same families;
  - to step 0's stop list, returning to John if fewer than three families remain.
- **RT-565.** There is a lens check for each family in step 0, with a pass rule.

## Change log from version 0.5, by finding of the closure check

- **RT-557 (serious).** Version 0.5's fix for RT-547 did not hold: the currency group's routine task could be
  done by copying, and the author had called copying "use of the property", which it is not. By John's choice
  7, these changes follow:
  - family 4 is now a second set of five languages;
  - family 3, code, is kept under a no-copy rule that applies to every routine task;
  - step 0 gets a copy check;
  - "the routine task did not use the property" is closed only for tasks that pass both;
  - the mixed-world scenario now carries a target.
- **RT-558.** A property family that cannot be matched leaves the pool like one that fails the gate, decided on
  step 0's sample.
- **RT-559.** The floor is now the clean margin with the passage removed.
- **RT-560.** Rules for the fixed sets are named for the specification in section 12. The currency points fall
  away with currency.
- **Leftovers from the review.**
  - The cross-model table's label for a pair of E readings is corrected (RT-553).
  - The version 0.5 change log's "eight points" should read seven (RT-555). It is kept as written, and this
    note corrects it.

## Change log from version 0.4, by finding of the closure check

- **RT-547 (serious).** By John's choice 6, property families 3 and 4 are now code and currency, and every
  routine task uses the same property as its flexible twin. The author's version 0.4 fix had given those groups
  routine tasks that ignored the property, which the study had already shown survive removal.
- **RT-548 (serious).** There are now targets for losing: "counts against H1" at least 80% of the time under a
  general pattern and under "flexible survives".
- **RT-549.** The room's floor is now each item's clean margin with a wrong-property passage, fixed in advance.
- **RT-550.** Both models' final norms use 1 + g. This was the author's error for Qwen, and it is corrected. The
  ranking is exact, and the dictionary for Comparison 2 is named.
- **RT-551.** Named for the specification (section 12).
- **RT-552.** Comparison 2's damage is reported, not gated, and the closing of "the comparison was too weak" now
  rests on Comparison 1 and the agreement rule.
- **RT-553.** E is always reported with point values in plain words.
- **RT-554.** Named for the specification (section 12).
- **RT-555.** Eight points are settled in section 12. The odd-one-out points fall away with the odd-one-out task.
- **RT-556.** The line-count swaps acted at every position, and section 1 now says so. Odd-one-out is named
  among the battery's unaffected tasks.

## Change log from version 0.3, by finding of the closure check

- **RT-534, a graded loss counted against H1.** By John's ruling (choice 5), outcome G, graded, is added before C:
  both cells lose, flexible clearly more, and it counts neither way. C now covers only losses with no clear
  difference, or with routine losing more. **A correction:** version 0.3's change log said a loss of 0.45 on
  flexible and 0 on routine "now reads as A". It does not: it fails the gap rule. Under version 0.4 it still
  reads E, because its gap is below 0.5. That is the intended reading of a loss smaller than half of what
  two-step questions lose.
- **RT-535, the one-family rule.** It now looks for a contradiction in point values, not a loss of
  significance. It is applied per reading before combining, works with three property families, and has a row
  in the cross-model table. "Property family" and "model family" are now kept apart.
- **RT-536, power and scale.**
  - There are power targets for the whole decision chain, with a simulation that runs it.
  - There is one U per comparison, with a check that U is large enough to read.
  - Five candidates are used everywhere, so the cells and the control share one scale.
  - The room rule is raised.
  - The control's halves, gate and F rule are stated.
  - Section 5 says openly that the flexible primary is the same kind of question as the control.
- **RT-537, the study's evidence on routine loss.** Section 1 now states that the swaps acted on the question
  only, and that the removal disrupted predictions resting on an inferred topic or era. Section 5 names H1's
  routine output as local, surface processing, and gives property families 3 and 4 surface odd-one-out tasks.
  "The routine task was not routine" is closed in advance. A secondary reading on the task line only is added.
- **RT-538, Comparison 2's specification.** The study's stripping is the top 16 lens components, not "at most
  25". That was the author's error, and it is corrected. The bank, the stripping, the alignment, the shrink
  and the target size ("would be", on the comparison's own activity) are fixed, and the cost is named. Section
  1 says where in the study the control comes from.
- **RT-539, Comparison 2's damage.** It is now called matched in size, not matched on damage. It gets a damage
  check in step 0, at least half the removal's damage, or a return to John.
- **RT-540, the Yes-bias score.** The anomaly task is now a five-way odd-one-out.
- **RT-541, a negative routine excess.** The gap counts a negative routine excess as zero.
- **RT-542, no ceiling.** A model on which the removal keeps fewer than half the top next words on prose is not
  testable.
- **RT-543, the wrap task.** The forced reply's source and length are fixed, and it is counted in the dose. The
  wrap task now has five candidates. If property family 2 fails the gate, three remain, which is allowed.
- **RT-544, two readings.**
  - The lens direction vector is defined.
  - The hook sits at each layer's output.
  - Family 1's reading position is given.
  - Matching is defined, within each property family.
  - The gate applies per twin.
  - Hooking every layer in the band is stated as the project's choice.
  - The identity check covers the comparisons.
- **RT-545, placement.** The like-for-like rule is rule 0 among the ordered rules, and section 7's repetition is
  gone.
- **RT-546, smaller points.**
  - The swap's restriction to the question is in section 1.
  - The gap is now strictly "greater than 0.5".
  - The two-families ruling is cited and listed.
  - The lens check has a pass rule.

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

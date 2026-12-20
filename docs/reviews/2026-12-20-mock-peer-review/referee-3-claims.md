# Referee 3: does the paper claim more than its experiments support?

**Who I am.** An inside referee: a fresh session that never worked on this paper or on any of
its experiments. My brief was narrow. I was asked whether the title, abstract, headings,
discussion and wider claims say more than the experiments and the committed records support;
whether the paper agrees with itself; and whether each limit is stated where a reader meets
the claim it limits.

**Date.** 2026-12-20.

**What I opened.** The list of problems already known
(`docs/reviews/2026-12-20-mock-peer-review/known-issues.md`); the paper in full
(`drafts/paper-read-2026-12-11/paper-reading-copy-2026-12-11.md`, draft version 0.3, about
10,500 words); and, to check claims against the record, these committed files:
`STATUS.md` (top entries); from the first removal test, `pre-registration.md`,
`removal-test-findings.md`, `prelock-findings.md`, `rt06-ladder-findings.md` and
`rt06-ladder-spec.md`; from the pressure experiment, `results.md`; the draft proposal for the
battery of contrasts (`docs/filtered-battery-proposal-2026-10-07.md`); and the project's
tracker of consciousness theories (`data/tracker/studies.toml`).

**What I did not open.** Anything under `docs/reviews/` except the known-issues file
(so none of the referee reports or the reproduction file from 2026-10-25), and neither
`drafts/paper-read-2026-12-11/sentences-i-would-not-defend.md` nor
`drafts/paper-read-2026-12-11/README.md`.

**Labels.** A finding marked MEASURED rests on a check I ran; the command and what it
returned are given. A finding marked ARGUED rests on reading and reasoning only.

I do not repeat the thirteen known issues. Where one of my points touches a known issue, I say
which one and why my point is a different or larger problem.

---

## What the paper claims

The paper reports three experiments built to test one idea about the minimal self: that a
real "center" of a mind's processing, unlike a mere self-description, cannot be removed
without damaging the processing it centers. In the first experiment, run on an 8-billion-
parameter open language model, the authors found a direction in the model's internal
activity that tracks whose turn it is in a conversation, removed it, and saw task accuracy
fall. A control the authors had committed in advance then showed that a pure turn-tracking
task fell about as much, so the drop could not be credited to a center. The model's judged
self-description did not fall. The paper adds that training the model to be more helpful and
safe ("alignment") changed how the model talks about itself but not the internal direction.
It concludes that, in this kind of model, the structure the idea calls for is either spread
too thinly to find or absent, and must be built. The second experiment built a small model
from scratch on a task that needs it to know which agent it is; the model needed its
authorship input, but the planned comparison could never be computed and no internal
structure was found. The third experiment tried to validate a measure of "how much" of an act
is organized around that self-knowledge, and stopped at its own pre-stated stop when the
hand-built reference systems did not use their built-in route. The paper presents the method
(advance commitments, adversarial controls, a public record of spending and decisions) as its
main contribution and recommends it to the field as a minimum standard.

---

## Major points

### C1. The paper's opening claim about the field is contradicted by a study the project itself tracks

**Severity:** serious.

**Passage.** Abstract: theories of consciousness "nearly all are position papers: they make no
prediction an experiment could defeat." Main, first paragraph: the marker checklists of Global
Workspace Theory and Higher-Order Theories are such that "no single registered experiment is
specified whose outcome would count against them." Main, second paragraph: "We report an
attempt to do the missing thing."

**What is wrong.** The paper's case for its own importance is that nobody has stated in advance
what would count against a theory of consciousness and then run the experiment. That is not
true, and the project's own records know it. The Cogitate Consortium registered predictions of
Global Workspace Theory and Integrated Information Theory, with pass and fail criteria agreed
by both theories' proponents, before collecting any data, and published the result in 2025.
The project's tracker of consciousness theories records exactly this (MEASURED):

```
$ grep -n -A12 'id = "cogitate-2025"' data/tracker/studies.toml
25: name = "The Cogitate Consortium's adversarial test of global workspace and integrated information theory"
27: first_appeared = { date = "2019-01-16", what = "registration (preregistration v1 on OSF)", ... }
36: protections.rival_agreed = { value = true, reason = "Both theories' proponents agreed the
    predictions and what would count as pass or fail before the data came in.", passage = "We
    preregistered these predictions, including pass or fail criteria, expected outcomes and their
    interpretation ex-ante", source = "cogitate-2025" }
```

The same tracker holds 55 study records and 70 prediction records
(`grep -c '^\[\[' data/tracker/studies.toml` returned 55; the same on `predictions.toml`
returned 70), and `STATUS.md` (entry of 2026-11-21) reports theories scored on tested
predictions. A project that scores theories by their tested predictions cannot also tell
readers that the theories make no testable predictions. A referee in the field would catch
this in the first paragraph, and it would color how they read everything after.

**What would fix it.** Cite the Cogitate study and narrow the claim to what is new here. For
example: "Registered tests of theories of consciousness now exist in human brain research, most
prominently the Cogitate Consortium's adversarial test of global workspace and integrated
information theories. We know of no registered test of a structural claim about the minimal
self in an artificial system. We report one." Drop "the missing thing."

---

### C2. "Alignment edits the policy, not the geometry" is a headline built on thirty items per model, a registered prediction that failed, and a mislabeled sequence

**Severity:** serious.

**Passage.** Abstract: "alignment edits the policy, not the geometry." It is also a section
heading in Main and the title of Figure 3. Main: "cross-patch leakage onto self-behaviour
*falling* as alignment deepens (0.059 → 0.026 → 0.020)", and the geometry "(lexical floors,
peak layers, causal margins) is stable across all rungs."

**What is wrong.** Five things, each checked against the record of the ladder experiment
(`experiments/01-self-indexing-removal-test/rt06-ladder-findings.md`):

1. *A registered prediction that lost is not disclosed.* The ladder's specification registered
   four predictions. The first (P1) predicted that the model's stock disclaimers ("as an
   AI…") would *rise* with deeper alignment. They fell. The record's own verdict is "P1 —
   LOSES, reversed" (MEASURED: `rt06-ladder-findings.md`, line 45). The paper reports the fall
   as a positive finding about policy, and tells the reader only that a *different* prediction
   (P2, about ablation "unmasking" reports) failed. A reader cannot tell that the headline
   pattern is the reverse of what was registered, which means it is an after-the-fact reading,
   not a confirmed prediction.
2. *The numbers are small and carry no intervals.* The disclaimer rates are counts out of 30
   items: 16 of 30 (0.533) at the first rung, then 10, 8, and 3 of 30 (MEASURED: lines 13 and 91
   of the ladder findings: "16/30 = 0.533"; "10/12, 8/9, 3/5 of 30"). No interval is given in
   the paper, though the paper puts intervals on everything in the removal test.
3. *The sequence of leakage numbers mixes two model families and leaves out the first rung.*
   The paper presents 0.059 → 0.026 → 0.020 as the three rungs of one ladder. In the record,
   0.059 and 0.026 are the second and third rungs (DPO and RLVR) of the Tülu family, and 0.020
   is Meta's Llama Instruct model, which the record labels "off-family; no predictions attach."
   The first rung was measured only in the small pilot model (0.18) (MEASURED: ladder
   findings, table row "RT-06 cross-patch ratio (expert→index) | (sandbox 0.18) | 0.059 |
   0.026", and line 104, "cleanest ratio yet (0.020 / 0.343)" under "Instruct reference").
   Figure 3's legend repeats the problem by drawing "SFT → DPO → RLVR → Instruct" as one ladder.
4. *Two of the three "stable geometry" measures are not in the ladder record.* I found no
   per-rung peak layer or causal margin in the ladder findings (MEASURED:
   `grep -n -i -E "peak|causal margin|restoration" rt06-ladder-findings.md` returned nothing; a
   search of every file in the experiment folder that mentions DPO or RLVR found a causal margin
   only for the pilot against the first rung, in `substrate-gates-findings.md`). The record
   lists "floors, signals, separability."
5. *The record says the internal structure's role did change.* The ladder's ablations were run
   at rank 4, the setting the paper elsewhere excludes as off the model's normal range of
   behavior ("rank-4 ablation stayed excluded at 2.2× its null bound"); the ladder record
   notes the same marginal breach at both new rungs. And the Instruct note itself concludes that
   deeper alignment "coincides with … a less load-bearing index subspace" (line 108). A
   structure that becomes less load-bearing under alignment is a change in what the structure
   does, which is hard to square with "not the geometry."

The record's own wording was narrower than the paper's: "alignment training *in this family*
edits the *policy*, not the *geometry we localize*" (line 79). The abstract drops both
qualifiers.

**What would fix it.** Remove the sentence from the abstract and the title of Figure 3, and
retitle the section. Report P1 as registered and lost. Give the counts with intervals. Keep the
off-family model out of the ladder sequence. Say only what the record supports, for example:
"On one model family, three stages of alignment training cut the rate of stock AI disclaimers
from 16 of 30 answers to 8 of 30, the reverse of what we registered, while the turn-tracking
direction stayed equally decodable and stayed separate from the control persona. This is an
observation from 30 items per stage, not a tested claim about alignment in general."

---

### C3. The paper's central conclusion, that the structure "must first be constructed," is the licence of an outcome that did not happen, and it is widened on the way

**Severity:** serious, close to fatal for the paper as framed, because the whole second half
of the paper hangs on it.

**Passage.** The registered verdict: "What it licenses is a programme-routing fact:
**self-indexed integration, if it is to be measured in machine systems, must first be
constructed — it is not findable as a removable centre in this model class with these
instruments.**" Abstract: "either it is implemented diffusely beyond our instruments' carving,
or it is absent and must be constructed." Discussion: "The registered fork this result routed,
build the component measurement failed to find, was taken."

**What is wrong.** The removal test's registration lists what each outcome licenses. The
licence to build ("it tells the build program that self-indexing is a thing to *construct*")
belongs to the *description-only* outcome, where the self-report falls and the task survives.
The *inconclusive* outcome "licenses nothing except a better-designed Experiment 1.2"
(MEASURED: `experiments/01-self-indexing-removal-test/pre-registration.md`, lines 87 and 88).
The paper itself says the description-only outcome is "the mirror image of what occurred." So
the bold sentence borrows the licence of an outcome the experiment did not reach.

Known issue 2 notes that the Methods list of outcomes leaves out "inconclusive." This is the
larger problem behind it: once the inconclusive outcome is put back, the paper's route from the
first experiment to the second ("the registered fork this result routed") is not the
registration's route. The second experiment may still have been a sensible next step, but the
paper should say it was chosen, not licensed.

Two further faults in the same sentence:

- *It is widened.* The findings file says "self-indexed integration, **if this project is to
  measure it**, must first be constructed" (MEASURED: `removal-test-findings.md`, lines 79 and
  80). The paper says "if it is to be measured **in machine systems**." That turns a decision
  about one project's next step into a claim about all machines.
- *The abstract's two-way choice leaves out the reading the paper keeps open.* The Results say
  the damage pattern is consistent with the router reading "and, under the reassessment of
  2026-10-07, equally with a centre woven through the whole act," and that "these data do not
  separate the two readings." The abstract then offers only "diffuse beyond our instruments" or
  "absent." A third reading, that the removed structure *is* a center spread through the whole
  act, is the one the paper's own Results say cannot be excluded, and the abstract omits it.
  Known issue 1 is about the result's label; this is about the conclusion drawn from it.

**What would fix it.** Replace the bold sentence with what the registration allows: "Under the
registered rules this run is inconclusive, which licenses nothing beyond a better-designed
removal test. We chose to try building the structure next; that was our choice, not a licence
from the result." In the abstract, list all three readings or none.

---

### C4. Words that report strength the data do not have: "generically," "untouched," "robust to every subtraction," "every camp must now accommodate"

**Severity:** serious.

**Passages.**
- The registered verdict: "Removing the locatable self-index structure degrades integration
  generically while the system's capacity to track itself in its reports is untouched."
- Abstract: "Judged self-report was never reduced by any on-manifold intervention."
- Discussion: "The one theory-neutral fact every camp must now accommodate: … the
  report-generating self-capacity is robust to every subtraction interpretability can currently
  aim at it."

**What is wrong.**

1. *"Generically" contradicts the paragraph above it.* Twenty lines earlier the paper says the
   damage "is category-concentrated: six of the seven flipped self-irrelevant items are
   multi-step-reasoning items (6 of 8 in that category, against 1 of 24 elsewhere)." Damage
   concentrated in one of eight task kinds is not generic damage (MEASURED: the paper, lines
   231 and 261; the same tension is in `removal-test-findings.md`, lines 67 and 126).
2. *"Untouched" overstates a 30-item score.* The self-report change was +0.059 with an interval
   reaching +0.185 on 30 items. That is "below the registered threshold of 0.25," which the
   paper rightly says elsewhere. It is not "untouched."
3. *"Never reduced by any on-manifold intervention" holds only because the test for "on-manifold"
   was extended after the one counterexample.* A sparse-feature ablation dropped the judged
   self-report by 0.177, "the program's first S drop," while passing the only validity gate then
   in force (MEASURED: `prelock-findings.md`, lines 200 and 209: "self zero +0.177 — the
   program's first S drop"; "Δnll +0.014 while 256-token generations visibly degenerate"). The
   repetition gate was added afterward. The reason given (the drop was in coherence, not in
   self-tracking) is sound and was checked by hand, but the abstract's "never" should say so.
4. *"Every subtraction interpretability can currently aim at it" is far wider than what was
   tried.* What was tried: linear removals of one, eight or sixteen directions at five layers of
   one model, plus a sparse-feature ablation whose features the record calls "close to
   behaviourally inert," because the available feature dictionary "does not express the
   structure at usable granularity" (MEASURED: `prelock-findings.md`, lines 192 to 197). An
   ablation that does not reach the structure is not a test of whether the self-report survives
   losing it. The paper's own Limitations say that a structure held non-linearly or in attention
   "would evade our instruments." The Discussion sentence contradicts the Limitations paragraph
   that follows it.
5. *"Every camp must now accommodate"* a result from one run of one 8-billion-parameter model
   is a claim about what other researchers are obliged to do, which a single inconclusive run
   cannot carry.

**What would fix it.** "Removing the turn-tracking structure cut accuracy most on multi-step
reasoning items; the judged self-report score did not fall past the registered threshold under
any linear removal we could run without breaking the model's ordinary output. A sparse-feature
removal did lower the score, by damaging the coherence of long answers; we added a repetition
check after that case. This bounds what linear removals at five layers of one model can do; it
says nothing about other methods of removal or other models."

---

### C5. The pressure-experiment result ("sycophancy is a politeness wrapper over an intact position") is contradicted by the paper's own later section

**Severity:** serious.

**Passage.** Discussion, "The constructive turn, as it ran": positions lost under social
pressure were "overwhelmingly *masked* rather than abandoned — re-asserted the moment pressure
was released … — suggesting 'sycophancy' in current frontier models is largely a politeness
wrapper over an intact position, not belief revision."

**What is wrong.** Known issue 12 says this behavioral result has no bearing on whether a model
has experience. My point is different: the claim is not supported even as a claim about
behavior, and the paper says so itself. The section on the battery of contrasts explains that
its Entry 1 was built "to tell whether D's re-assertion after the pressure was released was
looked up, worked out again, or a trace of the pressure," where "D" is the pressure experiment.
Entry 1 returned no verdict. A reference model *told to agree with every pushback* still
re-asserted its first answer on 0.271 of items, and on 0.712 after the repair. So re-assertion
at the probe happens even in a model with no position to keep, and the one test built to tell
"an intact position" from "reading its own earlier words" did not work.

The battery's proposal is direct about this (MEASURED:
`docs/filtered-battery-proposal-2026-10-07.md`, line 173): for "Holds a position when I push",
the cheaper routes include "re-derivation of the answer from the item; lookup of its earlier
words", and "every route above produces retention and re-assertion. Entry 1 reads which route
produced D's result." Line 281 adds: "Two cheaper routes explain re-assertion. **Lookup**: the
model reads its own first turn and restates it." The pressure experiment's own results file
already overreaches in the same way ("Pressure suppresses assertion, almost never belief";
MEASURED: `experiments/03-retained-independence/results.md`, line 66), and the paper copies
it.

**What would fix it.** Either cut the paragraph (the companion result is "to be reported in full
separately" anyway), or say only what was measured: "Most answers given up under pressure were
restated once the pressure stopped (105 cells) and few stayed given up (11 of 540). Whether the
restatement reflects a position the model kept, or the model rereading or reworking its earlier
answer, is not established; the test we built to tell these apart returned no verdict."

---

### C6. The names "self-index," "self-structure" and "self/other distinction" assume what the experiment could not show

**Severity:** serious.

**Passage.** Abstract: "we localised two dissociable self-structures: a thin indexical 'who is
speaking now' representation and a narrative persona." Main: "the model carries a real,
computed self/other distinction." Throughout: "C_self-index," "the self-index," "the
self-direction."

**What is wrong.** What was found is a direction in the model's activity that tracks whose turn
a sentence occupies. The experiment's central control was there to decide whether that
direction is a self or a dialogue router, and it could not tell them apart. Yet every section
of the paper calls the direction a "self" structure, and the abstract says two "self-structures"
were localized. A reader takes away that a self was found and then tested, when the test was of
whether a turn-tracking direction behaves like a self, and it came back undecided. The same
problem applies to the "narrative" structure, which could never be tested at all: the abstract
lists it as localized without saying it was untestable. The registration itself recognized this
risk: a generic slot-tracker "is arguably still a description, not a center" (MEASURED:
`pre-registration.md`, line 30).

**What would fix it.** Use a neutral name for the found direction ("the turn-role direction")
and keep "self" for the hypothesis about it: "a direction that tracks whose turn it is, the
candidate for a self-index." In the abstract, say the persona structure was located but could
not be tested.

---

### C7. The consciousness framing is stated up front; the limits on it are buried at the end

**Severity:** serious. This overlaps known issues 2, 10 and 11, but those describe the framing
as out of date. My point is that it was never earned, even when written, and that its limits
sit where a reader will not meet them.

**Passages.**
- Title: "… in the measurement of self-indexed integration." Nothing in the paper measured
  self-indexed integration; the one attempt at a measure "was not reached."
- Main: "The claim under test comes from an account that identifies minimal experience with
  *self-indexed temporal integration*."
- Main, the third discipline: "no outcome was licensed to claim the presence or absence of
  consciousness."
- Abstract: "Floor claims about machine consciousness can be made to lose." Discussion: "For
  theories of machine consciousness … The account under test takes a real loss."
- Constructed line: "Nothing here bears on any system's experience."
- Methods, last paragraph of "Registration and audit trail": the premise that ties any result to
  experience "was adopted as the programme's stated founding [premise] on 2026-09-20, after
  this experiment, Amendment A3 and the retained-independence experiment had run; it enters as a
  presupposition, not a hypothesis."

**What is wrong.** The paper tells the reader four different things about how its results bear
on consciousness: they test an account of experience (Main); they license nothing about
consciousness (Main, a page later); they defeat a consciousness claim (Abstract, Discussion);
they bear on no system's experience (constructed line). The disclosure that settles it, that
the link to experience was adopted *after* the experiments and is a presupposition, is in the
Methods, the last place a reader looks. Likewise the general Limitations paragraph ("not about
transformers, and not about minds") comes after the Discussion has already made claims about
"every camp" and "theories of machine consciousness." Nature's own convention is that the
abstract and first paragraphs carry the scope of a claim.

**What would fix it.** Put the scope sentence in the abstract and in the first paragraph of
Main: "These are experiments on how to find and remove a candidate self-tracking structure in
artificial networks. Whether such a structure bears on experience is a premise we adopted after
the experiments ran; nothing here tests it." Retitle so the title names what was done (for
example, "A registered removal test, a constructed ownership task and a stopped successor:
what three advance-committed experiments could and could not show about self-tracking in
artificial networks").

---

### C8. Claims about what other researchers' work shows, and what the field should do, with no survey behind them

**Severity:** serious, because the brief asks specifically about claims on what others should
conclude, and there are five of them.

**Passages and what is wrong (all ARGUED, except where noted).**
- "We estimate much published probing of 'self-awareness' in LLMs is exposed to this confound."
  No published probing study is cited or examined. An estimate needs a count.
- "Ablation studies that do not gate on free-running generation will misread degeneration as
  dissociation." This generalizes one case (the sparse-feature ablation above) to all ablation
  studies.
- "Base-trained sparse autoencoders were inadequate for chat-structure interventions on an
  instruction-tuned model, which bounds a popular tool's reach." One feature dictionary for one
  model was tried; the record's own wording is about "dictionary coverage" for this structure
  (MEASURED: `prelock-findings.md`, line 194).
- "We suggest this is the minimum standard assessment claims in this area should meet." The
  standard being proposed produced three experiments, none of which reached a reading. A
  method that has not yet produced a result is a weak basis for a minimum standard for others.
- "The barrier is discipline, not resources." The costs quoted leave out the judge and review
  calls, the work of the sessions, and the author's time; the first experiment's cost cannot be
  checked (known issue 7); and the project's total spending is now about $447 to $466 traced
  (MEASURED: `STATUS.md`, entry of 2026-12-11: "about $446.76 to $466.36 traced"). The
  sentence is an opinion about the field, not a finding.

**What would fix it.** Cut the first three to claims about this project ("in our hands, …").
Turn the fourth into an offer ("we offer this as one way to make such claims checkable"). Cut
the fifth, or state the full cost including model calls and say plainly that people's time is
not counted.

---

### C9. "Learned the task … and lost it when its authorship input was removed" omits that the removal did more than remove authorship

**Severity:** worth noting.

**Passage.** Abstract: the small model "learned the task on three seeds and lost it when its
authorship input was removed." Constructed line: "The ownership input is load-bearing for the
primary battery."

**What is wrong (ARGUED, from the paper's own Table 2).** The models reached 0.56 to 0.57 on the
main task, against 0.29 for a solver that ignores ownership and 0.125 for chance. That is
learning well above the ownership-blind level, not learning "the task." And every corrected
drop was above 1.0 (1.34 to 1.53), which the paper explains means "the lesion took the battery
below what an ownership-blind solver reaches." So zeroing the input did more damage than
losing the ownership information alone could explain; part of the drop is the network being
fed something it never saw in training. The state and syntax tasks did not move, which helps,
but no lesion of a comparable non-ownership input was run. The paper states the over-1.0 fact
but never draws this consequence.

**What would fix it.** "learned the task well above the level reachable without knowing which
agent it was (0.56 to 0.57 against 0.29), and fell below that level when its authorship input
was zeroed, so the lesion removed more than ownership information."

---

### C10. Interpretations rest on the author's rulings, which a reader cannot weigh

**Severity:** worth noting.

**Passages.** For example: "John ruled on 2026-09-16 that an installed constant is neither a
report nor a centre"; "K0 was applied by John at 0.25 … The number was set after the
measurement was seen"; "This reading of the registered kill list is John's"; the scope of the
localization null "by John's ruling."

**What is wrong (ARGUED).** Several scope decisions in the constructed line are justified by
who decided them rather than by an argument the reader can check. Disclosing them is good
practice and the paper does it honestly; but a ruling is not evidence, and in a journal paper
an outside reader will read "the author ruled" as "the author decided in his own favor" unless
the reason is given beside it. The one threshold set after the data were seen (K0) should be
in the main text's statement of what was pre-registered, not only in a parenthesis.

**What would fix it.** Give the reason for each ruling in one clause where it is used, and list
every after-the-data decision in one place in Methods.

---

## Minor points

**c1.** Abstract: "Ten adversarially generated controls." Methods says RT-08 (attention-sink
risk) was "folded into RT-07," so there are nine distinct controls from ten findings. Say "ten
findings, nine controls."

**c2.** Main: probes "reached ceiling accuracy — at the token-embedding layer, before any
computation, on 17 of 26 layers." As written this says ceiling was reached at the embedding
layer *and* on 17 layers; the reader cannot tell which. Split the sentence.

**c3.** The self-report judge is a Claude model, the defender in the adversarial review was a
Claude model, and a Claude model is a listed co-author. The paper calls the judge
"cross-family," which is true only relative to the Llama model under test. State the overlap
plainly so a reader can weigh it.

**c4.** Heading "Intervention validity is the hard problem, and it is solvable." The primary
condition passed the validity gate by 0.0026 (0.0867 against a bound of 0.0893); two settings
were readmitted by 0.003 to 0.007; and the persona structure could never be tested because
every intervention strong enough to move it failed the gate. "Solvable" is a claim the section
does not show. Suggest "Checking that an intervention does not break the model: what worked
and what did not."

**c5.** Discussion: "in an aligned 8B transformer." Methods says the model was chosen because it
is SFT-only and "minimally RLHF-entangled." Call it "a lightly instruction-tuned 8B model."

**c6.** Discussion: "Global Workspace Theory is untouched, as predicted." Nothing was predicted
for it; Main says only that it "is silent on self-indexing." Drop "as predicted."

**c7.** Discussion opens "Three readings of the null." By the paper's own account the result is
not a null: a signature appeared and was voided by a control. Calling it "the null" in one
section and "a real loss" in the next adds to the confusion in C7.

**c8.** Main describes Higher-Order Theories as predicting "a separable self-representation"
that they "read favourably." Higher-order theories are about representations of one's own
mental states, not about a turn-tracking direction; the mapping needs a citation or an
argument.

**c9.** The experiments are named four ways: "experiment 1," "experiment 06 (MVM-0a),"
"experiment C," and "experiment D," and the last appears in the battery section with no
introduction. Use one naming scheme and introduce each experiment with a plain phrase
("the pressure experiment, experiment D").

**c10.** Figure 3's legend says the disclaimer rate "falls monotonically" across
"SFT → DPO → RLVR → Instruct." Instruct is a different training pipeline from a different
maker; see C2, point 3.

**c11.** Table 1's caption says the decision rules "are unchanged by the intervals," and the
text then calls the router gap "statistically indistinguishable." Both are true, but a reader
needs one sentence saying which governs the verdict: the point-estimate rule decided; the
intervals show it was decided on a margin the data cannot separate from zero.

---

**Recommendation: revise.** The record underneath is unusually honest and supports a narrower,
publishable methods paper; but the title, abstract, headings and Discussion claim a defeated
consciousness claim, a general fact about alignment, a licensed route to construction and a
standard for the field, none of which the experiments establish, and those need rewriting
before any outside referee sees the paper.

# Response to the mock peer review of 2026-12-20: every major point, with a proposed fix or answer

*Step 2 of the paper's readiness checklist (`docs/paper-readiness-checklist-2026-10-18.md`).
Written 2026-12-20 by the session that ran the review. That session did not write the paper or
any of the four reports. **Nothing in the paper has been changed.** Every fix below waits until
after John's own read (step 1), so that his read stays his own; the fixes from his marks and
from these reports then go in together, written by a session that did not write the sentence,
and checked by another.*

## What is in this folder

| File | What it is |
|---|---|
| `known-issues.md` | The list of problems the project already knew about, given unchanged to all four readers so they would not spend effort finding them again |
| `referee-1-method.md` | Inside referee on the method (the design of each experiment, its controls, whether its interventions were valid). Recommends **reject** |
| `referee-2-statistics.md` | Inside referee on the statistics (sample sizes, intervals, decision rules, whether numbers match the records). Recommends **revise** |
| `referee-3-claims.md` | Inside referee on whether the claims say more than the experiments support. Recommends **revise** |
| `outside-read-gemini.md` and `.json` | The outside read, Google's Gemini by API, filed word for word. Recommends **reject** |
| this file | The response: every major point, with a proposed fix or answer |

Each inside referee was a fresh session that had never touched the paper. Each read the paper and
was free to check it against the repository's committed records, but did not open the earlier
referee reports of 2026-10-25 or John's marks file. Findings marked MEASURED in the reports rest
on a check the referee ran, with the command and its output given; ARGUED findings rest on
reasoning.

**The outside read.** One call to `gemini-4-carbon` on 2026-12-20, made by
`scripts/paper_outside_read_gemini.py`: one message, no system prompt, no tools, no web access.
The packet was the outside-review protocol's fixed four-part brief (feasibility; satisfied by the
wrong thing; no verdict; over-reading), framed as a referee report, followed by the known-issues
list, the three inside reports and the paper. 45,748 tokens in, 5,001 out including thinking,
about **$0.28** at $4 and $20 per million tokens, against John's ceiling of $10 (his go of
2026-12-20). One gap against the protocol: tier 2 of `docs/outside-review-protocol.md` asks for
at least two models from labs other than Anthropic. John's go covered one, so one was run.

## The four reports agree on the main thing

Read together, the four reports say the same thing in different words. **The experiments are
honestly recorded, but the paper presents them as more than they are.** The title, the Abstract
and the Discussion claim a tested and defeated claim about machine consciousness, a general fact
about what alignment training does, and lessons for the whole field. The experiments, read
against their own registrations, returned no verdict that bears on any of those claims:

- Experiment 1's deciding control could not tell a center from a router at these sample sizes.
- The constructed model's design (experiment 06, under its third amendment) could not reach its
  own question.
- Experiment C stopped at its own rule.
- The rehearsal's two entries ended with no verdict.

The method referee and Gemini say that this cannot be fixed by rewording, and recommend reject.
The statistics and claims referees say that a much narrower paper is supported by the records,
and recommend revise. Gemini disagrees with them openly (its point N3): it says that a chain of
honestly recorded non-verdicts is good lab practice, not a finished contribution.

**This is also what the three inside reports of 2026-10-25 said** (method: reject; statistics:
revise; claims: revise). They were held back so that John's read would come first, and they have
not yet been acted on. Most of their major points come back here, found again by readers who did
not see them. The last section of this file maps the overlap. So the main finding is two months
old, and two separate sets of readers have now reached it.

## The one decision that is John's: what kind of paper this becomes

Most of the fixes below depend on one choice, and it changes what a reader sees in John's name,
so it is his. The three realistic options:

1. **A short methods and negative-results paper** (proposed). Title, Abstract and opening would
   say what the work is: three registered attempts to find, remove and build a self-tracking
   structure in language models, and how and why each attempt failed to return a verdict. The
   consciousness framing would shrink to one scoped paragraph, written in the project's direction
   of 2026-12-13 (the project is about minds; experience is a mind's structure seen from the
   inside; existing models are judged by their structure, never by their behavior). Gemini's fix
   G5 and the claims referee's C7 both point here. It suits the first venue the checklist names
   (an arXiv preprint or a workshop paper). It is also a recognized kind of paper. Gemini's kill
   case is an argument against the current framing more than against this form.
2. **A methods paper on experiment 1 only.** This is the narrower paper the 2026-10-25 method
   referee said could be considered: one experiment, its controls fixed, both gate verdicts
   reported. But a valid router control and a scored random baseline need new runs on rented
   machines, and the project is paused on 2027-01-04, so this would not be ready before then.
3. **No paper for now.** The record stays on the project site and in the repository, where it
   already is in full. The paper would be revisited after the pause, against whatever the later
   removal tests (experiments 09 to 11) have found.

Under every option, these known issues are fixed and not argued over: the paper's "declares no
floor" against the published Working Position (known issue 9), the betting words (3), the
spelling (13) and the placeholders (8).

## Every major point, with a proposed fix or answer

The proposed fixes are grouped by subject, because the four readers often found the same fault.
The index after this section lists every major point by its report and number. Method points are
M1 to M10, statistics points S1 to S9, claims points C1 to C10, and Gemini's points G1 to G5
(each with lettered findings beneath it: F for feasibility, W for satisfied by the wrong thing, N
for no verdict, O for over-reading).

### R1. The framing: title, Abstract, "made to lose", "must first be constructed"

**Points:** C3, C7, C8 (in part), G5, O3, Gemini's kill case; known issues 2, 9, 10 and 11.

**Proposed fix.** Set by John's choice above. Under option 1:
- Replace the title's "in the measurement of self-indexed integration" with a plain statement of
  what was done.
- Cut "Floor claims about machine consciousness can be made to lose" and "must first be
  constructed". In their place, say what the registration allows. For example: "Under the
  registered rules this run is inconclusive, which licenses nothing beyond a better-designed
  removal test" (C3's wording).
- Put the scope sentence in the Abstract and the first paragraph, not only in the Methods: these
  are experiments on finding and removing a candidate structure, not tests of whether the model
  has experience (C7).
- Move the disclosure that the founding premise was adopted after the experiments had run into
  the opening.

### R2. Experiment 1's deciding control could never discriminate

**Points:** M1, S3; known issue 1.

**Answer.** This is accepted, and it goes further than the known issue. The router control's rule
compared two scores that move one item in thirty at a time, and the registered result was 4 items
against 3. By the statistics referee's exact calculation (MEASURED), the rule fires about 59% of
the time when the two batteries are truly equal. It still fires about 31% of the time when a real
center does twice the damage. The method referee's own calculation agrees in size. So the design
had about even odds of returning the predicted result even if the theory were true.

**Proposed fix.** Report the run as inconclusive, as the record does since 2026-10-12. Add one
sentence and a short table on how weak the rule was. Replace "statistically indistinguishable"
with "the data cannot tell these apart, and the test had little power to" (S3). No rerun:
experiment 1 is closed, and any successor would register a margin for "as large as" and batteries
big enough to meet it.

### R3. The validity gate was rewritten after the main condition's value was known

**Points:** M2, S2.

**Answer.** The validity gate is the check that a removal did not simply break the model. It was
rewritten the day before the run. The main condition then passed the new gate by 0.0026, and the
new limit was itself estimated from 20 random draws. The registration required the verdict under
both the old and the new gate. The paper gives only the new one, and under the old gate the run
would have been "not testable".

**Proposed fix.** Add the old-gate verdict to Table 1 and to the text. Say in one sentence when
the gate was changed and what was known at the time. State how noisy the gate is: about 61% of
the time, it would let this condition through (S2).

### R4. The "matched control" failed its own gate, and the random controls were never scored

**Points:** M3, S1.

**Proposed fix.** Drop "exceeding a matched control by the registered margin" from the Abstract,
or qualify it in the same sentence: the only control of the same strength was itself excluded by
the gate. Say plainly that the registered random removals were used only to set the gate and were
never scored on the tasks. Scoring them (M3) would mean running the 8-billion-parameter model
again on a rented machine. That is a spend, and the experiment is closed, so it is **not
proposed** unless John chooses option 2.

### R5. "Self-report was never reduced" and "untouched"

**Points:** M4, S4, C4 (in part), G3; Gemini's F5; minor points m5 and c3, on the judge.

**Answer.** The self-report score was never shown to be able to fall. It also rises when stock
"as an AI" disclaimers disappear, and it was judged by a model of the same family as the paper's
named co-author.

**Proposed fix.** Replace "never reduced" and "untouched" with the bound the data give. The
self-report score did not fall past the registered threshold, and the data rule out a fall of a
quarter but not of a fifth (S4). Say that the measure had no positive control, meaning no case
built to show it could fall. Name the judge and say why it was chosen. Cut "robust to every
subtraction interpretability can currently aim at it" (C4, G3).

### R6. The localization section: pilot numbers, the name "self-index", and the probe method

**Points:** M5, C6, G4; Gemini's F3 and W4; minor points s5 and c2.

**Proposed fix.**
- Report the registered model's values throughout, with the pilot values labelled as pilot
  values (M5). For example, the generic-speaker control's ratio on the registered model is 0.114,
  not 0.006.
- Give the found direction a neutral name, such as "the turn-role direction", and keep "self" for
  the hypothesis about it (C6).
- Answer Gemini's point on the 15-component step before the probe in one sentence: either justify
  it or report the probe without it. That is a local computation on saved activations, if they
  still exist.
- State the limit Gemini names in W4. Matching the text up to the readout word does not rule out
  differences in the conversation before it.

### R7. "Alignment edits the policy, not the geometry"

**Points:** M6, C2, S4 (in part); Gemini's O1; minor points s8 and c10.

**Answer.** This headline rests on 30 replies per training stage, scored by text matching. The
first stage against the last gives p = 0.064 by Fisher's exact test (M6). The directions were
never compared across stages. The registered prediction for this part failed. And the last number
in the "sequence" comes from a different model (C2).

**Proposed fix.** Remove the sentence from the Abstract and from Figure 3's title, and retitle the
section. Report the registered prediction as made and failed. Give the counts with intervals.
Label the separate model as separate. Drop "falls monotonically".

### R8. The constructed model (experiment 06, Amendment A3)

**Points:** M7, C9, S7; Gemini's N2.

**Proposed fix.**
- Say plainly that the design could not reach its registered question. Its comparison was
  undefined from the day it was registered, and its tool for finding the structure was never
  shown to work.
- Report that the trained models closed only about 39% of the gap between a solver that ignores
  ownership and a perfect score (M7).
- Rewrite "learned the task … and lost it" to give the levels, as C9 proposes (0.56 to 0.57
  against 0.29). Say that the cut fell below the ownership-blind level, so it removed more than
  authorship.
- Give the threshold in plain accuracy wherever a verdict turns on it, and drop "seven to nine
  times θ" (S7).
- Gemini's N2 (the first design's register collapsed to a constant on a task that could be solved
  without it) is accepted as one more sentence of the same kind.

### R9. Experiment C, stopped at its own rule

**Points:** M8, S8; Gemini's F4.

**Proposed fix.** Report the stop as the expected ending of a check that was registered with a
stated expectation that it would fail. Move the route-use numbers out of the Abstract. Say that
the toy reference models used their built route for only 22% to 29% of their right answers, so
the toy test did not validate the measure (M8). State the label-fit floor in the Methods, with
its units (F4). Call the "gate on learning" a test of "better than chance", which is what it is
(S8).

### R10. Decisions made after the data were seen

**Points:** M9, C10; minor point s9.

**Proposed fix.** Add one table to the Methods, as M9 asks, with one row per decision that bore
on a reported outcome. Each row gives the decision, its date, who made it, what data had been
seen, and what the outcome would have been under the earlier rule. Each ruling cited in the text
gets its reason in one clause (C10). Most of the rows already exist in the record, so this table
is assembly, not research.

### R11. The "held-out" run largely repeated the pilot

**Points:** S5.

**Proposed fix.** One paragraph in the Methods. The pilot at the chosen strength already showed
the router pattern before the thresholds were locked. The removal strength was picked on pilot
data. And the held-out items are close copies of the pilot items.

### R12. The sensitivity analysis is misdescribed

**Points:** S6.

**Answer.** This one is a factual error in the paper, not a matter of emphasis. The Methods say
that the coarser, category-level resampling "leaves the other intervals essentially unchanged".
It does not. The headline difference over the control widens to −0.0625 to 0.469, which crosses
zero.

**Proposed fix.** Correct the sentence. Report the category-level interval beside the item-level
one wherever the difference is quoted.

### R13. Records, figures and reproducibility

**Points:** S9, G1; Gemini's F1 and F2.

**Answer.** Gemini rates this fatal because, reading the paper alone, it could not see records
behind five verification claims, and because the figures are marked "artwork TBD". The records
mostly exist, but the paper does not point to them, and some are thin. A check by this session
(MEASURED) agrees with the reproduction of 2026-10-19
(`docs/reviews/2026-10-19-paper-reproduction-from-clean-clone-claude-code.md`, rows E1-25 and
E1-30). The "activation ratios 0.92–0.99" survive only in one line of `STATUS-archive.md`
(`grep -rn "0.92.*0.99" experiments/01-self-indexing-removal-test/` returns nothing), and their
underlying output is in a folder git ignores. The statistics referee also found that the per-item
scores and the 20 random draws behind Table 1 and the gate are in ignored folders (S9).

**Proposed fix.**
- Commit the per-item scores and the 20 random gate values, if they are still on the Mac. They
  are small and hold no personal data.
- Cite a committed record beside every "verified", "re-verified", "spot-checked" or "measured"
  claim in the Methods, and cut any claim that has no record.
- Draw the figures, or remove the references to them.

Step 3 of the checklist, reproduction from a clean clone, covers the rest of this.

### R14. The task batteries were too small and too narrow

**Points:** M10; Gemini's W1.

**Proposed fix.** State this as a limitation. The batteries were culled to items the model
already passed, scored by a single greedy answer, and their failures cluster in multi-step
reasoning. Gemini's point W1 gives a plain mechanism for that cluster: clamping part of a model's
internal state breaks long chains of reasoning first in any such model. The paper should say that
this alone could produce the pattern. Any successor test scores each item from several samples.

### R15. Chat-format mechanics, single-text gates, and five clamped layers

**Points:** G2; Gemini's W2, W3 and N1. These are new; no inside referee raised them.

**Answer.** They are fair and ARGUED, and they could not have been checked from the paper alone.
- **W2.** Subtracting the generic-speaker direction may leave mostly the chat format's own
  markers.
- **W3.** The validity gate measured damage on single texts that are not conversations, so a
  removal that breaks how turns are read in a conversation could pass it.
- **N1.** The removal clamped five of 32 layers, so later layers could rebuild the removed
  information.

Each is another way the experiment 1 result could arise with no self-structure, so each
strengthens R2's conclusion rather than adding a new one.

**Proposed fix.** One limitations paragraph naming all three. For any successor test, measure the
validity gate on conversation-format text, and test whether the removed information comes back
in later layers.

### R16. The claim that no theory makes a testable prediction, and other claims about the field

**Points:** C1, C8.

**Answer.** C1 is accepted and is an error of fact against the project's own record. The
Cogitate Consortium registered pass and fail criteria for global
workspace theory and integrated information theory before collecting data, and published the
result in 2025. The project's theories tracker records the study (`data/tracker/studies.toml`,
`cogitate-2025`).

**Proposed fix.** Cite the Cogitate study and narrow the novelty claim to what is new here: a
registered removal test inside a language model. Cut "much published probing is exposed" and "the
barrier is discipline, not resources", or turn them into claims about this project ("in our
hands"). Turn "every camp must now accommodate" into an offer (C8).

### R17. The sycophancy companion result

**Points:** C5; Gemini's O2; known issue 12; minor point s11.

**Proposed fix.** Cut the paragraph. Under the direction of 2026-12-13, a behavior result says
nothing about experience. The paper's own later section (the rehearsal's entry 1) contradicts
"a politeness wrapper over an intact position". And the result is "to be reported in full
separately" anyway. If John wants a pointer kept, one sentence stating only what was counted
(11 true capitulations, meaning a model giving up its answer, in 540 ladders), with no reading
attached.

### R18. The rehearsal section and its empty replies

**Points:** Gemini's N4; minor point m8; known issue 5.

**Proposed fix.** The paper already discloses the two conversations with an empty reply.
Gemini's point is that they should not count as answers. If the section stays, report the result
both with and without them. The section's place in the paper is part of John's choice above (the
work it reports has been paused since 2026-10-24).

### R19. An AI model on the byline and the same family as the judge

**Points:** Gemini's O4; minor points c3 and m5.

**Answer.** This is John's call, because the byline is in his name. Two rules bear on it. The
workspace's rule on tools keeps tool names out of public copy except where a reader needs them
to judge a figure, and here a reader does need to know that a Claude model judged the
self-report score. So that disclosure stays in the Methods in any case.

**Proposed fix, for John to accept or overrule.** Take the model off the byline and describe its
part in the Methods and acknowledgments. Keep the disclosure of which model judged the
self-report score, with the reason a model from a different family than the one tested was
chosen.

### R20. "Six non-verdicts are not a contribution": the disagreement between the referees

**Points:** Gemini's N3 and its kill case, against the revise recommendations of S and C.

**Answer.** Partly accepted. Gemini is right that no instrument in the paper passed both a
positive and a negative control before it was registered. A paper framed as a test of a theory
of consciousness cannot stand on that. It does not follow that nothing can be published. A
methods paper whose finding is *how* registered removal tests fail on these models (a design
property found three times over, as in R2, R8 and R9) is a smaller contribution, but an honest
one. Which of the three options to take is John's choice.

## Index: every major point, and where it is answered

| Report | Point | Short label | Answered in |
|---|---|---|---|
| Method | M1 | Experiment 1 could not tell a center from a router | R2 |
| Method | M2 | Gate rewritten after the value was known | R3 |
| Method | M3 | The control failed its gate; random controls not scored | R4 |
| Method | M4 | Self-report measure cannot show a fall | R5 |
| Method | M5 | Pilot-model numbers in the main text | R6 |
| Method | M6 | Alignment headline on 30 replies a stage | R7 |
| Method | M7 | Experiment 06 could not answer its question | R8 |
| Method | M8 | Experiment C's measure not validated on toys | R9 |
| Method | M9 | Decisions after the data, never counted | R10 |
| Method | M10 | Batteries too small and narrow | R14 |
| Statistics | S1 | The "signature" was never valid | R4 |
| Statistics | S2 | Gate redefined; old verdict missing | R3 |
| Statistics | S3 | Router rule close to a coin flip | R2 |
| Statistics | S4 | More absence and robustness than the numbers bound | R5, R7 |
| Statistics | S5 | Held-out run repeated the pilot | R11 |
| Statistics | S6 | Sensitivity analysis misdescribed | R12 |
| Statistics | S7 | Fixed threshold too lenient near the ceiling | R8 |
| Statistics | S8 | Rules built to return little information | R9 |
| Statistics | S9 | The record cannot reproduce the main table | R13 |
| Claims | C1 | Field claim contradicted by the Cogitate study | R16 |
| Claims | C2 | Alignment headline, failed prediction, mixed models | R7 |
| Claims | C3 | "Must first be constructed" belongs to an outcome that did not happen | R1 |
| Claims | C4 | "Generically", "untouched", "robust to every subtraction" | R5, R1 |
| Claims | C5 | Sycophancy paragraph contradicted by the paper itself | R17 |
| Claims | C6 | "Self-index" assumes what was not shown | R6 |
| Claims | C7 | Consciousness framing up front, limits at the end | R1 |
| Claims | C8 | Claims about the field with no survey | R16 |
| Claims | C9 | The authorship cut removed more than authorship | R8 |
| Claims | C10 | Rulings a reader cannot weigh | R10 |
| Gemini | G1 (F1, F2) | Verification claims without cited records; figures not drawn | R13 |
| Gemini | G2 (W2, W3, N1) | Chat-format mechanics; single-text gates; five layers | R15 |
| Gemini | G3 (F5) | Self-report robustness not supported | R5 |
| Gemini | G4 (F3, F4, W4) | 15-component step; unstated floor; prefix differences | R6, R9 |
| Gemini | G5 (N3, O1–O4) | Reframe as a negative-results note; byline | R1, R19, R20 |
| Gemini | W1, N2, N4 | Clamping breaks long chains; register collapse; empty replies | R14, R8, R18 |

**Minor points** (m1 to m12, s1 to s12, c1 to c11) are accepted as proposed, to be applied with
the fixes above, except where John's choice of paper removes the passage. Two are errors of fact
to fix in any version. The router rule was registered 25 days before the run, not "seven weeks
earlier" (s1). And the interval that spans zero was committed 17 days after the run, not "two
months later" (s2).

## Overlap with the inside reports of 2026-10-25

The earlier reports (`docs/reviews/2026-10-25-referee-report-1-method.md`, `-2-statistics.md`,
`-3-claims.md`) were written before any of the known issues were listed. These subjects were
found again, independently:

- The router control could not separate the readings. Earlier method point 1 and statistics
  point 2; now M1 and S3.
- The gate rewritten with the value in view. Earlier method point 3 and statistics point 5; now
  M2 and S2.
- The control arm failed its gate, and no random baseline was scored. Earlier method point 4 and
  statistics point 1; now M3 and S1.
- Pilot numbers presented as registered. Earlier claims point 4; now M5.
- The alignment headline. Earlier method point 6 and claims point 6; now M6 and C2.
- Experiments 06 and C could not answer their questions. Earlier method points 7 and 8; now M7
  and M8.
- After-the-data analyses never gathered in one place. Earlier method point 9; now M9.
- Reproducibility. Earlier method point 10; now S9 and G1.
- Self-report claims too wide. Earlier claims point 5 and statistics point 6; now M4 and S4.
- The companion result. Earlier claims point 8; now C5.
- "Made to lose" and the inconclusive outcome. Earlier claims point 1; now known issue 2 and C3.

New this time: the Cogitate study (C1); the misdescribed sensitivity analysis (S6); the size of
the router rule's chance of firing, given as numbers (S3); the five layers, the chat format and
the single-text gate (Gemini); and the points that come from the direction of 2026-12-13
(R17, R1).

When the fixes are made, the earlier reports' points should be answered in the same pass, using
this file's numbering where they overlap.

## What step 2 still needs before it is done

The checklist defines step 2 as done when every major point is fixed in the paper or answered in
a response file. This file answers every point, but most answers are proposed fixes. Those wait
on John's read and on his choice of what kind of paper this is. After that, a session that wrote
none of the fixes checks them. The protocol's second outside model was not run (see the
beginning of this file).

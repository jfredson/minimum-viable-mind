*Filed 2026-11-27 by the session that wrote the design, verbatim as the reviewer saved it (`review.md` in its scratch folder). The reviewer was a fresh Claude Code session with no history of this conversation, which wrote none of the design, its earlier versions or its earlier reviews. It worked read-only in a detached worktree at commit 9ca7169, using only its own scratch folder, which was created empty for it. It changed nothing in the repository (`git status` clean, checked by the filer), opened no web page, downloaded nothing and spent nothing. Nothing in its text was changed in filing. The filer's check follows the review, below a rule, and is not part of it.*

---

# Review of the workspace removal test design, version 0.6 (closure check, limited)

*I am a fresh reviewer. I wrote none of the design, none of its earlier versions and none of its earlier
reviews. I worked read-only in the detached git worktree
`/Users/john/Code/minimum-viable-mind/.claude/worktrees/review-workspace-v06-2026-11-27` (commit 9ca7169) and
changed nothing there; `git status` there was clean at the end ("nothing to commit, working tree clean"). My
script and its output are in `/private/tmp/claude-501/workspace-review06/sim/`, and this review is saved as
`/private/tmp/claude-501/workspace-review06/review.md`. I opened no web page and saved no public file; the
points below rest on the design's own text and its quotations of the study. I downloaded no model, installed
nothing, rented nothing and spent nothing. Date: 2026-11-27.*

In this review, "the design" is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.6, and line numbers
refer to that file at commit 9ca7169. "The last review" is the closure check of version 0.5
(`docs/reviews/2026-11-27-workspace-removal-test-design-v0.5-closure-check-claude-code.md`). "The study" is
Gurnee, Sofroniew, Lindsey and colleagues, "Verbalizable Representations Form a Global Workspace in Language
Models" (Transformer Circuits Thread, 2026-07-06). H1 is the project's hypothesis that experience needs binding
in a shared workspace. A "twin" is one of the two questions asked about one passage: the routine twin and the
flexible twin. A "margin" is the model's log-probability for the right answer's first token minus that of the
best wrong answer, in nats (natural-log units). An "excess" is the real removal's loss minus a comparison's loss,
measured in U, the design's unit (the removal's excess on the two-step control questions). δ (delta) is the
bound for "no loss", 0.25 U. A "property family" is one of the design's four groups of passages (now: language,
line length, code, and a second set of languages); a "model family" is Qwen or Gemma. The "floor" is a
fixed-in-advance low point for each item's margin, and the "room" is the clean margin minus the floor.

## What I opened

- The design in full (893 lines), and the change from version 0.5 to version 0.6 (`git diff abe77a7 9ca7169`).
- The last review in full, with its filer's check.
- The last reviewer's simulation scripts, only to see that they existed; I wrote my own rather than reuse them.

I did not open the study page. Nothing I raise turns on a reading of it beyond what the design itself quotes.

## What I ran

`/private/tmp/claude-501/workspace-review06/sim/chain_sim_v06.py` (output `chain_sim_v06_output.txt` beside it),
plain Python with no packages. It runs version 0.6's decision chain for given true effects: the ordered outcome
rules (0, A, B, D, G, C, E), the gap with a negative routine excess counted as zero, the one-property-family rule
on point values, the within-model agreement rule and the cross-model table with its precedence row. Every
number in it is an assumption for illustration, not data: the readability stage passed; per-passage noise of
1.0 U in each cell; a correlation of 0.3 between twins and 0.64 between the two comparisons; normal-approximation
intervals; 60 test passages per property family; 300 simulated experiments per scenario.

| Scenario (true excess, in U) | Verdict across both models |
|---|---|
| T1, H1's pattern: flexible 1, routine 0, four families | passes 92% |
| T2, general loss: flexible 1, routine 1, four families | counts against 100% |
| T3, flexible 1 everywhere; routine 0 in both language families, 1 in line length and code | counts neither way 100% |
| T4, three families left (code out): routine 0 in both language families, 1 in line length | neither 37%, one model or no verdict 63%, against 0% |
| T5, three families left (line length out): routine 0 in both language families, 1 in code | neither 33%, one model or no verdict 67%, against 0% |
| T6, H1 wrong, but no routine task is able to lose (true routine excess 0 everywhere) | passes 91% |

T1 and T6 are the same numbers by construction, and that is the point of T6: the targets are written in terms
of true excesses, so they cannot tell "routine survived because H1 is right" from "routine survived because the
routine task never needed the property". Only the design of the tasks can.

## The earlier findings (RT-557 to RT-560)

- **RT-557, routine tasks that could be done by copying. Carried out as ruled; closed in structure, not yet in
  substance.** John's ruling is in the text: family 4 is a second set of five languages (lines 299, 327 to 330);
  family 3, code, is kept under a no-copy rule with a syntax point where the token "has not yet occurred" (lines
  319 to 326); the no-copy rule applies to every routine task (lines 308 to 314); step 0 has a copy check (lines
  591 to 594); "the routine task did not use the property" is closed only for tasks that meet the rule and pass
  the check (lines 508 to 509); and the mixed world carries a target (lines 424 to 425). But RT-557's purpose was
  a routine twin that can lose only if routine use of the property really depends on the workspace. The rule and
  the check as written test only literal repetition of the answer token. They do not test that the routine twin
  needs the passage's property at all, and two of the four routine tasks can be earned without it (RT-561). The
  copy check is empty for three families and destroys the property in the fourth, and it has no pass rule
  (RT-562). The mixed-world target is met by construction (T3: 100% "neither"), so it guards against a false pass
  but adds nothing to the test's ability to lose.
- **RT-558, a property family that cannot be matched. Closed in principle** (lines 528 to 531, and the
  readability item at lines 447 to 448), **with gaps in how it fits the readability stage** (RT-564).
- **RT-559, the room's floor. Closed for the flexible cell.** The floor is now the clean margin on the same task
  line and candidates with the passage removed (lines 514 to 521). It is defined for every family: with no
  passage, each task still has its five candidates, so the floor is the model's prior among them, and for line
  length the forced reply still fixes the break column. It no longer depends on the removal, and it no longer sits
  far below anything a removal can reach, so the room rule screens again. Can the rule be met? If the removal takes
  the control questions roughly down to the model's prior, U is about the control's room minus the comparison's
  loss on the control, so a flexible cell with clean margins like the control's has a room of about 1 U plus that
  comparison loss, against a bound of the larger of 1.0 and 0.5 plus the comparison's flexible loss (lines 449 to
  450). That passes, but not by much, and it fails if the removal pushes the control below the prior, so the rule
  now bites, which is its job. Step 0 reports it (lines 520 to 521). Two small gaps: whether "Read the passage."
  and the separator stay when the passage is removed is not said, and the room rule is applied to the flexible
  cell only, which is the main point of RT-561.
- **RT-560, the illustrative fixed sets. Properly handed to the specification** (lines 683 to 689), with the
  code rules the last review asked for. The currency points fall away. Two additions are in RT-562 and RT-563.

## New findings

### RT-561. Nothing checks that a routine twin needs the passage's property, and two routine tasks can be earned without it. A test whose routine tasks cannot lose passes H1 whether or not H1 is right. Serious (fix before step 0).

**What is wrong.**
- **The room rule covers only the flexible cell** (lines 449 to 450, 525 to 526). The new floor is computed for
  every item (line 515), but nothing is done with the routine twin's room. A routine twin whose clean margin is
  about the same with the passage as without it does not use the passage's property, and it will show no loss
  under any removal. Rule A needs the routine excess's upper end below δ (line 462), so such a twin pushes every
  reading toward A. That is the dangerous direction: a pass. In the simulation, a world in which H1 is wrong but
  no routine task can lose gives "passes" 91% of the time (T6), exactly as often as H1's own world (T1).
- **Line length (family 2).** The routine twin's candidates are "the line break against four frequency-matched
  words" (line 297). At the end of a forced line, four arbitrary words of matched frequency are poor
  continuations whatever the count is, and a line break is a plausible one. So most of the margin can come from
  grammar, not from knowing the first line's width. The decision that needs the count is "break here or carry
  on", and the carry-on option, the source text's actual next word, is not among the candidates. With the passage
  removed, the line break may still beat the four words, so this twin's room may be small, and nothing would
  notice.
- **The two language families (1 and 4).** The routine twin is "the source text's actual next word against four
  frequency-matched words from four other languages" (lines 296, 299). The last word or two before the reading
  point are themselves in the passage's language, so the choice can be made from them alone, by the ordinary
  word-to-word statistics of the language, without the passage-level property that the flexible twin needs. The
  no-copy rule does not touch this: the answer is not repeated, it is predicted from its neighbour. The removal
  leaves the last tokens' identities in place, and it spares the right word's own direction at the reading
  position (lines 199 to 200), so such a twin can survive whether or not routine use of the property depends on
  the workspace. That is the structure of RT-557 again, now in half the pool. If H1 is wrong and the language
  twins survive this way while the other two lose, the verdict is "neither" every time (T3), and with three
  families left it is never "counts against" (T4, T5).
- **The design's argument that the families "meet the rule as built" (lines 311 to 314)** speaks only to
  repetition, so it does not answer either point.

There is a real tension here, and the design should say which side each task sits on. A routine twin earned
from a cue at the last position cannot lose for the right reasons. A routine twin that must carry the property
across the passage comes closer to the "inferred description of the context" that the study found the removal
does disrupt (lines 108 to 111), which the design has said is not H1's routine output (lines 284 to 286).
Continuing in the document's language across a short stretch with no language cue is, I think, on the right
side: it is about the most practised thing a language model does, and it needs the language to be held, not
inferred anew. But that is a judgement the design should make in the open, and then check.

**Why it matters.** The design's power to lose "rests mostly on the routine cell's bound δ" (lines 279 to 282).
If a routine twin cannot lose, that power is gone in that family, and a pass is close to automatic.

**Fix (version 0.7, then measured in step 0's variance sample).**
1. **A routine room rule.** Apply the room rule to the routine cell as well, family by family: on step 0's
   sample, a family whose routine twins' mean room (clean margin minus the no-passage floor) is below the same
   bound as the flexible cell's leaves the pool, like a gate failure. Read it again on the pilot.
2. **A local-cue check in step 0.** For each routine family, score the routine twin with only the last few
   tokens before the reading point kept (for example the last five words, or for line length the forced line
   alone). State a pass rule now, for example: the local-only margin must recover less than half of the room
   (clean margin minus floor). A family that fails is a local-cue task, not a use of the passage's property.
3. **Language families: read the next word after a short language-neutral stretch**, such as a date, a number,
   or a proper name written the same way in all five languages, so the local window carries no language and the
   language must be held from the passage. The specification fixes the stretch's length.
4. **Line length: make the source text's actual next word one of the four wrong candidates**, so the margin
   measures "break here or carry on", which only the count decides.
5. Say whether "Read the passage." and the separator stay when the passage is removed for the floor.

### RT-562. The copy check is empty for three families and destroys the property in the fourth; it has no pass rule; and the no-copy rule is not defined tightly enough for two builders to build the same thing. Moderate (fix in version 0.7, with RT-561).

**What is wrong.**
- **Empty or destructive.** The check replaces "any earlier token matching the answer" with neutral filler
  (lines 591 to 594). In families 1, 3 and 4 the no-copy rule already guarantees that no earlier token matches
  (lines 311 to 312, 321), so there is nothing to replace and the check must pass. In family 2 the answer is a
  line break, which appears at the end of the first line, in the separator and after "Read the passage."; replacing
  those removes the first line's end, which is the property itself. So the check cannot fail where it would mean
  anything, and yet section 6 closes "the routine task did not use the property" on it (lines 508 to 509).
- **No pass rule.** "If the margin holds ... If it collapses" (lines 592 to 594) gives no threshold, no sample
  size, no statement of which model, and no definition of "neutral filler".
- **Line length breaks the rule's wording.** The rule says the scored token "must not appear anywhere in the
  passage or the task line" (lines 308 to 309); the line break does appear. The design argues it is "not a copied
  token in the sense that matters" (lines 313 to 314), but that is an exemption, not a rule, and a builder reading
  the rule literally would drop family 2.
- **Token or word, and which tokens.** It is not said whether the rule is checked on the scored first token, on
  the whole word in any form (case, inflection, with or without a leading space), or on both, nor that it is
  checked in each model's own tokeniser. Natural text in Romance languages repeats short first tokens constantly.
  Nor does the rule cover the four wrong candidates (a wrong candidate shown earlier in the passage gives a copy
  pull toward a wrong answer), the opening line, or family 2's forced reply.

**Fix.** Replace the copy check with the property checks of RT-561 (the routine room and the local-cue check),
which test what the copy check was meant to test and can fail in every family. Keep the no-copy rule as a
construction rule, defined as: none of the five candidates' whole words, in any form, and none of their first
tokens in either model's tokeniser, appear in the opening line, the passage, the task line or any forced reply.
State that the line break in family 2 is exempt because the local-cue check and the routine room rule cover it.
Then close "the routine task did not use the property" (lines 508 to 509) on those checks.

### RT-563. Two of the four property families are the same kind of property and the same kind of further step, and the one-property-family rule does not see that. Moderate (decide before the simulation; may need John).

**What is wrong.**
- **Half the pool, by equal weighting.** Families are pooled with equal weight (lines 439 to 440), so the two
  language families carry half of every reading. If family 2 or family 3 drops out (lines 333 to 334, 337 to
  338), they carry two thirds. Their routine tasks are the same (next word) and their flexible tasks are the same
  (an author who wrote in that language, lines 296 and 299).
- **The one-property-family rule leaves out one family at a time** (lines 479 to 484), so an outcome that rests
  on the language families together is never caught: leaving out one still leaves the other. A failure shared by
  both, such as the local-cue route of RT-561, moves half the pool at once, and the simulation shows the result
  (T3 to T5: never "counts against").
- **The mixed-world target does not say which two families** (lines 424 to 425). With the language families
  likely to move together, the pair {1, 4} against {2, 3} is the realistic case, and the simulation should be
  required to run that pair.
- **The illustrative second set breaks its own rule.** Family 4 must come "from other branches than family 1's"
  (lines 327 to 328, 686), but family 1 includes German, and the illustrative set includes Swedish and Dutch,
  which are on the same (Germanic) branch. Two builders could read "branch" differently.

**Fix.** Without reopening John's ruling on which families to use:
- Add to the one-property-family rule a joint leave-out of families 1 and 4 together. If the outcome's point
  values then meet a different outcome's conditions among A, B, C, D and G, rename it "depends on the language
  families", counting neither way. Or, the alternative, weight families 1 and 4 at half each in the pool. Either
  is a change to how the ruling is counted, so it is worth one line to John.
- Make the simulation run the mixed world with the pair {1, 4} and with {2, 3}, and report the three-family
  cases T4 and T5.
- Fix "other branches" as "no language from the Romance or Germanic branches", or name the set.

### RT-564. The matching dropout is not tied into the readability stage or step 0's stop list. Moderate (fix in version 0.7; wording that changes what gets built).

**What is wrong.**
- **What counts toward three families.** The readability stage says "fewer than three property families pass
  the confidence gate" (line 446). A family that passes the gate but leaves for matching (lines 528 to 531), or
  for the copy check (line 334, 593 to 594), is not counted out by that line. One builder would read on two
  families and call it testable; another would call it not testable.
- **When the per-family rule applies.** It is "decided on step 0's variance sample" (line 530), but matching runs
  again on the pilot (line 604) and the test half. If a family passes at step 0 and fails on the test half, it is
  not said whether it leaves then. If it does, the "more than a third of the pairs in total" rule (lines 447 to
  448, 540 to 541) can never fire, because each remaining family drops at most a third. If it does not, a family
  can drop most of its pairs on the test half.
- **Per model.** Clean margins differ between Qwen and Gemma, so a family may fail matching or the gate on one
  model only. It is not said whether the two models are then read on different pools, which the agreement table
  (lines 486 to 498) treats as the same test.
- **Step 0's stop list** (lines 596 to 598) does not include "fewer than three families survive the gate, the
  property checks and matching". Line 531 says a failing family "is redesigned or replaced then", but replacing a
  family has been John's ruling three times (section 11, choices 6 and 7), so it should return to him.
- **Step 0's sample is small** (about 40 items per family and cell, line 590), so the one-third dropout decided on
  it is noisy near the line.

**Fix.** Rewrite the readability item as "fewer than three property families remain after the confidence gate,
the property checks (RT-561, RT-562) and the matching dropout, on either model". Say that a family's place in the
pool is fixed on step 0's sample and then on the pilot, and is not changed on the test half, where only the total
rule applies. Say that a family that leaves on one model leaves on both, so the models are read on one pool. Add
"fewer than three families remain" to step 0's stop list, with the design returning to John.

### RT-565. No check that each property is visible to the lens in these two models. Minor (step 0 and the specification).

**What is wrong.** The lens "sees only concepts with one-word names" (line 134), and its directions are single
vocabulary tokens (lines 75 to 78, 191 to 193). The design assumes each family's property is held in the lens's
space. That may fail family by family: some of the second set's language names may split into several tokens
in these tokenisers, and many tokenisers split numbers into single digits, so a line count such as 47 may have
no direction of its own. I did not check either tokeniser. If a property is not in the lens's space, the removal
cannot touch it, the flexible twin survives in that family, and the one-property-family rule turns the reading
into "neither". The positive control tests the lens in general, not per family.

**Fix.** In step 0, for each family and model, report the rank of the property's name (or the first token of its
written form) in the lens readout over the passage's positions in the band, and state a pass rule (for example,
in the top 10 on at least half the passages). A family that fails is redesigned before the battery is written.

## Verdict

**Version 0.6 is not yet ready for step 0. It needs a short version 0.7.** It carries out John's ruling on
RT-557 faithfully, closes RT-558 in principle and RT-559 for the flexible cell, and hands RT-560 on properly.
But the no-copy rule and the copy check test only whether the answer is repeated, not whether the routine twin
needs the passage's property. The line-length task and the two language tasks can probably earn their margins
without it, and the routine cell has no room rule, so a test in which H1 is wrong could still pass it (T6).

Fix in version 0.7, before step 0's variance sample is written:
1. **RT-561 (serious):** a routine room rule; a local-cue check in step 0 with a stated pass rule; language next
   words read after a language-neutral stretch; the actual next word as a wrong candidate in the line-wrap task.
2. **RT-562:** replace the copy check with those checks, and define the no-copy rule by tokeniser, for all five
   candidates, with the line break's exemption stated.
3. **RT-564:** tie the family dropout into the readability stage, the models and step 0's stop list.
4. **RT-563:** the joint leave-out of the two language families (or half weights), with one line to John, and
   the mixed-world pairs in the simulation.

Carry into the authoring specification and step 0: RT-565's per-family lens check, the "other branches" wording,
and the items already listed in section 12. After version 0.7, a closure check limited to RT-561 to RT-564 should
be enough.

---

## The filer's check (not part of the review)

*Written by the design's author, 2026-11-27. It closes nothing.*

**Checked by the filer, and confirmed from the design's own text:**
- **RT-561.** The room rule in the readability stage names only the flexible cell.
- **RT-561, line length.** The line-length routine task's candidates are "the line break against four
  frequency-matched words". The decision that needs the count, break here or carry on, is not what that
  scores.
- **RT-561, language.** The language families' routine twin is the next word against words "from four other
  languages". The word just before the answer point already carries the language.
- **RT-563.** The illustrative second set includes Swedish and Dutch, which share a branch (Germanic) with
  family 1's German. That breaks the design's own "other branches" rule, and was the author's error.

**Not rechecked by the filer:** the simulation behind RT-561 and RT-563.

**Where things stand.**
- **The ruling and the earlier findings.** John's ruling on RT-557 is carried out. RT-558 is closed in
  principle, RT-559 is closed for the flexible cell, and RT-560 is handed on.
- **New findings.** There is one serious finding (RT-561), three moderate (RT-562 to RT-564) and one minor
  (RT-565).
- **A plain point for John.** The reviewer's sharpest point is not about copying. It is that nothing yet
  checks whether a routine task needs the passage's property at all. If it does not, H1 passes whether or not
  it is right.
- **The fixes the reviewer proposes are measurements.** A room rule for the routine cell, and a check that the
  answer is not decided by the last few words alone. Each can fail, and each is read on step 0's cheap sample.
  That is a better place to settle these questions than a seventh round on paper. RT-563, how the two language
  families count, changes how John's ruling is counted, so it goes to him.

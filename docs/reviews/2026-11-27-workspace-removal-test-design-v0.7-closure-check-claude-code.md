*Filed 2026-11-27 by the session that wrote the design, verbatim as the reviewer saved it (`review.md` in its scratch folder). The reviewer was a fresh Claude Code session with no history of this conversation, which wrote none of the design, its earlier versions or its earlier reviews. It worked read-only in a detached worktree at commit ba4f092, using only its own scratch folder, which was created empty for it. It changed nothing in the repository (`git status` clean, checked by the filer), opened no web page, downloaded nothing and spent nothing. Nothing in its text was changed in filing. The filer's check follows the review, below a rule, and is not part of it.*

---

# Review of the workspace removal test design, version 0.7 (short closure check)

*I am a fresh reviewer. I wrote none of the design, none of its earlier versions and none of its earlier
reviews. I worked read-only in the detached git worktree
`/Users/john/Code/minimum-viable-mind/.claude/worktrees/review-workspace-v07-2026-11-27` (commit ba4f092) and
changed nothing there; `git status` there was clean at the end ("nothing to commit, working tree clean"). The
only file I saved is this review, at `/private/tmp/claude-501/workspace-review07/review.md`. I opened no web
page, downloaded no model, installed nothing, rented nothing and spent nothing. Date: 2026-11-27.*

In this review, "the design" is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.7, and line
numbers refer to that file at commit ba4f092. "The last review" is the closure check of version 0.6
(`docs/reviews/2026-11-27-workspace-removal-test-design-v0.6-closure-check-claude-code.md`). H1 is the
project's hypothesis that experience needs binding in a shared workspace. A "twin" is one of the two questions
asked about one passage: the routine twin and the flexible twin. A "margin" is the model's log-probability for
the right answer's first token minus that of the best wrong answer. An "excess" is the real removal's loss
minus a comparison's loss, in U, the design's unit (the removal's excess on the two-step control questions).
δ (delta) is the bound for "no loss", 0.25 U. The "floor" is an item's clean margin with the passage removed,
and the "room" is the clean margin minus the floor. "Step 0" is the first cheap rented run.

The bar I applied, as asked: I report only problems that could let the experiment pass or fail for the wrong
reason, or that two builders would build differently, and that step 0's measured checks or the authoring
specification do not already cover.

## What I opened

- The design in full (964 lines), and the change from version 0.6 to version 0.7 (`git diff 9ca7169 ba4f092`
  on the design: about 160 changed lines, all accounted for by the change log at lines 771 to 791).
- The last review in full, with its filer's check.

I did not open the study page or any tokeniser. Nothing below turns on either beyond what the design itself
states.

## What I ran

Nothing. The points below are about how the rules are worded and how they fit together, and they need no
simulation.

## The earlier findings (RT-561 to RT-565)

- **RT-561, routine twins that need no property. Partly closed.** All five parts of the last review's fix are
  in the text:
  - the routine room rule (lines 329 to 333, 557 to 559);
  - the local-cue check with a pass rule (lines 334 to 336);
  - the language families' next word read after a stretch that carries no language (lines 303, 306, 310 to 313);
  - the source text's actual next word as a wrong candidate in the line-wrap task (lines 304, 317 to 319);
  - the floor keeping the opening line, separator and task line (lines 547 to 548).

  The language and line-length changes close the two concrete worries. But the two new checks, as worded,
  do not yet do their job. The local-cue check's window is measured back from "the answer point", which comes
  after the task line, so read literally it cannot fail in any family. The routine room rule borrows a bound
  built from the wrong cell's comparison loss. These are RT-566 and RT-567 below. Both are one-sentence
  corrections.
- **RT-562, the copy check and the no-copy rule. Closed.** The copy check is gone (line 326). The no-copy rule
  is now a rule for building items, covering all five candidates, the whole word in any form and the first
  token in either model's tokeniser, across the opening line, passage, task line and any forced reply (lines
  320 to 323). The line break's exemption is stated, with its reason (lines 324 to 325). "The routine task did
  not use the property" is closed only on the two property checks (lines 539 to 540). One sentence is now
  untrue: "both can fail in every family" (lines 327 to 328) does not hold for the local-cue check in line
  length (RT-566).
- **RT-563, the two language families. Closed.** By John's choice 8, both are also left out together
  (lines 512 to 515), with equal weights kept. The mixed-world target is run both ways, with the three-family
  cases reported (lines 449 to 452). The second set now excludes the Romance and Germanic branches (lines 351
  to 354), and the illustrative set (Polish, Finnish, Hungarian, Greek, Turkish) meets that. One gap is
  carried below: the cross-model table (lines 519 to 529) has no row for the new "depends on the language
  families" outcome.
- **RT-564, the family dropout. Closed.** The readability stage now counts families after the gate, the two
  property checks, the per-family lens check and matching, on either model (lines 473 to 474). A family's
  place is decided on step 0 and the pilot and fixed on the test half, where only the total rule applies
  (lines 564 to 565, 475). The two models are read on the same families (lines 566 to 567). Step 0's stop list
  returns to John if fewer than three families remain (lines 638 to 639), and replacing a family is his call
  (lines 568 to 569).
- **RT-565, a lens check per family. Closed in substance.** There is a check for each family and model, with
  a pass rule: the property's name in the top 10 of the lens readout on at least half the passages (lines
  632 to 635). Top 10 is the right number, because the removal takes the ten most active directions (line
  218). Three definitions are left for the specification (listed in the verdict); none of them can turn a
  failed test into a pass.

## New findings

### RT-566. The local-cue check is measured back from the answer point, which comes after the task line, so as written it cannot fail; and in line length it is the floor itself. Moderate (one sentence, before step 0's code is written).

**What is wrong.**
- **Where the five words are taken from.** The check scores the routine twin "with only the last five words
  before the answer point kept" (lines 334 to 335). In every routine family the answer is read at the first
  reply position, after the task line (lines 308 to 309, 344 to 345). So the last five words before the answer
  point are the end of the English task line ("...passage with its next word.") and the chat template's own
  tokens, not the end of the passage. Read literally, the check keeps none of the passage. Its margin is then
  about the floor, it recovers about none of the room, and every family passes. That is the same fault the last
  review found in the copy check (RT-562): a check that cannot fail where failing would mean anything.
- **Line length.** There the check keeps "only the forced line" (line 335). But the floor already keeps the
  opening line, the separator, the task line and the forced reply, and drops only the passage (lines 547 to
  548). So the local-cue condition and the floor are the same prompt, the recovered share is zero by
  construction, and family 2 always passes. For line length the routine room rule does the work instead,
  because with the passage gone the model has no width and the forced line is all it has. That is acceptable,
  but the design should say so, and lines 327 to 328 ("both can fail in every family") should be corrected.
- **Code has no "words".** For family 3, the window needs to be counted in something defined, such as tokens
  of one model or whitespace-separated pieces.

**Why it matters.** The local-cue check is what closes "the routine task did not use the property" for the
families where a cue at the end of the passage could decide the answer (lines 539 to 540). As written it
closes that worry for free. A builder who reads it literally builds an empty check; a builder who reads it
as intended builds a real one. The two would disagree most in code, where the last few tokens of a snippet
usually give away the language, so one builder keeps family 3 and the other drops it.

**Fix.** One sentence: "The local-cue prompt keeps the opening line, the separator, the task line and any
forced reply unchanged, and replaces the passage with only its last five whitespace-separated words." Then
add: "In family 2 this prompt is the floor's prompt, so the local-cue check is not run there, and the routine
room rule carries that family." With the window defined this way, the specification's choice of the language
stretch's length (line 736) and the check meet properly. If the stretch is five words or longer, the window is
the stretch alone, and the check tests that the stretch really carries no language. A proper name such as a
typically Polish surname is written the same way everywhere but still points to one language. If the stretch
is shorter, words in the passage's language enter the window and the check will likely fail, which is the
right outcome. Say also whether the recovered share is the ratio of the family's mean margins or the mean of
per-item ratios. I suggest the ratio of means, because a per-item ratio is unstable when an item's room is
near zero.

### RT-567. The routine room rule uses the flexible cell's bound, which is built from the comparison's loss on the flexible cell, not on the routine cell. Moderate (one sentence, before step 0's code is written).

**What is wrong.** The routine room rule asks each family's routine twins for a mean room "at least as large
as the flexible cell's bound in the readability stage" (lines 331 to 333). That bound is "the larger of 1.0 and
0.5 plus that comparison's own pilot loss on the flexible cell" (lines 476 to 477). The bound exists because a
cell's excess is roughly at most its room minus the comparison's loss on that same cell. For the routine cell,
the loss that eats into the room is the comparison's loss on the routine twins. That loss can be the larger of
the two. Comparison 1 is matched to the removal's damage to next-word prediction on neutral prose (lines 390
to 391), and the routine twins are next-word tasks.

**Why it matters.** This is the direction that passes H1 by default. Suppose Comparison 1 costs a family's
routine twins most of their room. Then the routine excess cannot rise above δ even if the removal does hurt
routine use, and rule A's condition "the routine excess interval's upper end is below δ" (line 489) is met
by a ceiling, not by evidence. This is the worry RT-561 was raised for, which the routine room rule was
meant to close.

Two smaller gaps sit in the same sentence:
- There are two comparisons, so there are two bounds and two U's, and the rule does not say the routine room
  must meet both.
- In step 0 there is no pilot yet (U is fixed on the pilot, line 422), so the step-0 reading needs step 0's own
  provisional U and comparison losses.

Two builders would compute this rule differently.

**Fix.** Replace lines 331 to 333's bound with: "at least the larger of 1.0 and 0.5 plus that comparison's own
loss on that family's routine twins, in that comparison's U, for both comparisons; in step 0, using step 0's
estimates of U and of the losses; on the pilot, the pilot's." Step 0's variance sample already runs the
removal and both comparisons on the routine twins, so this costs nothing extra.

### Checked and not raised

- **The pass rules are coherent and can fail.** Once RT-566 and RT-567 are fixed:
  - The room rule and the local-cue rule each have a threshold, a sample (step 0, then the pilot), a scope (per
    family, per model, a failure on either model removing the family from both) and a consequence (the family
    leaves the pool).
  - "Recovers half the room or more fails" fits the room rule: with a room of at least 1 U, a family that
    passes keeps more than 0.5 U that the local cue does not explain, which is above δ.
  - The lens check's top 10 matches the removal's ten directions.
- **A family can fail without making the test unreadable.**
  - With three families left, the test still reads (lines 473 to 474). If those three are {1, 2, 4} or
    {1, 3, 4}, the joint language leave-out reads on a single family's point values. That is strict but
    defined, and the power simulation, which must include it, sets the counts.
  - The live risk is practical. Line length may fail the confidence gate, because a 4-billion model may not
    count characters (lines 362 to 363). Code may fail the corrected local-cue check, because code syntax is
    local by nature.
  - If both fail, only the two language families remain. The design then returns to John at step 0, before
    the larger runs are paid for (lines 638 to 639). That is a correct stop, not a wrong verdict, so it does
    not need a paper fix now. It is worth naming to John as the most likely way step 0 ends early.
- **The no-copy rule's feasibility in the language families.** The right answer is the source text's actual
  next word after a neutral stretch. Neither its whole word nor its first token may appear anywhere in the
  passage, in either tokeniser. In ordinary Romance-language text that rules out most function words, so
  builders will pick reading points before rarer words. That narrows the items but does not bias the
  verdict. It shows up when the specification's items are written, so it is left there.

## Verdict

**Ready for the authoring specification and step 0, once two one-sentence corrections are made.** Neither
needs another review round on paper. They can go into a version 0.7.1 note or into the specification's step-0
section, as long as they are in writing before step 0's code is written and the specification's review is
told to check them:

1. **RT-566:** the local-cue prompt keeps the opening line, separator, task line and forced reply, and replaces
   the passage with its last five words; the check is not run in family 2, where the routine room rule
   carries it; correct "both can fail in every family"; state the ratio as the ratio of mean margins.
2. **RT-567:** the routine room bound uses the comparison's loss on that family's routine twins, for both
   comparisons, with step 0's own provisional U and losses at step 0.

RT-562 to RT-565 are closed. RT-561 closes when these two are made.

Carry into the authoring specification and step 0 (none of these can make the test pass or fail for the wrong
reason):
- **The per-family lens check (lines 632 to 635):** how ranks are pooled over the passage's positions and the
  band's layers (any position, the last position, or a majority). Taking the best rank over every position
  and layer would let common tokens pass by chance. Also which written form counts for line length (the
  digits, of which these tokenisers may keep only the first, or the number word). And a rule against
  first-token fallbacks that are common tokens on their own, such as "C" for C# or "Java" for JavaScript.
- **Step 0's stop list (line 638):** "the lens check" there should read "the lens-quality check (section 5)",
  so that one family failing the per-family lens check removes that family (line 635) rather than stopping
  step 0.
- **The cross-model table (lines 519 to 529):** add "depends on the language families" to the last row,
  beside "depends on one property family", and say which of the two renamings is applied first when both
  would apply.
- **The floor for family 2:** say that the forced reply stays when the passage is removed (lines 547 to 548
  name only the opening line, separator and task line).
- The items already listed in section 12, including the language-neutral stretch's form and length, which
  should be at least the local-cue window's five words.

---

## The filer's check (not part of the review)

*Written by the design's author, 2026-11-27. It closes nothing.*

**Checked by the filer against the design's text at ba4f092, and confirmed:**
- **RT-566.** The local-cue check keeps "the last five words before the answer point". The answer point comes
  after the task line, so the check as worded keeps none of the passage. In line length, "only the forced line
  kept" is the floor's own prompt.
- **RT-567.** The routine room rule borrows "the flexible cell's bound", and that bound is built from the
  comparison's loss on the flexible cell.

Both were the author's wording errors.

**Where things stand.**
- **The verdict.** The reviewer finds version 0.7 ready for the authoring specification and step 0, once two
  one-sentence corrections are made, with no further round on paper.
- **The corrections.** They are made in version 0.7.1, in the commit after this filing, together with three of
  the points the reviewer listed to carry forward:
  - the cross-model table's row;
  - the stop-list wording;
  - the forced reply kept in family 2's floor.
- **The rest.** The other points are carried into the authoring specification.
- **The likeliest early stop, which the reviewer named for John.** Line length may fail the confidence gate,
  and code may fail the local-cue check. If both fail, only the two language groups remain, and the design
  comes back to John at step 0, before the larger runs are paid for.

# Check of the whole-answer scoring proposal, version 1 (2026-12-11)

*An independent read by a separate reviewing agent, given the proposal, the design (version 0.7.1, sections 4 to
6) and the item authoring specification (version 2.1), and asked for real problems only. It read files and ran
nothing. Its findings are recorded here in short; the proposal's version 2, section 6, answers each one.*

1. **Serious.** Dropping the distinct-first-token rule, while keeping the removal off the answer's own positions,
   lets the choice between answers that share a first piece (Kivi, Karinthy and Kazantzakis all begin with "K"
   in Qwen) be made at a position the removal never touches. That position can read the property back from the
   layers outside the removal's band, which would hide a loss on the further-step questions and tilt the test
   against the account. Fix: keep different first pieces on each item.
2. **Moderate to serious.** The reason given for keeping the removal off the answer's positions was overstated:
   general damage to spelling pieces mostly cancels against the comparisons matched on damage, U is set on
   control answers that are also several pieces, and the "spare the answer" step protects the next spelling
   piece. Fix: correct the reasoning and act on all positions, or require both readings to agree.
3. **Moderate.** "Single-piece answers score exactly as before" is wrong, because the margin depends on the
   best wrong answer, and family 2's wrong answers are often several pieces. Fix: strike the claim; match
   family 2's stand-in words on their number of pieces.
4. **Minor.** The 2.2-nat gate was set for first-piece scoring. Fix: report gate passes under both scorings.
5. **Minor.** Several places in the design, the specification and `src/build_answer_lists.py` that depend on
   first pieces were missing from the proposal's list.
6. **Minor.** The lens claim covered fifteen names and left out line length's tens words.
7. **Minor.** Narrowing the no-copy rule dropped a guard against the first-letter shortcut, with nothing to
   measure the cost.
8. **Minor.** The weaker start rule's reason held only for scoring without an end marker; say so.

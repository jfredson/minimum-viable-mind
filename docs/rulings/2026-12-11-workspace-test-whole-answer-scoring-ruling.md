# Ruling, 2026-12-11: the workspace removal test scores each answer as a whole

*Recorded 2026-12-11 by the session that wrote the proposal. Authorship is mixed: the session proposed the
rule, and John adopted it in his own words, "Yes, adopt it".*

**The question.** Should the workspace removal test (experiment 11) score each of an item's five answers by the
probability of the whole answer, all of its word pieces, instead of its first word piece only? The proposal,
version 2, is `docs/rulings/2026-12-11-workspace-test-whole-answer-scoring-PROPOSAL.md`. Its version 1 was
checked by a separate reviewer, whose eight findings are in
`docs/reviews/2026-12-11-workspace-test-whole-answer-scoring-proposal-check-claude-code.md`.

**John's answer:** "Yes, adopt it".

**What this means.**
- The design becomes version 0.7.2. One sentence changes, the scoring sentence in section 5.
- The item authoring specification gains section 18, which carries the ruling out:
  - the authors' rule 4 is dropped;
  - the authors' rule 5 moves from the pool to each item's draw;
  - family 2's stand-in words are matched on their number of word pieces;
  - step 0 reports three new lines.
- Everything else stands as written: the distinct-first-token rule, the no-copy rule, the 2.2-nat gate, the
  removal acting on every position, the comparisons, the unit U and the outcomes.
- The supply count, the content lists and the item generator are built under this rule.

**Why.** Both models split most authors' names into a first piece of one or two letters ("Hugo" is "H" +
"ugo" in Qwen). Under first-piece scoring, the further-step question would mostly measure a first letter. The
rule meant to prevent that kept only 4 of 29 authors, and none in the second language set (family 4).
Under whole-answer scoring, 27 of the 29 can be used.

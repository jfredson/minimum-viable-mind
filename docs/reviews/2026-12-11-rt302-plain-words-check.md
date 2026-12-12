# RT-302 plain-words check, 2026-12-11

*Saved by the session that made the change. The checker was a separate reader that did not write
the change and worked read-only. Its findings are condensed below; what was done about each is at
the end.*

**What was checked:** commit `6f084e8` on branch `claude/rt302-plain-words-2026-12-11`. That commit
rewords the site-data sentences that carry ruling 4 of 2026-10-12 (the ruling on how to describe the
July 2026 removal test's result: "the result was ambiguous", never "the instrument could never return
the other answer"). It also corrects how finding F1 labels the set of test tasks behind the 0.219 drop.

**Checked against:** `experiments/01-self-indexing-removal-test/removal-test-findings.md` (with its
2026-08-04 addendum), `pre-registration.md` and `rt09-reflexivity-findings.md` in the same folder,
and the row for red-team finding RT-302 (the router argument's missing step) in
`experiments/06-mvm-0a-constructed-self-index/red_team_ledger.md`.

## Results

1. **Ruling 4's wording is kept: passes.** Every changed field calls the result ambiguous, and nothing
   says the check could never have pointed to a centre. There was one soft spot: goal G2 gave only
   the centre's prediction and did not say that routing fits the same damage.
2. **Figures and labels: passes.** The drops are 0.219 (tasks with no reference to the self), 0.100
   (tasks about the model's own earlier answers) and 0.133 (turn-tracking tasks). The +0.156 is
   0.219 minus 0.063, the same drop under the control removal, with an uncertainty range of 0.000 to
   +0.312. The router gap is +0.033, from -0.133 to +0.200. The old label ("the self-indexing battery,
   the set of test tasks on the model keeping track of itself") was wrong. The findings file itself
   says "the self-irrelevant battery dropped hardest (0.219 vs 0.100)".
3. **No other fact changed: fails on one point.** Stage 1 said the story-of-itself part of the test
   "could not be run". It was run, and it gave no readable result.
4. **Plain language: mostly passes.** "The check passed by a margin" (in goal G2 and question Q1)
   reads as if the centre passed. In fact the check came out against the centre reading. Some
   jargon was left inside the changed fields.
5. **The ledger note is accurate,** but it does not mention the "wager" fix or the version stamp.
6. **No old phrasing remains:** "could not discriminate", "cheaper account", "taken in advance" and
   "predictions coincide" are gone from `data/` (outside the tracker) and `site/src/pages/`.

**Verdict:** do not merge until findings 1 and 2 below are fixed.

## Findings and what was done

1. **Blocking: "passed" in goal G2 and question Q1.** Fixed. Both now say "came out against a centre
   by a margin of only +0.033, whose uncertainty range spans zero".
2. **Blocking: stage 1's "could not be run".** Fixed. It now says the part "was run but gave no
   readable result", and it names the story-of-itself part of the model, so "that part" no longer
   points two ways.
3. **Minor: goal G2 gave only the centre's prediction.** Fixed: "plain routing predicts the same
   damage, so both explanations fit".
4. **Minor: in F1's title, "it could not tell".** Fixed: "the result did not tell".
5. **Minor: stage 1's "as the plan fixed in advance required" and "a loss for that account".**
   Fixed: "as recorded under the plan fixed in advance" and "as counting against that account".
6. **Minor: jargon left in the changed fields.** "Both are registered results" now reads "results
   recorded under plans fixed in advance". F21 says "check" throughout, "uncertainty range" in place
   of "interval", and "the result recorded under the plan". Goal G2's later sentence, "the battery
   is paused", is about experiment D's set of tests and not about RT-302, so it is left for the
   next plain-words pass.
7. **Minor: the ledger note.** Fixed. It now mentions the "wager" fix, the version stamp and this
   check.

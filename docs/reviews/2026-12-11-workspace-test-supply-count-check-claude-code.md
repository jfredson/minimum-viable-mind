# Check of the workspace removal test's supply count (2026-12-11)

*An independent read by a separate reviewing agent of `experiments/11-workspace-removal-test/supply-count-2026-12-11.md`,
its scripts and its result files, against the item authoring specification (2.1, with amendments 17 and 18). It
reran the code on the Mac and quoted no corpus text. Recorded here in short, with what was done.*

**Overall.** No error changes the report's conclusions: both language families fall far short under the
specification's rules after both relaxation steps, mainly because of the Zipf cap; without the cap the halves reach
60 and the reserve slice stays short; the family 2 diagnosis ("passage's" fails the answer "s") is right. The cut,
the cap and matching, the next-sentence rules, the length rule, the no-copy tests in families 1 and 4, the
distinct-first-token rule and the separator check all match the specification.

1. **Moderate, fixed.** Family 2 tested its next word and stand-ins for copying without their leading space, so
   their first tokens were too short and failed test 1 too often. They are now tested in their scored form, after
   the forced reply. Supply did not change.
2. **Moderate, fixed.** The report's "about 19%" did not match the data; replaced with the measured figures.
3. **Moderate, named for John.** Family 2's reserve slice having exactly 40 passages comes from rounding 4.5 books
   down (half to even); rounding half up gives 5 books and 50 passages. The specification does not say which.
4. **Minor, fixed.** "Greek is scarcest in every run" held only without the cap.
5. **Minor, fixed.** The "26 and 14 articles" figure is at the base rules; after relaxing it is 48 and 65.
6. **Minor, named.** The equal-share rule cannot be applied as written; the script's reading, and its one-share gap
   against the best assignment, are in the report.
7. **Minor, named.** Only the longest fitting window is tried at each start; trying every fitting window would
   raise the no-cap halves (family 1 to 90 and 90, family 4 to 75 and 75).
8. **Minor, fixed in part.** The author filter now covers the two dropped authors too. Prefix matching for banned
   words is the language list's own stated rule and is kept.
9. **Minor, named.** Half B's sharing-out seed is a placeholder until registration.

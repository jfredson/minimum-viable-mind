# Where the paper has fallen behind the record

*For John's read, 2026-12-11. The paper draft (version 0.3) was last changed on
2026-10-25. This list compares it with the project's current record: the site data
(`data/project.toml`), `STATUS.md`, the red-team ledger and the rulings. Nothing
here has been changed in the paper. Each item is for your read to settle: bring the
paper up to date, keep it as it is with a reason, or cut the passage. Section
names are the paper's own, so you can find each place in the PDF.*

## 1. The July result's label: "ambiguous" since 2026-10-25

- **The paper says** (Abstract, and again in "The registered verdict"): "The test
  could not discriminate routing from a centre; the cheaper account was taken in
  advance."
- **The record says** "the result was ambiguous". This comes from ruling 4 of
  2026-10-12 (`docs/rulings/2026-10-12-two-sided-question-section-2-v3.md`; your
  "all as recommended"), made on the red-team finding about the router argument's
  missing step (RT-302 in
  `experiments/06-mvm-0a-constructed-self-index/red_team_ledger.md`). The check
  that decided the result came out against a centre by only +0.033, and that
  figure's 95% range runs from −0.133 to +0.200, which takes in zero. A real centre
  would also have damaged every set of test tasks, so both explanations fit what
  was seen. The record also says that it does not show the check could never have
  pointed to a centre. The site has used this wording since 2026-10-25 and put it
  into plain words on 2026-12-11 (pull request 255). The red-team ledger names the
  paper as the one place still owed it.
- **Related:** the Discussion's first paragraph says the test "came back 'no
  removable center'". That is the label from before 2026-10-07.

## 2. "Made to lose": the floor framing against two later decisions

- **The paper says:** "Floor claims about machine consciousness can be made to
  lose" (Abstract); the account "takes a real loss" and "the honest retreat is to
  construction" (Discussion, first paragraph); "a floor claim made to lose, in
  public" (Discussion, third paragraph); and "self-indexed integration ... must
  first be constructed — it is not findable as a removable centre" ("The
  registered verdict").
- **The record says** two things that came later. First, the ruling of 2026-10-12
  treats the removal test as the floor's definition and not as an instrument for
  measuring it, until the book states a pattern of damage that a centre predicts
  and plain routing does not. The paper says this itself in "The constructive
  turn, as it ran", so the Abstract and that paragraph now disagree with each
  other. Second, the revised account approved on 2026-10-23 withdrew binding as
  the floor, and the sharp line, but not the floor itself. The Working Position
  on the seven features (`a-map-not-a-line.md` on Sentient Horizons) says "There
  is a floor: a rock is clearly below it", and leaves open where it lies and how
  sharp it is. The paper's last paragraph says the account declares no floor, so
  that sentence is out of date too. *(Corrected 2026-12-20: this list first
  repeated the paper's "declares no floor".)* The run fell into the
  registration's "inconclusive" outcome, which the Methods list of outcomes
  leaves out (the third referee report, point 1, makes the same case).

## 3. Betting words: "bet" and "wager"

- **The paper says:** "Its bet about a point of view is the split between what a
  system does and what happens to it" (Discussion, "What the removal test means
  under the map"), and the premise "was adopted as the programme's stated founding
  wager on 2026-09-20" (Methods, "Registration and audit trail").
- **The record says:** since your ruling of 2026-12-10, positions and expectations
  are never called bets or wagers in anything public or in the working documents
  that feed it (`~/Code/CLAUDE.md`, "No betting language"). The site changed
  question Q1's "founding wager" to "founding assumption" on 2026-12-11.

## 4. The founding premise's wording and standing

- **The paper says** (Methods, "Registration and audit trail") that the premise is
  "that experience is a sufficiently deep act of temporal integration marked within
  the act as happening to someone", and that it "enters as a presupposition, not a
  hypothesis".
- **The record says** that this is the premise as worded before the revised
  account of 2026-10-23. The site's note on the founding premise (`[wager]` in
  `data/project.toml`) now says the revised version states a way to be shown
  wrong, though no experiment yet separates it from the weaker view that experience
  merely depends on binding. Reference 8, which supplies the account under test,
  still cites the book's chapter 5, the pre-revision statement.

## 5. What the project is doing now

- **The paper says** that "on 2026-10-07 the measurement target moved from the
  floor to the axes an observer perceives" (Discussion, "The constructive turn, as
  it ran"), and its rehearsal section is titled "The refounded question's first
  measurement rehearsal". Read today, both present that question as the live aim.
- **The record says** that on 2026-10-24 the planned battery of tests was paused
  and the aim changed with the revised account, to removing its features one at a
  time (`STATUS.md`, entry of 2026-10-24). On 2026-11-26 you made the aim to put the
  Sentient Horizons account to removal tests that could show it wrong (site data,
  "where we are going"). Whether the paper should say so in a sentence, or simply
  report the rehearsal as dated work, is your call.

## 6. Work since 2026-10-25 that the paper does not mention

The paper reports nothing after the rehearsal of 2026-10-19 except the paragraph
on the revised account. Since then:

- **The split removal test** (experiment 09, 2026-10-24): on the small test model,
  the information about who is speaking cannot be removed from inside the model.
  Removing it either breaks the model or changes nothing. It was recorded as a
  result about the method, not the theory (finding F27 in the site data). The guide
  of 2026-10-25 already asked whether you wanted this in the paper.
- **The loop removal test** (experiment 10): rehearsed in November and paused on its
  findings of 2026-11-24.
- **The shared-workspace removal test** (experiment 11): being designed.

Leaving these out is a choice the paper can make, since it is about three registered
designs. But a reader who knows the project will ask why the paper stops in October.

## 7. Costs and where they are recorded

- **The paper says** "the programme stands at about $230.94 of its $450 ceiling"
  ("The registered ending", in the present tense), and in Methods, "Compute and
  cost", that API calls "are recorded in the project's worklog".
- **The record says:** $230.94 was the rented-machine total when experiment C
  stopped on 2026-10-12, and it is right as a figure for that date. API calls are now
  recorded in `docs/spending-record.md`, which the paper's next sentence already
  cites. The spending record now puts the whole project at about $447 to $466 across
  every vendor, from 2026-07-12 to 2026-12-11.
- **One figure to check, not yet a correction:** the paper gives experiment 1 as
  "≈ $10–20 of rented GPU time". The spending record has $42.85 for rented work
  before the ledger opened (2026-07-12 to 2026-08-06), and that sum covers
  experiment 1 "and other early rented work", so it cannot be split. The
  Discussion's "the barrier is discipline, not resources" leans on the smaller
  figure.

## 8. Placeholders that can now be filled

- Reference 8 says "citation form to be resolved at promotion". *The Calibration
  Problem* was published on 2026-10-25, so it can now be cited in full.
- The revised account is cited by a path in another repository
  (`editorial/2026-10-23-assembled-time-revised-theory.md` in sentient-horizons),
  which a reader outside cannot open. If a public version exists, it can be cited
  instead.

## 9. The project's direction since 2026-12-13 (added 2026-12-20)

- **The paper says** nothing about it: it was written before your rulings of
  2026-12-13.
- **The record says** the project is about minds: it asks what the least
  structure is that makes a working mind, and holds that experience *is* that
  structure seen from the inside. Existing AI models are judged by their
  structure, never by their behavior, and the project never gives a verdict that
  a system is conscious (`data/project.toml`, the question and the founding
  statement). Wherever the paper says what the programme is for, it now
  describes an earlier aim.

## 10. Spelling (added 2026-12-20)

- **The guide says** the paper was put into British spelling (README, "What
  changed since version 0.2").
- **The record says** everything public in the family is now spelled the
  American way (`~/Code/CLAUDE.md`, "American spelling", your rulings of
  2026-12-11 and 2026-12-13). The paper's "programme", "centre", "behavioural"
  and the like would change.

## 11. The behavior result beside the removal test (added 2026-12-20)

- **The paper says** (Discussion, after "The constructive turn, as it ran") that
  a parallel behavioral programme found most of the models' giving way under
  social pressure was masked rather than real (the companion result on
  sycophancy, "11 true capitulations in 540 ladders").
- **The record says** that since 2026-12-13 existing models are judged by their
  structure, never by their behavior. The figures stand, but a result about
  behavior can only sit beside this project's work as a separate finding, not
  as part of judging what these models are.

## 12. The framing as a whole (added 2026-12-20)

Items 2, 4, 5 and 9 together mean the paper's frame, not only some sentences,
has fallen behind: it is built around "self-indexed integration" and a "floor
claim made to lose", and the project now asks a different question. Your read
may be best spent deciding what the paper is now for, before marking sentences
one by one.

## Checked and not out of date

- **"11 true capitulations in 540 ladders"** (Discussion, the companion result) is
  right: the findings file corrected 9 to 11 on 2026-08-04
  (`experiments/03-retained-independence/results.md`, "Correction to this memo's
  headline count"). The site is the one behind here: finding F3 and goal G2 in
  `data/project.toml` still say nine. That is a fix for the site, not the paper.
- **Arm M's 0.000** in experiment C is explained in the paper, as the record has it
  (`docs/2026-10-18-arm-m-separable-zero-findings.md`).
- **The figures in Tables 1 to 3** were checked against the repository on
  2026-10-25 (`docs/reviews/2026-10-25-reproduction-paper-numbers.md`). None of the
  differences it found changes a registered verdict.

# Your read of the paper: what changed since version 0.2, and where to look hardest

> **Read this first (added 2026-12-20).** On 2026-12-20 you agreed that the paper
> becomes a short methods paper, rewritten from June 2027. That followed a mock
> peer review in which all four readers said it claims more than its experiments
> tested (`docs/reviews/2026-12-20-mock-peer-review/response.md`). So your read now
> asks one question: **which methods results would you defend to an expert?**
> These are the main candidates:
> - the checks that a removal had not pushed a model outside its normal range;
> - the finding that sparse autoencoders trained on the base model do not work
>   for interventions on a chat-tuned model;
> - the account of why each pre-registered test returned no verdict.
>
> Mark those passages, and anything in them you think is wrong. Sentences in the
> consciousness framing ("a floor claim made to lose", "self-indexed integration")
> need no marks, because that framing is being dropped. You can still overturn
> the decision after your read. The guide below was written before it.

*For John, 2026-12-11. This is step 1 of the paper's readiness checklist
(`docs/paper-readiness-checklist-2026-10-18.md`): you read the paper end to end
and write down every sentence you would not defend aloud to an expert. It
replaces the guide of 2026-10-25 (`docs/paper-reading-guide-2026-10-25.md`),
whose reading copy was put in Downloads and is no longer there. The paper has
not changed since that guide was written.*

*Added 2026-12-20: a review of the plan against the Working Positions found that the
list of out-of-date wording repeated one of the paper's own errors (item 2, the
floor) and missed four things (items 9 to 12). Both are fixed in
`out-of-date-wording.md`. Item 12 is worth reading first: the paper's framing,
not only some of its sentences, has fallen behind the project.*

## What is in this folder

- **The paper to read**, `paper-reading-copy-2026-12-11.pdf` (21 pages), also as
  `.html` (opens in any browser) and `.md`. It is the draft as it stands on main
  (version 0.3, commit `4309d61`), with the editorial notes at the top taken out.
  Nothing else is changed: every sentence below the title is the draft's own,
  checked line for line against the draft. So the file paths, the red-team numbers
  (RT-01 and so on) and the words "authorship john" and "authorship mixed" are
  still in the text, because the draft has them. If you think a reader outside the
  project should not meet them, that is a mark too.
- **`out-of-date-wording.md`**: places where the paper has fallen behind the
  project's own record. Read it before you start, so you are not surprised, and
  settle each item as you reach it.
- **`sentences-i-would-not-defend.md`**: where you write your marks.
- **Time:** about two to two and a half hours. The paper is about 10,500 words,
  and the two sections on the small built models are the densest.

## What changed since version 0.2 (2026-08-04)

Version 0.2 reported one experiment, the July removal test on an
8-billion-parameter chat model. Five things changed after it.

1. **The July result was relabelled.** On your ruling of 2026-10-07 (decision 2
   in `docs/rulings/2026-10-07-two-sided-question-rulings.md`), "the structure
   found is dialogue routing" became "the test could not tell routing from a
   centre; the cheaper explanation was chosen in advance". No number and no
   registered rule changed. *Where:* the Abstract, "The registered removal test"
   and "The registered verdict". Since 2026-10-12 the record words it more simply
   still, which the paper has not caught up with (out-of-date list, item 1).
2. **Two results sections were added** in version 0.3 (2026-10-17). In
   "The constructed line", a 30-million-parameter model built so that its task
   needs to know which agent it is learned the task, and lost it when its
   authorship input was cut. But the planned comparison could never be computed,
   so it closed as "not testable", and the tools for finding the structure
   inside it found nothing (Amendment A3, closed 2026-09-25). In "The successor",
   experiment C stopped at its own rule, because the reference models built to
   check its measure did not use their built-in route (your "accept the stop",
   2026-10-12). Methods gained a paragraph for each, and the Abstract gained
   four sentences. Methods now also says that the founding premise was adopted
   on 2026-09-20, after these experiments had run.
3. **Your four rulings of 2026-10-18** (`docs/rulings/2026-10-18-paper-reserved-places-ruling.md`):
   the new title; the paragraph that said the damage "supports the router reading
   twice over", replaced with one saying the data cannot separate the two
   explanations; two Discussion changes and a sentence in Limitations; British
   spelling. The same evening, on your "Yes to both", the cost sentence was
   corrected.
4. **The battery rehearsal's result** (2026-10-19): the section "The refounded
   question's first measurement rehearsal". Both of its two tests ended with no
   verdict, as your ruling of 2026-10-19 recorded
   (`docs/rulings/2026-10-19-battery-rehearsal-results-and-entry1-repair-ruling.md`).
5. **A paragraph on the revised theory** (2026-10-25), "What the removal test
   means under the map", the last of the Discussion, on your ruling 3a of
   2026-10-24 (`docs/rulings/2026-10-24-revised-theory-next-steps-ruling.md`).
   It re-reads the July test against the revised account and finds the test
   cannot answer the revised question, because it had too few routine items.
   One separate session has checked it. The voice and cold-reader passes have not
   been run on it, and they are still owed on everything written before 2026-10-17.

## Where your attention is worth most

1. **The Abstract and the first and third paragraphs of the Discussion.** They
   still speak in the July reading's stronger voice: "Floor claims ... can be made
   to lose", "takes a real loss", "not findable as a removable centre". The
   paper's own later paragraphs, and the record, say less than this (out-of-date
   list, items 1 and 2). If you defend only one part of the paper aloud, it will
   be the Abstract.
2. **"What the removal test means under the map".** It is the newest paragraph,
   the least read, and it carries a betting word (item 3).
3. **"The constructed line" and "The successor".** They are accurate and very
   dense. The question for you is whether a reader outside the project could
   follow them, not whether the numbers are right.
4. **The rehearsal section.** Decide whether it belongs in this paper at all,
   since the work it reports has been paused since 2026-10-24 (item 5).

**One thing to know before you start.** Three inside referee reports were written
on 2026-10-25 (`docs/reviews/2026-10-25-referee-report-1-method.md`, `-2-statistics.md`,
`-3-claims.md`; method: reject; statistics: revise; claims: revise), and every number
in the paper was checked against the repository the same day
(`docs/reviews/2026-10-25-reproduction-paper-numbers.md`). They were held back so
that your read comes first and stays your own. Read them after you finish, not
before. The fixes from your marks and from the reports go in together.

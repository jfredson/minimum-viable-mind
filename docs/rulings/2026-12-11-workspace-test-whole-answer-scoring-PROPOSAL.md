# Proposal, 2026-12-11: score each answer as a whole, not by its first word piece

*A proposed amendment to the workspace removal test (experiment 11). It changes one sentence of the design
(`docs/workspace-removal-test-design-2026-11-26.md`, version 0.7.1, section 5) and several rules of the item
authoring specification (`experiments/11-workspace-removal-test/item-authoring-spec.md`, version 2.1). Because
it changes a fixed scoring rule, it is put to John before anything is applied. Nothing in this proposal has
been run on a model, and nothing has been spent. The token counts below were measured on 2026-12-11 with the
two tokenisers downloaded on 2026-11-27 (the programs that split text into the pieces a model reads).*

## 1. The problem, found on 2026-11-27

**How answers are scored now.** Each item offers five answers. The model's preference between them is read
from the probability it gives to each answer's **first word piece** only. (A word piece, or token, is a
fragment of text the model reads and writes in one step. Common words are one piece; rarer words are split
into several.) The margin is the right answer's log-probability minus the best wrong one's.

**Why that fails for names.** The two models split most names into a short first piece and the rest. In
Qwen, "Hugo" is "H" + "ugo", "Cervantes" is "C" + "erv" + "antes", and "Kazantzakis" is "K" + "az" + "antz" +
"akis". So the score for "Hugo" is really the score for "any answer starting with H", which includes every
other name starting with H. The further-step question ("name an author who wrote in the passage's language")
would then measure mostly a first letter. That is the shortcut an earlier finding of the specification's
review (RT-575) warned about.

**What the current rules do about it, and why that is not enough.** The specification answered RT-575 with a
rule: an author is used only if their first piece is at least three characters long in both tokenisers. Applied
to the pool of 29 authors on 2026-11-27, that rule kept **4** (Voltaire, Balzac, Schiller and Manzoni), all in
the first language set. **The second language set (family 4) kept none,** so its further-step question could
not be built at all, and the family would return to John. The same splitting hits other answers: "Finnish" is
"F" + "inn" + "ish" in Qwen, "Kotlin" is "K" + "otlin", "Portuguese" is "Port" + "ug" + "uese", and "JetBrains"
and "EPFL" are two pieces in both models.

Choosing other names does not help. A name that is a single piece in both models is a very common name, and
the five authors in a set would also need different first pieces. For Finnish, Hungarian, Greek and Turkish
authors there are almost none.

## 2. The proposed rule

**Score each answer by all of its word pieces.** An answer's score is the log-probability the model gives to
the whole answer: the log-probability of its first piece at the reply's first position, plus that of each
later piece given the pieces before it. That is simply the probability of the answer as written. The margin is
the right answer's score minus the best wrong answer's score, as now.

**Where the removal acts while the later pieces are read.** The removal (and each comparison's hook) acts on
every position of the prompt, including any forced reply, exactly as now. It does **not** act on the positions
inside an answer, where the model is reading off the rest of a name it has already begun. The reason: those
later pieces are mostly spelling ("H" then "ugo"). If the removal acted there too, it would add a loss to every
answer that is several pieces long. Names are usually several pieces and the code keywords are single pieces,
so that added loss would fall mostly on the further-step questions, which is the side the account predicts
should lose more. That would tilt the test toward the account, and a test of an account must not be tilted
toward it. The model still has to carry the passage's property through to the reply's first position, where
the removal does act, because every later piece attends back to the removed prompt.

**What stays the same.** The 2.2-nat confidence gate, the margins, the unit U, the comparisons, the outcomes
and the halves are all unchanged. A margin is still in nats (the natural-log unit the gate uses), now taken
between whole answers.

**Answers that are a single piece score exactly as before.** That covers the code keywords (`function`,
`func`, `fn`, `fun`, `def`), the line break, the class letters and most language names in Gemma.

## 3. What it changes elsewhere

**In the design (a version 0.7.2, one sentence and two phrases):**
- Section 5, "Scoring": the sentence becomes "The margin is the log-probability of the right candidate as a
  whole (the sum over its word pieces, each given the pieces before it) minus the best wrong one's, read from
  the reply's first position. The removal acts on the prompt's positions, not on the answer's own."
- Section 5, "Answers", and the change-log line for RT-524: "five candidates with distinct first tokens" becomes
  "five candidates, none of which is the start of another as the model splits them" (the new rule below).
- Section 5, the no-copy rule: "and not as its first token in either model's tokeniser" is narrowed as below.

**In the authoring specification (written in as an amendment, section 18):**
1. **The authors' rules (section 3).**
   - Rule 4 (a first piece of three or more characters) is **dropped**. It existed only because of
     first-piece scoring.
   - Rule 5 (first pieces different from every other author's) becomes **the start rule**: no author's
     pieces, in either tokeniser, may be the first part of another author's pieces in the same family.
   - Rules 1 to 3 stay, including rule 3 (no letters outside the plain English alphabet), which is what keeps
     the model from matching an author to a passage by spelling.
   - **Effect, measured:** 27 of the 29 authors pass. Lorca and Hikmet stay out, as before, because their
     sources name them by longer names. Every language keeps at least two authors except Turkish, which keeps
     one (Pamuk), as the specification already foresaw. No two authors in a family fail the start rule.
2. **The distinct-first-token rule (sections 4, 7, 8 and 9) becomes the start rule** for every twin's five
   answers. It existed because two answers with the same first piece could not be told apart by a first-piece
   score. Whole-answer scoring tells them apart, so it is only necessary that no answer is a proper first part
   of another; otherwise the shorter answer's probability would include the longer one's, and could never be
   lower. This is checked on the pieces, under both tokenisers. In the language families it will reject fewer
   passages than the old rule did, which helps the supply count.
3. **The no-copy rule (section 8).**
   - Test 2 (the whole answer appears at the start of a word in the prompt) is unchanged.
   - Test 1 (the answer's first piece appears at the start of a word in the prompt) now applies **only when
     that first piece is three or more characters long**. A one- or two-letter first piece such as "K" or "Ar"
     starts many ordinary words, so test 1 would reject most passages for a reason that no longer matters:
     copying one letter now moves only a small part of a whole-answer score. A first piece of three or more
     characters ("Vol", "Sch", "Man") is still caught, because copying it could move the score noticeably.
   - The rule for one- and two-character answers (the class letters) is unchanged.
4. **The table of exact forms (section 8)** stays, with one change in wording: each answer is scored as the
   whole string in the context given, not as that string's first piece.
5. **The reply-boundary check (section 6)** already works on the whole answer, so it is unchanged.
6. **The lens checks (section 11)** are unchanged. They read single pieces, and every name they read, with its
   leading space (" French", " Finnish", " Kotlin" and the other twelve), is one piece in both tokenisers,
   measured on 2026-12-11.
7. **Step 0's report (section 10)** gains three lines, which are reported and decide nothing:
   - for each family and twin, the share of the clean margin that comes from the first piece;
   - how often the first-piece margin and the whole-answer margin disagree in sign;
   - the mean number of pieces in right and in wrong answers. A whole-answer score is lower for a longer
     answer, so a family whose right answers are much longer than its wrong ones will show smaller clean
     margins, and the gate will drop more of its items. The same baseline is used with and without the
     removal, so a loss is still measured fairly; this line makes the effect visible.
   - Also reported, deciding nothing: the margins with the removal acting on the answer's own positions as
     well, so a reader can see how much the choice in section 2 matters.

**The cost of a rented run** rises a little. The prompt is run once, and its stored state is reused to read
each of the five answers' later pieces, so the extra work is a few short pieces per item. Because the removal
does not act on the answer's own positions, that reuse is exact. Step 0's estimate includes it.

## 4. The alternatives, and why they are not recommended

- **Keep first-piece scoring and replace the names.** Not workable: family 4 has almost no authors whose names
  are one piece in both models, and the language and organisation names would need the same treatment.
- **Score with a leading space, as if the answer followed a space.** It helps a few names (" Hugo" is one
  piece) but leaves many split (" Ar" + "any", " K" + "ivi"), so the problem stays.
- **Let the removal act on the answer's own positions too.** It would be closer to how the study ran its
  removal while the model writes freely. But for the reason in section 2 it would tilt the further-step
  questions toward a loss. It is kept as a reported reading.
- **Average the pieces' log-probabilities instead of adding them.** It removes the length effect, but the
  average is not the probability of any answer, and it makes a long answer's easy spelling pieces count for as
  much as its first piece. Not recommended.

## 5. What John is asked

Whether to adopt the rule in section 2, with the changes in section 3. If he adopts it, the design is
amended to version 0.7.2, the specification gains section 18, the author list is rebuilt under the new rules,
and the supply count, the content lists and the item generator are built under it. If he picks an alternative
instead, that is written in and the same steps follow under it.

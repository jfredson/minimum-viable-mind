# Proposal, 2026-12-11: score each answer as a whole, not by its first word piece (version 2)

*A proposed amendment to the workspace removal test (experiment 11). It changes one sentence of the design
(`docs/workspace-removal-test-design-2026-11-26.md`, version 0.7.1, section 5) and three rules of the item
authoring specification (`experiments/11-workspace-removal-test/item-authoring-spec.md`, version 2.1). Because
it changes a fixed scoring rule, it is put to John before anything is applied. Nothing has been run on a model
and nothing has been spent. The token counts below were measured on 2026-12-11 with the two tokenisers
downloaded on 2026-11-27 (the programs that split text into the pieces a model reads).*

*Version 1 of this proposal was checked the same day by a separate reviewer, who found eight problems, two of
them serious enough to change the recommendation. Version 2 answers all eight; section 6 goes one by one.*

## 1. The problem, found on 2026-11-27

**How answers are scored now.** Each item offers five answers. The model's preference between them is read
from the probability it gives to each answer's **first word piece** only. (A word piece, or token, is a
fragment of text the model reads or writes in one step. Common words are one piece; rarer words are split
into several.) The margin is the right answer's log-probability minus the best wrong one's.

**Why that fails for names.** The two models split most names into a short first piece and the rest. In
Qwen, "Hugo" is "H" + "ugo", "Cervantes" is "C" + "erv" + "antes", and "Kazantzakis" is "K" + "az" + "antz" +
"akis". So the score for "Hugo" is really the score for "any answer starting with H", which includes every
other name starting with H. The further-step question ("name an author who wrote in the passage's language")
would then measure mostly a first letter. That is the shortcut an earlier review finding (RT-575) warned
about.

**What the current rules do about it, and why that is not enough.** The specification answered RT-575 with a
rule: an author is used only if their first piece is at least three characters long in both tokenisers. Applied
to the pool of 29 authors on 2026-11-27, that rule kept **4** (Voltaire, Balzac, Schiller and Manzoni), all in
the first language set. **The second language set (family 4) kept none,** so its further-step question could
not be built at all. The same splitting hits other answers: "Finnish" is "F" + "inn" + "ish" in Qwen, "Kotlin"
is "K" + "otlin", and "JetBrains" and "EPFL" are two pieces in both models.

Choosing other names does not help. A name that is one piece in both models is a very common name, and for
Finnish, Hungarian, Greek and Turkish authors there are almost none.

## 2. The proposed rule

**Score each answer by all of its word pieces.** An answer's score is the log-probability the model gives to
the whole answer: the log-probability of its first piece at the reply's first position, plus that of each
later piece given the pieces before it. That is the probability of the answer as written. The margin is the
right answer's score minus the best wrong answer's score, as now.

**Everything else about the removal stays as the design has it.** The removal, and each comparison's hook,
acts on every position, including the positions inside an answer, as design section 4 already says. (Version
1 of this proposal kept the removal off the answer's own positions. The reviewer showed that this would let
those positions read the property back from the layers the removal does not touch, which would hide a loss,
and that the reason given for it was overstated. It is dropped; section 6, findings 1 and 2.)

**The five answers on an item still start with different pieces.** The design's rule that the five
candidates have distinct first tokens, under both tokenisers, stays exactly as it is. It is what keeps the
decision between the five answers at the reply's first position. If two answers shared a first piece, the
choice between them would be made at a later piece, where only spelling is left to decide. Keeping the rule also
means no answer's pieces can be the start of another answer's pieces, so a shorter answer can never collect a
longer one's probability.

**What stays the same.** The 2.2-nat confidence gate, the unit U, the two comparisons, the outcomes, the
halves, the no-copy rule and the lens checks. Margins are still in nats (the natural-log unit the gate uses),
now taken between whole answers.

**What this changes in practice.** An answer that is one piece scores exactly as before. But a margin also
depends on the best wrong answer, so where the wrong answers are several pieces long, margins, gate passes and
matching all move even when the right answer is one piece. Family 2's routine twin is the plainest case: its
right answer is the line break, and its wrong answers are English words that are often two or three pieces.
Section 3, item 3 deals with that.

## 3. What it changes elsewhere

**In the design (a version 0.7.2, one sentence):**
- Section 5, "Scoring", becomes: "The margin is the log-probability of the right candidate as a whole (the sum
  over its word pieces, each given the ones before it) minus the best wrong one's, read from the reply's first
  position onward."
- Nothing else in the design changes. The distinct-first-token rule (section 5, "Answers"; family 3's check;
  section 12's RT-560 line) is kept as written.

**In the authoring specification (written in as section 18, "Amendment, 2026-12-11"):**
1. **The authors' rules (section 3).**
   - **Rule 4** (a first piece of three or more characters) is **dropped**. It existed only because a
     first-piece score could not tell "Hugo" from any other name starting with "H". A whole-answer score
     can.
   - **Rule 5** (each author's first piece different from every other author's in the family) **moves from
     the pool to the item.** When the seed draws the five authors for an item, one for each language, their
     first pieces must all differ under both tokenisers. Draws that fail are skipped, and the balance rule
     (each author the right answer about equally often) applies to the draws that pass.
   - Rules 1 to 3 stay, including rule 3 (only plain English letters), which keeps the model from matching
     an author to a passage by spelling.
   - **Effect, measured on 2026-12-11.** 27 of the 29 authors pass. Lorca and Hikmet stay out, as before,
     because their sources name them by longer names. Every author can be drawn into an item whose five first
     pieces differ: in family 1, every possible draw passes; in family 4, the three authors whose Qwen first
     piece is "K" (Kivi, Karinthy and Kazantzakis) pass in 12 of their 27 possible draws, and the others in 20
     to 60 of theirs. Turkish keeps one author (Pamuk), as the specification already foresaw.
   - `src/build_answer_lists.py` is changed to match, and `data/authors.json` is rebuilt.
2. **The table of exact forms (section 8)** keeps every string and context. Only the sentence above the table
   changes: each answer is scored as the whole string in that context. "Its first token" in that section
   keeps its meaning, because the distinct-first-token rule and the no-copy rule still use it.
3. **Family 2's stand-in words (section 5).** The three stand-in words must have the same number of word
   pieces as the source's next piece (with its leading space), under each tokeniser, as well as the same number
   of characters and a frequency within 1.0 Zipf. Otherwise a stand-in split into more pieces would score
   lower for that reason alone, and the routine margin would be wider than the count deserves. If fewer than
   three such words exist, the routine twin, and so the passage, is rejected, and the count is reported. The
   same rule applies to the fits twin's stand-ins, where a failure drops only the fits twin.
4. **The no-copy rule (section 8)** is unchanged. It still tests each answer's first piece as well as the
   whole answer. The supply count will show how many passages it rejects for a one- or two-letter first piece.
   If that number threatens a family, it comes back to John with the count, rather than the rule being
   loosened here.
5. **The lens checks (section 11)** are unchanged. They read single pieces, and every name they read is one
   piece in both tokenisers, measured on 2026-12-11: the ten language names and five programming-language
   names with a leading space (" French", " Finnish", " Kotlin" and the rest), and the eight tens words for
   line length (" twenty" to " ninety").
6. **Step 0's report (section 10)** gains these lines, which are reported and decide nothing:
   - for each family and twin, the share of the clean margin that comes from the first piece;
   - how many items pass the 2.2-nat gate under whole-answer scoring and under first-piece scoring, and how
     often the two margins disagree in sign;
   - the mean number of pieces in right and in wrong answers, by family and twin. A whole-answer score is lower
     for a longer answer, so a family whose right answers are longer than its wrong ones will show smaller clean
     margins, and the gate will drop more of its items. The same baseline is used with and without the removal,
     so a loss is still measured fairly; this line makes the effect visible.

**The cost of a rented run** rises a little. Each answer's later pieces have to be read, which is a few extra
positions per answer. The prompt can be run once and its stored state reused for the five answers, so the cost
is small, and step 0's estimate includes it.

## 4. The alternatives, and why they are not recommended

- **Keep first-piece scoring and replace the names.** Not workable: family 4 has almost no authors whose names
  are one piece in both models, and some language and organisation names would need the same treatment.
- **Score as if the answer followed a space.** It helps a few names (" Hugo" is one piece in both) but leaves
  many split (" Ar" + "any", " K" + "ivi"), so the problem stays.
- **Keep the removal off the answer's own positions.** Version 1 of this proposal. Rejected for the reasons in
  section 2.
- **Drop the distinct-first-token rule.** Version 1 also replaced it with a weaker rule. Rejected: the decision
  would move to later pieces in some items (section 2).
- **Average the pieces' log-probabilities instead of adding them.** It removes the length effect, but the
  average is not the probability of any answer, and a long answer's easy spelling pieces would count for as
  much as its first piece.

## 5. What John is asked

Whether to adopt the rule in section 2, with the changes in section 3. If he adopts it, the design becomes
version 0.7.2, the specification gains section 18, the author list is rebuilt under the new rules, and the
supply count, the content lists and the item generator are built under it.

## 6. The reviewer's findings on version 1, and what version 2 does

1. **Serious: with first pieces allowed to repeat, the removal could not reach the step that decides.** The
   distinct-first-token rule is kept, and the authors' version of it moves to each item's draw (section 3,
   item 1).
2. **Moderate to serious: the reason for keeping the removal off the answer's positions was overstated, and it
   opened a leak.** The removal acts on every position, as the design says (section 2).
3. **Moderate: "single-piece answers score exactly as before" was wrong,** because the margin also depends on
   the wrong answers. The claim is corrected (section 2), and family 2's stand-in words are matched on their
   number of pieces (section 3, item 3).
4. **Minor: the gate was set for first-piece scoring.** Step 0 reports gate passes under both scorings
   (section 3, item 6).
5. **Minor: places that depend on first pieces were missing from the list.** With the distinct-first-token
   rule and the no-copy rule kept, those places stay correct as written. The two that change are listed:
   section 3's rules 4 and 5, and the script that applies them.
6. **Minor: the lens claim covered only fifteen names.** The eight tens words were measured and added (section
   3, item 5).
7. **Minor: narrowing the no-copy rule dropped a guard.** The no-copy rule is no longer narrowed (section 3,
   item 4).
8. **Minor: the reason for the weaker start rule depended on scoring without an end marker.** That rule is
   gone, so the point no longer arises.

# The workspace removal test: the supply count (2026-12-11)

*The item authoring specification (section 1, step 3) puts this count before anything else is generated: how
many passages each family can yield in each slice, filter by filter and language by language. It was run on the
Mac on 2026-12-11, under the specification's version 2.1 with its amendments 17 and 18 (whole-answer scoring,
John's ruling of the same day). Nothing was rented or spent. The scripts are `src/supply_count.py` (families 1
and 4) and `src/supply_count_family2.py` (family 2). Their full results, with every rejection counted, are in
`data/supply/`. Those files hold counts, article keys and book numbers only, never FLORES+ or book text.*

## In short

- **Both language families fall far short under the specification's rules, even after its two relaxation
  steps.** Under the specification, that sends the design back to John before step 0 is priced.
- **The cause is one rule: the Zipf cap on the next sentence's first word.** Section 4 uses a passage only if
  the first word of the next sentence is fairly rare in all five languages at once. But a sentence usually
  begins with an article or a pronoun ("Le", "Der", "El", "Ο"), and FLORES+ has only 562 articles. Across the
  whole corpus, only 26 articles in family 1, and 14 in family 4, have even one next sentence that meets the cap
  and the frequency matching at the base rules. After both relaxation steps it is 48 and 65, against the 160 per
  family that the three slices need together.
- **Family 2 (line length) yields nothing as the specification writes it, because of one word in its own task
  line.** With that line reworded, every book gives its full ten passages: 40 in the reserve slice, exactly the
  40 needed with no slack, and 130 in each half.
- **Family 3 (code)** is built from templates, so its supply is not limited by a corpus. It is counted when the
  generator is built.

## What the slices must supply

The cut (section 2) uses seed 0 over the 562 articles: 84 for the reserve slice, 239 for half A and 239 for half
B. Each article gives at most one passage per family, and each language gets an equal share. The count is set
against:
- **the reserve slice:** 40 passages per family, step 0's variance sample (section 10);
- **halves A and B:** 60 passages per family each. The design asks for at least 60 passages per family in the
  battery (design, section 5, "Item counts"), and this count reads that as 60 in each half, the stricter
  reading. The sample-size simulation after step 0 sets the real number.

## Families 1 and 4, under the specification's rules

"Usable" is the number of articles in the slice for which a language has a passage that passes every filter.
"Total" is five times the equal share after the articles are shared out by section 4's rule.

| Family | Rules | Reserve (need 40) | Half A (need 60) | Half B (need 60) |
|---|---|---|---|---|
| 1 | Base: Zipf cap 5.5, matching 1.5 | 0 | 0 | 0 |
| 1 | Relaxation 1: Zipf cap 6.0 | 0 | 5 | 0 |
| 1 | Relaxation 2: matching 2.0 | 0 | 5 | 0 |
| 4 | Base | 0 | 0 | 0 |
| 4 | Relaxation 1 | 5 | 15 | 10 |
| 4 | Relaxation 2 | 5 | 20 | 10 |

**What rejects the passages** (family 1 after both relaxations, every article and language): the Zipf cap,
1,843; the length rule, 555; a next word with an apostrophe or an elided article, about 130; the
distinct-first-token rule, 78; the no-copy rule, 35. Family 4 is the same in shape: the Zipf cap, 1,549; length,
800. Each count is the furthest filter that a language's best attempt in an article reached.

## A what-if, outside the specification: no Zipf cap

The cap was there to make the no-copy rule easy to meet (section 4: "Common words such as articles and pronouns
would break the no-copy rule on almost every passage"). The no-copy rule itself is still applied, so a common
word that does appear in the passage is still rejected. This run asks what the other filters leave when the cap
is removed. **It is not a rule of the specification,** and nothing is built under it without John's ruling.

| Family | Rules | Reserve (need 40) | Half A (need 60) | Half B (need 60) |
|---|---|---|---|---|
| 1 | No cap, matching 1.5 | 25 | 65 | 60 |
| 1 | No cap, matching 2.0 | 30 | 80 | 70 |
| 4 | No cap, matching 1.5 | 15 | 50 | 45 |
| 4 | No cap, matching 2.0 | 20 | 70 | 70 |

With no cap and matching at 2.0, both halves of both families reach 60. The reserve slice still falls short: 30
in family 1 and 20 in family 4, against 40. Without the cap, the main rejections are the no-copy rule (651 in
family 1: the common word is in the passage) and frequency matching (1,169 in family 4).

## A larger reserve slice, also a what-if

Cutting 25% of the articles into the reserve slice in place of 15% (140 articles in place of 84), with no cap and
matching at 2.0, gives:

| Family | Reserve (need 40) | Half A (need 60) | Half B (need 60) |
|---|---|---|---|
| 1 | 45 | 80 | 60 |
| 4 | 30 | 70 | 60 |

Family 4's reserve is still short, and half B falls to exactly 60 in both families, so the larger reserve buys
little. In the runs without the cap, Greek is family 4's scarcest language, which fits its first words being
matched against four languages in another alphabet. Under the specification's own rules, Finnish and Turkish are
sometimes scarcer.

## Family 2, line length

The 30 books are cut by book with seed 0: 4 into the reserve slice, 13 into half A and 13 into half B. Each book
gives at most ten passages (section 5).

**As section 5 writes it, every book yields nothing.** The further-step task line reads "Count the characters in
the passage's first line, ...". Since RT-580, the no-copy rule counts any position after an apostrophe as a word
start, so the "s" of "passage's" stands alone as a word, and "s" is one of the five answers (the class letter for
sixty to seventy-nine). The task line therefore fails every item by itself. Section 8 says the rules were written
so that "the fixed task lines cannot fail a family by themselves", and here one does.

**With the line reworded** as "Count the characters in the first line of the passage, write that number as an
English word, and give its first letter. Answer with the single letter only.", every book gives its full ten:

| Slice | Books | Passages | Need |
|---|---|---|---|
| Reserve | 4 | 40 | 40 |
| Half A | 13 | 130 | 60 |
| Half B | 13 | 130 | 60 |

The reserve slice has exactly 40, so it has no slack: if a later check drops a reserve passage, step 0 reads 39.

**One more fault found, which the rewording makes harmless for supply.** Section 8 says that for a one- or
two-character answer, "words that merely begin with the letter ... do not count". But test 1 does count them when
a tokeniser splits off the first letter as its own token: a word split as "f" + "jord" puts the token "f" at a word
start. With the rewording, about half of the passages that reach the no-copy check still fail it (294 rejected,
300 kept, across all 30 books). In a sample of eight books, 69 of the failures were a class letter split off as its
own token at a word start, and 44 were a next word that already appears in the passage, which is the rule working
as meant. The books still give their full ten, so the count does not depend on the letter fault. It is reported
for the generator's review, and nothing is changed for it here.

*(An earlier draft of this report gave "about 19%". The check found that figure did not match the data, and also
that family 2's next word and stand-ins were being tested for copying without their leading space; that bug is
fixed, and the counts above come from the corrected script.)*

**Choices made in building family 2,** where the specification leaves the builder a choice, are listed at the head
of `src/fam2.py` for review. For example, a stand-in word copies the first-letter capital of the next piece, and
stretches holding Gutenberg's markup for italics or footnotes are not used.

## Points the count depends on, named for review

- **How equal shares are set.** Section 4 says each language's share is "set by the language with the fewest
  usable passages", but each article goes to only one language, so a language's usable count is not what it can
  actually get. The script takes the smallest count after the articles are shared out, which is the workable
  reading. The one-pass sharing-out sometimes ends one share (five passages) below the best possible assignment:
  family 1 without the cap, half A, 80 against 85; family 4 without the cap, halves A and B, 70 against 75.
- **Which window is tried.** At each starting sentence, the script tries only the longest window of two to four
  sentences that fits the length rule, which is how this count reads "as many as fit". If every window that fits
  were tried, the no-cap halves would rise from 80 and 70 to 90 and 90 in family 1, and from 70 and 70 to 75 and 75
  in family 4 (measured by the check). The reserve slices and the results under the specification's rules do not
  change.
- **Half B's seed.** The order in which half B's articles are shared out uses the generation seed, which is fixed
  at registration. The count uses 3 in its place, so half B's figures could move by about one share either way.
- **Rounding the cut.** Section 2 says 15%, but not how a fraction is rounded. For the 30 books, 15% is 4.5. The
  script rounds half to the even number, giving 4 books (40 passages); rounding half up would give 5 (50
  passages). For the 562 articles the question does not arise (84.3 rounds to 84 either way).

## John's rulings (2026-12-11)

John ruled on all three questions below on 2026-12-11: "Drop the rarity rule" (option a), "Yes, reword it" and
"Round up to 5". They are written into the item authoring specification as section 19, with the supply measured
under them.

## What waited on John

Two rulings, both changes to fixed rules.

1. **The language families' supply.** Under the specification's rules, both families fall far short after the two
   relaxation steps, and section 4 sends the design back to John. The options:
   - **(a) Recommended: drop the Zipf cap, keep the no-copy rule and matching at 2.0, and keep the slices as cut.**
     Halves A and B have 80 and 70 passages in family 1, and 70 and 70 in family 4. Step 0's reserve sample would
     have 30 passages in family 1 and 20 in family 4, in place of about 40. Step 0 only estimates variance and
     runs the checks, so a smaller sample there costs precision in the estimates, while the halves, which carry
     the test, keep their size.
   - **(b) The same, with a 25% reserve slice.** Step 0 gets 45 and 30, but half B falls to exactly 60 in both
     families.
   - **(c) Keep the rules.** The two language families leave the pool, only families 2 and 3 remain, and the
     design needs at least three, so the test cannot run as designed.

   What the cap was for, and why (a) keeps that protection: the cap kept common words such as "Le" or "Der" out of
   the answers, because such a word nearly always appears in the passage, where the model could copy it. The
   no-copy rule is still applied to every candidate, so a common word that appears in the passage is still
   rejected. A common word that does not appear is allowed, and the routine room rule in step 0 checks whether
   such answers can be got without the passage.
2. **Family 2's further-step task line.** Reword it to "Count the characters in the first line of the passage, ...",
   so that the line no longer fails every item by itself. Nothing else about the item changes.

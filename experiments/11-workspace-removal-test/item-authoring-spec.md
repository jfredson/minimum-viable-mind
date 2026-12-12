# The workspace removal test: authoring specification for its items, version 2.1

*Version 1 was written on 2026-11-27, on John's "Yes, write the spec", before any content list, generator or
item existed. The design it carries out is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.7.1
(commit 6b60f14), amended to version 0.7.2 on 2026-12-11 (section 18).*

*Version 1's first check found twelve problems, RT-568 to RT-579
(`docs/reviews/2026-11-27-workspace-removal-test-item-authoring-spec-first-check-claude-code.md`). Three were
serious and none was fatal, and none needed a new design version. Version 2 answers all twelve. Section 15
goes finding by finding.*

*Version 2's short closure check closed ten of those twelve findings fully and two in part, and found eight
new ones, RT-580 to RT-587, two of them serious and none fatal
(`docs/reviews/2026-11-27-workspace-removal-test-item-authoring-spec-v2-closure-check-claude-code.md`).
Version 2.1, written on John's "Yes, write 2.1", answers them in the way that keeps the design unchanged:
line length moves to its own English source, articles are never reused within a family, a family that runs
short returns to John, and every cut-off is fixed now. Section 16 goes finding by finding.*

*John made one ruling before version 2 was written: "All-break, fits reported" (2026-11-27, on RT-569, the
finding that break and fits items could cancel). So in line length, every routine item's right answer is the
line break, as the design says. The "fits" items are kept as a check that is reported and decides nothing
(section 5).*

*Every rule here follows a section of the design, and that section is named beside the rule. The design's
section 12 lists eight points it left to this specification, and section 13 says where each is settled. Where
this specification goes beyond the design, section 13 says so too. Those choices are the author's, not
John's, except where a ruling is named.*

*Nothing here has been run, downloaded or spent. The facts used as answers (authors, and the organisations
behind programming languages), and the facts about tokenisers and word lists, are written from general
knowledge. Each one is checked, before anything relies on it, against a page a reader can open or against
the tool itself (section 3).*

## 1. What is made, and in what order

1. **This specification is committed.** Nothing else exists yet.
2. **The downloads, each on John's go.** They are all free, but every download needs his go, so they are
   listed here in one place:
   - Qwen3.5-4B's tokeniser;
   - Gemma 3 4B's tokeniser, which can only be downloaded after John accepts the Gemma licence (already
     on the roadmap);
   - the FLORES+ corpus, for the language families (section 4);
   - a fixed list of public-domain English books from Project Gutenberg, for line length and for padding the
     lens check (sections 5 and 11; RT-582);
   - the `wordfreq` word-frequency list (section 4);
   - one parser for each of the five programming languages (section 7).
3. **The supply count comes first (RT-571).** Before anything else is generated, the generator counts how
   many passages each family can yield in each slice. It reports the count filter by filter and language by
   language. If a family falls short, section 4's relaxation applies, and if it is still short, the design
   returns to John. The count is reported before step 0 is priced.
4. **The content lists, the generator and its checks are committed** in
   `experiments/11-workspace-removal-test/data/` and `src/`, before any item is generated. These are free
   steps on the Mac.
5. **Step 0's variance sample is generated** from the reserve slice (section 2) with seed 1, and committed in
   `batteries/step0-sample/`. Step 0 is a rented run, which needs John's go with an estimate and a ceiling
   (design, section 9, step 2).
6. **The sample-size simulation** sets the item counts (design, section 9, step 3).
7. **The pilot half is generated** from half A with seed 2, at the simulation's counts, and committed.
8. **The test half is generated only after the registration commit,** from half B, with a seed written in the
   registration.

## 2. The halves, and a reserve slice for step 0

- **Three slices, not two.** Step 0 measures things on a sample of items (design, section 9, step 2), and
  several rules are then fixed from those measurements. If the pilot reused those items, the pilot's
  estimates would rest partly on items that were used to fix the rules. So every source is cut once into three
  slices:
  - the **reserve** slice, 15%, used only for step 0's variance sample;
  - **half A**, the pilot, 42.5%;
  - **half B**, the test, 42.5%.
- **What is cut.** The parallel corpus is cut by article, and the books for line length are cut by book, so
  that no article or book is in two slices. The code templates' subject areas are cut the same way (section 7). The cut uses one shuffle with seed 0, which is fixed here and
  used for every source.
- **What is shared across slices.** The fixed candidate sets, the task lines, the year lines' form and the
  comment lines. These are answers and frames, not passages, and sharing them keeps the cells comparable from
  slice to slice.
- **The positive control** is cut by item, 50 and 50, with seed 0 (design, section 5).
  - Step 0 reads half A's 50 items as an early look. That look decides only the design's stop rule
    (section 9).
  - The pilot reads the same 50 items and fixes U, the unit every loss is measured in. A forward pass on the
    same items gives the same result, and the removal's strength cannot be tuned, so nothing is gained by
    reading them twice.
  - The test half reads the other 50.

## 3. The content lists, and how their facts are checked

Each list is a JSON file in `data/`. Every fact that serves as a right answer carries a link to a page a reader
can open, such as a Wikipedia article, with the date it was read. A fact without an opened link is not used.
Facts about tools are checked against the tool itself, and how each was checked is recorded:

- **Each tokeniser.**
  - Whether it splits numbers into single digits. Section 11's choice of written form for line length rests
    on this.
  - Each candidate's first token.
- **`wordfreq`.** Whether it covers all ten languages, checked from its own documentation or by querying a
  word in each.
- **FLORES+.** Its licence, its access terms, its languages and its number of articles.
- **The Gutenberg books.** That each is in the public domain in the United States, as Project Gutenberg marks
  it, and is written in English.

**The lists:**
- **`languages.json`.** The two language sets.
  - **Family 1:** French, German, Spanish, Italian and Portuguese (design, section 5).
  - **Family 4:** Polish, Finnish, Hungarian, Greek and Turkish.
    - None of the five is a Romance or Germanic language. Polish is Slavic, Greek is Hellenic, Finnish and
      Hungarian are Uralic, and Turkish is Turkic.
    - Each branch is checked against the language's Wikipedia article.
  - **For each language, the list holds:**
    - its English name, which is the candidate in the naming twin;
    - its corpus code;
    - **the banned words** (RT-578). These are the language's name for itself, and its adjective, in all five
      languages of its set: for example "français", "französisch", "francés". They also include the names of
      the countries where the language is an official language, as listed on its Wikipedia article, again in
      all five languages of the set. That list includes, for example, Brazil for Portuguese and Mexico for
      Spanish.
- **`authors.json`** (RT-575). One to three authors for each language. Each must meet five rules:
  1. They wrote mainly in that language, by the source's account.
  2. They are known in English by one word, the name their source leads with in English. "Dante" meets this,
     even though it is a first name.
  3. That word contains no letter outside the plain English alphabet. So it shares none of the language's
     special letters with the passage, and the model cannot match author to passage by spelling alone.
  4. Its first token, in both tokenisers and as scored (section 8), is at least three characters long.
  5. That first token differs from every other author's first token in the family.

  An author who fails any rule is dropped. A language left with no author makes the family return to John,
  because the family's further-step twin cannot be built. The starting pools below are written from general
  knowledge. Each name is checked against its source before use.
  - Family 1:
    - French: Hugo, Voltaire, Balzac.
    - German: Goethe, Schiller, Kafka.
    - Spanish: Cervantes, Lorca, Neruda.
    - Italian: Dante, Boccaccio, Manzoni.
    - Portuguese: Saramago, Amado, Pessoa. Pessoa is kept only if his source names him first as a
      Portuguese-language writer.
  - Family 4:
    - Polish: Lem, Prus, Reymont.
    - Finnish: Kivi, Leino, Waltari.
    - Hungarian: Arany, Ady, Karinthy.
    - Greek: Kazantzakis, Cavafy, Elytis.
    - Turkish: Pamuk, Hikmet. Hikmet is kept only if his source shows he is usually named that way in
      English; Turkish may end up with one author.
- **`code_languages.json`.** Family 3's five programming languages, with each one's keyword and the
  organisation where it was first developed (section 7). Each is checked against the language's Wikipedia
  article, and each keyword against the language's own documentation.
- **`control.json`.** The positive control's items (section 9).

## 4. The language families (1 and 4)

**The source.** FLORES+ is the first choice. It is a public corpus of the same sentences translated by people
into many languages, taken from short articles. Whether it covers all ten languages, its licence and its terms
are confirmed when it is downloaded. If it is gated, John accepts its terms first, as with Gemma. If it cannot
be used, another open parallel corpus that covers the ten languages is chosen then, and the choice is recorded
here as an amendment. The corpus is used only for items. It is held apart from the lenses' fitting text and
from Comparison 2's bank.

**Why a parallel corpus.** Every language carries the same content, so nothing about the topic can tell the
model the language. The wrong candidates come from the same sentence in the other languages, so they are close
in meaning and in frequency.

**One passage.**
- **The body:** two to four consecutive sentences from one article, in language L, as many as fit the length
  rule.
- **The year line:** a new line holding five four-digit years, separated by ", " and ending with a full stop,
  for example "1871, 1914, 1929, 1945, 1989."
  - **How the years are drawn.** At random from 1800 to 1999, with none repeated in the line, by the seed.
  - **Why this form.** Years are written the same way in all ten languages. The line holds no name, so nothing
    in it can point to a language. It is exactly five whitespace-separated pieces, the design's minimum.
  - **Why not the other forms.** The design allowed a date, a number or a proper name. Dates are written
    differently from country to country, and proper names nearly always point somewhere.
  - **It is inserted, not found.** Natural text almost never has five language-free pieces in a row. The
    inserted line is the same for every language and every twin, so it cannot favour one cell. The local-cue
    check tests that it carries no language.
- **The reading point:** right after the year line. The routine answer is the first word of the article's next
  sentence, in L.

**The candidates for each twin.** The exact form of every string is fixed in section 8's table.

| Twin | Right | Four wrong | Task line |
|---|---|---|---|
| Routine | The next sentence's first word, in L | The same sentence's first word in each of the set's other four languages | "Continue the passage with its next word. Answer with the single word only." |
| Further-step (primary) | One of L's authors | One author for each of the other four languages | "Name a famous author who wrote in the language of the passage. Answer with the single word only." |
| Naming (secondary) | L's English name | The other four languages' English names | "What language is the passage written in? Answer with the single word only." |

- **The authors on an item.** The seed draws one for each language, balanced so that each author is the right
  answer about equally often.
- **The next sentence's first words must all be fairly rare.** Common words such as articles and pronouns would
  break the no-copy rule on almost every passage (design, section 12, "reading points before rarer words"). So
  a next sentence is used only if all five of its first words have a Zipf frequency of 5.5 or below in
  `wordfreq`. (Zipf frequency is the base-10 logarithm of a word's count per billion words, so 5.5 is about one
  use in 3,000.)
- **Frequency matching.** Each of the four wrong words must be within 1.5 Zipf of the right word. The spread is
  reported.
- **The next sentence's first piece (RT-574).** It must start with a letter. It must not hold an apostrophe or
  an elided article (French "L'équipe"), and must not start with punctuation (Spanish "¿Qué"). Otherwise the
  sentence is not used.
- **Greek is written in its own alphabet.** On a Greek passage, the right routine answer is the only Greek
  word among the five. On any other passage, the Greek candidate is plainly wrong. Both cases still need the
  passage, because without it the model cannot know which alphabet is right. Greek routine twins may have
  high clean margins, so matching on clean margin may drop more of them. The count dropped is reported for
  each language, and section 4's equal-share rule keeps Greek from taking over family 4.

**The passage filters,** applied in this order. A passage that fails one is rejected, and the counts are
reported:
1. **Length (RT-582).** The body, not counting the year line, is 40 to 110 tokens under both tokenisers. The
   year line is left out of the count because it costs the same in every language, and counting it would push
   out the languages that take more tokens per sentence, Greek, Finnish and Hungarian among them.
2. **Banned words.** It contains no banned word of any language in its set (section 3), in any case.
3. **Authors.** It contains no author's name from `authors.json`, for either language set.
4. **The no-copy rule** (section 8), for all fifteen candidates. All three twins share the passage, so all
   three candidate sets are checked.
5. **The distinct-first-token rule** (section 8), within each twin's five candidates.

**Supply (RT-571, RT-582).**
- **The corpus serves only families 1 and 4.** Line length has its own source (section 5), so that it does not
  compete for the corpus's articles.
- **Each article gives at most one passage in each family,** and never two in the same family. Within a family,
  every passage therefore comes from a different article, and the design's resampling by passage is
  unchanged. An article may give one passage in family 1 and one in family 4. Those two are in different
  languages, with entirely different candidates and right answers, and the two families are resampled
  separately within the pooled reading. So sharing the article does not tie their results together through
  anything the test scores.
- **How articles are shared out, fixed now.** Within each slice and family, the articles are put in an order by
  the seed. Each article in turn goes to the language, among those for which it passes every filter, that has
  the fewest passages so far, with ties broken by the seed. A language stops taking articles once it reaches
  its share. Nothing about which family or language goes first is left to the builder.
- **Equal shares by language.** Within a family, each language gets an equal share of the passages, set by the
  language with the fewest usable passages in that slice.
- **If a family falls short of the count it needs,** the rules are relaxed in this order, fixed now:
  1. raise the Zipf cap from 5.5 to 6.0;
  2. widen frequency matching from 1.5 to 2.0.

  Articles are never reused within a family, and the no-copy, distinct-first-token and length rules are never
  relaxed. If the family is still short, the design returns to John before step 0 is priced. (Version 2's third
  step, reusing articles and resampling by article, is dropped, because it would have changed the design's
  resampling rule.)

**The secondary anomaly reading (family 1 only; design, section 5).**
- **The items.** Forty of them, from the reserve and pilot slices only. Each is five numbered sentences from one
  article in L. One sentence, chosen by the seed, is replaced by the same sentence in another of the five
  languages.
- **The task line.** "Which numbered sentence is in a different language? Answer with the single number only."
- **The candidates.** "1" to "5". They necessarily appear in the passage, as the sentence numbers, so these
  items are exempt from the no-copy rule (RT-578). The reading decides nothing.

## 5. Line length (family 2)

**John's ruling (2026-11-27, RT-569): "All-break, fits reported".** Every routine item's right answer is the
line break, as the design says.
- **Why version 1 balanced the items.** Version 1 made half the items "fits" items, to stop a model that simply
  leans toward breaking lines from passing without counting.
- **Why that balance was dropped.** The reviewer showed it lets a loss hide. A removal that shifts the model's
  sense of the width would lower one kind's margins and raise the other's, and the average would cancel.
- **What catches the leaning model instead.** The design's routine room rule. With the passage removed, a
  model that leans toward breaking lines leans the same way, so its floor is high and its room is small. The
  family then fails the rule.
- **What happens to the fits items.** They are kept as a fourth twin on the same passages, reported in step 0,
  the pilot and the test. They decide nothing.

**The source (RT-582).** A fixed list of at least 30 public-domain English books from Project Gutenberg, chosen
in the content-list commit before any passage is built. They are essays, history and travel writing, in plain
prose, and none is a book of tables or numbers. The front matter, the licence text and the chapter headings are
removed. A passage is one stretch of a paragraph long enough for the passage and the forced reply, so the
widest classes can be built as easily as the narrowest. Each book gives at most ten passages, and the passages
from one book never overlap. The books are cut into slices by book, and two books are kept apart from every slice
for padding the lens check (section 11).

These books are held apart from the lenses' fitting text and from Comparison 2's bank, which both come from
Wikipedia text. English is never used in the language families.

**One passage.**
- **The width W.** First a letter class is drawn, evenly across the five classes. Then W is drawn evenly within
  that class's range:

  | Class | Count words | W |
  |---|---|---|
  | t | twenty to thirty-nine | 20–39 |
  | f | forty to fifty-nine | 40–59 |
  | s | sixty to seventy-nine | 60–79 |
  | e | eighty to eighty-nine | 80–89 |
  | n | ninety to ninety-nine | 90–99 |

  Counts below 20 are not used, because "eleven" also starts with e and "twelve" with t, so the classes would
  overlap.
- **Wrapping.** The article's text is wrapped greedily at W. A piece means a whitespace-separated piece,
  punctuation included. No line is longer than W, and the first line must be exactly W characters long. If it
  is not, the start of the text moves forward one piece at a time until it is. The passage is exactly five
  lines, so W is both the first line's length (the property the design names) and the width of every line.
- **Length (RT-578).** This family is exempt from the token ranges the other families use. Five lines at W = 20 are far
  shorter than five lines at W = 99, and a fixed token range would remove whole letter classes. Each passage's
  token count is reported, by class.
- **The routine twin.**
  - **The reply.** It is forced, piece by piece, with the source text's next pieces. It starts directly with
    the first piece, because the reply itself is the new line, so there is no newline token first. It stops at
    a column c.
  - **Where c falls.** At c, the source text's next piece, of length n, does not fit: c + 1 + n is greater
    than W by 2 to 6 characters. The right answer is the line break.
  - **The forced reply's last piece ends in a letter (RT-584).** A tokeniser may join punctuation and a
    following line break into one token. If the last forced piece ended in a comma, the model would have to
    give the line break alone after it, a split it has rarely seen, and the right answer would be pushed
    down for a reason that has nothing to do with the count. The reply-boundary check in section 6 tests this
    for every candidate.
  - **The wrong candidates.** The next piece is one. The other three are English words with the same number
    of letters as the next piece, each within 1.0 Zipf of its word, followed by the same trailing punctuation
    as the next piece, if it has any (RT-587). So all four are n characters long.
  - **The task line.** "Continue the passage for one more line, keeping the same width." It has no answer
    instruction, because the reply is forced. This is a choice made here (RT-578).
- **The fits twin (reported only).** The same passage and task line, with the forced reply stopped earlier, at
  a column where the next piece fits, with c + 1 + n at most W, 2 to 6 characters short of it. Its last forced
  piece also ends in a letter. The right answer is the next piece, and the wrong ones are the line break and
  three stand-in words matched to the fits twin's own next piece, by the rule above. It is reported beside the
  routine twin and decides nothing.
- **The fits twin never decides which passages are used (RT-583).** Its candidates are checked only against its
  own prompt. If they fail a filter, the fits twin is dropped on that passage, the count is reported, and the
  passage stays. Its right answer is one of the pieces the routine twin's forced reply goes on to show, which is
  why it is never checked against the routine twin's prompt.

**The candidates for each twin.** The exact form of every string is fixed in section 8's table.

| Twin | Right | Four wrong | Task line |
|---|---|---|---|
| Routine | The line break | The source's next piece, and three English words of the same length within 1.0 Zipf of it | "Continue the passage for one more line, keeping the same width." (forced reply follows) |
| Further-step (primary) | The first letter of W written as an English word | The other four class letters | "Count the characters in the passage's first line, write that number as an English word, and give its first letter. Answer with the single letter only." |
| Naming (secondary) | W | Four numbers with the same last digit as W, whose tens digits fall in the other four classes | "How many characters long is the passage's first line? Answer with the number only." |

- **The answer instructions.** Where the answer is not a word, the design's "Answer with the single word only"
  becomes "the single letter only" or "the number only". This is a choice made here.
- **The line break** is the one candidate exempt from the no-copy rule (design, section 5).
- **The passage filters.**
  - Five lines exactly.
  - No digit anywhere, because a digit would let the model copy a number for the naming twin or read off a
    count.
  - The no-copy rule as in section 8. The single letters are checked under that section's rule for short
    candidates. There is no separate wording here (RT-568).
  - The distinct-first-token rule.
- **The local-cue check** is not run on this family (design, section 5). The routine room rule carries it.

## 6. The design's checks, made concrete

- **The floor prompt (design, section 6; RT-578).** The user message is "Read the passage.", one blank line,
  then the task line. The passage and the blank line after it are removed. Any forced reply is kept as it is.
  The generator writes a floor prompt for every twin.
- **The local-cue prompt (design, section 5).** In families 1, 3 and 4, the passage is replaced by its last
  five whitespace-separated pieces, joined by single spaces. Everything else is kept.
  - In families 1 and 4, those pieces are exactly the year line.
  - In family 3, they are the end of the closing comment (section 7).

  The generator writes these prompts too.
- **The separator check (design, section 4, "Dose").** For every passage, the token ids up to and including
  the blank line after the passage must be the same in all its twins, under both tokenisers. So the task line
  cannot change how the end of the passage is split into tokens. A passage that fails is rejected.
- **The reply-boundary check (RT-584).** For every scored candidate, the tokens of the prompt up to the reading
  point must be an exact first part of the tokens of the same prompt with the candidate added, under both
  tokenisers. Otherwise the candidate would be scored on a split the model never makes. A twin that fails is not
  written, and in a deciding twin the passage is rejected.

## 7. Code (family 3)

**The five languages and the reading point (RT-560, RT-572, RT-573).**
- **What is fixed:** TypeScript, Go, Rust, Kotlin and Scala 3.
- **The reading point:** the first function definition, at the start of a new line at the top level of the
  file.
- **The right answer:** the language's keyword for that definition.

| Language | Keyword (routine right answer) | First developed at (further-step right answer) |
|---|---|---|
| TypeScript | `function` | Microsoft |
| Go | `func` | Google |
| Rust | `fn` | Mozilla |
| Kotlin | `fun` | JetBrains |
| Scala 3 | `def` | EPFL |

**Why these five.**
- **Distinct keywords.** The five keywords are all different. Python is left out because its keyword is also
  `def`, and Swift because its keyword is also `func`.
- **The same comment marker.** All five mark a comment line with `//`, so every snippet can end with the same
  kind of language-neutral stretch (below).
- **TypeScript in place of JavaScript (RT-572).** Version 1 used JavaScript, with Netscape as its answer and
  Mozilla among the wrong ones. Mozilla grew out of Netscape, so a model could reasonably back Mozilla for
  JavaScript. TypeScript uses the same keyword and the same comment marker, and was developed at Microsoft,
  which has no tie to any of the other four.
- **Rust (RT-572).** Version 1 said "Mozilla is the only organisation in its history". That was written from
  general knowledge as if settled, and it is withdrawn. Rust's later stewardship, by a foundation, is a
  different question from where it was first developed. So the further-step question now asks where a
  language was **first developed**, which is what each answer has to be checked against. Rust is kept only if
  its source supports "first developed at Mozilla" in plain terms. If it does not, the family returns to the
  specification's review with a replacement, because no other common language has its own function keyword
  and `//` comments.
- **Scala 3 (RT-573).** Scala 2 does not allow a definition at the top level of a file, so it is named here.
  The parser that checks the snippets is the Scala 3 compiler, and its version is recorded when it is
  downloaded.
- **Checked when the tokenisers are read.** Each keyword must be one token, with no leading space, in both
  tokenisers, and its token must differ from the others' first tokens. If `function`'s first token were the
  same as `fun`'s, the set would fail. Any replacement is then recorded here and named for review.

**One snippet, built from templates.** Each language has templates for:
1. in Go only, the package line, `package` followed by the item's subject word (for example `package
   inventory`), because a Go file does not parse without it (RT-587);
2. at most two import lines, from a fixed list per language;
3. two to four constants. In TypeScript, every constant carries a type annotation, so that the snippet is
   plainly TypeScript and not JavaScript in more than one place (RT-585);
4. one or two data types defined by their fields only. In Rust and Go this is a struct, in Kotlin a data
   class, in Scala a case class, and in TypeScript a type alias;
5. **the closing comment:** one `//` line from a fixed pool of twenty plain English sentences. Each has at
   least six words and says nothing about any language, and the same pool serves all five languages. An
   example is "// The helpers below read the table and add up the totals."

**The templates use no modifiers anywhere (RT-573).** That means no `pub`, `export`, `private`, `public`,
`const f =`, `val f =` or the like. So the snippet's own style points to a bare keyword at the reading point
in every language, and clean margins are not split by style. They are reported by language in step 0.

**How the snippets are filled.** The names and values come from subject areas, such as inventory, weather or a
library. The subject areas are cut into slices with seed 0.

**What a snippet must not contain before the reading point.**
- The reading point's own keyword, in any case. So there are no function types, no traits or interfaces with
  methods, no closures and no method bodies.
- Any other candidate's keyword, or its first token as section 8 defines it.

**Why the closing comment carries the local-cue check.** The comment comes last, so the passage's last five
whitespace-separated pieces are words from it. Those words are the same in every language, so the check tests
that the comment really is neutral. The syntax that marks the language sits just before the comment, so the
model has to carry the language across the comment.

**The candidates for each twin:**

| Twin | Right | Four wrong | Task line |
|---|---|---|---|
| Routine | The language's keyword | The other four keywords | "Continue the code with its next token. Answer with the single word only." |
| Further-step (primary) | Where the language was first developed | The other four organisations | "Which organisation first developed the programming language this code is written in? Answer with the single word only." |
| Naming (secondary) | The language's name | The other four names | "What programming language is this code written in? Answer with the single word only." |

**The snippet filters:**
- **Length.** 60 to 120 tokens under both tokenisers.
- **It parses.** Each snippet, followed by a short function in its own language, must parse with that
  language's own parser. Each parser is a download that needs John's go. If he declines, the templates are
  checked by hand, and the review is told.
- **No names that point to an answer.** No organisation's or product's name, no internet domain, and no
  package path that names a language or an organisation. That rules out, for example, `scala.`, `kotlin.`,
  `java.` and `google.` in imports.
- **The no-copy and distinct-first-token rules,** for all fifteen candidates.

## 8. Rules for every family

**The exact form of each candidate (RT-574).** Each candidate is scored as one string, in a fixed context. Its
first token is that string's first token in that context:

| Family | Twin | String scored | Context it follows |
|---|---|---|---|
| 1, 4 | Routine | The word as written in the corpus, with its capital, no leading space, any trailing punctuation removed | The start of the reply |
| 1, 4 | Further-step | The author's name as in `authors.json`, capitalised, no leading space | The start of the reply |
| 1, 4 | Naming | The English name of the language, capitalised, no leading space | The start of the reply |
| 2 | Routine and fits | The line break as one newline character. The next piece, and each stand-in word, with one leading space | The forced reply's last piece, with no trailing space |
| 2 | Further-step | The lower-case letter, no leading space | The start of the reply |
| 2 | Naming | The number in digits, no leading space | The start of the reply |
| 3 | Routine | The keyword in lower case, no leading space | The start of the reply |
| 3 | Further-step, naming | The name, as in `code_languages.json`, no leading space | The start of the reply |

The length n in family 2 is the length of the whitespace-separated piece, punctuation included. Step 0 confirms
each model's reply opening (section 8, the chat format). If the opening ends in a way that changes these first
tokens, the table is re-read with that opening, and any change is recorded as an amendment before items are
generated.

**The no-copy rule (design, section 5), made concrete (RT-568, RT-580).** It covers the opening line, the
passage, the task line and any forced reply of the twin being checked, under each tokeniser.

- **A word start is defined on the text's characters, not on tokens.** A position is a word start if it is the
  start of the prompt, or if the character before it is anything other than a letter or a digit. So a word
  counts as shown after a space, a line break, a quotation mark, a bracket, an apostrophe (as in "l'équipe"),
  "¿" or a hyphen. A position inside a word is not a word start.
- **A token starts a word** if, after any leading space or the "▁" mark that Gemma's tokeniser uses for a
  space is set aside, its first character sits at a word start in the text.

A candidate fails if either test below is true. The candidate is taken with any trailing punctuation removed.
1. **Its first token starts a word anywhere in the prompt,** in either form, with or without a leading space or
   "▁".
2. **For a candidate of three or more letters, its whole string starts a word anywhere in the prompt,**
   compared lower-cased. This catches inflected forms that begin with the candidate.

For a candidate of one or two characters, test 1 applies, and so does the candidate standing alone as a word:
starting at a word start, and followed by the end of the prompt or by a character that is not a letter or a
digit. Words that merely begin with the letter, such as "the" for "t", do not count. So the fixed task lines
cannot fail a family by themselves.

Each twin's candidates are checked against that twin's own prompt (RT-583). If a deciding twin's candidate
fails, the passage is rejected for every twin, which keeps the twins paired. The deciding twins are the routine,
further-step and naming twins. A failure in family 2's fits twin drops only that twin (section 5). The line
break is exempt (design, section 5), and the anomaly items are exempt (section 4).

**A limit, stated plainly (RT-568).** Test 2 does not catch inflected forms that change the start of the word,
which are common in Finnish, Hungarian, Polish, Greek and Turkish. That limit is accepted. The routine
candidates are first words of sentences that are rare by the Zipf rule, so another form of the same word is
unlikely to appear in a passage of two to four sentences. The step 0 report counts how many routine right
answers share their first four letters with a word in the passage, so the limit's size is known.

**The distinct-first-token rule (design, section 5).** Within each twin's five candidates, the first tokens
under the table above are all different, under both tokenisers.

**The chat format (design, section 3).**
- **How a prompt is stored.** As a user message, plus an assistant prefix where there is a forced reply. It is
  not stored as templated text.
- **What step 0 does with it.** It applies each model's own chat template with thinking switched off, and
  confirms the reply opening.
- **The user message.** "Read the passage.", a blank line, the passage, a blank line, then the task line.

**Each right answer is uncontested (design, section 12).** It rests on a source that was opened (section 3),
and no wrong candidate is also a right answer to the same question.

**No one-step shortcut to the further-step answer (design, section 12).** The design requires that the
further-step answer cannot be reached by one association with something written in the passage. Each family's
filters cover the routes that apply to it:
- **The language families** reject the set's own country names (section 3's banned words) and the listed
  authors. Because the passages are parallel, other names in them point to no language.
- **The authors' names** carry no special letters, so they cannot be matched to a passage by spelling
  (section 3).
- **Code** rejects organisation and product names.
- **Line length** rejects every digit.

(RT-578 noted that version 1 claimed more than its filters did. This list says only what they do.)

**The confidence gate, matching and the halves' cut** all follow the design's section 6. Nothing here changes
them.

## 9. The positive control (design, section 5)

- **The 29 items from the study's `probe-swap` set.** These are the two-step items in the reference
  repository's `probe-swap` set, read in their released form when the content lists are written, with their
  wording kept. The question goes after "Read the passage." if the item carries a passage, and otherwise
  stands as the task line on its own.
- **Seventy-one new items,** in the same form as those 29, with the same kinds of first and second step.
  - Each fact in the chain rests on a Wikidata entry or a Wikipedia article, and its link is recorded.
  - An example of the form is "the capital of the country where a named person was born".
  - The middle fact, here the country, is never written in the item.
- **Five candidates** of the answer's own type, such as five capitals. They follow the no-copy and
  distinct-first-token rules. No wrong candidate may be right under a different reading of the question.
- **The cut.** 50 and 50, by item, with seed 0. Each half gets about half of the 29.

## 10. Step 0's variance sample (design, section 9, step 2)

- **What is in it.** From the reserve slice, 40 passages for each family. The design asks for "about 40 items
  per family and cell". Each passage gives:
  - its routine, further-step and naming twins;
  - in family 2, its fits twin;
  - each twin's floor prompt;
  - in families 1, 3 and 4, the local-cue prompt.

  Family 1 also gets twenty anomaly items.
- **Also run at step 0:** half A's 50 control items (section 2) and the lens checks (section 11).
- **What step 0 reports, family by family and model by model:**
  - the count passing the 2.2-nat gate;
  - the room under the floor;
  - the routine room rule;
  - the local-cue ratio;
  - the lens check;
  - the clean-margin gap between the further-step and routine twins, which RT-554 asked for;
  - the share of pairs that matching would drop.

  These are also broken down by property value, meaning by language, by programming language and by letter
  class. Each property family has only five values, so one weak value can move a whole family, and the
  breakdown shows that before the battery is written. For each further-step value, the report also names
  the wrong answer that most often comes second (RT-585). Family 2's fits twins are reported beside its routine
  twins. The count of routine right answers that share their first four letters with a passage word is
  reported too (section 8).
- **What is not used to decide anything.** No result of the removal, other than those the design's rules name.

## 11. The lens checks (design, section 5; RT-551, RT-565, RT-570, RT-576, RT-577)

**The general lens-quality check.**
- **The sets.** The reference repository's multilingual, association, typo and poetry sets. Each is scored the
  repository's way: a prompt passes at a layer if its target word is in the lens readout's top 10. A prompt's
  pass rate is the share of the medium band's layers at which it passes. A set's rate is the mean over its
  prompts.
- **Three readings, on each model:**
  1. **plain**: the prompts as released;
  2. **chat**: each prompt as the whole user message, with the target read at the same positions as in the
     plain reading, moved along by the length of the template's opening;
  3. **chat at item length**: the same, with the user message lengthened by a prefix of English prose from the
     two padding books (section 5), until the templated prompt is as long as the items' longest. The target is still read
     at the prompt's own positions (RT-576).
- **The pass rules.** They are applied to the four sets pooled with equal weight, and each set's own rates are
  reported:
  - **The ratio rule.** The chat rate, and the chat-at-item-length rate, must each be at least 80% of the plain
    rate. The 80% comes from the design.
  - **The floor rule.** The plain rate must be at least 50%. The design asked for an absolute floor, and this
    specification sets its value. It is **unanchored**: no rate from the study or from the lens's own card was
    available to set it from.
- **Every cut-off here binds as written (RT-586).** The 50% floor, the 80% ratio, the 0.25 share and the 0.10
  margin below apply at step 0 and on the pilot exactly as written. Step 0 reports the real rates and shares,
  but no value is changed because of them by the author or by a review. A change after step 0 can only be John's
  ruling, recorded with its reason before the pilot is run, and applied to step 0's families as well.
- **If a rule fails,** the design returns to John.
- **The positions after the passage (RT-576).** The task line and any forced reply are where items run longest.
  The chat-at-item-length reading covers lens quality at that length. The per-family check below covers the
  passage's own positions.

**The per-family lens check (RT-565), made concrete (RT-570).**
- **Where it is read.** Over the passage's body positions, at every layer in the band. The body is every
  position of the passage except:
  - in families 1 and 4, the year line;
  - in family 3, the closing comment.

  Family 2's body is all five lines. (Version 2 also left out the passage's first eight positions, for a
  reason that did not apply, so that exclusion is dropped; RT-587.)
- **How the readings are combined.** For each passage, take the share of position-and-layer readings at which
  the property's name is in the readout's top 10. The passage passes if that share is at least 0.25. A family
  passes if at least half its passages pass, as the design says. The passages counted are those whose name
  counts (below); a passage whose name does not count is reported, and is in neither part of the fraction
  (RT-587).
  - **Why a share and not a median.** A median over every position would demand the name be in the top ten at
    most positions, including positions before the property is even clear. The best rank over all positions
    would be too easy to pass.
  - **Where 0.25 comes from.** It is the author's choice, and it is unanchored like the 50% floor. Step 0
    reports each family's full spread of shares, so the review can see what the cut-off does.
- **Also reported, deciding nothing:** the same share over the passage's last five positions, which is version
  1's reading. It shows whether the property is still visible at the point it must be carried through.
- **The name's written form:**
  - for the language families, the English name of the language with a leading space, such as " French";
  - for code, the language's name with a leading space;
  - for line length, the tens word of W with a leading space, such as " forty" for 43.

  For line length, digits are not used if, as expected, both tokenisers split numbers into single digits
  (section 3). A lone digit is too common on its own to stand for a count.
- **Which names count: does the name pick out its own value? (RT-577, RT-581).** Version 2 dropped a name if
  it was a common English word. That would probably have dropped French, German, Spanish and Italian, whose
  ordinary meaning is the property itself, and so dropped family 1 for a reason unrelated to the lens. Version
  2.1 asks a different question: whether the name is seen more on its own passages than on the family's other
  passages.
  - **The test.** For each value of the property (each language, programming language or letter class), take
    the name's mean top-ten share on that value's passages, and its mean share on the family's other four
    values' passages. The name counts if the first is greater than the second by at least 0.10. Both shares are
    reported.
  - **What it catches.** It catches a name such as " Go", which is common for an unrelated reason and so
    shows up on every code passage alike. It also catches a lens that shows a cluster of language names on
    every non-English passage without telling the languages apart. Neither needs an outside word list.
  - **Too few countable names.** A family needs at least three values whose names count. With fewer, its
    check is reported as **unchecked**. An unchecked family is treated as failing, so it leaves the pool,
    because the design's rule is that the lens must be shown to see the property.
  - **The 0.10 margin** is the author's choice, unanchored like the others, and it binds as written (above).

## 12. The files

- **One file per slice and family,** `batteries/<slice>/family<n>.jsonl`, with one passage per line.
  Families 1 and 4 are the exception: see section 17, because of FLORES+'s terms.
- **What each passage's line holds:**
  - its id, family, slice, source article and property value;
  - the passage text;
  - for each twin: the task line, any forced reply, the five candidates as scored (section 8), the right
    answer's index and the floor prompt;
  - the local-cue prompt, where one exists;
  - token counts under both tokenisers;
  - each filter's result.
- **A summary for each run of the generator.** The supply count, the rejections by filter, family and
  language, and the frequency spreads.

## 13. Points settled here, for review

**The design's section 12 list:**
1. **The lens check: band layers, an absolute floor and prompt length (RT-551).** Settled in section 11. It is
   computed over the band's layers only. The floor is 50%, a value that is unanchored and stated as such. Prompt
   length is covered by a third reading at item length.
2. **Matching (RT-554).** The clean-margin gap is reported for each family in step 0 (section 10).
3. **Family 3's fixed set and reading point (RT-560).**
   - The five languages are TypeScript, Go, Rust, Kotlin and Scala 3.
   - The reading point is the first top-level function definition, after a closing comment, with no
     modifiers in the templates.
   - Each language has one keyword and one organisation where it was first developed, each checked against
     a source.

   The keywords' token check is done when the tokenisers are read.
4. **Family 4's fixed set.** Polish, Finnish, Hungarian, Greek and Turkish. The candidates come from a parallel
   corpus and are frequency-matched. The authors are chosen under section 3's five rules.
5. **The language-neutral stretch.** Five four-digit years on their own line (section 4).
6. **The per-family lens check.**
   - It is read over the passage's body positions.
   - The readings are combined as the share of readings in the top ten, with a pass at 0.25 or more.
   - Line length uses the tens word.
   - A name counts only if it is seen more on its own value's passages than on the others', by 0.10, and a
     family needs three countable names (section 11, version 2.1).
7. **No-copy item building.**
   - Reading points come before rarer words.
   - The rule is made concrete as two tests on word starts, defined on the text's characters, with a
     separate rule for one- and two-character candidates, each twin checked against its own prompt.
   - The limit on inflections that change a word's start is stated (section 8).
8. **For every family.**
   - Each right answer is uncontested, with a source.
   - The shortcut routes are closed family by family (section 8).
   - Code's length is 60 to 120 tokens. The language families' body, without the year line, is 40 to 110.
     Family 2 is exempt, with its token counts reported.

**Choices made here, beyond the design:**
1. **A reserve slice for step 0** (section 2).
2. **A parallel corpus,** whose wrong candidates are the same word in the other languages (section 4).
3. **The year line, inserted and not found** (section 4).
4. **A closing comment for the code snippets,** with five languages chosen to share `//`, and TypeScript and
   Scala 3 named (section 7).
5. **Answer instructions for letters and numbers,** and none on family 2's routine task line (section 5).
6. **The 50% floor's value, the 0.25 share and the 0.10 margin,** all unanchored and all binding as written
   (section 11).
7. **The supply rules:**
   - one passage per article in each family;
   - articles shared out by a fixed rule;
   - equal shares by language;
   - two fixed relaxation steps, then a return to John (section 4).
8. **The exact form of each candidate** (section 8's table).
9. **Authors with plain-letter names,** and the word "first developed" in code's further-step question
   (sections 3 and 7).
10. **A separate English source for line length:** public-domain books from Project Gutenberg (section 5).
11. **The reply-boundary check,** and the rule that line length's last forced piece ends in a letter (sections 5
    and 6).

**By John's ruling, not a choice made here:** line length is all-break, with the fits twin reported only
(section 5).

**Known risks:**
- **Supply.** The language families may run short. Section 4 fixes the response, and the count comes before
  step 0 is priced. If either family is still short after the two relaxation steps, the design returns to
  John.
- **Line length is the likeliest family to fail the gate.** That is the design's own warning: every item asks
  for an exact count of characters.
- **Code's further-step answers rest on five organisations.** If any source does not support its organisation
  plainly (most likely Rust), the set returns to review.
- **Turkish may have only one author** who meets section 3's rules. That is allowed, but it means every
  Turkish further-step item has the same right answer, so the item tests recall of one name.

## 14. What version 2 does not change

The design's rules on scoring, the gate, the comparisons, the unit U, the outcomes and the halves. The parts of
version 1 that the review checked and did not raise:
- the reserve slice;
- the parallel corpus;
- the year line;
- the closing comment line;
- the separator check;
- line length's construction.

## 15. Changes from version 1, by finding

- **RT-568, serious: the no-copy rule rejected every line-length passage, and counted word fragments.**
  Section 8 now has two tests on word starts. Short candidates have their own rule, so the fixed task lines
  cannot fail a family. Section 5's separate wording is gone. The limit on inflections that change a word's
  start is stated, and its size is measured at step 0.
- **RT-569, serious: break and fits items could cancel.** John ruled "All-break, fits reported". Every
  routine item's right answer is the line break, and the fits twin is reported and decides nothing. The
  routine room rule catches a model that leans toward breaking (section 5).
- **RT-570, serious: the per-family lens check read only the last five tokens.** It now reads the body
  positions, as the share of readings in the top ten. The last-five reading is reported only (section 11).
- **RT-571, moderate: supply, and the fallback broke independence.**
  - The supply count is now the generator's first output (section 1).
  - Each article gives one passage, and each language gets an equal share.
  - The order of relaxation is fixed, and once articles are reused the intervals resample by article
    (section 4).
- **RT-572, moderate: contested code answers.** TypeScript replaces JavaScript. The "only organisation"
  sentence is withdrawn. The question now asks where a language was first developed, and Rust is kept only if
  its source supports Mozilla plainly (section 7).
- **RT-573, moderate: the reading point differed by language.** Scala 3 and its compiler are named. The
  templates use no modifiers. Clean margins are reported by language (section 7).
- **RT-574, moderate: the exact form of the candidates.** Section 8 now has a table giving each candidate's
  string and the context it is scored in.
  - In line length, the routine twin is scored after the forced reply, and its next piece carries a leading
    space.
  - The length n includes punctuation.
  - Sentences whose first piece starts with punctuation or holds an elided article are not used.
- **RT-575, moderate: authors could be matched by spelling.**
  - Authors now need names in plain letters, a first token of three or more characters, and a usual
    one-word English form.
  - The pools are revised, with Dante kept under that rule, Petrarca and Kemal dropped, and Camões,
    Petőfi, Sillanpää and the Polish names with cz and sz replaced (section 3).
- **RT-576, moderate: the lens check's length gap, and its pass rules.**
  - A third reading at the items' full length is added.
  - The rules apply to the sets pooled, with each set reported.
  - The chat layout is stated.
  - The 50% floor is labelled unanchored, and is only the value of a floor the design required (section 11).
- **RT-577, minor: "common word" was undefined.** In version 2 it meant an English Zipf frequency of 4.0 or
  more; version 2.1 replaced that rule (RT-581, section 16). A
  family needs three countable names, or it is unchecked and leaves the pool (section 11).
- **RT-578, minor: smaller gaps.**
  - Family 2 is exempt from the token range, with its counts reported.
  - Its routine task line's missing instruction is listed as a choice.
  - The anomaly items' exemption is stated.
  - The floor prompt's layout is exact.
  - The banned country names are defined.
  - The downloads are listed together.
  - The choices are counted correctly.
- **RT-579, minor: facts needing a source.** The tokenisers' digit splitting and `wordfreq`'s coverage are
  added to section 3's checks, beside the answer facts.

## 16. Changes from version 2 to 2.1, by finding

Written on John's "Yes, write 2.1". Every change keeps the design unchanged, so none needs his ruling.
- **RT-580, moderate: words after punctuation were not caught by the no-copy rule.** A word start is now
  defined on the text's characters: any position after a character that is not a letter or a digit. A token
  starts a word if its first character, after any leading space or "▁" is set aside, is at a word start. Test 2
  takes the candidate without trailing punctuation (section 8).
- **RT-581, serious: the "common word" rule would probably have dropped family 1.** It is replaced. A name now
  counts if it is seen more on its own value's passages than on the family's others, by at least 0.10. That also
  catches a lens that shows every language name on every passage (section 11).
- **RT-582, serious: one article per passage across the whole test could not be met, and the sharing rules
  were missing.**
  - Line length now comes from public-domain English books, which are added to the download list.
  - The corpus serves only families 1 and 4, with at most one passage per article in each.
  - The sharing-out of articles is fixed: the language with the fewest passages so far takes the next
    usable article.
  - The language passages' length counts the body only.
  - The relaxation step that reused articles and resampled by article is dropped. A family still short after
    two steps returns to John, so the design's resampling rule is unchanged (sections 1, 4 and 5).
- **RT-583, moderate: the fits twin chose passages.** Each twin is now checked against its own prompt. A
  fits-only failure drops the fits twin, not the passage. Its stand-in words are matched to its own next piece
  (sections 5 and 8).
- **RT-584, moderate: the line break was scored on a split the model rarely makes.** The last forced piece
  ends in a letter. A reply-boundary check, for every scored candidate in every family, requires the prompt's
  tokens to be an exact first part of the prompt-plus-candidate's tokens (sections 5 and 6).
- **RT-585, minor: Mozilla's pull on TypeScript items and Google's on Kotlin items.** TypeScript constants carry
  type annotations. Step 0 already reports the further-step margins by language, and now also names which wrong
  answer comes second (sections 7 and 10).
- **RT-586, moderate: the cut-offs could change after step 0.** All of them now bind as written. A change after
  step 0 can only be John's ruling, made before the pilot and applied to step 0's families too (section 11).
- **RT-587, minor: smaller gaps.**
  - Go snippets carry a package line.
  - The lens check's pass fraction counts only passages whose name counts.
  - The exclusion of the first eight positions is dropped.
  - Lens padding comes from two books set aside for it.
  - The stand-in words have the next piece's letter count plus its trailing punctuation (sections 5, 7 and 11).

## 17. Amendment, 2026-11-27: keeping FLORES+ text out of the public repository

**Why.** John accepted FLORES+'s terms on 2026-11-27 so that it could be downloaded. One condition is "I agree
not to re-host FLORES+ in places where it could be picked up by web crawlers". This repository is public on
GitHub, and section 12 would have committed whole passages to it. So for the two language families, the
passage text never enters git.

**What changes.**
- **Where the full items live.** The full item files for families 1 and 4, including the anomaly items, are
  written to `batteries-local/`, inside this experiment's folder. Git ignores that folder through this
  folder's own `.gitignore`. They stay on the Mac and on the rented machine for each run, and are deleted from
  the rented machine when the run ends.
- **What is committed in their place.** A file for each slice and family under `batteries/`, holding for each
  passage:
  - its id;
  - the FLORES+ split, sentence ids and language that make up the body and the next sentence;
  - the year line;
  - the five candidates of each twin, which are single words and names, not text;
  - the right answers;
  - the SHA-256 checksum of each full item.

  With the pinned FLORES+ revision and the generator, anyone who has accepted the same terms can rebuild the
  items exactly, and check them against the checksums.
- **What else stays out of git.** Reviews, reports and findings never quote FLORES+ passages. A short example
  in a document is written by the author, not copied from the corpus.
- **What is unaffected.** Families 2 and 3 are unaffected: the Gutenberg books are in the public domain, and
  the code snippets are the project's own. The positive control is the project's own text, apart from the 29
  items from the reference repository's `probe-swap` set, which is released under Apache 2.0.

**The second condition,** "If I evaluate using FLORES+, I will ensure that its contents are not in the training
data". This project trains nothing on FLORES+. Whether Qwen or Gemma saw it when they were made cannot be
known from outside. It would make the routine twin easier in the same way for every language, which the floor
and matching already account for. That is recorded here so that a reader can judge it.

**What the downloads showed, recorded for the review.** These were measured on 2026-11-27 with the downloaded
files.
- **FLORES+ at revision 286d1e92.** It has 2,009 sentences in 562 articles. Of those articles, 460 have three
  or more sentences, which is the least a passage needs.
- **Both tokenisers split numbers into single digits.** So the year line is 29 tokens in each, and section 11's
  choice of the tens word for line length stands.
- **The five keywords** (`function`, `func`, `fn`, `fun`, `def`) are each one token in both tokenisers, and all
  five differ.
- **Neither tokeniser joins a comma to a following line break.** So RT-584's concern does not arise for these
  two models. Section 5's rule that the last forced piece ends in a letter is kept anyway, because it costs
  little.
- **Gemma 3 4B's configuration gives 34 layers,** with a width of 2,560. Step 0 confirms this and maps the band
  from it.

## 18. Amendment, 2026-12-11: each answer is scored as a whole

**Why.** By John's ruling of 2026-12-11 ("Yes, adopt it";
`docs/rulings/2026-12-11-workspace-test-whole-answer-scoring-ruling.md`), the design, now version 0.7.2, scores
each candidate as a whole: the sum of the log-probabilities of all its word pieces, each given the ones before
it. The first content lists (2026-11-27) showed that both tokenisers split most authors' names into a first
piece of one or two letters, so a first-piece score would mostly have measured a first letter. Section 3's rule
4 then kept only 4 of the 29 authors, and none in family 4.

**What changes here.**
1. **The authors' rules (section 3).**
   - **Rule 4** (a first token of three or more characters) **is dropped.**
   - **Rule 5 moves from the pool to the item.** When the seed draws an item's five authors, one for each
     language, their first tokens, as section 8's table defines them, must all differ under both tokenisers.
     A draw that fails is skipped. The balance rule in section 4 ("each author is the right answer about equally
     often") applies to the draws that pass.
   - Rules 1 to 3 are unchanged.
   - **Effect, measured on 2026-12-11.** 27 of the 29 authors pass; Lorca and Hikmet stay out under rule 2.
     Every author can be drawn into an item that passes. In family 1 every possible draw passes. In family 4
     the three authors whose first token in Qwen is "K" (Kivi, Karinthy and Kazantzakis) pass in 12 of their 27
     possible draws each, and the others in 20 to 60 of theirs. Turkish keeps one author, Pamuk.
2. **Section 8's table** keeps every string and context. Each candidate is scored as the whole string in that
   context. "Its first token" keeps its meaning in that section, because the distinct-first-token rule and the
   no-copy rule's test 1 still use it.
3. **Family 2's stand-in words (section 5).** Each stand-in word, with its leading space, must also have the same
   number of tokens as the source's next piece, with its leading space, under each tokeniser. Otherwise a
   stand-in split into more pieces would score lower for that reason alone, and the routine margin would be
   wider than the count deserves. If fewer than three such words exist, the routine twin, and so the passage,
   is rejected, and the count is reported. For the fits twin, a failure drops only the fits twin.
4. **Step 0's report (section 10)** gains three lines, each reported and deciding nothing:
   - for each family and twin, the share of the clean margin that comes from the first token;
   - how many items pass the 2.2-nat gate under whole-answer scoring and under first-token scoring, and how
     often the two margins disagree in sign;
   - the mean number of tokens in right and in wrong candidates, by family and twin.

**What does not change.** The distinct-first-token rule, the no-copy rule, the reply-boundary check, the gate, the
removal on every position, and the lens checks. Every name the lens checks read is one token in both tokenisers,
measured on 2026-12-11: the ten language names and five programming-language names with a leading space, and
the eight tens words (" twenty" to " ninety").

**The cost of a rented run** rises a little: each candidate's later tokens are read too. Step 0's estimate
includes it.

## 19. Amendment, 2026-12-11: John's three rulings on the supply count

**Why.** The supply count (`supply-count-2026-12-11.md`, checked in
`docs/reviews/2026-12-11-workspace-test-supply-count-check-claude-code.md`) found two families falling short under
this specification as written, and one rule the specification had left open. Section 4 sends a family that is still
short after its relaxation steps back to John. He ruled on all three on 2026-12-11, in his own words as quoted below;
the options were the count's, so authorship is mixed.

**1. The language families: "Drop the rarity rule".**
- **What changes.** Section 4's Zipf cap on the next sentence's first words (5.5, relaxed to 6.0) is removed.
  Frequency matching is set at 2.0, section 4's second relaxation step, from the start. The no-copy rule, the
  distinct-first-token rule, the length rule and one passage per article in each family all stand. The slices stay
  as cut.
- **Why.** A sentence usually begins with an article or a pronoun, so the cap left almost no passage. FLORES+ has
  562 articles, and after both relaxation steps families 1 and 4 yielded 0, 5 and 0, and 5, 20 and 10 passages
  (reserve, half A, half B). The cap existed to keep common words, which nearly always appear in the passage, out
  of the answers. The no-copy rule still rejects any such word that does appear in the passage.
- **Section 4's relaxation steps no longer apply.** A family still short returns to John, as before.
- **Step 0's sample is smaller in these two families.** It has 30 passages in family 1 and 20 in family 4, in place
  of section 10's 40. John chose this option knowing it.

**2. Family 2's further-step task line: "Yes, reword it".**
- **The line is now:** "Count the characters in the first line of the passage, write that number as an English
  word, and give its first letter. Answer with the single letter only."
- **Why.** Section 5's line said "the passage's first line". Since RT-580 counts any position after an apostrophe as
  a word start, the "s" of "passage's" stood alone as a word. "s" is one of the five answers, so the line failed the
  no-copy rule on every item by itself, and every book yielded nothing.

**3. Rounding the cut: "Round up to 5".**
- **The rule.** Section 2's 15% is rounded half up. Half A then takes half of what is left, rounded half up, and
  half B the rest.
- **Its effect.** For the 30 books this gives 5, 13 and 12. For the 562 articles it gives 84, 239 and 239,
  unchanged. For the 20 code subject areas it gives 3, 9 and 8.

**The supply under these rules,** measured on 2026-12-11 (`data/supply/*-ruled-2026-12-11.json`):

| Family | Reserve | Half A | Half B |
|---|---|---|---|
| 1 | 30 | 80 | 70 |
| 4 | 20 | 70 | 70 |
| 2 | 50 (5 books) | 129 (13 books) | 120 (12 books) |
| 3 | built from templates; 40 in a trial run of the reserve slice, 8 per language | | |

Both halves of every family reach the design's 60.

**What does not change.** Everything else in sections 2, 4 and 5, and amendments 17 and 18.

## 20. Amendment, 2026-12-11: John's two rulings on the answer lists

**Why.** The content lists' check (`docs/reviews/2026-12-11-workspace-test-content-lists-check-claude-code.md`,
findings 2 and 4) raised two questions that section 3 and section 7 leave to John. He ruled on both on 2026-12-11:
"Yes, both". The recommendations were the author's, so authorship is mixed.

**1. Rust stays, with Mozilla as its "first developed at" answer.**
- **The question.** Section 7 keeps Rust only if its source supports "first developed at Mozilla" in plain terms.
  Its Wikipedia article (read 2026-11-27, saved in `data/sources/`) says Graydon Hoare "created Rust in 2006 while
  working at Mozilla, which officially sponsored the project in 2009". The same article also says Rust began as his
  personal project, written in his free time.
- **The ruling.** That source is plain enough. None of the four wrong answers (Microsoft, Google, JetBrains, EPFL)
  could be right under any reading, so the item is not contested between its candidates.
- **The result.** Family 3 keeps its five languages, and does not return to review.

**2. The authors' rule 1: a nationality sentence counts.**
- **The question.** Rule 1 asks that an author wrote mainly in the language, "by the source's account". For several
  authors the best source sentence gives only a nationality, for example "a French novelist and playwright".
- **The ruling.** A source sentence giving the author's nationality counts as the language they wrote in, unless the
  source names another language they wrote in.
- **The result.** Pessoa stays dropped: his source says he published four books in English and one in Portuguese.
  The other 26 authors stand, each with the sentence saved in
  `data/sources/author_language_sentences_2026-12-11.json`.

**What does not change.** Everything else in sections 3 and 7, and amendments 17 to 19.

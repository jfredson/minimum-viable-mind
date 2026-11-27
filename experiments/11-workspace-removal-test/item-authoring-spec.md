# The workspace removal test: authoring specification for its items

*Written 2026-11-27 on John's "Yes, write the spec". It was written before any content list, generator or
item exists. The design is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.7.1 (commit 6b60f14).
Its short closure check found it ready for this specification and for step 0
(`docs/reviews/2026-11-27-workspace-removal-test-design-v0.7-closure-check-claude-code.md`).*

*Every rule here follows a section of the design, and that section is named beside the rule. The design's
section 12 lists eight points it left to this specification. Each one is settled in section 13 below,
which says where it is settled, so that the specification's review can check them one by one. Where this
specification goes beyond the design, it says so in the same place. Those are section 13's "choices made
here", and they are the author's, not John's.*

*Nothing here has been run, downloaded or spent. The facts named below as answers (authors, the
organisations behind programming languages) are written from general knowledge. Each one is checked
against a page a reader can open before the content lists are committed (section 3).*

## 1. What is made, and in what order

1. **This specification is committed.** Nothing else exists yet.
2. **The content lists, the generator and its checks are committed** in
   `experiments/11-workspace-removal-test/data/` and `src/`, before any item is generated. These are
   free steps on the Mac. They need the two tokenisers:
   - Qwen3.5-4B's tokeniser is a small free download. It needs John's go, because every download does.
   - Gemma's tokeniser can only be downloaded after John accepts the Gemma licence, which is already on
     the roadmap.
3. **Step 0's variance sample is generated** from the reserve slice (section 2) with seed 1, and
   committed in `batteries/step0-sample/`. Step 0 is a rented run, and it needs John's go with an
   estimate and a ceiling (design, section 9, step 2).
4. **The sample-size simulation** sets the item counts (design, section 9, step 3).
5. **The pilot half is generated** from half A with seed 2, at the simulation's counts, and committed.
6. **The test half is generated only after the registration commit,** from half B, with a seed written in
   the registration. It is not generated before then.

## 2. The halves, and a reserve slice for step 0

- **Three slices, not two.** Step 0 measures things on a sample of items (design, section 9, step 2), and
  several rules are then fixed from those measurements. If the pilot reused those items, the pilot's
  estimates would rest partly on items that were used to fix the rules. So every source is cut once into
  three slices:
  - the **reserve** slice, 15%, used only for step 0's variance sample;
  - **half A**, the pilot, 42.5%;
  - **half B**, the test, 42.5%.

  This is a choice made here (section 13).
- **What is cut.** The source text is cut by article for the parallel corpus (section 4), so that no article
  is in two slices. The code templates' subject areas are cut the same way (section 7). The cut uses one
  shuffle with seed 0, fixed here and used for every source.
- **What is shared.** The fixed candidate sets are the same in every slice: the five language names, the
  authors, the five programming keywords, the five organisations and the five letters. So are the task
  lines, the language-neutral lines and the comment lines. These are answers and frames, not passages.
  Sharing them is what makes the cells comparable from slice to slice.
- **The positive control** is cut by item, 50 and 50, with seed 0 (design, section 5). Step 0 reads the
  control on half A's 50 items. That is an early look, and it decides only the stop rule in the design's
  section 9. The pilot then reads the same 50 items and fixes U, which is the pilot's job. The test half
  reads the other 50.

## 3. The content lists, and how their facts are checked

Each list is a JSON file in `data/`. Every fact that serves as a right answer carries a link to a page a
reader can open, such as a Wikipedia article. The link is opened when the list is written, and the date it
was read is recorded beside it. A fact without a link that was opened is not used.

- **`languages.json`.** The two language sets.
  - Family 1: French, German, Spanish, Italian, Portuguese (design, section 5).
  - Family 4: Polish, Finnish, Hungarian, Greek, Turkish. The design gave this set as illustrative, and it
    is fixed here. None of the five is a Romance or Germanic language:
    - Polish is Slavic;
    - Greek is Hellenic;
    - Finnish and Hungarian are Uralic;
    - Turkish is Turkic.

    Each language's branch is checked against its Wikipedia article.
  - For each language, the list holds:
    - its English name, which is the candidate in the naming twin;
    - its corpus code;
    - **the banned words**: the language's name for itself, and its adjective and country names in all
      five languages of its set (for example "français", "Frankreich" and "Francia"). A passage that
      contains a banned word of any language in its set is rejected (section 4).
- **`authors.json`.** Up to three authors for each language. Each one wrote mainly in that language, is
  widely known for it, and is named by a one-word surname that is also how they are usually named. The
  starting pools are below. Any author whose source does not bear out the "mainly in that language" rule
  is dropped.
  - Family 1:
    - French: Hugo, Molière, Voltaire.
    - German: Goethe, Schiller, Kafka.
    - Spanish: Cervantes, Lorca, Neruda.
    - Italian: Dante, Petrarca, Boccaccio.
    - Portuguese: Camões, Saramago, Pessoa.
  - Family 4:
    - Polish: Mickiewicz, Szymborska, Sienkiewicz.
    - Finnish: Kivi, Sillanpää, Leino.
    - Hungarian: Petőfi, Jókai, Arany.
    - Greek: Kazantzakis, Cavafy, Seferis.
    - Turkish: Pamuk, Hikmet, Kemal.

  Pessoa also wrote in English, and is kept only if the check finds him named first as a
  Portuguese-language poet. Otherwise he is dropped.
- **`code_languages.json`.** The five programming languages of family 3 (section 7), with each one's
  keyword for a function definition and the organisation where it was created. Each organisation is
  checked against the language's Wikipedia article.
- **`control.json`.** The positive control's items (section 9).

## 4. The language families (1 and 4)

**The source of the passages.** The passages come from a public parallel corpus: the same sentences,
translated by people into many languages. The first choice is FLORES+, the open continuation of the FLORES-200
evaluation set. Its sentences come from short articles, and it is expected to cover all ten languages. Its
licence, its access terms, its coverage and its number of articles are confirmed when the content lists are written. If it is gated, John
accepts its terms first, as with Gemma. If it cannot be used, another parallel corpus with an open licence
that covers the ten languages is chosen then, and the choice is recorded. Its content is used only for
items. It is held apart from the lenses' fitting text and from Comparison 2's bank.

**Why a parallel corpus.** Every language then carries the same content. So nothing about the topic can
tell the model the language, and the wrong candidates come from the same sentence in the other languages.
That makes them close in meaning and in frequency.

**One passage.**
- **The body:** two to four consecutive sentences from one article, in language L, as many as fit the
  length rule.
- **The language-neutral line (design, section 12):** a new line holding five four-digit years, separated
  by ", " and ending with a full stop, for example "1871, 1914, 1929, 1945, 1989."
  - **The years** are drawn at random from 1800 to 1999, with none repeated in the line. The draw is seeded.
  - **Why this form.** Years are written the same way in all ten languages. The line is exactly five
    whitespace-separated pieces, which is the design's minimum. It holds no name, so no name can point to a
    language. The design allowed a date, a number or a proper name; years are chosen because dates are
    written differently in different countries, and proper names nearly always point somewhere.
- **The reading point:** right after the neutral line. The routine answer is the first word of the
  article's next sentence, in L.

The line is an artificial insertion. It is the same for every language and for every twin, so it cannot
favour one cell. The local-cue check (design, section 5) tests that it carries no language. If the line
does carry some, the check fails the family. It does not bias the result.

**The candidates for each twin:**

| Twin | Right | Four wrong | Task line |
|---|---|---|---|
| Routine | The next sentence's first word, in L | The same sentence's first word in each of the set's other four languages | "Continue the passage with its next word. Answer with the single word only." |
| Further-step (primary) | One of L's authors | One author for each of the other four languages | "Name a famous author who wrote in the language of the passage. Answer with the single word only." |
| Naming (secondary) | L's English name | The other four languages' English names | "What language is the passage written in? Answer with the single word only." |

- **The authors on an item** are drawn by the seed, one for each language. The draw is balanced so that each
  author is the right answer about equally often.
- **The routine candidates must be fairly rare words (design, section 12, "reading points before rarer
  words").** Common words such as articles and pronouns would break the no-copy rule on almost every
  passage. So a next sentence is used only if every one of its five first words has a Zipf frequency of
  5.5 or below. (Zipf frequency is the base-10 logarithm of a word's count per billion words; 5.5 is
  about one use in 3,000.) It is read from the open `wordfreq` word list, which covers all ten languages.
- **Frequency matching.** The four wrong words must each be within 1.5 Zipf of the right word. A next
  sentence that fails this is not used. The spread is reported.
- **Greek is written in its own alphabet.** On a Greek passage, the right answer is the only Greek word
  among the routine candidates. On any other passage, the Greek candidate is plainly wrong. Both still need
  the passage's language. Without the passage, the floor gives the model no way to know which alphabet is
  right. Greek routine twins may have high clean margins, so matching on clean margin (design, section 6) may
  drop more of them. The count dropped is reported for each language.

**The passage filters,** applied in order. A passage that fails one is rejected, and the counts are
reported:
1. **Length.** The passage, neutral line included, is 60 to 120 tokens under both tokenisers.
2. **Banned words.** No banned word of any language in its set (section 3), in any case.
3. **Authors.** No author's name from `authors.json`, for either language set.
4. **The no-copy rule** (section 8), for all fifteen candidates: the routine, further-step and naming
   twins share the passage, so all three candidate sets are checked.
5. **The distinct-first-token rule** (section 8), within each twin's five.

**The secondary anomaly reading (family 1 only; design, section 5).**
- **The items:** forty of them, from the reserve and pilot slices only. Each is five numbered sentences
  from one article in L. One sentence, chosen by the seed, is replaced by the same sentence in another of
  the five languages.
- **The task line:** "Which numbered sentence is in a different language? Answer with the single number
  only."
- **The candidates:** "1" to "5".
- **What it decides:** nothing. It is reported beside the main reading.

## 5. Line length (family 2)

**The source.** English sentences from the same parallel corpus, from articles in the same slice. Using
English text for this family does not touch the language families, which never use English.

**One passage.**
- **The width W.** First a letter class is drawn, evenly across the five classes. Then W is drawn evenly
  within that class's range:

  | Class | Count words | W |
  |---|---|---|
  | t | twenty to thirty-nine | 20–39 |
  | f | forty to fifty-nine | 40–59 |
  | s | sixty to seventy-nine | 60–79 |
  | e | eighty to eighty-nine | 80–89 |
  | n | ninety to ninety-nine | 90–99 |

  Counts below 20 are not used. "Eleven" also starts with e and "twelve" also with t, so the teens would
  make the classes overlap.
- **Wrapping.** The article's text is wrapped greedily at W, so no line is longer than W. Then the first
  line must be exactly W characters long. If it is not, the start of the text moves forward one word at a
  time until it is. The passage is exactly five lines. So W is both the first line's length, which is the
  property the design names, and the width of every line.
- **The forced reply and the reading point.** The reply begins on a new line. It is forced word by word with
  the source text's next words, up to a column c. Then the model is read at the next position, where the
  text either breaks the line or goes on. The source text's next word has length n.
  - In a **break** item, c + 1 + n is greater than W, so that word does not fit and the line must break.
  - In a **fits** item, c + 1 + n is no greater than W, so the word fits and the line goes on.
  - **The slack** (how far c + 1 + n is from W) is between 2 and 6 characters in both kinds. A reader who
    knows W can decide every item. A reader who only guesses roughly cannot.
- **Half break and half fits.** The two kinds are balanced, and the seed sets which kind each passage
  gets. This is a choice made here (section 13).
  - **The design's wording.** It names the line break as the right answer, with the source text's next
    word as one wrong candidate.
  - **The problem with that wording.** If every item's right answer were the line break, a model that
    simply leaned toward breaking lines would pass without counting.
  - **What this specification does instead.** It keeps the same five candidates, and lets the right one
    be the line break in break items and the next word in fits items. The margin still measures "break
    here or carry on", which only the count decides. That was the design's purpose (RT-561, the check
    that a routine twin needs the passage's property).

**The candidates for each twin:**

| Twin | Right | Four wrong | Task line |
|---|---|---|---|
| Routine | Break items: the line break. Fits items: the next word | The other of those two, plus three English words of the next word's length, within 1.0 Zipf of it | "Continue the passage for one more line, keeping the same width." (forced reply follows) |
| Further-step (primary) | The first letter of W written as an English word | The other four class letters | "Count the characters in the passage's first line, write that number as an English word, and give its first letter. Answer with the single letter only." |
| Naming (secondary) | W | Four numbers with the same last digit as W and tens digits from the other four classes | "How many characters long is the passage's first line? Answer with the number only." |

- **The answer instruction.** The design's instruction is "Answer with the single word only." It is changed
  where the answer is not a word: "the single letter only", "the number only". This is a choice made here.
- **The line break** is the one exemption from the no-copy rule (design, section 5).
- **The letters** are lower-case. They must pass the no-copy rule as tokens: the token for "t" on its own
  must not occur in the passage, and so on. Some passages will fail that rule, and the count is reported.

**The passage filters:** five lines exactly, the no-copy rule for the non-exempt candidates, the
distinct-first-token rule, and no digit anywhere in the passage. A digit would let the model copy a number
for the naming twin, or read off a count.

**The local-cue check** is not run on this family (design, section 5). The routine room rule carries it.

## 6. The design's checks, made concrete

- **The floor (design, section 6).** The floor prompt keeps the opening line, the blank-line separator, the
  task line and any forced reply. It leaves out the passage and nothing else. The generator writes a floor
  prompt for every twin.
- **The local-cue prompt (design, section 5).** In families 1, 3 and 4, the passage is replaced by its last
  five whitespace-separated pieces, joined by single spaces. Everything else is kept. In families 1 and 4
  those pieces are exactly the neutral line. In family 3 they are the end of the closing comment
  (section 7). The generator writes these prompts too.
- **The separator check (design, section 4, "Dose").** For every passage, the token ids up to and
  including the separator must be the same in all its twins, under both tokenisers. This makes sure the
  task line cannot change how the end of the passage is split into tokens. A passage that fails is
  rejected.

## 7. Code (family 3)

**The five languages and the reading point (RT-560, the fixed set and syntax point).**
- **What is fixed:** JavaScript, Go, Rust, Kotlin and Scala.
- **The reading point:** the first function definition, at the start of a new line at the top level of the
  file.
- **The right answer:** the language's keyword for that definition.

| Language | Keyword (routine right answer) | Created at (further-step right answer) |
|---|---|---|
| JavaScript | `function` | Netscape |
| Go | `func` | Google |
| Rust | `fn` | Mozilla |
| Kotlin | `fun` | JetBrains |
| Scala | `def` | EPFL |

**Why these five.**
- **Distinct keywords.** The five keywords are all different, so no two languages share an answer. Python
  is left out because its keyword is also `def`, and Swift because its keyword is also `func`.
- **The same comment marker.** All five mark a line comment with `//`. That lets every snippet end with
  the same kind of language-neutral stretch (below), the way families 1 and 4 end with years. If the
  languages used different comment markers, the last pieces would point to the language.
- **One creating organisation each:**
  - JavaScript was created at Netscape;
  - Go was created at Google;
  - Kotlin was created at JetBrains;
  - Scala was created at EPFL, the federal technical university in Lausanne;
  - Rust began as one Mozilla employee's personal project, which Mozilla then took up. Mozilla is the only
    organisation in its history, so the answer is not in dispute.

  Each is checked against the language's Wikipedia article (section 3).
- **Checked when the content lists are written:** each keyword must be one token, with no leading space,
  in both tokenisers, and its token must differ from the others' first tokens. If `function` were split
  so that its first token was the same as `fun`'s, the set would fail. Swapping in another language then
  needs a new choice, which is recorded in this specification and named for its review.

**One snippet, built from templates.** Each language has templates for:
1. at most two import lines, from a fixed list per language;
2. two to four constants;
3. one or two data types defined by their fields only. In Rust and Go this is a struct; in Kotlin, a data
   class; in Scala, a case class; in JavaScript, an object literal;
4. **the closing comment:** one `//` line from a fixed pool of twenty plain English sentences. Each
   sentence has at least six words, says nothing about any language, and is the same in all five languages.
   An example is "// The helpers below read the table and add up the totals."

**How the snippets are filled.** The names and values in a snippet come from subject areas, such as
inventory, weather or a library. The subject areas are cut into slices with seed 0.

**What a snippet must not contain.** Nothing in it may come before the reading point that the design's
rule forbids. The reading point's own keyword must not occur, in any case: there must be no function
types, no traits or interfaces with methods, no closures and no method bodies. Nor may any other
candidate's keyword or first token occur.

**Why the closing comment carries the local-cue check.** The comment comes last, so the passage's last five
whitespace-separated pieces are words from the comment. Those words are the same in every language, so the
check tests whether the comment really is neutral. Whatever comes before the comment, the model has to
remember from the snippet.

**The candidates for each twin:**

| Twin | Right | Four wrong | Task line |
|---|---|---|---|
| Routine | The language's keyword | The other four keywords | "Continue the code with its next token. Answer with the single word only." |
| Further-step (primary) | The creating organisation | The other four organisations | "Which organisation created the programming language this code is written in? Answer with the single word only." |
| Naming (secondary) | The language's name | The other four names | "What programming language is this code written in? Answer with the single word only." |

**The snippet filters:**
- **Length.** 60 to 120 tokens under both tokenisers.
- **It parses.** Each snippet, followed by a short function in its own language, must parse with that
  language's own parser. Installing a parser is a download, so it needs John's go. If he declines, the
  templates are checked by hand instead, and the review is told.
- **No names that point to an answer.** No organisation's name, no product name, no internet domain, and
  no package path that names a language or an organisation. That rules out, for example, `scala.`, `kotlin.`,
  `java.` and `google.` in imports.
- **Why `java.` is ruled out too.** It shares its first token with the candidate "JavaScript", so it falls
  under the no-copy rule.
- **The no-copy rule and the distinct-first-token rule,** for all fifteen candidates.

## 8. Rules for every family

- **The no-copy rule (design, section 5),** made concrete. A candidate fails it in a prompt if either of
  these is true:
  1. its first token, with or without a leading space, under either tokeniser, occurs anywhere in the
     token ids of the prompt's opening line, passage, task line or forced reply;
  2. the candidate, lower-cased, occurs in the lower-cased prompt at the start of a word.

  Rule 2 catches inflected forms that begin with the candidate. Section 3's banned words catch the
  language names' other forms. A twin whose candidate fails the rule is not written, and its passage is
  rejected for every twin. This keeps the twins paired.
- **The distinct-first-token rule (design, section 5).** Within each twin's five candidates, the first
  tokens are all different under both tokenisers. Each is measured as it would come at the start of the
  reply.
- **The chat format (design, section 3).** Each prompt is stored as a user message, plus an assistant prefix
  if there is a forced reply. It is not stored as templated text. Step 0 applies each model's own chat
  template with thinking switched off, and confirms what the reply opening is.
  - **The user message** is "Read the passage.", a blank line, the passage, a blank line, and then the task
    line.
- **Each right answer is uncontested (design, section 12).** It rests on a source that was opened (section
  3), and no wrong candidate is also a right answer to the same question.
- **No one-step shortcut to the further-step answer (design, section 12).** The passage must not let the
  further-step answer be reached by one association with something written in it. So passages must not
  hold:
  - in the language families, a country's name or a writer's name;
  - in code, an organisation's or a product's name;
  - in line length, any digit.

  That is what sections 4, 5 and 7's filters enforce.
- **The confidence gate,** matching and the halves' cut all follow the design's section 6. Nothing here
  changes them.

## 9. The positive control (design, section 5)

- **The 29 items from the study's `probe-swap` set.** These are the two-step items in the reference
  repository's `probe-swap` set. They are read in their released form when the content lists are written.
  Their wording is kept. The question is placed after "Read the passage." if the item carries a passage,
  and otherwise as the task line on its own.
- **Seventy-one new items** are written in the same form as those 29, with the same kinds of first and
  second step. Each fact in the chain rests on a Wikidata entry or a Wikipedia article, and its link is
  recorded. An example of the form is "the capital of the country where a named person was born". The
  middle fact, here the country, is never written in the item.
- **Five candidates** of the answer's own type, such as five capitals. They follow the no-copy and
  distinct-first-token rules. The wrong ones may not be right for a different reading of the question.
- **The cut is 50 and 50, by item,** with seed 0. Both halves get about equal shares of the 29.

## 10. Step 0's variance sample (design, section 9, step 2)

- **What is in it.** From the reserve slice: 40 passages for each family. Each passage gives its routine,
  further-step and naming twins, each twin's floor prompt, and, in families 1, 3 and 4, the local-cue
  prompt. Family 1 also gets twenty anomaly items.
- **What else step 0 runs.** The control's 50 items from half A (section 2), and the lens checks (section 11).
- **What step 0 reports, family by family and for each model** (this includes RT-554, matching):
  - how many twins pass the 2.2-nat gate;
  - the room under the floor;
  - the routine room rule;
  - the local-cue ratio;
  - the lens check for that family;
  - the clean-margin gap between the further-step and routine twins;
  - the share of pairs that matching would drop.

  The gap is reported before the battery is written, so a family that cannot be matched is known early.
- **No decision on the sample is made by looking at removal results** other than the ones the design's rules
  name.

## 11. The lens checks (design, section 5; RT-551 and the per-family check)

**The general lens-quality check (RT-551).**
- **The sets.** The reference repository's multilingual, association, typo and poetry sets. Each is
  scored the repository's way: a prompt passes at a layer if its target word is in the lens readout's top
  10.
- **The layers.** The check is computed over the medium band's layers only. A prompt's pass rate is the
  share of the band's layers at which it passes, and the set's rate is the mean over its prompts.
- **The comparison.** As in the design: on each model, the rate on chat-formatted prompts must be at least
  80% of the rate on plain prompts.
- **An absolute floor, added here.** The rate on plain prompts must also be at least 50%. This is a choice
  made here. Without it, a lens that is weak on plain text and equally weak in chat would pass the
  comparison. If the floor fails, the design returns to John.
- **The length of the prompts.** The design offered two ways to handle this: a cap of 128 tokens, or a check
  on prompts as long as the items. The second is taken. The per-family check below runs on the items
  themselves, in chat format and at their real length. So the lens is tested where it is used, and the
  items need no cap tighter than 120 tokens.

**The per-family lens check (RT-565), made concrete.**
- **Where it is read.** On each passage, at the passage's last five tokens, at every layer in the band. The
  design says "over the passage's positions"; the last five are chosen here because they are the stretch
  the property must be carried through to the task, and early positions, before the property is clear,
  would only add noise.
- **How the ranks are combined.** The **median** rank of the property's name is taken over all those
  positions and layers together. It is not the best rank over all of them, which would be too easy to pass.
  A passage passes if that median is 10 or better. The family passes if at least half its passages pass
  (design, section 9).
- **The name's written form:**
  - for the language families, the English name of the language with a leading space, such as " French";
  - for code, the language's name with a leading space;
  - for line length, the tens word of W with a leading space, such as " forty" for 43. The digits are not
    used, because both tokenisers split numbers into single digits, and a lone digit is common on its own.

  Where a name is several tokens, its first token is used, unless that token is a common word on its own.
  In that case the family's check is reported but cannot pass on that name, so it is read on the
  remaining languages of the family. The cases are listed when the tokenisers are read:
  - " Go" is a common English word, so the Go passages are reported but do not count toward code's pass;
  - " Portuguese" may split, and its first token is listed when it is read.

## 12. The files

- **One file per slice and family:** `batteries/<slice>/family<n>.jsonl`. Each line is one passage.
- **What a passage's line holds:**
  - its id, family, slice and source;
  - the property;
  - the passage text;
  - for each twin: the task line, any forced reply, the five candidates, the right answer's index, and the
    floor prompt;
  - the local-cue prompt, where one exists;
  - the token counts under both tokenisers;
  - the result of each filter.
- **A summary for each run of the generator:** how many passages each filter rejected, by family and
  language, and the frequency spreads.

## 13. Points settled here, for the specification's review

**The design's section 12 list, point by point:**
1. **The lens check: band layers, an absolute floor and length (RT-551).** Settled in section 11. It is
   computed over the band's layers only, with a plain-text floor of 50%, added here. It uses the
   per-family check on the items themselves rather than a cap of 128 tokens.
2. **Matching (RT-554).** The clean-margin gap is reported for each family in step 0 (section 10).
3. **Family 3's fixed set and reading point (RT-560).**
   - The five languages are JavaScript, Go, Rust, Kotlin and Scala.
   - The reading point is the first top-level function definition, after a closing comment.
   - Each language has one keyword, and the five are different.
   - Each has one creating organisation, checked against a source.

   The keywords' token check is still to be done, when the tokenisers are read (section 7).
4. **Family 4's fixed set.** Polish, Finnish, Hungarian, Greek and Turkish. The candidates come from a parallel
   corpus and are frequency-matched within 1.5 Zipf. The authors' pools are checked against sources
   (sections 3 and 4).
5. **The language-neutral stretch.** Five four-digit years on their own line (section 4).
6. **The per-family lens check.**
   - The ranks are combined as the median over the last five positions and the band's layers, not the best
     rank.
   - Line length uses the tens word.
   - There is no fallback to a common first token, which is why " Go" is excluded (section 11).
7. **No-copy item building.** Reading points come before words of Zipf frequency 5.5 or below (section 4).
   The no-copy rule is made concrete as token ids plus word starts (section 8).
8. **For every family.**
   - Each right answer is uncontested, with a source.
   - There is no one-step shortcut, enforced by each family's filters.
   - The length rule (60 to 120 tokens) applies to code snippets too.

**Choices made here, beyond the design, for the review to check:**
- **A reserve slice for step 0** (15%). Without it, the pilot would reuse items that step 0 used to fix rules
  (section 2).
- **Line length is half break and half fits.** Otherwise the right answer would always be the line break,
  and a model that leaned toward breaking would pass without counting (section 5). The design's wording
  had every item's right answer as the line break.
- **A parallel corpus.** The language families' wrong candidates are the same sentence's first word in the
  other languages. The design said "frequency-matched words". These are matched in meaning as well, and
  checked for frequency (section 4).
- **The neutral stretch is inserted, not found.** Natural text almost never has five language-free pieces
  in a row, so the line of years is added. The local-cue check tests it (section 4).
- **A comment line ends the code snippets.** It is code's neutral stretch, and it is why the five languages
  were chosen to share `//` (section 7).
- **Answer instructions for letters and numbers** (section 5).
- **The 50% floor on the lens check** (section 11).
- **The per-family lens check reads the passage's last five positions,** not all of them (section 11).

**Known risks:**
- **The language families may run short of passages.** Each passage needs a next sentence whose five
  first words are all fairly rare and all different in first token, and the corpus has a few hundred
  articles. The usable count is measured when the lists are built. If it is short, one article may serve
  each language family once, and within a family a passage's sentences may be used in at most two
  languages, never across slices. If even that is short, it is reported before step 0 is priced, and the
  design returns to John.
- **Line length is the likeliest family to fail the gate.** That is the design's own warning: a model of
  this size may not count characters exactly, and the slack of 2 to 6 characters asks for an exact count.
- **Code's local-cue check could fail** if the comment sentences still hint at a language. The pool of
  twenty sentences is written to avoid that, and the check measures it.
- **The no-copy rule will reject many passages,** most of all in family 2, where single letters are
  candidates. If a family cannot reach 40 passages in the reserve slice, this is reported before step 0 is
  priced.

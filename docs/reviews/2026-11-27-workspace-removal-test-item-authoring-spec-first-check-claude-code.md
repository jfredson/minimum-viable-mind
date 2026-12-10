*Filed 2026-11-27 by the session that wrote the specification. The review is reproduced verbatim as the reviewer saved it (`review.md` in its scratch folder).*

*The reviewer was a fresh Claude Code session with no history of this conversation. It wrote none of the
specification, the design or their earlier reviews. It worked read-only in a detached worktree at commit
01482f2, using only its own scratch folder, which was created empty for it. It ran one small script there
(`rule2_check.py`).*

*It changed nothing in the repository: `git status` was clean, which the filer checked. It opened no web page,
downloaded nothing and spent nothing. Nothing in its text was changed in filing.*

*The filer's check follows the review, below a rule, and is not part of it.*

# Review of the workspace removal test's item authoring specification

*I am a fresh reviewer. I wrote none of the specification, none of the design and none of their earlier
reviews. I worked read-only in the detached checkout `/private/tmp/claude-501/spec-review-wt` (commit
01482f2) and changed nothing there. The only files I wrote are this review and one small scratch script, both
in `/private/tmp/claude-501/workspace-review08/`. I opened no web page, downloaded nothing, installed nothing
and spent nothing. Date: 2026-11-27.*

In this review, "the spec" is `experiments/11-workspace-removal-test/item-authoring-spec.md` at commit 01482f2,
and "the design" is `docs/workspace-removal-test-design-2026-11-26.md`, version 0.7.1. Section numbers are each
document's own. A "twin" is one of the questions asked about one passage: the routine twin (ordinary, local
use of the passage's hidden property), the further-step twin (the primary flexible question: work out the
property, then apply a further fact) and the naming twin (secondary). A "margin" is the log-probability of the
right candidate's first token minus that of the best wrong one. The "floor" is a twin's clean margin with the
passage removed, and the "room" is the clean margin minus the floor. "Step 0" is the first cheap rented run.
"A" is the outcome that supports the workspace half of the hypothesis (flexible use lost, routine use kept).

## What I opened

- The spec in full (508 lines).
- The design in full (997 lines), with sections 4 to 6, 9 and 12 read closely.
- The last design review, the short closure check of version 0.7
  (`docs/reviews/2026-11-27-workspace-removal-test-design-v0.7-closure-check-claude-code.md`), in full.
- The original wording of two earlier findings the spec settles: RT-551, the lens-quality check's gaps
  (`docs/reviews/2026-11-27-workspace-removal-test-design-v0.4-closure-check-claude-code.md`), and RT-565, the
  check that each property is visible to the lens (`...-v0.6-closure-check-claude-code.md`).
- The loop removal test's battery authoring spec (`experiments/10-loop-removal-test/battery-authoring-spec.md`),
  sections 1 to 7, for conventions.

I did not open either model's tokeniser, the FLORES+ corpus, the `wordfreq` list or the reference repository's
prompt sets, because none is in the checkout. Every point below that turns on how a word splits into tokens,
or on how large the corpus is, is stated as a likelihood to be measured, not as a fact.

## What I ran

One scratch script, `/private/tmp/claude-501/workspace-review08/rule2_check.py`. It applies the spec's no-copy
rule 2 (section 8: "the candidate, lower-cased, occurs in the lower-cased prompt at the start of a word") to the
fixed text every item carries: the opening line and the task lines, with no passage at all. Result for the
line-length family's five letter candidates: "t" is hit by "the" and "that", "f" by "first" and "for", "s" by
"same" and "single", "e" by "English", "n" by "number". The code family's fifteen candidates are not hit by the
fixed lines. It also confirms the spec's arithmetic that a Zipf frequency of 5.5 is about one use in 3,000
(exactly one in 3,162).

## Findings

### RT-568. The no-copy rule, as the spec makes it concrete, rejects every line-length passage, and its token test will reject most passages whose candidates have short first tokens. Serious (before the generator is written).

**Evidence.**
- **Rule 2 cannot be met by the letters.** Section 8 says a candidate fails "in a prompt" if, lower-cased, it
  "occurs in the lower-cased prompt at the start of a word", and that a failing candidate rejects the passage
  "for every twin". The line-length family's further-step candidates are the single letters t, f, s, e and n
  (section 5). The opening line "Read the passage." already contains a word starting with t, and the
  further-step task line contains "first", "same"/"single", "English" and "number" (my script, above). So
  every line-length passage fails before its text is even looked at.
- **Section 5 says something different.** It says the letters "must pass the no-copy rule as tokens: the token
  for 't' on its own must not occur in the passage". That is narrower in two ways: tokens only (no rule 2), and
  the passage only (not the opening line, task line or forced reply, which the design's rule covers, design
  section 5). Two builders would follow different sections.
- **Rule 1 counts mid-word fragments.** Rule 1 fails a candidate if its first token "occurs anywhere in the
  token ids" of the prompt, with or without a leading space. For a candidate whose first token is one or two
  characters, that token occurs inside ordinary words: a lone "s" or "e" fragment after an unfamiliar stem, an
  "S" or "K" at the start of a split surname, a "go" piece inside "algorithm". Short first tokens are likely
  for the letters, for several family 4 authors (Szymborska, Sienkiewicz, Sillanpää, Seferis), for "EPFL" and
  perhaps "Kotlin" and "Scala", and for the rarer next words the language families are now forced to use
  (section 4). I could not measure this without the tokenisers.
- **Inflections that change the stem are not caught.** Rule 2 catches only forms that begin with the
  candidate. The design's rule covers "any ... inflection". In Polish, Finnish, Hungarian, Turkish and Greek,
  many inflected forms change the stem (Finnish "käsi"/"käden"), so a different form of the right word can
  sit in the passage.

**Why it matters.** As written, family 2 yields no items, and the design's three-family fallback would be
triggered by the spec's wording, not by the model. Read the other way, a builder who uses section 5's narrower
rule is not applying the design's rule to the task line. The token test's reach also decides how many passages
survive in every family (RT-571, the supply of passages).

**Fix.** Rewrite section 8's two tests so that they mean "copying a token already shown":
1. Rule 1 counts a token only where it starts a word (with a leading space, or at the start of a line or of
   the reply), in the opening line, passage, task line and forced reply, under each tokeniser.
2. Rule 2 applies only to candidates of three or more letters. For shorter candidates, rule 1 alone applies,
   plus the whole letter or number standing as a word.
3. Delete section 5's separate wording for the letters, or make it say the same thing.
4. Say that stem-changing inflections are not caught, and accept that as a limit, or catch them with a
   lemma list for the five second-set languages.

Then count, with the real tokenisers, how many passages each rule rejects in each family before step 0's
sample is drawn.

### RT-569. Making half the line-wrap items "fits" items lets gains on one kind cancel losses on the other, so a removal that shifts the model's sense of the width can leave the routine mean unchanged. Serious (before the generator; a ruling for John if the scoring rule changes).

**Evidence.** Section 5 makes half the line-length routine items "break" items (right answer: the line break)
and half "fits" items (right answer: the source's next word), with the next word's end 2 to 6 characters past or
short of the width W. The spec's reason is sound: if every right answer were the line break, a model that leaned
toward breaking would score well without counting.

But the routine cell's loss is a mean over items (design, section 6). Suppose the removal does not erase W but
moves the model's estimate of it, say toward a default line width. Where the estimate moves up, break items with
small slack flip to "carry on" and lose margin, while fits items become more confident and gain margin. Where it
moves down, the reverse. With the two kinds balanced, these gains and losses offset in the mean, so the routine
excess can stay below δ (delta, the 0.25 bound for "no loss") while the property has plainly been damaged. Only a
loss of precision, which hurts both kinds, shows up reliably.

The routine room rule (design, section 5: the routine twins' mean room must be at least 1.0 plus the comparison's
own loss) does not guard against this. The room is measured by removing the passage, which is a different
change from shifting the estimate.

**Why it matters.** A masked routine loss is the direction that turns a true general loss into A, which counts
for the hypothesis. That is the direction the last two reviews treated as the one to close (RT-561, the check that
a routine twin needs the passage's property; RT-567, the routine room bound).

**Fix.** Keep the balance, which closes the break-leaning worry, but stop the two kinds from cancelling. Two
options:
- **(a)** Read the routine cell for family 2 as the larger of the two kinds' excesses (each kind scored as its
  own sub-cell, with equal weight), so that a loss on either kind counts as a routine loss. This changes how the
  design's routine excess is computed for one family, so it should go to John as a ruling.
- **(b)** Return to the design's wording (every right answer the line break), and add the fits items as a
  reported check that decides nothing, so that a break-leaning model is still visible. This needs no ruling.

Either way, report break and fits items separately in step 0.

### RT-570. The per-family lens check reads only the passage's last five tokens, which in the language families are the digits of the inserted year line, so it is likely to drop those families for a reason that has nothing to do with whether the removal reaches the property. Serious (before step 0).

**Evidence.** Section 11 reads the property's name "at the passage's last five tokens", at every layer in the
band, and passes a passage if the median rank is 10 or better. The design says "over the passage's positions in
the band" (design, section 9), and the reviewer who asked for the check wanted to know whether the property is
in the lens's space at all, because "if a property is not in the lens's space, the removal cannot touch it"
(RT-565).
- **In families 1 and 4** the passage ends with the year line (section 4). If both tokenisers split numbers
  into single digits, as section 11 itself says, then the last five tokens are the last digits and the full
  stop of "1989.". At those positions the lens's top ten are likely to be digits and punctuation. Section 11
  gives a median over 40 readings (5 positions × 8 layers), so " French" must be in the top ten in most of
  them.
- **In family 2** the last five tokens are the end of the fifth line of ordinary English, where " forty" would
  have to rank in the top ten.
- **In family 3** they are the end of the English comment.

The spec's reason, that these are "the stretch the property must be carried through", is a reasonable idea,
but it is a different question from the design's. It also falls exactly on the stretches the spec built to carry
no visible trace of the property.

**Why it matters.** A family that fails this check leaves the pool on both models (design, section 6). If
families 1 and 4 fail, fewer than three families remain, and step 0 returns to John. That would be a stop caused
by where the check was read, not by the lens or the removal. The removal acts at every position, so the property
can be removed at the body's positions even if it never ranks highly at the year digits.

**Fix.** Read the check over the passage's body positions in the band: every position of the passage except the
inserted year line or comment, and, in family 2, all five lines. Pool them as the share of position-and-layer
readings in the top 10. A passage passes if that share is at least a stated fraction (for example 0.25), not the
best rank. Report the last-five reading beside it, as information that decides nothing.

### RT-571. The language families are likely to run short of passages after the filters, and the spec's fallback would break the independence that the intervals assume. Moderate (count the supply before step 0's sample is drawn).

**Evidence.** Each language passage needs, from one article: two to four sentences of 60 to 120 tokens under
both tokenisers, plus a next sentence whose first word in all five languages of the set has a Zipf frequency of
5.5 or below. The five first words must also be within 1.5 Zipf of each other and have distinct first tokens. On
top of that, all fifteen candidates must pass the no-copy rule, and the passage must contain no banned names
(section 4). Several of these bite hard:
- News sentences mostly begin with articles, pronouns, conjunctions or proper names. The first three fail the
  Zipf cap, and proper names are spelled the same across languages, so they fail the distinct-first-token
  rule.
- Romance translations often begin with cognates that share a first token, so they fail too.
- Greek, Finnish and Hungarian text runs to many more tokens per sentence, so two sentences may already exceed
  120 tokens.

The spec itself says the corpus "has a few hundred articles" (section 13, known risks). From general knowledge,
which needs checking, FLORES-200's public part is about 2,000 sentences from fewer than 900 articles, a few
sentences each. The spec then sets 15% of articles aside for step 0's reserve slice of 40 passages per family,
before the simulation is "expected to raise the count" above 60 (design, section 6).

The fallback (section 13) lets one article serve both language families, and lets a passage's sentences be used
in two languages within a family. The design's intervals resample by passage (design, section 6). Two passages
from one article, with the same five candidates and swapped right answers, are not independent, so the
intervals would be too narrow. The default rule (may one article give passages in more than one language?) is
also not stated.

**Fix.**
- Make the supply count the first thing the generator does once the corpus and tokenisers are in hand, and
  report it filter by filter, per language, before step 0 is priced.
- State the default article rule now.
- If reuse is ever allowed, resample by article, not by passage.
- Fix now the order in which filters may be relaxed: for example, first the Zipf cap, then the article-reuse
  rule, never the no-copy rule. That way the choice is not made after seeing which passages survive.
- State whether each language gets an equal share of its family's passages. Without that, the easiest language
  (Greek, decided by its alphabet) could dominate family 4.

### RT-572. Two of the code family's organisation answers are contested, and the spec states one of them as settled. Moderate (before the content lists).

**Evidence.**
- **Rust.** Section 7 says Rust "began as one Mozilla employee's personal project, which Mozilla then took up.
  Mozilla is the only organisation in its history, so the answer is not in dispute." The second sentence is
  not established, and from general knowledge it is wrong: Rust has been stewarded by the Rust Foundation since
  2021. A personal project later sponsored by a company also does not fit the question "Which organisation
  created the programming language". The design asks for "an uncontested creating organisation for each"
  (design, section 12).
- **JavaScript.** "Mozilla" is a wrong candidate on every JavaScript item. Mozilla came out of Netscape, and
  JavaScript's creator later co-founded it, so a model may reasonably back "Mozilla" for JavaScript. Section
  8's rule that "no wrong candidate is also a right answer to the same question" is then not clearly met.

**Why it matters.** It lowers the further-step margins on Rust and JavaScript items, so the gate may drop them
unevenly. It also leaves the family open to the objection that the flexible answer was ambiguous.

**Fix.** Replace one of the pair. For example, TypeScript (created at Microsoft, uses `function` and `//`) could
replace JavaScript, which removes the Netscape–Mozilla tie. Rust is still the weaker case, so either find a
language with a single creating organisation, its own function keyword and `//` comments, or keep Rust and
reword the answer's source so that it says "developed at Mozilla", checked against a page. Whichever set is
chosen, delete the "only organisation" sentence, and check every organisation against a source as section 3
already requires.

### RT-573. The code reading point is not the same thing in all five languages, and Scala's version is not stated. Moderate (before the templates are written).

**Evidence.** Section 7 puts the reading point at "the first function definition, at the start of a new line at
the top level of the file", after top-level constants and data types.
- **Scala.** Top-level `val` and `def` are allowed in Scala 3 but not in Scala 2. Most Scala code a model has
  seen is Scala 2, where both sit inside an `object`. The "it parses" filter's result depends on which parser
  is used, and the spec does not say.
- **Modifiers.** In real code, the token that most often starts a top-level function line is often a modifier,
  not the keyword: `pub fn` in Rust, `export function` or `const f = ...` in JavaScript, `private fun` in
  Kotlin. Scoring among the five fixed candidates protects the margin from this. But the clean margins, and so
  the gate and matching, will differ by language for reasons of style, not of the property.

**Fix.** Name Scala 3 and the parser version, or put every language's definitions in the same kind of position.
State that templates use no modifiers anywhere, so that the snippet's own style points to a bare keyword. Report
clean margins by language in step 0.

### RT-574. The exact form of each candidate at its reading point is not defined, and for line length the spec's one rule is wrong. Moderate (before the generator is written).

**Evidence.**
- Section 8 measures first tokens "as it would come at the start of the reply". Line length's routine twin is
  read in the middle of a forced reply, after a word. There the next word and the three stand-in words come
  with a leading space, and the line break may merge with what precedes it.
- Section 5 does not say whether the next word's length n includes attached punctuation ("word," is wrapped as
  one piece), nor whether "the reply begins on a new line" means a literal newline token at the start of the
  reply.
- In the language families, the routine right answer is "the first word of the article's next sentence". The
  spec does not say whether it keeps its sentence-initial capital, or what happens with leading punctuation and
  elision (French "L'équipe", Spanish "¿Qué"), where the first token may be a single letter or a mark.

Each of these changes the first tokens, so it changes the no-copy rule, the distinct-first-token rule and the
margin. Two builders would build different items.

**Fix.** Add a short table: for each family and twin, the exact string scored at the reading point (case,
leading space, punctuation stripped or kept), and the context it follows. Define n as the length of the
whitespace-separated piece, punctuation included. Reject next sentences whose first piece starts with
punctuation or an elided article.

### RT-575. The further-step author candidates can be matched to the passage by their letters, and several do not meet the spec's own naming rule. Moderate (before the content lists).

**Evidence.**
- **A spelling shortcut.** The design requires that "the flexible answer [is] not reachable by a one-step
  association with a surface cue in the passage" (design, section 12). Section 8 enforces this only for names.
  But several authors' names carry their language's typical letters, which fill the passage:
  - Petőfi (ő) on Hungarian passages;
  - Sillanpää (ää) on Finnish ones;
  - Camões (õ) on Portuguese ones;
  - Mickiewicz, Szymborska and Sienkiewicz (cz, sz) on Polish ones.

  A model can then lean toward the author whose spelling matches the passage's letters, which is a surface
  match, not "work out the language, then recall an author". Scoring is on the first token, which weakens but
  does not remove this.
- **First tokens that say little.** Surnames such as Szymborska, Sillanpää or Seferis may start with a one- or
  two-letter token, possibly the same letter as another language's author. Then the margin measures a letter,
  not an author.
- **The naming rule.** Section 3 asks for "a one-word surname that is also how they are usually named":
  - "Dante" is a first name;
  - in English, "Petrarca" is usually "Petrarch";
  - "Kemal" alone more often means Atatürk or Namık Kemal than Yaşar Kemal;
  - Nazım Hikmet is usually named in full.

**Fix.** Prefer authors whose names carry none of their language's special letters. Require each author's first
token, in both tokenisers, to be at least three characters and distinct from the other four authors' on the
item. Replace Dante, Petrarca and Kemal, or check each one's usual English form against a source. Report
further-step margins by author in step 0.

### RT-576. The spec's answer to RT-551 (the lens-quality check's gaps) leaves the length gap and two pass-rule details open. Moderate (before step 0).

**Evidence.** RT-551 named a real gap: "both lenses were fitted on prompts of at most 128 tokens", and items run
longer. Section 11 takes "a check on prompts as long as the items" and says the per-family check, run on the
items, covers it. It covers only the passage's positions, and only for one target word per family:
- **The later positions are not checked.** The positions past the passage are where the items run furthest
  past 128 tokens: the task line, and in family 2 a forced reply of up to about twenty tokens. They are not
  checked at all, yet the removal acts there and the answer is read there.
- **There is no plain-against-chat comparison at item length.** The per-family check runs only in chat format,
  so a weak result cannot be told apart from a lens that is weaker at length.

The 50% floor is not grounded in anything. RT-551 suggested a share of the study's rate or of the Qwen lens's
own rate. The spec also does not say whether the 80% ratio and the 50% floor apply to each of the four sets or
to them pooled, nor how a check prompt is put into chat format (what goes in the user message, and at which
position the target word is read).

(A small labelling point: the design required an absolute floor, so only its value is the spec's choice. Section
11 calls the floor itself "a choice made here".)

**Fix.**
- Run the lens-quality check a second time on prompts padded to the items' full length after the chat
  template, read at the final positions.
- Set the floor from a reference rate, or keep 50% and say plainly that it is unanchored.
- State whether both rules apply per set or pooled.
- Write one sentence on the chat layout of the check prompts.

### RT-577. The rule against common first tokens in the lens check is not defined, and it may leave code's lens check resting on one or two languages. Minor (when the tokenisers are read).

**Evidence.** Section 11 drops a name whose first token "is a common word on its own", and excludes " Go". But
it gives no test for "common". " Rust" and " Polish" are common English words too. " Kotlin", " Scala" and
" Hungarian" may split into short first tokens (" K", " Sc", " Hung"). With Go out and perhaps Rust and one or
two more, code's pass could rest on one or two languages, while the excluded languages' items still enter the
test with no evidence that the removal reaches them.

**Fix.** Define "common" by a number (for example, a Zipf frequency of 4 or above for the token's own string in
English). List the outcome per name once the tokenisers are read. Require at least three countable names for a
family's check to count, and otherwise report the family as unchecked rather than passed.

### RT-578. Smaller gaps a builder would have to decide. Minor (before the generator is written).

- **Family 2 has no length rule.** Five lines at W = 20 are about 25 tokens, and at W = 99 well over 100. The
  60-to-120-token rule is applied to families 1, 3 and 4 only (sections 4, 7 and 13). Say whether family 2 is
  exempt.
- **Family 2's routine task line has no answer instruction.** Every other task line ends with one, and the
  design's answer instruction applies to every item (design, section 5). The omission is right, because the
  reply is forced, but section 13 does not list it as a choice.
- **The anomaly items break the no-copy rule by construction.** Their candidates "1" to "5" are the sentence
  numbers shown in the passage. The reading decides nothing, but the exemption should be stated.
- **The floor prompt's layout is unclear.** The user message has two blank lines, one after "Read the
  passage." and one after the passage. Section 6 keeps "the blank-line separator" in the singular. Say what
  the floor prompt looks like exactly.
- **"Country names" in the banned list are open-ended.** Does Portuguese's list include Brazil? Does Spanish's
  include Mexico? Section 8 also claims the filters keep out "a country's name or a writer's name", but
  section 4's filters cover only the set's own countries and the listed authors. Because the passages are
  parallel, other names do not point to the language, so the claim can simply be narrowed.
- **Downloads.** The `wordfreq` list and the FLORES+ corpus are downloads, and so need John's go like the
  tokenisers (section 1). Section 1 names only the tokenisers and a parser.
- **The count of choices.** Section 13 lists eight choices made beyond the design, not seven.

### RT-579. Some facts are stated as settled that need a source before they are relied on. Minor (before the content lists).

Besides Rust (RT-572), these are written as facts and carry weight in the spec:
- "both tokenisers split numbers into single digits" (section 11), which the line-length lens form and the
  year-line reading rest on;
- "`wordfreq` ... covers all ten languages" (section 4);
- that each of the five function keywords is one token in both tokenisers (section 7 does mark this as still
  to check);
- each author's "mainly in that language" status (section 3 marks this as to check).

The branch memberships (Polish Slavic, Greek Hellenic, Finnish and Hungarian Uralic, Turkish Turkic), the shared
`//` comment marker, `def` in Python and `func` in Swift, and the creators of JavaScript, Go, Kotlin and Scala
match my general knowledge. Section 3's rule that every answer fact carries an opened link already covers them.
**Fix:** add the first two items above to section 3's list of facts checked against an opened page or the
tokeniser itself.

## Checked and not raised

- **The design's section-12 list.** Each of its eight points has a home in the spec:
  - the lens check, settled in part (RT-576);
  - matching, settled: the clean-margin gap is reported for each family in step 0;
  - family 3's set, settled, though two answers are contested (RT-572) and the reading point is not yet the
    same in all five languages (RT-573);
  - family 4's set, settled;
  - the neutral stretch, settled;
  - the per-family lens check, settled, though read at the wrong positions (RT-570, RT-577);
  - no-copy item building, settled, though the wording is broken (RT-568);
  - the rules for every family, settled except the spelling shortcut (RT-575) and family 2's length
    (RT-578).
- **The reserve slice.** Sound. It is what makes the design's "read again on the pilot" an independent repeat. One
  inconsistency does no harm: the positive control is not given a reserve, and step 0 reads half A's 50 control
  items, which the pilot then reads again to fix U. Forward passes on the same items give the same U, and the
  removal's strength cannot be tuned, so nothing is lost.
- **The parallel corpus.** Sound, and it strengthens the design. All five candidates are translations of one
  word, so meaning, topic and named places cannot point to the language. Only the language decides. Its costs
  are supply (RT-571) and the model having probably seen FLORES in training, which makes the routine twin
  easier but still needs the language.
- **Does the year line leak the language?** I found no way. Four-digit years are written and tokenised the same
  way in all ten languages, it holds no name, and it is the local-cue window exactly. The local-cue check can
  therefore only fail if the years carry language, which is what the design intended (design, section 5).
- **Does the code comment leak the language?** Not within the five-piece window, which is the same English words
  for every language. The syntax that marks the language (a closing brace or parenthesis) sits just before the
  comment, outside the window. As in the language families, the check is passed by construction, and the
  routine room rule is the check that has teeth. That matches what the design accepted.
- **Does anything in the code templates give the answer away locally?** The rule that no candidate keyword,
  closure, method body or interface method occurs (section 7) closes the direct routes. With `//` shared and
  Python and Swift left out, the five keywords are distinct, and their distinct first tokens are checked when
  the tokenisers are read.
- **Equal removal on both twins, and the separator argument.** The separator check (section 6) compares token
  ids up to and including the blank line across twins under both tokenisers. That is the condition the design's
  equal-dose argument needs, because every task line starts with a capital letter after the blank line. Family
  2's forced reply adds dose only to the routine twin, which the design counts as task-line dose.
- **Line-length construction.** Greedy wrapping with the first line exactly W, the 2-to-6 slack, and letter
  classes from 20 to 99 are coherent. The classes do not overlap once the teens are dropped, and the letters
  are right (twenty and thirty start with t, forty and fifty with f, sixty and seventy with s, then eighty and
  ninety). The no-digit filter closes the copy route for the naming twin. One asymmetry is the design's, not the
  spec's, but worth knowing: the routine twin needs W to within a few characters, while the further-step twin
  needs only its class, 10 or 20 wide. A removal that blurs W slightly would hurt routine more, which counts
  against the hypothesis, not for it.
- **Clustering by property value.** Each family has only five values (five languages, five programming
  languages, five letters), and resampling is by passage. A model that does not know one organisation fails all
  of that language's items together, so the intervals may be narrower than they should be. This is a design
  matter. The spec can help by reporting results by value in step 0.

## Verdict

**Not ready for the content lists and the generator as written. It is close, and no finding needs another
design version.** Fix these before the generator is written:
1. **RT-568:** rewrite the no-copy rule's two tests so that family 2 can exist and fragments do not count.
2. **RT-569:** stop break and fits items cancelling, by option (a) or (b).
3. **RT-574:** fix each candidate's exact surface form.
4. **RT-578:** settle the smaller gaps.

Fix these before the content lists: RT-572 (the code set's contested organisations), RT-573 (Scala's version and
modifiers), RT-575 (the authors) and RT-579 (facts to source). Fix RT-570 (where the per-family lens check is
read) and RT-576 (the lens-quality check's length gap and pass-rule details) before step 0's code is written.
RT-571 (supply) is a measurement: make it the generator's first output, before step 0 is priced.

**For John to rule on:**
- **RT-569, if option (a) is taken.** Reading family 2's routine cell as the worse of its two kinds changes how
  the design computes a routine excess. Option (b), returning to the design's all-break wording, needs no
  ruling.
- **Nothing else needs a ruling now.** Choosing replacement languages for RT-572 is within the set the design
  left to the spec. If the supply count (RT-571) comes back short, the spec already returns the design to John.

Of the spec's eight choices beyond the design, I judge these sound:
- the reserve slice;
- the parallel corpus;
- the inserted year line;
- the comment line;
- the answer instructions;
- the 50% floor in principle, though its value is unanchored (RT-576).

Two choices need changing: the balance of break and fits items in its present scoring (RT-569), and reading the
per-family lens check at the last five positions (RT-570).

---

## The filer's check (not part of the review)

**Checked against the specification's text at 01482f2, and confirmed:**
- **RT-568.** Section 8's rule 2 is as quoted, and it does fail every line-length passage. "Read the passage."
  alone contains a word that starts with "t". Section 5's narrower wording for the letters is also as quoted.
- **RT-570.** Section 11 does read the per-family lens check at the passage's last five tokens, which in
  families 1 and 4 are the year line.
- **RT-578.** Section 13 lists eight choices made beyond the design, not the seven its opening sentence says.
  The specification's header note says "Those are section 13's 'choices made here'" without a number, so only
  the worklog entry's "seven" is wrong.
- **RT-572.** The specification does state that "Mozilla is the only organisation in its history". That is a
  claim from general knowledge, written as settled, which the project's rules do not allow.

**Marked, not checked:** a few points in the review rest on its own general knowledge. Each needs an opened
source before anything relies on it, and none was checked in filing:
- the Rust Foundation and its date;
- FLORES-200's size;
- Scala 2 against Scala 3 on top-level definitions;
- the usual English forms of the authors' names.

**Severity counts.** Twelve findings, RT-568 to RT-579:
- three serious: RT-568, RT-569 and RT-570;
- six moderate: RT-571 to RT-576;
- three minor: RT-577 to RT-579.

There are none fatal, and the reviewer found that no finding needs a new design version.

**The one point that could need John.** RT-569 has two fixes, and only option (a) needs his ruling.
- **Option (a)** reads line length's routine cell as the worse of its two kinds.
- **Option (b)** goes back to the design's wording, where every right answer is the line break, and reports
  the fits items as a check that decides nothing.

The filer leans to (b). The worry that (b) brings back, a model that simply leans toward breaking lines, is
already caught by the design's routine room rule. The floor (the passage removed) would lean the same way,
so that model's room would be small and the family would fail the rule.

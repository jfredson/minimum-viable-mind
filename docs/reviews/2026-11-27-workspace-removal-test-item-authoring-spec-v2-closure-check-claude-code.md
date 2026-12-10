*Filed 2026-11-27 by the session that wrote the specification. The review is reproduced verbatim, as the
reviewer saved it (`review.md` in its scratch folder).*

*The reviewer was a fresh Claude Code session with no history of this conversation. It wrote none of the
specification, the design or their earlier reviews. It worked read-only in a detached worktree at commit
7763c51, using only its own scratch folder, which was created empty for it, and ran one small script there
(`word_start_check.py`). It changed nothing in the repository (`git status` clean, checked by the filer). It
opened no web page, downloaded nothing and spent nothing. Nothing in its text was changed in filing.*

*The filer's check follows the review, below a rule, and is not part of it.*

# Closure check of the workspace removal test's item authoring specification, version 2

*I am a fresh reviewer with no history with this specification, its design or their earlier reviews. I worked
read-only in the detached checkout `/private/tmp/claude-501/spec-review-wt2` (commit 7763c51) and changed
nothing there. I wrote only this review and one scratch script, both in
`/private/tmp/claude-501/workspace-review09/`. I opened no web page, downloaded nothing, installed nothing and
spent nothing. Date: 2026-11-27.*

In this review "the spec" is `experiments/11-workspace-removal-test/item-authoring-spec.md` at 7763c51
(version 2), "version 1" is the same file at 01482f2, and "the design" is
`docs/workspace-removal-test-design-2026-11-26.md`, version 0.7.1. A "twin" is one of the questions asked about
one passage (routine, further-step, naming, and in family 2 the new "fits" twin). The "no-copy rule" is the
design's rule that no answer choice may already appear in the prompt.

## What I opened

- The spec, version 2, in full (708 lines).
- Version 1, read in parts through `git show`, to compare wording (supply, line length, code).
- The first check and the filer's note below it
  (`docs/reviews/2026-11-27-workspace-removal-test-item-authoring-spec-first-check-claude-code.md`), in full.
- The design, sections 4 to 6, 9 and 12, closely.

I did not open either model's tokeniser, the FLORES+ corpus or the `wordfreq` word-frequency list: none is in
the checkout, and none is installed on this Mac (I checked that the Python packages `wordfreq`, `tokenizers`,
`sentencepiece` and `regex` are absent; I installed nothing). So every point below about how a word splits into
tokens, about English word frequencies, or about the corpus's size is a likelihood from general knowledge, to be
measured, not a measured fact.

## What I ran

One scratch script, `/private/tmp/claude-501/workspace-review09/word_start_check.py`:
- It applies the spec's test 2 (section 8: the candidate's whole string "starts a word", where a word starts
  "after a space, at the start of a line or at the start of the reply") to short passages that plainly show the
  candidate word after a quotation mark, a bracket, an elided article, "¿", a hyphen, or with a comma attached.
  The spec's test misses all seven; a version that counts any non-letter, non-digit character as a word start
  catches all seven.
- It approximates the pre-splitting step of a Qwen-style tokeniser (the published pattern, with letter classes
  approximated because the `regex` module is not installed). It groups one punctuation mark with the next word
  ("„Damals", "(durante", "'équipe"), and groups punctuation with a following line break ("report" then ",\n").
- It does the supply arithmetic used in RT-582 below.

## The earlier findings (RT-568 to RT-579)

- **RT-568 (the no-copy rule rejected every line-length passage and counted word fragments): closed, with a new
  hole in the fix.** Section 8 now has two tests on word starts and a separate rule for one- and two-character
  candidates. I checked the fixed lines again: no single-letter word and no digit appears in the opening line or
  any task line, so the letters t, f, s, e, n and the numbers can no longer fail a family by themselves. Section
  5's separate wording is gone, and the inflection limit is stated and measured. But the definition of "starts a
  word" lets plain copies through after punctuation (RT-580).
- **RT-569 (break and fits items could cancel): closed, as John ruled.** Every routine right answer is the line
  break, and the fits twin decides nothing. One knock-on effect: the fits twin's answer choices now go through
  the shared filters and can decide which passages are used (RT-583).
- **RT-570 (the per-family lens check read only the last five tokens): closed in substance.** It now reads the
  body positions as a share of top-ten readings, and the last-five reading is reported only. Its status is
  undermined by the "common word" rule (RT-581) and by an open question about whether 0.25 may change after step
  0 (RT-586).
- **RT-571 (supply, and a fallback that broke independence): partly closed.** The supply count comes first, the
  default article rule and equal shares are stated, and the relaxation order is fixed. But the new
  one-article-across-all-families rule is very likely impossible to meet from FLORES+, how articles are shared
  out among families and languages is not said, and the last relaxation step changes the design's resampling
  rule (RT-582).
- **RT-572 (contested code answers): closed.** TypeScript replaces JavaScript, the "only organisation" sentence
  is gone, the question asks where a language was first developed, and Rust is conditional on its source. A
  weaker version of the same pull remains (RT-585, minor).
- **RT-573 (the code reading point differed by language): closed.** Scala 3 and its compiler are named, the
  templates use no modifiers, and margins are reported by language. One template gap: Go needs a package line
  to parse (RT-587).
- **RT-574 (the exact form of each candidate): mostly closed.** The table settles case, leading space and
  context, n includes punctuation, and elided or punctuation-led first pieces are rejected. One case the table
  gets wrong: the line break after a piece that ends in punctuation (RT-584).
- **RT-575 (authors matched by spelling): closed.** Five rules, plain-letter names, first tokens of three or
  more characters, and revised pools. Turkish may end with one author, which the spec states.
- **RT-576 (the lens-quality check's length gap and pass rules): closed.** A third reading at item length,
  pooled rules with each set reported, the chat layout stated, and the floor labelled unanchored.
- **RT-577 ("common word" undefined): closed as asked, but the chosen definition causes a serious new problem**
  (RT-581).
- **RT-578 (smaller gaps): closed.** Each of the seven points is answered in the place section 15 names.
- **RT-579 (facts needing a source): closed.** The tokenisers' digit splitting and `wordfreq`'s coverage are
  in section 3's list.

## New findings

### RT-580. The no-copy rule's "starts a word" counts only words after a space or at a line start, so a candidate shown after a quotation mark, bracket, elided article, "¿" or hyphen is not caught. Moderate (before the generator).

**Evidence.** Section 8 defines "starts a word" as "the token comes after a space, at the start of a line or at
the start of the reply", and uses it in both tests. My script shows test 2 missing "Damals" in „Damals,
"durante" in (durante, "équipe" in l'équipe, "inverno" in dell'inverno, "Durante" in ¿Durante, and "Ostsee" in
Nord-Ostsee-Bahn. These are not word fragments: each is the whole word, shown as itself, which is what the
design's rule forbids ("not as the whole word in any form"). Test 1 cannot catch them either: a Qwen-style
tokeniser joins one punctuation mark to the following word before splitting ("(durante" is one pre-token), so
the token for "dur" or "Dur" at a word start never occurs there. Elided articles are frequent in the French and
Italian passages, and German quotation marks sit directly against the word.

Two smaller points in the same rule:
- **"After a space" is not how either tokeniser stores a space.** In Qwen's tokeniser the space is inside the
  token (" French" is one token), and in Gemma's SentencePiece tokeniser it is the "▁" mark inside the token.
  A builder who looks for a space token before the candidate's token will find almost none, and the rule will
  pass nearly everything. The spec's "either form (with or without a leading space)" shows the intent, but the
  definition should be written on characters, not on neighbouring tokens.
- **Test 2 compares "the whole string"**, and family 2's pieces keep their punctuation (section 8, "n ... 
  punctuation included"). So "report," as a candidate does not match "reports" in the passage.

**Why it matters.** Copying a word already on the screen needs no knowledge of the property, and it would
survive the removal whether the hypothesis is right or wrong. That is the reason for the rule (design, section
5).

**Fix.** Define a word start on the text's characters: a position at the start of the prompt or preceded by any
character that is not a letter or a digit. Apply test 1 through each token's character span: the token starts a
word if, after any leading space or "▁" is set aside, its first character is at a word start. Apply test 2 and
the short-candidate rule with the same definition, to the candidate string with trailing punctuation removed.
This keeps the version 2 point that a fragment inside a word does not count.

### RT-581. The "common word" rule (an English Zipf frequency of 4.0 or more) is likely to make French, German, Spanish, Italian, and the counts twenty to fifty uncountable, so family 1's lens check comes out unchecked and the family leaves the pool for a reason that has nothing to do with the lens. Serious (before step 0's code is written).

**Evidence.** Section 11 drops a name if "its own text, without the leading space, has an English Zipf frequency
of 4.0 or more", and a family with fewer than three countable names is unchecked and "leaves the pool". From
general knowledge, to be confirmed with `wordfreq`: "french", "german", "spanish" and "italian" are all well
above 4.0 in English (they are everyday words), as are "greek" and probably "polish"; "twenty", "thirty",
"forty" and "fifty" are above 4.0, while "sixty" to "ninety" are near or below it. `wordfreq` also lower-cases
every word, so it cannot tell "French" from "french". If those values hold:
- **Family 1** keeps only " Portuguese", one countable name, so it is unchecked and leaves the pool.
- **Family 2** loses the t and f classes and keeps three, at the edge.
- **Family 4** keeps Finnish, Hungarian and Turkish, at the edge.

The worry behind RT-577 was a first token whose ordinary English use is a different meaning (" Go" the verb,
" Rust" the oxide, " Polish" the verb). " French" is common, but its common use is the nationality and the
language, which is the property. Frequency measures how common a word is, not whether it means something else.

There is a second gap in the same check. It asks whether the name is in the top ten, but not whether it is in
the top ten more on its own passages than on the family's other passages. A readout that shows a general cluster
of language names on every non-English passage would put " French" in the top ten on German passages too, and
the family would pass without the lens telling the languages apart.

**Why it matters.** A family that leaves the pool on one model leaves on both (design, section 6). Family 1 is
the family built on the study's own language experiment. With family 1 out and family 2 at risk of failing the
gate (the design's own warning), fewer than three families may remain and the design returns to John, because of
how a word list was used rather than anything about the lens or the removal.

**Fix.** Replace the frequency test with a test of whether the name picks out its own value. For example: a
name counts toward the family's pass only on passages where its top-ten share is higher on its own value's
passages than its mean share on the family's other four values' passages, by a stated margin; report both
shares. That answers both the "common word" worry and the cluster worry, and it needs no outside word list. If
a frequency rule is kept, apply it only to a short list of names whose ordinary English use is a different
meaning, written out now and confirmed by the review.

### RT-582. The rule that one article gives one passage across all families is very likely impossible to meet from FLORES+, and the rules for sharing articles among families and languages are not stated. Serious (before the supply count is coded).

**Evidence.**
- **Arithmetic.** Families 1, 2 and 4 all draw on the same corpus (sections 4 and 5), and section 4 says "One
  article gives at most one passage in the whole test, across all families". Step 0's sample takes 40 passages
  per family from the reserve slice (section 10), so the reserve needs 120 usable articles. At 15%, that needs a
  corpus of about 800 usable articles, before any filter (my script). The halves need at least 180 each at the
  design's minimum of 60 per family, which the simulation is expected to raise (design, section 6). Version 1
  said the corpus "has a few hundred articles"; my general knowledge is that FLORES's public part is about 2,000
  sentences from well under 900 articles, a few sentences each. That needs checking, but the gap is large.
- **Family 2 needs long English stretches.** Five lines at a width of 80 to 99, plus the sixth line's forced
  reply, is about 500 to 600 characters from one article, and the start may move forward until the first line
  is exactly W. If articles hold only a few sentences, the e and n classes may be close to unbuildable, and the
  classes are drawn evenly.
- **The year line eats the token window.** If both tokenisers split numbers into single digits, five years with
  separators cost about 25 to 30 tokens. That leaves about 30 to 90 tokens for two to four sentences in the 60
  to 120 window, which Greek, Finnish and Hungarian may often exceed. With equal shares set by the scarcest
  language, one such language caps all of family 4.
- **The relaxation order does not reach family 2.** Steps 1 and 2 relax the Zipf cap and frequency matching,
  which apply only to families 1 and 4.
- **Assignment is unstated.** An article that is usable for several families, or several languages, can give
  only one passage, but nothing says which. A greedy order (family 1 first, say) would quietly favour one family.
- **Step 3 changes a design rule.** "From then on, the intervals resample by article" departs from the design's
  "10,000 paired resamples, by passage" (section 6). It is the more honest choice, but the design should say so,
  and the sample-size simulation must resample the same way.

**Fix.**
1. Take family 2 from a separate English source with longer articles, held apart from the lenses' fitting text,
   the bank and every other item. That frees the parallel corpus for families 1 and 4, which are the ones that
   need it. It is another download and needs John's go, so it belongs in section 1's list now.
2. State how articles are shared out: for example, the seed assigns each article to one family and one language
   among those it can serve, before the slices are filled.
3. Say whether the 60-to-120 window counts the year line. Since section 11's third reading now covers lens
   quality at item length, the window is the spec's own choice and could be widened or measured on the body
   alone.
4. Either drop relaxation step 3 (return to John instead), or record the change to resampling by article as an
   amendment to the design's section 6, so the simulation and the test use the same rule.

### RT-583. The fits twin, which decides nothing, goes through the same filters as the deciding twins, and its right answer lies inside the routine twin's forced reply. Moderate (before the generator).

**Evidence.** In section 5 the fits twin's reply stops earlier on the same line "at a column where the next
piece fits". That next piece is therefore one of the pieces the routine twin's forced reply goes on to show.
Section 8 says "Each passage is checked against all candidates of all its twins (the routine, further-step,
naming and, in family 2, fits twins)" and that the rule covers "any forced reply", without saying whether each
candidate is checked against its own twin's prompt or against every twin's prompt. Read the second way, every
family-2 passage fails. Read the first way, a fits-only failure still "rejects the passage for every twin", so a
twin that decides nothing chooses which passages enter the deciding battery and further cuts family 2's supply
(its next piece must also be a word not shown in the five lines). Separately, the fits twin uses "the same three
stand-in words", which were length-matched to the routine twin's next piece, not to the fits twin's.

I checked the other places the fits twin could reach a decision, and it does not: the separator check is met
because the fits twin shares the routine twin's task line; dose, the gate, matching and the room rule all use
only routine and further-step twins.

**Fix.** Check each twin's candidates against that twin's own prompt. Let a fits-only failure drop the fits twin
on that passage, with the count reported, and never the passage. Either length-match the fits stand-ins to the
fits piece or say that they are kept the same on purpose.

### RT-584. In family 2, scoring the line break as a separate newline token after a piece that ends in punctuation is not how a Qwen-style tokeniser writes that text, which biases the routine twin against its right answer. Moderate (before the generator).

**Evidence.** Section 8's table scores "the line break as one newline character" after "the forced reply's last
piece, with no trailing space". A Qwen-style pre-splitter groups punctuation with the line break that follows it
("report,\n" becomes "report" then ",\n"; my script). So in the passage's own lines, a line that ends in a comma
or full stop ends in a joined token, while at the reading point the context already ends with the comma and the
model must give the newline on its own, a split it has rarely seen. That lowers the right answer's probability on
those items only. Gemma's tokeniser may behave differently; it is not measured.

**Fix.** Add a reply-boundary check like section 6's separator check: for each scored candidate, the tokens of
the context must be an exact prefix of the tokens of the context with the candidate added, under both
tokenisers. Or simply require the routine twin's last forced piece to end in a letter.

### RT-585. Two of family 3's wrong answers still carry a pull towards their item's language: Mozilla on TypeScript items and Google on Kotlin items. Minor (report in step 0).

**Evidence.** TypeScript is a superset of JavaScript and shares its keyword, and JavaScript is closely tied to
Netscape and Mozilla, the same tie RT-572 named. Google promotes Kotlin as the main language for Android. Under
"first developed", neither wrong answer is also right, so section 8's rule is met; but both pulls will lower
those languages' further-step margins. Section 7 also lets a TypeScript snippet hold only constants and a type
alias, so the type alias is the only thing that tells it apart from JavaScript.

**Fix.** Require each TypeScript snippet to carry type annotations on its constants as well. In step 0, report
the further-step margin by language and which wrong answer comes second.

### RT-586. The spec leaves the 50% floor, and implicitly the 0.25 share, open to change after step 0 reports, although family membership turns on them. Moderate (before step 0).

**Evidence.** Section 11 says the 50% floor "stands until step 0 reports the real plain rates, and if they
suggest another value, that is put to the review before anything is decided on it", and for 0.25, "Step 0
reports each family's full spread of shares, so the review can see what the cut-off does." The design says
step 0 settles the open questions with "pass rules fixed here" (design, section 9, step 1), and family
membership is decided on step 0 and then on the pilot (design, section 6). A cut-off reset after seeing which
families it keeps is a choice made on the results.

**Fix.** State that both values bind at step 0 and on the pilot as written. Any change after step 0 is a ruling
for John, recorded with its reason, before the pilot is run, and applied to step 0's families as well.

### RT-587. Smaller gaps. Minor (before the templates and the lens-check code).

- **Go needs a package line.** A Go file does not parse without `package <name>` at the top. Section 7's
  template list (imports, constants, types, comment) omits it, so the "it parses" filter would reject every Go
  snippet. Name the package line in the Go template (it carries no organisation or language name if it uses a
  subject word).
- **The denominator of "half its passages".** With some names uncountable, say whether a family passes when half
  of all its passages pass or half of its countable ones.
- **The first eight positions.** The reason given ("which the bank also leaves out") does not apply: the bank
  drops a prompt's first positions, and the passage starts well inside the prompt. At W = 20 these eight are
  about a third of family 2's body. Either drop the exclusion or give its real reason.
- **Lens padding uses reserve articles.** The third lens reading pads with "English sentences from the reserve
  slice", which spends articles the reserve is short of (RT-582). Any held-apart English text will do.
- **Stand-in length.** n includes punctuation, but the stand-ins are "English words of length n". Say whether a
  stand-in is n letters, or n − 1 letters plus the same punctuation.

## Checked and not raised

- **John's ruling is carried out.** Every routine right answer is the line break (section 5), the fits twin is
  reported in step 0, the pilot and the test, and nothing in sections 6, 8, 10 or 11 lets it decide anything,
  apart from the filters in RT-583.
- **The short-candidate rule.** With single letters and numbers judged only as tokens at word starts and as
  standalone words, no fixed line hits them. Digits are excluded from family 2's passages.
- **SentencePiece word-start marks.** Gemma's tokeniser writes a word's leading space as "▁" inside the token
  and, at a line start, usually writes no mark. The spec's "either form (with or without a leading space)" covers
  both, once the definition is written on characters (RT-580).
- **Family 2's length exemption and dose.** Passages run from about 25 to about 130 tokens by class, but each
  pair's twins share the passage, so the dose on the passage is equal within a pair (separator check), and the
  third lens reading pads to the longest item.
- **The per-family lens check's body positions.** Leaving out the year line and the closing comment is right:
  those stretches were built to carry no trace of the property.
- **"Unchecked leaves the pool."** Sound in principle, matching the design's requirement that the lens be shown
  to see the property. It is only a problem through RT-581's definition.
- **The authors' rules.** No family is unbuildable on its face. Turkish is thin (two names, one conditional) and
  rule 4 (a first token of three or more characters, with no leading space) may cut short names such as Lem,
  Ady, Prus and Kivi; the spec returns to John only if a language is left with none, which is the right
  response. Plain-letter names can still look like their language (Kazantzakis, Karinthy), but matching a
  name's look to a passage needs the passage's language first, so it is not a one-step surface match.
- **TypeScript and "first developed".** The keyword is distinct, the comment marker is shared, and "first
  developed" is a narrowing of the design's "created" that is listed as a choice in section 13.
- **The banned country lists** are now defined and narrowed honestly in section 8.
- **The reserve slice and the control's reuse of half A** are as the first check found them.

## Verdict

**Ready for the downloads, once one item is added to their list; not yet ready for the generator or step 0's
code.** No finding is fatal, and none needs a new design version, except that the last relaxation step's
resampling rule should be recorded against the design.

- **Before the downloads are asked for:** decide family 2's source (RT-582, fix 1). If it moves off FLORES+,
  that source joins section 1's list for John's go.
- **The content lists** can be written now, with RT-585's type-annotation rule and RT-587's Go package line in
  the code templates.
- **Before the generator and the supply count:** RT-580 (word starts), RT-582 (the article rules and the token
  window), RT-583 (the fits twin in the filters) and RT-584 (the line break's token form).
- **Before step 0's code:** RT-581 (replace the "common word" rule) and RT-586 (fixed cut-offs).

**For John:**
- the go on the downloads, including any separate English source for family 2;
- RT-582's relaxation step 3: whether resampling by article may replace the design's resampling by passage, or
  whether a short family returns to him instead;
- any change to the 50% floor or the 0.25 share after step 0 (RT-586).

---

## The filer's check (not part of the review)

**What the filer checked against version 2's text at 7763c51, and confirmed:**
- **RT-580.** Section 8 defines "starts a word" as after a space, at the start of a line or at the start of the
  reply, and nothing else.
- **RT-581.** Section 11 sets the "common word" bar at an English Zipf frequency of 4.0 for the name's own
  text. Section 11 also makes a family with fewer than three countable names unchecked, and unchecked
  families leave the pool.
- **RT-582.** Section 4 says one article gives at most one passage "in the whole test, across all families",
  and section 5 takes family 2 from the same corpus. Relaxation step 3 does switch the intervals to resampling
  by article.
- **RT-583.** Section 8 checks each passage "against all candidates of all its twins", and lists the fits twin
  among them.
- **RT-586.** Section 11 says that if step 0's plain rates suggest another value for the floor, "that is put to
  the review before anything is decided on it". So the value is open after step 0 reports.

**What the review rests on but the filer did not check.** These are the reviewer's general knowledge, and
were not checked in filing:
- word frequencies;
- the size of FLORES+;
- how each tokeniser splits text;
- the pull between organisations and languages.

The reviewer says plainly that each still needs measuring.

**Severity counts.** There are eight new findings, RT-580 to RT-587:
- two serious: RT-581 and RT-582;
- four moderate: RT-580, RT-583, RT-584 and RT-586;
- two minor: RT-585 and RT-587.

None is fatal, and none needs a new design version.

**Where the filer leans on the two points the reviewer named for John.** Both are leanings, not decisions:
- **RT-582, the article rules.** Keep the design's resampling by passage, and do not reuse articles. Take
  family 2 from a separate English source. If a family still falls short, return it to John. That needs no
  ruling, because it changes nothing in the design.
- **RT-586, the 50% floor and the 0.25 share.** Fix both values now. After step 0, a change could only come by
  John's ruling, made before any removal result is read. That also needs no ruling now.

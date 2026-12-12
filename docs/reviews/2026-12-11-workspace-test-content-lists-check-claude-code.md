# Check of the workspace removal test's content lists (2026-12-11)

*An independent read by a separate reviewing agent of the positive control (`data/control.json` and its two
build scripts), the authors' and code languages' lists, and the code templates, against the item authoring
specification (2.1, with amendments 17 and 18). It opened a few live pages and ran the no-copy check over every
template word. It edited nothing. Recorded here in short, with what was done about each finding.*

1. **Serious: six capital items could be answered in one step,** because the person was born in the capital. Fixed: a
   person born in the capital or inside it (Wikidata "located in", saved answer of 48 places) is left out of the
   capital kind, and so is anyone born in the Brussels-Capital Region. Israel (Jerusalem's standing is disputed) and
   Luxembourg (the capital carries the country's name) are left out of the capital kind too.
2. **Serious: Rust's "first developed at Mozilla" fails section 7's condition** ("in plain terms"): its article also
   says Rust began as Graydon Hoare's personal project, written in his free time. **Put to John,** as section 7
   requires.
3. **Moderate: Cavafy's saved sentence was cut at an initial.** Fixed: sentences are never split after a single
   capital letter.
4. **Moderate: the authors' rule 1 rested on nationality.** Each author now carries a second sentence, read on
   2026-12-11, tying them to the language (`data/sources/author_language_sentences_2026-12-11.json`). Pessoa's own
   source says he published four books in English and one in Portuguese in his lifetime, so he fails rule 1 and is
   dropped; Portuguese keeps Saramago and Amado. For several authors the best sentence still names a nationality
   ("a French novelist"); whether that is enough is **put to John**.
5. **Moderate: "Oceania" and "Australia" both used for a continent.** Fixed: Oceania throughout.
6. **Moderate: the violin item's source says "four strings (sometimes five)", and 5 was a wrong answer.** Fixed: 8 in
   its place.
7. **Moderate: some study sources did not state their fact.** Fixed: calcium is now sourced by "the most abundant metal
   ... in the human body" with bone's "mainly calcium"; the emerald by the Emerald article ("birthstone for May"); the
   Amazon by "across Brazil to the Atlantic".
8. **Minor: Venezuela's currency changed form in 2021.** Kept: the word "bolivar" still holds. Noted here.
9. **Minor: "bir" misspelt.** Fixed: "birr".
10. **Minor: some Rust constant names start with the first token of "Rust" or "Kotlin" in Qwen ("R", "K").** Kept: the
    generator's no-copy check rejects those snippets, and the count by subject and language is reported.
11. **Minor: Kotlin's sentence was typed into the script.** Fixed: read from the live page and saved.
12. **Minor: bookkeeping.** The counts in the script's description are corrected (25 study items, 75 new). The Space
    Needle item's recorded middle fact is the study's own field; a note says the middle fact is the state. Five or six
    of the eighteen currency items answer "dollar"; noted.

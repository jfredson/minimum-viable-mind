# The workspace removal test's free downloads (2026-11-27)

*Recorded 2026-11-27 by the session that wrote the item authoring specification. The downloads were made on
John's go of the same day ("Yes, download them"), in answer to the list in the specification's section 1
(`experiments/11-workspace-removal-test/item-authoring-spec.md`). John accepted the two gated terms himself
on Hugging Face. Gemma's licence had in fact already been accepted earlier, and FLORES+'s was accepted on
2026-11-27. No model weights were downloaded, and nothing was spent.*

**Where they are.** Everything is stored outside git, in the project's ignored cache, `.hf-cache.nosync/`, in
the main checkout. Hugging Face downloads used John's own access token, already saved on this Mac, and only
for these files. Each repository's revision is pinned in a `REVISION` file beside its files.

## Tokenisers and configurations

| Source | Revision | Folder | Files |
|---|---|---|---|
| [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B), not gated | `851bf6e8` | `qwen3.5-4b-tokenizer/` | tokenizer, vocabulary, merges, chat template, `config.json`, licence |
| [google/gemma-3-4b-it](https://huggingface.co/google/gemma-3-4b-it), gated (Gemma licence) | `093f9f38` | `gemma-3-4b-it-tokenizer/` | tokenizer (`.json` and `.model`), its configuration, special and added tokens, chat template, `config.json` |

**Neither tokeniser needs outside code.** Neither tokeniser configuration has an `auto_map` entry, so loading
either one runs no code from its repository.

**What the configurations give.**
- Qwen3.5-4B: 32 layers, width 2,560, which matches the design.
- Gemma 3 4B: 34 layers, width 2,560.

Step 0 confirms both.

## FLORES+

- **The source.** [openlanguagedata/flores_plus](https://huggingface.co/datasets/openlanguagedata/flores_plus),
  revision `286d1e92`, released under CC BY-SA 4.0 (its README).
- **What was downloaded.** The `dev` and `devtest` files for the ten languages (French, German, Spanish,
  Italian, Portuguese, Polish, Finnish, Hungarian, Greek and Turkish), plus the README and change log. That is
  9 MB in `flores-plus/`.
- **Its size.** 2,009 sentences in 562 articles.
- **Its terms, and how they are kept.** They are handled in the specification's section 17: no FLORES+ text
  goes into this public repository.

## The word-frequency list

`wordfreq` 3.1.1 was installed into the project-only environment, `.venv/`. It covers all ten languages and
English.

## Parsers for the five programming languages

| Language | Parser | How installed |
|---|---|---|
| TypeScript | `tsc` 5.9.3 | npm, into `.hf-cache.nosync/parsers/ts/` only |
| Go | `gofmt` from Go 1.26.3 | already installed |
| Rust | `rustc` 1.100.0 | Homebrew `rustup`, with the minimal stable toolchain, and no change to the shell's path |
| Kotlin | `kotlinc` 2.4.21 | Homebrew, using the Homebrew Java already present |
| Scala 3 | Scala 3.10.1 | Homebrew |

A test snippet in each language, built like the specification's templates, parsed cleanly in all five.

## Gutenberg books

The catalogue, `pg_catalog.csv` (SHA-256 `8c06ec1c…`), and the books came from Project Gutenberg's official
mirror, `gutenberg.pglaf.org`. The main site was turning away automated requests with a six-hour wait.

**How the books were chosen.** The rule was fixed before any book was read, and the script recorded its result
in `gutenberg-books/selection.json`.
1. **Which books were eligible.** Text items in English whose subjects or bookshelves name essays, history or
   travel. Fiction, poetry, drama, children's books, periodicals, reference works, tables, statistics,
   collections of sources or letters, and books on law were all left out. That made 12,560 eligible
   books.
2. **The order.** The eligible books were sorted by their Gutenberg number and then shuffled with seed 0.
3. **Which were kept.** Books were taken in that order. A book was kept if its text, without Gutenberg's front
   and back matter, was at least 150,000 characters long, and if digits made up less than 0.3% of its
   characters. The first 32 books that passed were kept.
4. **What was turned down.** 70 books were turned down on the way: 50 for digits and 20 for
   length.
5. **What the books are for.** The first 30 kept are line length's books. The last two are kept apart for
   padding the lens check, as the specification's section 5 asks.

**One caution for whoever builds the items.** These are books from the nineteenth and early twentieth
centuries, and some hold the period's language about race and empire. The test only shows them to the models,
for counting characters. Nothing from them will be quoted in public copy without a reader checking it first.

| # | Gutenberg number | Title | Characters | Use |
|---|---|---|---|---|
| 1 | 70180 | Twenty years around the world | 1,422,885 | items |
| 2 | 46328 | In the Old West | 471,313 | items |
| 3 | 27240 | Pyrrhus | 357,591 | items |
| 4 | 49881 | Reminiscencies of a Confederate soldier of Co. C, 2nd Va. Cavalry | 225,312 | items |
| 5 | 43959 | The Arctic Whaleman; or, Winter in the Arctic Ocean | 370,852 | items |
| 6 | 70889 | Travels of an Arab merchant in Soudan (the Black Kingdoms of Central A | 495,627 | items |
| 7 | 10112 | American Political Ideas Viewed from the Standpoint of Universal Histo | 199,170 | items |
| 8 | 1863 | Notes on a Journey from Cornhill to Grand Cairo | 375,493 | items |
| 9 | 19814 | Three years in France with the Guns: Being Episodes in the life of a F | 198,273 | items |
| 10 | 41475 | Old Times in Dixie Land: A Southern Matron's Memories | 361,981 | items |
| 11 | 6469 | Queen Victoria, her girlhood and womanhood | 426,923 | items |
| 12 | 13911 | Little Journeys to the Homes of the Great - Volume 03 | 378,965 | items |
| 13 | 16606 | Elizabeth Fry | 401,314 | items |
| 14 | 37372 | In the Russian Ranks: A Soldier's Account of the Fighting in Poland | 506,631 | items |
| 15 | 22871 | Over the Rocky Mountains to Alaska | 184,470 | items |
| 16 | 75745 | Alsace in rust and gold | 328,431 | items |
| 17 | 10399 | The Story of Louis Riel: The Rebel Chief | 357,013 | items |
| 18 | 5416 | The Memoirs of Count Grammont — Complete | 633,350 | items |
| 19 | 59400 | The History of Christianity | 1,037,319 | items |
| 20 | 45631 | Twelve Years a Slave | 483,585 | items |
| 21 | 22254 | The Substance of a Journal During a Residence at the Red River Colony, | 267,660 | items |
| 22 | 16797 | Luther and the Reformation: | 248,612 | items |
| 23 | 40938 | Wigwam and war-path; or, The royal chief in chains | 1,149,867 | items |
| 24 | 69750 | Under the periscope | 348,551 | items |
| 25 | 39911 | The Army Mule, and Other War Sketches | 289,890 | items |
| 26 | 13235 | In the Ranks of the C.I.V. | 309,067 | items |
| 27 | 33472 | With the World's Great Travellers, Volume 2 | 513,448 | items |
| 28 | 76216 | From the Yalu to Port Arthur | 593,848 | items |
| 29 | 66899 | The Flowers and Gardens of Madeira | 190,246 | items |
| 30 | 39298 | Modern Leaders: Being a Series of Biographical Sketches | 920,038 | items |
| 31 | 39999 | The Great Acceptance: The Life Story of F. N. Charrington | 446,951 | padding |
| 32 | 48275 | The Philosophy of History, Vol. 2 of 2 | 500,805 | padding |

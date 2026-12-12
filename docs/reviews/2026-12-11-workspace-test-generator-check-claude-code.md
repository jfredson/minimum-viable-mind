# Check of the workspace removal test's item generator (2026-12-11)

*An independent read by a separate reviewing agent of `src/generate.py` with `src/wrt.py`, `src/fam14.py`,
`src/fam2.py` and `src/fam3.py`, against the item authoring specification, and of a dry run of the reserve slice.
It reran the generator in a scratch folder, edited nothing and quoted no FLORES+ text. It found the slices and
seeds, the twins in section 8's exact forms, the right-answer indices, the floor and local-cue prompts, family 2's
break point and fits twin, the anomaly items, the control's halves and the FLORES+ rule all as specified: the files
meant for git hold no FLORES+ text. Recorded here in short, with what was done.*

1. **Serious, fixed: the author draw changed from run to run with the same seed,** because names from a set were
   sorted with random keys. They are now sorted first. Two runs with seed 1 now give identical files in every family.
2. **Serious, fixed: the copy and name checks could miss words after a Turkish capital "İ",** whose lower case is
   two characters long. Text is now lower-cased one character for one. The supply under John's rules is unchanged
   (one Turkish passage in half B is now rejected; the share is the same).
3. **Moderate, fixed: line length's letter classes came out uneven** (t 17, f 9, s 6, e 5, n 3 of 40). Each class now
   has a quota; the reserve slice gives 8 in each.
4. **Moderate, fixed: the frequency spread was not reported.** Each item and stub carries its five Zipf values, and
   the summary gives the spread.
5. **Minor, fixed:** every relaxation step's rejection counts are kept; Kotlin constants are plain `val` (section 7
   allows no modifiers); the summary records the FLORES+ revision and how each checksum is computed; the generator
   refuses to run when the what-if setting for the reserve slice's size is set; the TypeScript parse check fails
   loudly if the parser does not answer for every snippet; the anomaly stubs carry their family and slice; the
   rounding note is right for every slice; step 0's sample is written to `batteries/step0-sample/`, as section 1
   names it.

**Not faults, recorded:** under John's rulings, step 0's sample has 30 passages in family 1 and 20 in family 4,
which the summary marks as short of 40, as section 19 records; family 2 drops the fits twin on about half its
passages, mostly because the next piece already appears in the passage (the spec working as written); Qwen splits
"Rust" into a first piece "R", so the code family rejects some snippets on the naming twin.

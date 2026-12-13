# A published evaluation of lenses on Qwen3.5-4B

Copied unchanged on 2026-12-13 from https://huggingface.co/bubskee/qwen3.5-4b-r-jpp-lenses, revision
`c1b9747f3861977df31482adc142eb3b38811546`, folder `evaluation/`. The release is under the Apache License 2.0. Its
author is the Hugging Face user bubskee; its README describes the evaluation.

What it is: three ways of reading Qwen3.5-4B's layers (no lens at all, called `logit`; the R lens, `r`; and the J++
lens, `jpp`), scored on the reference repository's prompt sets (association, multihop, multilingual, poetry, typo)
for the same model revision step 0 used (`851bf6e8`). The plain Jacobian lens that step 0 used is not among the
three. `split.json` names the 265 held-out items scored. `heldout_raw_by_layer.csv` gives each set's top-1 and top-10
rate at each of the 31 layers; `heldout_raw_ranks.csv` gives every word's rank at every layer (ranks start at 1);
`heldout_raw_summary.csv` gives the rates when each word is allowed its best layer.

`sums.txt` holds the SHA-256 of each file as downloaded. `src/free_steps_analyse.py` reads these files.

# Where `final-norm-gain-stats.json` comes from

Each model's final norm multiplies every dimension of the last layer's activity by a gain, `1 + weight`. The file
holds summary figures of that gain for the two models, read on 2026-12-13 with `src/read_final_norm_weight.py`,
which fetches only the one small tensor (2,560 numbers, about 5 KB) from the public model file by byte range.

- **Qwen3.5-4B:** `Qwen/Qwen3.5-4B` at revision `851bf6e8`, the revision step 0 ran.
- **Gemma 3 4B:** `google/gemma-3-4b-it` needs a signed-in token for its files, and none was used. The tensor was
  read from the open copy `unsloth/gemma-3-4b-it` at revision `bf46152c`. Its mean gain, 10.989311218261719, is the
  same to every printed digit as the mean gain step 0 recorded from the real model
  (`step0-run-2026-12-13/out/gemma/basics.json`, `gain_mean`), so it is taken to be the same tensor.

The weights themselves are not stored here, only the summary figures. "On random input" compares the final norm
applied once with the final norm applied twice, on 2,000 random vectors: how much longer the result is, and how far
its direction moves.

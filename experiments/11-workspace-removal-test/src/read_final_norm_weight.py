"""Reads one small tensor, the final norm's weight (2,560 numbers, about 5 KB), from a public model file by byte
range, without downloading the model and without a token. Used on 2026-12-13 for
free-steps-2026-12-13/final-norm-gain-stats.json (see final-norm-SOURCE.md there).
Run: python3 -I src/read_final_norm_weight.py <repository> <revision>   (writes <repository>__<tensor>.bin and .json
in the current folder; run it in a scratch folder, since the weights are not kept in this repository)."""
import json, struct, sys, urllib.request
repo, rev = sys.argv[1], sys.argv[2]
def get(url, rng=None):
    req = urllib.request.Request(url, headers={"Range": f"bytes={rng[0]}-{rng[1]}"} if rng else {})
    return urllib.request.urlopen(req, timeout=60).read()
files = json.loads(get(f"https://huggingface.co/api/models/{repo}/tree/{rev}"))
st = [f["path"] for f in files if f["path"].endswith(".safetensors")]
print("files", st)
for f in st:
    url = f"https://huggingface.co/{repo}/resolve/{rev}/{f}"
    n = struct.unpack("<Q", get(url, (0, 7)))[0]
    hdr = json.loads(get(url, (8, 8 + n - 1)))
    keys = [k for k in hdr if k.endswith("norm.weight") and "layers" not in k and "vision" not in k and "visual" not in k]
    for k in keys:
        m = hdr[k]; a, b = m["data_offsets"]
        raw = get(url, (8 + n + a, 8 + n + b - 1))
        print(f, k, m["dtype"], m["shape"], len(raw))
        open(f"{repo.replace('/','__')}__{k}.bin", "wb").write(raw)
        json.dump({"repo": repo, "revision": rev, "file": f, "key": k, **m}, open(f"{repo.replace('/','__')}__{k}.json", "w"))

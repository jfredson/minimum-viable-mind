# Diagnostic only: is the low lens-quality rate real, or a fault in how step0_collect applies the lens?
import sys, json, os, torch
sys.path.insert(0, "/root/wrt/src")
import step0_collect as C
name = sys.argv[1]
class A: tiny=False; quick=False; cache=None
dev = torch.device("cuda")
model, tok, text, path = C.load_model(name, A, dev)
cfg = model.config.get_text_config(); L = cfg.num_hidden_layers
J, meta = C.load_lens(name, A, L, cfg.hidden_size)
W = model.lm_head.weight.float()
H = C.Hooked.__new__(C.Hooked); H.norm = text.norm
g = C.Hooked.measure_gain(H).to(dev)
band = list(range(round(C.BAND[0]/100*(L-1)), round(C.BAND[1]/100*(L-1))+1))
layers = sorted(J)
print("lens layers", layers[:3], "...", layers[-3:], "n", len(layers), "band", band, flush=True)
def top(v):  # v [d] float32 residual-like -> top10 ids through norm+head
    x = v * torch.rsqrt(v.pow(2).mean() + 1e-6) * g
    return set((W @ x).topk(10).indices.tolist())
variants = ["J_out", "JT_out", "J_in", "logit_out"]
res = {}
for s in ("multilingual", "association", "typo", "poetry"):
    items = json.load(open(f"/root/wrt/data/lens-eval/lens-eval-{s}.json"))["items"][:40]
    acc = {v: {l: [] for l in layers} for v in variants}; final = []
    for it in items:
        bos = tok.bos_token or ""; textp = bos + it["prompt"]
        ids, pos = C.readout_position(s, it["prompt"], tok, textp, len(bos))
        with torch.no_grad():
            o = model(input_ids=torch.tensor([ids], device=dev), output_hidden_states=True)
        hs = o.hidden_states
        targets = [C.word_token_ids(tok, w) for w in it["intermediates"]]
        def score(t): return sum(bool(t & set(ts)) for ts in targets) / len(targets)
        final.append(score(set(o.logits[0, pos].float().topk(10).indices.tolist())))
        for l in layers:
            if l + 1 >= len(hs): continue
            Jl = J[l].to(dev)
            hout = hs[l+1][0, pos].float(); hin = hs[l][0, pos].float()
            acc["J_out"][l].append(score(top(Jl @ hout)))
            acc["JT_out"][l].append(score(top(Jl.T @ hout)))
            acc["J_in"][l].append(score(top(Jl @ hin)))
            acc["logit_out"][l].append(score(top(hout)))
    r = {"final_output_rate": sum(final)/len(final)}
    for v in variants:
        per = {l: (sum(a)/len(a) if a else None) for l, a in acc[v].items()}
        bm = [per[l] for l in band if per.get(l) is not None]
        r[v] = {"band_mean": sum(bm)/len(bm), "best_layer": max((x, l) for l, x in per.items() if x is not None)}
    res[s] = r
    print(s, json.dumps(r), flush=True)
json.dump(res, open(f"/root/wrt/probe_{name}.json", "w"), indent=1)

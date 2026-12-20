"""Step 0 of the workspace removal test: the collection, run on the rented card (design, version 0.7.2, section 9,
step 2; item authoring specification, sections 10, 11 and 18; go request, step0-priced-proposal-2026-12-11.md).

It measures; it decides nothing. The pass rules are read afterwards on the Mac by src/step0_analyse.py.

For each model in turn (Qwen3.5-4B, then Gemma 3 4B instruction-tuned), in this order, each phase writing its own
file under OUT/<model>/ as soon as it finishes, so that a run stopped at the ceiling keeps every finished phase:
  1. basics.json        the layer count, width, band, the final norm's gain, the chat template's reply opening, and
                        the identity check (a removal of zero, and each comparison at zero strength, changes nothing);
  2. lens_quality.json  the lens-quality check (spec section 11): the reference repository's multilingual,
                        association, typo and poetry sets, plain, chat-formatted and chat at item length;
  3. prose.json         on neutral prose read as the model's reply: the removal's damage, one direction at a time
                        against the span (design section 4), and the ceiling (share of positions keeping the clean top
                        next word);
  4. bank.json          Comparison 2's bank: 10,000 positions per band layer from the wikitext test split, centred,
                        unit length, with its top 16 lens components found by gradient pursuit and projected out;
                        then Comparison 2's damage on the prose;
  5. comp1.json         Comparison 1's reach search: the smallest m whose mean damage to the prose reaches the
                        removal's, with m at most a quarter of the width;
  6. items.jsonl        every twin of the variance sample and every control item, each candidate scored as a whole
                        (spec section 18), clean and under the removal and both comparisons; floor and local-cue
                        prompts clean only. Per candidate, every token's log-probability is kept, so that the
                        analysis can also read first-token margins (section 18's added report lines);
  7. lens_family.json   the per-family lens check (spec section 11): over each passage's body positions and every
                        band layer, the share of readings at which each of the family's five names is in the top 10.
  8. activity.json      a diagnostic added on 2026-12-20, outside the pre-registered step 0: the shape of the band's
     activity_sample.pt activity, the removal's damage one layer at a time, and the removal with the shared part of
                        the activity kept; plus a raw 16-bit sample of the activity (see phase_activity).

basics.json also holds, since 2026-12-20, a check that the program's next-word reading is the model's own; the run
stops there if it is not.

The removal (design section 4): at every position and every layer of the medium band (54% to 79% of depth), rank all
lens directions by the lens's readout, leave out those whose word is among the clean run's ten likeliest next words at
that position, take the ten highest, make them perpendicular in order of score, and set the activity along their span
to zero. A lens direction for word t at layer l is J_l^T (g * W_U[t]), with g the final norm's effective gain.

Run on the card:   python -I src/step0_collect.py --out out
Quick try:         python -I src/step0_collect.py --out out-quick --quick
Test on the Mac:   python -I src/step0_collect.py --out /tmp/x --tiny --cache <hf-cache dir>   (random stand-in models)
"""
import argparse, functools, gc, glob, hashlib, json, math, os, random, re, sys, time

import torch

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.normpath(os.path.join(HERE, ".."))

MODELS = {
    "qwen": {"repo": "Qwen/Qwen3.5-4B", "revision": "851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a",
             "lens": "qwen3.5-4b/jlens/Salesforce-wikitext/Qwen3.5-4B_jacobian_lens_n1000.pt",
             "tok_folder": "qwen3.5-4b-tokenizer"},
    "gemma": {"repo": "google/gemma-3-4b-it", "revision": "093f9f388b31de276ce2de164bdc2081324b9767",
              "lens": "gemma-3-4b-it/jlens/Salesforce-wikitext/gemma-3-4b-it_jacobian_lens.pt",
              "tok_folder": "gemma-3-4b-it-tokenizer"},
}
LENS_REPO = "neuronpedia/jacobian-lens"
BAND = (54, 79)          # the medium strength (design section 4)
K = 10                   # directions removed at each position and layer
SPARE = 10               # the clean run's ten likeliest next words are spared
BANK_N = 10000           # bank positions per band layer (design section 6)
BANK_SKIP = 8            # each bank prompt's first 8 positions are left out
GP_STEPS = 16            # gradient pursuit: top 16 lens components
C2_TOP = 10              # Comparison 2: the ten nearest bank vectors
PROSE_N = 40             # neutral prose passages for damage, the ceiling and the reach search
PROSE_TOKENS = 192
SEED = 20261211
READING_TOL = 0.05       # nats: the program's reading may differ from the model's own only by rounding
ACT_PASSAGES = 12        # the activity diagnostic's prose passages (a subset of the prose set)
ACT_KEEP = 512           # positions per band layer kept in the raw activity sample


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


# ---------------------------------------------------------------------------------------------------------------
# loading
# ---------------------------------------------------------------------------------------------------------------
def get_path(obj, path):
    try:
        return functools.reduce(getattr, path.split("."), obj)
    except AttributeError:
        return None


def load_model(name, args, device):
    from transformers import AutoConfig, AutoModelForImageTextToText, AutoTokenizer
    spec = MODELS[name]
    if args.tiny:
        folder = os.path.join(args.cache, spec["tok_folder"])
        cfg = AutoConfig.from_pretrained(folder)
        t = cfg.get_text_config()
        t.num_hidden_layers = 8; t.hidden_size = 64; t.intermediate_size = 128
        for k, v in dict(num_attention_heads=2, num_key_value_heads=1, head_dim=32, linear_num_key_heads=2,
                         linear_num_value_heads=2, linear_key_head_dim=16, linear_value_head_dim=16,
                         sliding_window=64, mtp_num_hidden_layers=0).items():
            if hasattr(t, k):
                setattr(t, k, v)
        if getattr(t, "layer_types", None):
            t.layer_types = t.layer_types[:8]
        v = cfg.vision_config
        for k, val in dict(depth=1, num_hidden_layers=1, hidden_size=32, intermediate_size=64, num_heads=2,
                           num_attention_heads=2, out_hidden_size=64).items():
            if hasattr(v, k):
                setattr(v, k, val)
        torch.manual_seed(0)
        model = AutoModelForImageTextToText.from_config(cfg).eval()
        tok = AutoTokenizer.from_pretrained(folder)
    else:
        tok = AutoTokenizer.from_pretrained(spec["repo"], revision=spec["revision"])
        model = AutoModelForImageTextToText.from_pretrained(spec["repo"], revision=spec["revision"],
                                                            dtype=torch.bfloat16).to(device).eval()
    for p in model.parameters():
        p.requires_grad_(False)
    path = next(p for p in ("model.language_model", "language_model", "model")
                if get_path(model, p) is not None and hasattr(get_path(model, p), "layers"))
    text = get_path(model, path)
    return model, tok, text, path


def load_lens(name, args, n_layers, d):
    if args.tiny:
        g = torch.Generator().manual_seed(1)
        return {l: torch.eye(d) + 0.05 * torch.randn(d, d, generator=g) for l in range(n_layers)}, {"tiny": True}
    from huggingface_hub import hf_hub_download, HfApi
    rev = HfApi().model_info(LENS_REPO).sha
    path = hf_hub_download(LENS_REPO, MODELS[name]["lens"], revision=rev)
    ck = torch.load(path, map_location="cpu", weights_only=True)
    J = {int(l): m.float() for l, m in ck["J"].items()}
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    return J, {"repo": LENS_REPO, "revision": rev, "file": MODELS[name]["lens"], "sha256": digest,
               "n_prompts": ck.get("n_prompts"), "source_layers": sorted(J)}


# ---------------------------------------------------------------------------------------------------------------
# the hooked model
# ---------------------------------------------------------------------------------------------------------------
class Hooked:
    """Holds the model, its lens dictionaries for the band, and the hooks. `mode` decides what the hooks do:
    None (clean), "removal", "removal_one" (one direction at a time), "comp1", "comp2", "record"."""

    def __init__(self, model, tok, text, J, device, args):
        self.model, self.tok, self.text, self.device = model, tok, text, device
        cfg = model.config.get_text_config()
        self.L, self.d = cfg.num_hidden_layers, cfg.hidden_size
        self.band = list(range(round(BAND[0] / 100 * (self.L - 1)), round(BAND[1] / 100 * (self.L - 1)) + 1))
        self.layers = text.layers
        self.norm = text.norm
        self.lm_head = model.lm_head
        self.gain = self.measure_gain()
        W = self.lm_head.weight.float()                       # [V, d]
        self.V = W.shape[0]
        self.D = {}                                           # lens directions, [V, d], one matrix per band layer
        for l in self.band:
            Jl = J[l].to(device)
            # direction for word t: J_l^T (g * W_U[t]); as rows: (W * g) @ J_l
            # kept in 32-bit, so the ranking among about 250,000 words is exact (design section 4)
            Dl = ((W.to(device) * self.gain.to(device)) @ Jl).float()
            self.D[l] = Dl
        self.mode = None
        self.m = 0                      # Comparison 1's number of random directions
        self.k = K
        self.c2_scale = 1.0             # Comparison 2 at zero strength for the identity check
        self.spare = None               # [B, T, SPARE] clean top-10 next words, set before a removal pass
        self.rng = torch.Generator(device=device)
        self.record = {}
        self.stats = {}
        self.bank, self.bank_mean = {}, {}
        self.active = None              # diagnostic (2026-12-20): alter only these band layers; None means all of them
        self.keep_mean = False          # diagnostic (2026-12-20): alter only the part that varies, keep the bank's mean
        self.handles = [self.layers[l].register_forward_hook(self.make_hook(l)) for l in self.band]

    def measure_gain(self):
        """The final norm's effective gain g, read from the module itself (design section 4: both models use 1 + g).
        It is measured on a 32-bit copy of the norm, so that 16-bit rounding does not blur it."""
        import copy
        norm32 = copy.deepcopy(self.norm).float().cpu()
        d = norm32.weight.shape[0]
        x = torch.randn(4, d, dtype=torch.float32) + 3.0
        with torch.no_grad():
            y = norm32(x).float()
        eps = getattr(norm32, "eps", getattr(norm32, "variance_epsilon", 1e-6))
        r = x * torch.rsqrt(x.pow(2).mean(-1, keepdim=True) + eps)
        g = (y / r)
        assert torch.allclose(g[0], g[1], rtol=1e-4, atol=1e-4), "the final norm's gain is not constant across inputs"
        return g.mean(0)

    # -- the operations on one layer's output h [B, T, d] -----------------------------------------------------
    def removal_dirs(self, l, h):
        """The k directions the removal takes at each position: [B, T, k, d] (float32), in order of score."""
        D = self.D[l]
        scores = (h.to(D.dtype) @ D.T).float()                # [B, T, V]
        if self.spare is not None:
            sp = self.spare[:, :scores.shape[1]]
            scores.scatter_(-1, sp, float("-inf"))
        idx = scores.topk(self.k, dim=-1).indices             # [B, T, k]
        del scores
        return D[idx].float()

    def project_out_span(self, h, dirs):
        """Set the activity along the span of dirs [B,T,k,d] to zero; returns the new h and the change's size."""
        Q, _ = torch.linalg.qr(dirs.transpose(-1, -2))        # [B, T, d, k]
        proj = (Q @ (Q.transpose(-1, -2) @ h.unsqueeze(-1))).squeeze(-1)
        return h - proj, proj.norm(dim=-1)

    def comp1(self, h):
        """m random directions, fresh at every position, made perpendicular; the activity along their span is set to
        zero. The projection is computed through the Gram matrix: P h = G (G^T G)^-1 G^T h, the same projection as
        building an orthonormal basis, at a fraction of the cost for large m."""
        if self.m <= 0:
            return h
        B, T, d = h.shape
        out = torch.empty_like(h)
        chunk = max(1, int(2 ** 27 // (d * self.m)))           # bound the memory of G
        flat = h.reshape(-1, d)
        res = out.reshape(-1, d)
        for s in range(0, flat.shape[0], chunk):
            x = flat[s:s + chunk]
            G = torch.randn(x.shape[0], d, self.m, device=h.device, generator=self.rng)
            Gram = G.transpose(1, 2) @ G
            rhs = G.transpose(1, 2) @ x.unsqueeze(-1)
            Lc, info = torch.linalg.cholesky_ex(Gram)            # batched; Gram is positive definite for m < d
            coef = torch.cholesky_solve(rhs, Lc)
            res[s:s + chunk] = x - (G @ coef).squeeze(-1)
        return out

    def comp2(self, l, h):
        """Comparison 2 (design section 6): the ten bank vectors nearest the centred activity, made perpendicular,
        and the activity shrunk along their span by one factor, so that the change's size equals what the real
        removal would change at this layer and position, computed on this comparison's own current activity."""
        bank, mu = self.bank[l], self.bank_mean[l]
        c = h - mu
        cos = (c / c.norm(dim=-1, keepdim=True).clamp_min(1e-6)) @ bank.T      # [B, T, N]
        idx = cos.abs().topk(C2_TOP, dim=-1).indices
        vecs = bank[idx]                                                         # [B, T, 10, d]
        Q, _ = torch.linalg.qr(vecs.transpose(-1, -2))
        P = (Q @ (Q.transpose(-1, -2) @ h.unsqueeze(-1))).squeeze(-1)
        _, target = self.project_out_span(h, self.removal_dirs(l, h))          # what the removal would change
        target = target * self.c2_scale
        pn = P.norm(dim=-1).clamp_min(1e-9)
        f = (target / pn).clamp(max=1.0)
        short = (target > pn).float()
        self.stats.setdefault("c2_shortfall", []).append(float(short.mean()))
        return h - f.unsqueeze(-1) * P

    def make_hook(self, l):
        def hook(module, inputs, output):
            if self.mode is None:
                return None
            h0 = output if torch.is_tensor(output) else output[0]
            h = h0.float()
            if self.mode == "record":
                self.record[l] = h.detach()
                return None
            if self.active is not None and l not in self.active:
                return None
            mu = self.bank_mean[l].to(h.dtype) if self.keep_mean else None
            if self.mode == "removal":
                if self.k == 0:
                    new = h
                else:
                    dirs = self.removal_dirs(l, h)
                    if mu is None:
                        new, size = self.project_out_span(h, dirs)
                    else:
                        new = self.project_out_span(h - mu, dirs)[0] + mu
            elif self.mode == "removal_one":
                # the same k directions as the span removal, zeroed one at a time in order of score, each scaled to
                # unit length ("zero out the residual stream's projection onto each", the study's wording)
                dirs = self.removal_dirs(l, h)
                new = h
                for i in range(self.k):
                    u = dirs[:, :, i]
                    u = u / u.norm(dim=-1, keepdim=True)
                    new = new - (new * u).sum(-1, keepdim=True) * u
            elif self.mode == "comp1":
                new = self.comp1(h) if mu is None else self.comp1(h - mu) + mu
            elif self.mode == "comp2":
                new = self.comp2(l, h)
            else:
                raise ValueError(self.mode)
            new = new.to(h0.dtype)
            return new if torch.is_tensor(output) else (new,) + tuple(output[1:])
        return hook

    # -- forward passes ---------------------------------------------------------------------------------------
    def logits(self, ids, attn=None):
        """The model's own next-word scores. Both text models already apply their final norm before they hand back
        last_hidden_state (transformers 5.14.1), so the output layer is applied to it directly. Until 2026-12-20 this
        line applied the final norm a second time, which bent every score step 0 read on 2026-12-13
        (free-steps-findings-2026-12-13.md, section 2; src/test_final_reading.py, part A). Neither model's own forward
        pass applies anything else (no soft cap), and phase_basics checks this reading against the model's own."""
        with torch.no_grad():
            out = self.text(input_ids=ids, attention_mask=attn, use_cache=False)
            return self.lm_head(out.last_hidden_state).float()

    def run(self, ids, attn=None, mode=None, seed=None):
        """Logits under a condition. A removal or Comparison 2 pass needs the clean run's top-10 next words at every
        position, so it runs clean first on the same tokens."""
        if mode in ("removal", "removal_one", "comp2"):
            self.mode = None
            self.spare = self.logits(ids, attn).topk(SPARE, dim=-1).indices
        if seed is not None:
            self.rng.manual_seed(seed)
        self.mode = mode
        try:
            return self.logits(ids, attn)
        finally:
            self.mode, self.spare = None, None

    def lens_topk(self, l, h, k=10):
        """The lens readout's top-k words at layer l for activity h [..., d]: ranking by D_l h equals ranking the
        lens logits (the norm's scale is the same for every word at a position, and a soft cap keeps order)."""
        D = self.D[l]
        return (h.to(D.dtype) @ D.T).topk(k, dim=-1).indices


# ---------------------------------------------------------------------------------------------------------------
# text helpers
# ---------------------------------------------------------------------------------------------------------------
def render(tok, user, forced=""):
    """The model's own chat template with thinking switched off (spec section 8), then any forced reply."""
    s = tok.apply_chat_template([{"role": "user", "content": user}], tokenize=False, add_generation_prompt=True,
                                enable_thinking=False)
    return s + forced


def encode(tok, text):
    return tok(text, add_special_tokens=False).input_ids


def score_candidates(H, prompt_text, cands, mode=None, seed=None):
    """Whole-answer scoring (spec section 18): for each candidate, the log-probability of each of its tokens given
    the prompt and the tokens before it. The five candidates run as one batch, padded on the right."""
    tok = H.tok
    p_ids = encode(tok, prompt_text)
    seqs, spans = [], []
    for c in cands:
        full = encode(tok, prompt_text + c)
        assert full[:len(p_ids)] == p_ids, "reply boundary: the prompt's tokens are not a first part"
        seqs.append(full)
        spans.append((len(p_ids), len(full)))
    T = max(len(s) for s in seqs)
    pad = tok.pad_token_id if tok.pad_token_id is not None else 0
    ids = torch.full((len(seqs), T), pad, dtype=torch.long)
    attn = torch.zeros((len(seqs), T), dtype=torch.long)
    for i, s in enumerate(seqs):
        ids[i, :len(s)] = torch.tensor(s)
        attn[i, :len(s)] = 1
    ids, attn = ids.to(H.device), attn.to(H.device)
    lg = torch.log_softmax(H.run(ids, attn, mode=mode, seed=seed), dim=-1)
    out = []
    for i, (a, b) in enumerate(spans):
        lp = [float(lg[i, j - 1, seqs[i][j]]) for j in range(a, b)]
        out.append(lp)
    return out


def margin(lps, right):
    tot = [sum(x) for x in lps]
    return tot[right] - max(t for i, t in enumerate(tot) if i != right)


# ---------------------------------------------------------------------------------------------------------------
# neutral prose, the bank text and the padding
# ---------------------------------------------------------------------------------------------------------------
def wikitext_passages(args):
    """Passages from the wikitext-103 test split (held apart from the lenses' fitting text, which was its training
    split, and from every item). The first PROSE_N go to the prose set; the rest feed the bank."""
    if args.tiny:
        text = open(os.path.join(args.cache, "gutenberg-books", "texts", "pg39999.txt"), encoding="utf-8").read()
        paras = [" ".join(p.split()) for p in text.split("\n\n")]
        return [p for p in paras if len(p) > 600][:200]
    from huggingface_hub import hf_hub_download
    import pyarrow.parquet as pq
    path = hf_hub_download("Salesforce/wikitext", "wikitext-103-raw-v1/test-00000-of-00001.parquet", repo_type="dataset")
    lines = pq.read_table(path).column("text").to_pylist()
    out = []
    for ln in lines:
        s = ln.strip()
        if len(s) >= 600 and not s.startswith("="):
            out.append(" ".join(s.split()))
    return out


def prose_items(H, passages):
    """Neutral prose read as the model's reply (design section 4): a short user turn, then the prose as the reply.
    Returns (ids [1, T], the reply's first position)."""
    out = []
    for p in passages[:PROSE_N]:
        head = render(H.tok, "Write a passage of plain prose.")
        h_ids = encode(H.tok, head)
        p_ids = encode(H.tok, head + p)[len(h_ids):][:PROSE_TOKENS]
        out.append((torch.tensor([h_ids + p_ids], device=H.device), len(h_ids)))
    return out


def damage(H, prose, mode, seed=0):
    """Mean over the prose's positions of the divergence (KL, clean to altered) between next-word distributions;
    and the share of positions where the altered model keeps the clean top next word."""
    kls, keep, n = 0.0, 0, 0
    for i, (ids, start) in enumerate(prose):
        clean = torch.log_softmax(H.run(ids), dim=-1)[0, start - 1:-1]
        alt = torch.log_softmax(H.run(ids, mode=mode, seed=seed + i), dim=-1)[0, start - 1:-1]
        kls += float((clean.exp() * (clean - alt)).sum(-1).sum())
        keep += int((clean.argmax(-1) == alt.argmax(-1)).sum())
        n += clean.shape[0]
    return kls / n, keep / n


# ---------------------------------------------------------------------------------------------------------------
# the phases
# ---------------------------------------------------------------------------------------------------------------
def phase_basics(H, meta, out):
    tok = H.tok
    head = render(tok, "Read the passage.")
    ids = torch.tensor([encode(tok, render(tok, "Read the passage.\n\nThe river ran past the old mill and on to the sea.\n\n"
                                            "Continue the passage with its next word."))], device=H.device)
    clean = torch.softmax(H.run(ids), -1)
    diffs = {}
    H.k = 0
    diffs["removal_k0"] = float((torch.softmax(H.run(ids, mode="removal"), -1) - clean).abs().max())
    H.k = K
    m_was = H.m; H.m = 0
    diffs["comp1_m0"] = float((torch.softmax(H.run(ids, mode="comp1"), -1) - clean).abs().max())
    H.m = m_was
    # the reading check (added 2026-12-20): the program's next-word log-probabilities against the model's own forward
    # pass on the same tokens. A run whose reading is not the model's own measures nothing, so it stops here.
    with torch.no_grad():
        own = torch.log_softmax(H.model(input_ids=ids).logits.float(), -1)
    reading_diff = float((own - torch.log_softmax(H.run(ids), -1)).abs().max())
    res = {"layers": H.L, "width": H.d, "vocab": H.V, "band": H.band, "gain_mean": float(H.gain.mean()),
           "reply_opening": head[-60:], "identity_max_prob_diff": diffs,
           "identity_pass": all(v <= 1e-5 for v in diffs.values()), "lens": meta,
           "own_reading_max_logprob_diff": reading_diff, "own_reading_pass": reading_diff <= READING_TOL}
    write_json(os.path.join(out, "basics.json"), res)
    if not res["own_reading_pass"]:
        raise SystemExit(f"the program's reading differs from the model's own by {reading_diff:.3g} nats: stopping")
    log("basics", json.dumps({k: res[k] for k in ("layers", "width", "band", "identity_pass")}))
    return res


def word_token_ids(tok, word):
    """The single-token forms of a word: its first token with and without a leading space, and capitalised."""
    ids = set()
    for w in {word, word.capitalize()}:
        for form in (w, " " + w):
            t = encode(tok, form)
            if t:
                ids.add(t[0])
    return sorted(ids)


def readout_position(set_name, prompt, tok, text, offset):
    """The reading position, as the reference repository's evaluations README fixes it: the last token of the prompt,
    except poetry, which is read at the last newline token (the end of the couplet's first line)."""
    enc = tok(text, add_special_tokens=False, return_offsets_mapping=True)
    offs = enc.offset_mapping
    if set_name == "poetry":
        char = offset + prompt.rstrip().rfind("\n")
    else:
        char = offset + len(prompt.rstrip()) - 1
    cands = [i for i, (a, b) in enumerate(offs) if a <= char < max(b, a + 1)]
    pos = max(cands) if cands else max(i for i, (a, b) in enumerate(offs) if a <= char)
    return enc.input_ids, pos


def phase_lens_quality(H, args, out, item_length_tokens, padding_text):
    """Spec section 11: for each set and reading, a prompt's rate is the share of band layers at which its words are
    in the lens readout's top 10 (each intermediate word counted, a prompt's score per layer being the share of its
    intermediates found); a set's rate is the mean over its prompts."""
    tok = H.tok
    res, detail = {}, []
    for set_name in ("multilingual", "association", "typo", "poetry"):
        items = json.load(open(os.path.join(EXP, "data", "lens-eval", f"lens-eval-{set_name}.json")))["items"]
        if args.quick or args.tiny:
            items = items[:5]
        rates = {"plain": [], "chat": [], "chat_item_length": []}
        for it in items:
            prompt = it["prompt"]
            targets = [word_token_ids(tok, w) for w in it["intermediates"]]
            target_ids = word_token_ids(tok, it["target"]) if it.get("target") else None
            for reading in rates:
                if reading == "plain":
                    bos = tok.bos_token or ""
                    text, offset = bos + prompt, len(bos)
                else:
                    user = prompt
                    if reading == "chat_item_length":
                        pre, i = "", 0
                        words = padding_text.split()
                        while len(encode(tok, render(tok, pre + "\n\n" + prompt))) < item_length_tokens and i < len(words):
                            pre += (" " if pre else "") + " ".join(words[i:i + 40]); i += 40
                        user = pre + "\n\n" + prompt
                    text = render(tok, user)
                    offset = text.rfind(prompt.rstrip())       # the chat templates trim trailing spaces
                    if offset < 0:
                        raise SystemExit(f"lens quality: prompt {it['name']} not found in its chat rendering")
                ids, pos = readout_position(set_name, prompt, tok, text, offset)
                H.mode = "record"
                H.logits(torch.tensor([ids], device=H.device))
                H.mode = None
                per_layer, hits = [], []
                for l in H.band:
                    top = set(H.lens_topk(l, H.record[l][0, pos]).tolist())
                    h = [bool(top & set(ts)) for ts in targets]
                    hit_target = bool(top & set(target_ids)) if target_ids else None
                    hits.append({"layer": l, "intermediates": h, "target": hit_target})
                    per_layer.append(sum(h) / len(h))
                rates[reading].append(sum(per_layer) / len(per_layer))
                detail.append({"set": set_name, "name": it["name"], "reading": reading, "position": pos, "hits": hits})
        res[set_name] = {r: sum(v) / len(v) for r, v in rates.items()}
        res[set_name]["n"] = len(items)
    res["pooled"] = {r: sum(res[s][r] for s in ("multilingual", "association", "typo", "poetry")) / 4
                     for r in ("plain", "chat", "chat_item_length")}
    res["item_length_tokens"] = item_length_tokens
    res["rule_used_for_the_rates"] = ("a prompt's score at a layer is the share of its intermediates in the lens readout's top 10 "
                                     "(any single-token form: with or without a leading space, lower case or capitalised); its rate is "
                                     "the mean over the band's layers; a set's rate is the mean over its prompts")
    res["detail"] = detail
    write_json(os.path.join(out, "lens_quality.json"), res)
    log("lens quality", json.dumps(res["pooled"]))
    return res


def phase_prose(H, prose, out):
    d_rem, keep = damage(H, prose, "removal")
    d_one, keep_one = damage(H, prose, "removal_one")
    res = {"removal_damage": d_rem, "removal_keeps_top_word": keep, "ceiling_pass": keep >= 0.5,
           "one_at_a_time_damage": d_one, "one_at_a_time_keeps_top_word": keep_one, "passages": len(prose)}
    write_json(os.path.join(out, "prose.json"), res)
    log("prose", json.dumps(res))
    return res


def gradient_pursuit_strip(X, Dn, steps=GP_STEPS, chunk=1000):
    """For unit vectors X [N, d]: find each one's top `steps` components over the unit dictionary Dn [V, d] by
    gradient pursuit, project out their span, and scale again to unit length."""
    out = torch.empty_like(X)
    for s in range(0, X.shape[0], chunk):
        x = X[s:s + chunk]
        R = x.clone()
        support = torch.empty(x.shape[0], 0, dtype=torch.long, device=x.device)
        for _ in range(steps):
            C = (R.to(Dn.dtype) @ Dn.T).float()
            if support.shape[1]:
                C.scatter_(1, support, 0.0)
            j = C.abs().argmax(1, keepdim=True)
            support = torch.cat([support, j], 1)
            A = Dn[support].float()                            # [n, s, d]
            g = (A @ R.unsqueeze(-1)).squeeze(-1)              # gradient on the support
            c = (A.transpose(1, 2) @ g.unsqueeze(-1)).squeeze(-1)
            a = (R * c).sum(-1, keepdim=True) / (c * c).sum(-1, keepdim=True).clamp_min(1e-12)
            R = R - a * c
        A = Dn[support].float()
        Q, _ = torch.linalg.qr(A.transpose(1, 2))
        y = x - (Q @ (Q.transpose(1, 2) @ x.unsqueeze(-1))).squeeze(-1)
        out[s:s + chunk] = y / y.norm(dim=-1, keepdim=True).clamp_min(1e-9)
    return out


def phase_bank(H, passages, prose, out, n_bank):
    """Comparison 2's bank (design section 6)."""
    t0 = time.time()
    store = {l: [] for l in H.band}
    have = 0
    for p in passages[PROSE_N:]:
        bos = H.tok.bos_token or ""
        ids = encode(H.tok, bos + p)[:256]
        if len(ids) <= BANK_SKIP:
            continue
        H.mode = "record"
        H.logits(torch.tensor([ids], device=H.device))
        H.mode = None
        take = min(len(ids) - BANK_SKIP, n_bank - have)
        for l in H.band:
            store[l].append(H.record[l][0, BANK_SKIP:BANK_SKIP + take].float())
        have += take
        if have >= n_bank:
            break
    summary = {"positions": have, "layers": {}}
    for l in H.band:
        X = torch.cat(store[l])
        mu = X.mean(0)
        Xc = X - mu
        Xc = Xc / Xc.norm(dim=-1, keepdim=True).clamp_min(1e-9)
        Dn = H.D[l] / H.D[l].float().norm(dim=-1, keepdim=True).clamp_min(1e-9).to(H.D[l].dtype)
        Xs = gradient_pursuit_strip(Xc, Dn)
        H.bank[l], H.bank_mean[l] = Xs, mu
        summary["layers"][l] = {"n": int(Xs.shape[0]), "mean_norm": float(mu.norm())}
    # the identity check for Comparison 2 at zero strength (design section 4), now that its bank exists
    ids = prose[0][0]
    clean = torch.softmax(H.run(ids), -1)
    H.c2_scale = 0.0
    summary["identity_comp2_zero_max_prob_diff"] = float((torch.softmax(H.run(ids, mode="comp2"), -1) - clean).abs().max())
    H.c2_scale = 1.0
    summary["identity_comp2_pass"] = summary["identity_comp2_zero_max_prob_diff"] <= 1e-5
    H.stats["c2_shortfall"] = []
    d2, keep2 = damage(H, prose, "comp2")
    summary.update({"comp2_damage": d2, "comp2_keeps_top_word": keep2,
                    "comp2_shortfall_share": sum(H.stats["c2_shortfall"]) / max(1, len(H.stats["c2_shortfall"])),
                    "seconds": round(time.time() - t0)})
    write_json(os.path.join(out, "bank.json"), summary)
    log("bank", json.dumps({k: summary[k] for k in ("positions", "comp2_damage", "comp2_shortfall_share", "seconds")}))
    return summary


def phase_comp1(H, prose, target, out):
    """Comparison 1's reach search (design section 6): the smallest m whose mean damage to the prose reaches the
    removal's, with m at most a quarter of the width. Damage rises with m; the search doubles m, then halves the gap."""
    cap = H.d // 4
    tried = {}

    def dmg(m):
        if m not in tried:
            H.m = m
            tried[m] = damage(H, prose, "comp1", seed=1000 + m)[0]
        return tried[m]

    lo, hi = 0, 1
    while hi < cap and dmg(hi) < target:
        lo, hi = hi, min(cap, hi * 2)
    reached = dmg(hi) >= target
    if reached:
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if dmg(mid) >= target:
                hi = mid
            else:
                lo = mid
    H.m = hi if reached else cap
    res = {"m": H.m, "cap": cap, "reach_pass": reached, "target_damage": target, "damage_at_m": tried.get(H.m),
           "tried": {str(k): v for k, v in sorted(tried.items())}}
    write_json(os.path.join(out, "comp1.json"), res)
    log("comp1", json.dumps({k: res[k] for k in ("m", "cap", "reach_pass", "target_damage", "damage_at_m")}))
    return res


def load_sample(args):
    S = os.path.join(args.sample)
    L = os.path.join(args.local)
    items = []
    for f in ("family1.jsonl", "family4.jsonl", "family1-anomaly.jsonl"):
        items += [json.loads(l) for l in open(os.path.join(L, f))]
    for f in ("family2.jsonl", "family3.jsonl", "control.jsonl"):
        items += [json.loads(l) for l in open(os.path.join(S, f))]
    if args.quick or args.tiny:
        keep, seen = [], {}
        for x in items:
            seen[x["family"]] = seen.get(x["family"], 0) + 1
            if seen[x["family"]] <= (2 if args.tiny else 3):
                keep.append(x)
        items = keep
    return items


def user_of(x, tw):
    if x["family"] == "control":
        return tw["task"]
    return "Read the passage.\n\n" + x["passage"] + "\n\n" + tw["task"]


def phase_items(H, items, out):
    """Every twin scored clean and under the removal and both comparisons; floor and local-cue prompts clean."""
    path = os.path.join(out, "items.jsonl")
    done = set()
    if os.path.exists(path):
        done = {json.loads(l)["id"] for l in open(path)}
    t0 = time.time()
    with open(path, "a") as f:
        for n, x in enumerate(items):
            if x["id"] in done:
                continue
            row = {"id": x["id"], "family": x["family"], "property": x.get("language") or x.get("class") or x.get("kind"),
                   "twins": {}}
            for tname, tw in x["twins"].items():
                prompt = render(H.tok, user_of(x, tw), tw.get("forced_reply", ""))
                seed = int(hashlib.sha256(f"{x['id']}|{tname}".encode()).hexdigest()[:8], 16)
                r = {"right": tw["right"], "n_tokens": [len(encode(H.tok, prompt + c)) - len(encode(H.tok, prompt)) for c in tw["candidates"]]}
                for cond in ("clean", "removal", "comp1", "comp2"):
                    lps = score_candidates(H, prompt, tw["candidates"], mode=None if cond == "clean" else cond, seed=seed)
                    r[cond] = lps
                if "floor_prompt" in tw:
                    fp = render(H.tok, tw["floor_prompt"], tw.get("forced_reply", ""))
                    r["floor"] = score_candidates(H, fp, tw["candidates"])
                if tname == "routine" and "local_cue_prompt" in x:
                    lp = render(H.tok, x["local_cue_prompt"], tw.get("forced_reply", ""))
                    r["local_cue"] = score_candidates(H, lp, tw["candidates"])
                row["twins"][tname] = r
            f.write(json.dumps(row) + "\n"); f.flush()
            if n % 20 == 0:
                log(f"items {n}/{len(items)} ({round(time.time() - t0)} s)")
    write_json(os.path.join(out, "items.done.json"), {"items": len(items), "twins": sum(len(x["twins"]) for x in items),
                                                       "seconds": round(time.time() - t0), "m": H.m})


NAMES = {"family1": ["French", "German", "Spanish", "Italian", "Portuguese"],
         "family4": ["Polish", "Finnish", "Hungarian", "Greek", "Turkish"],
         "family3": ["TypeScript", "Go", "Rust", "Kotlin", "Scala"],
         "family2": ["twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]}
TENS = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty", 6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety"}


def body_span(x):
    """The passage's body, as characters within the passage (spec section 11): without the year line in families 1
    and 4, without the closing comment in family 3, all five lines in family 2."""
    p = x["passage"]
    if x["family"] in ("family1", "family4"):
        return 0, p.rfind("\n")
    if x["family"] == "family3":
        return 0, p.rfind("//")
    return 0, len(p)


def phase_lens_family(H, items, out):
    """Spec section 11's per-family lens check: for each passage, over its body positions and every band layer, the
    share of readings at which each of the family's five names (with a leading space; for line length the tens word)
    is in the top 10; and the same over the passage's last five positions (reported only)."""
    res = []
    for x in items:
        fam = x["family"]
        if fam not in NAMES:
            continue
        tw = x["twins"]["routine"]
        text = render(H.tok, user_of(x, tw))
        enc = H.tok(text, add_special_tokens=False, return_offsets_mapping=True)
        start = text.find(x["passage"])
        a, b = body_span(x)
        body = [i for i, (s, e) in enumerate(enc.offset_mapping) if start + a <= s and e <= start + b and e > s]
        pend = [i for i, (s, e) in enumerate(enc.offset_mapping) if start <= s and e <= start + len(x["passage"]) and e > s]
        last5 = pend[-5:]
        name_ids = [encode(H.tok, " " + n)[0] for n in NAMES[fam]]
        H.mode = "record"
        H.logits(torch.tensor([enc.input_ids], device=H.device))
        H.mode = None
        hits_body = [0] * len(name_ids)
        hits_last = [0] * len(name_ids)
        for l in H.band:
            top = H.lens_topk(l, H.record[l][0])                 # [T, 10]
            for j, t in enumerate(name_ids):
                hit = (top == t).any(-1)
                hits_body[j] += int(hit[body].sum())
                hits_last[j] += int(hit[last5].sum())
        nb, nl = len(body) * len(H.band), len(last5) * len(H.band)
        # the property's value: the language, or for line length the tens word of W (spec section 11)
        value = x.get("language") or (TENS[x["W"] // 10] if fam == "family2" else None)
        res.append({"id": x["id"], "family": fam, "value": value, "names": NAMES[fam],
                    "share_body": [h / max(1, nb) for h in hits_body], "share_last5": [h / max(1, nl) for h in hits_last],
                    "body_positions": len(body)})
    write_json(os.path.join(out, "lens_family.json"), {"passages": res})
    log("lens family", len(res), "passages")


# ---------------------------------------------------------------------------------------------------------------
# the activity diagnostic (added 2026-12-20; not part of the pre-registered step 0, and it decides nothing)
# ---------------------------------------------------------------------------------------------------------------
def phase_activity(H, prose, out):
    """Why does removing a few directions cost Gemma so much (free-steps-findings-2026-12-13.md, section 2)? The
    candidate left open there: most of Gemma's activity is one large part shared by every position, and projecting out
    any direction smears a little of that shared part over the small part that varies. This phase measures:
      shape       per band layer, on the prose's reply positions: the length of the mean activity against the length
                  of what varies around it, the share of each position's squared length that lies along the mean, how
                  much of the mean sits in its ten largest dimensions, and the share of the varying part's spread in
                  its first ten principal directions;
      by_layer    the removal's damage with only one band layer altered at a time (which layers do the damage);
      shared_kept the removal and one random direction, at every band layer, applied to the activity minus the bank's
                  mean (the shared part), which is then added back unchanged; and the same two as run in step 0, on
                  the same passages, for comparison. If the shape candidate is right, keeping the shared part should
                  remove most of Gemma's damage and change little on Qwen.
    It also saves a raw sample of the activity (ACT_KEEP positions per band layer, 16-bit) to activity_sample.pt."""
    t0 = time.time()
    sub = prose[:ACT_PASSAGES]
    acts = {l: [] for l in H.band}
    toks = []
    for ids, start in sub:
        H.mode = "record"
        H.logits(ids)
        H.mode = None
        for l in H.band:
            acts[l].append(H.record[l][0, start:].float())
        toks.append(ids[0, start:].tolist())
    shape = {}
    for l in H.band:
        X = torch.cat(acts[l])                                   # [n, d]
        mu = X.mean(0)
        C = X - mu
        lengths = X.norm(dim=-1)
        u = mu / mu.norm().clamp_min(1e-9)
        along = ((X @ u) ** 2 / lengths.pow(2).clamp_min(1e-9))
        top = mu.abs().topk(10)
        sv = torch.linalg.svdvals(C)
        var = sv.pow(2)
        bm = H.bank_mean[l].float()
        g = torch.Generator(device=X.device).manual_seed(SEED + l)
        R = torch.randn(64, X.shape[1], device=X.device, generator=g)
        R = R / R.norm(dim=-1, keepdim=True)
        shape[l] = {"positions": int(X.shape[0]),
                    "mean_length": float(mu.norm()),
                    "position_length_median": float(lengths.median()),
                    "varying_length_median": float(C.norm(dim=-1).median()),
                    "share_of_squared_length_along_mean_median": float(along.median()),
                    "mean_top10_dims": top.indices.tolist(),
                    "mean_top10_dims_share_of_squared_length": float(top.values.pow(2).sum() / mu.pow(2).sum()),
                    "varying_top10_pc_share": float(var[:10].sum() / var.sum()),
                    "random_direction_change_median": float((X @ R.T).abs().median()),
                    "random_direction_change_of_varying_part_median": float(((C @ R.T).abs()).median()),
                    "cosine_prose_mean_to_bank_mean": float((mu @ bm) / (mu.norm() * bm.norm()).clamp_min(1e-9)),
                    "bank_mean_length": float(bm.norm())}
    import hashlib as _h
    raw = {"model": H.model.config.get_text_config().model_type, "band": H.band, "tokens": toks,
           "activity": {l: torch.cat(acts[l])[:ACT_KEEP].to(torch.float16).cpu() for l in H.band},
           "bank_mean": {l: H.bank_mean[l].float().cpu() for l in H.band}}
    raw_path = os.path.join(out, "activity_sample.pt")
    torch.save(raw, raw_path)
    with open(raw_path, "rb") as f:
        raw_sha = _h.sha256(f.read()).hexdigest()
    del acts, raw
    res = {"passages": len(sub), "shape": {str(l): v for l, v in shape.items()}, "raw_sample": "activity_sample.pt",
           "raw_sample_sha256": raw_sha, "raw_positions_per_layer": ACT_KEEP}
    log("activity shape", json.dumps({l: round(v["share_of_squared_length_along_mean_median"], 3) for l, v in shape.items()}))
    m_was = H.m
    try:
        d, k = damage(H, sub, "removal")
        res["removal_all_layers"] = {"damage": d, "keeps_top_word": k}
        H.keep_mean = True
        d, k = damage(H, sub, "removal")
        res["shared_kept_removal_all_layers"] = {"damage": d, "keeps_top_word": k}
        H.keep_mean = False
        H.m = 1
        d, k = damage(H, sub, "comp1", seed=5000)
        res["random_one_all_layers"] = {"damage": d, "keeps_top_word": k}
        H.keep_mean = True
        d, k = damage(H, sub, "comp1", seed=5000)
        res["shared_kept_random_one_all_layers"] = {"damage": d, "keeps_top_word": k}
        H.keep_mean = False
        res["by_layer"] = {}
        for l in H.band:
            H.active = {l}
            d, k = damage(H, sub, "removal")
            res["by_layer"][str(l)] = {"damage": d, "keeps_top_word": k}
        H.active = None
        write_json(os.path.join(out, "activity.json"), res)
    finally:
        H.m, H.keep_mean, H.active = m_was, False, None
    res["seconds"] = round(time.time() - t0)
    write_json(os.path.join(out, "activity.json"), res)
    log("activity", json.dumps({k: res[k] for k in res if k.endswith("layers")}), res["seconds"], "s")
    return res


# ---------------------------------------------------------------------------------------------------------------
def item_length_tokens(H, items):
    m = 0
    for x in items:
        for tw in x["twins"].values():
            m = max(m, len(encode(H.tok, render(H.tok, user_of(x, tw), tw.get("forced_reply", "")))))
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--models", default="qwen,gemma")
    ap.add_argument("--sample", default=os.path.join(EXP, "batteries", "step0-sample"))
    ap.add_argument("--local", default=os.path.join(EXP, "batteries-local", "step0-sample"))
    ap.add_argument("--padding", default=os.path.join(EXP, "padding"), help="folder holding the two padding books")
    ap.add_argument("--quick", action="store_true", help="a few items per family, a small bank: the quick try")
    ap.add_argument("--tiny", action="store_true", help="random stand-in models on the CPU, for testing the code")
    ap.add_argument("--cache", default=None, help="with --tiny: the folder holding the downloaded tokenisers")
    ap.add_argument("--no-activity", action="store_true", help="skip the activity diagnostic added on 2026-12-20")
    args = ap.parse_args()
    device = torch.device("cuda" if torch.cuda.is_available() and not args.tiny else "cpu")
    torch.backends.cuda.matmul.allow_tf32 = False      # 32-bit products stay 32-bit, so rankings are exact
    torch.manual_seed(SEED)
    log("device", device, "torch", torch.__version__)
    items = load_sample(args)
    padding_text = " ".join(" ".join(open(f, encoding="utf-8").read().split()) for f in sorted(glob.glob(os.path.join(args.padding, "*.txt"))))
    if not padding_text.strip():
        raise SystemExit("no padding text found in " + args.padding + ": the lens check at item length needs the two padding books")
    passages = wikitext_passages(args)
    n_bank = 300 if args.tiny else (1000 if args.quick else BANK_N)
    global PROSE_N
    if args.tiny or args.quick:
        PROSE_N = 4 if args.tiny else 8
    for name in args.models.split(","):
        out = os.path.join(args.out, name)
        os.makedirs(out, exist_ok=True)
        t0 = time.time()
        model, tok, text, path = load_model(name, args, device)
        cfg = model.config.get_text_config()
        J, meta = load_lens(name, args, cfg.num_hidden_layers, cfg.hidden_size)
        meta["text_module"] = path
        missing = [l for l in range(round(BAND[0] / 100 * (cfg.num_hidden_layers - 1)),
                                    round(BAND[1] / 100 * (cfg.num_hidden_layers - 1)) + 1) if l not in J]
        if missing:
            raise SystemExit(f"the lens has no matrix for band layers {missing}")
        H = Hooked(model, tok, text, J, device, args)
        del J
        prose = prose_items(H, passages)
        if not os.path.exists(os.path.join(out, "basics.json")):
            phase_basics(H, meta, out)
        elif not json.load(open(os.path.join(out, "basics.json"))).get("own_reading_pass"):
            raise SystemExit("basics.json shows no passed reading check: delete it to run the check again")
        if not os.path.exists(os.path.join(out, "lens_quality.json")):
            phase_lens_quality(H, args, out, item_length_tokens(H, items), padding_text)
        pr = json.load(open(os.path.join(out, "prose.json"))) if os.path.exists(os.path.join(out, "prose.json")) else phase_prose(H, prose, out)
        phase_bank(H, passages, prose, out, n_bank)          # the bank lives in memory, so it is always built
        c1 = json.load(open(os.path.join(out, "comp1.json"))) if os.path.exists(os.path.join(out, "comp1.json")) else phase_comp1(H, prose, pr["removal_damage"], out)
        H.m = c1["m"]
        if not os.path.exists(os.path.join(out, "items.done.json")):
            phase_items(H, items, out)
        if not os.path.exists(os.path.join(out, "lens_family.json")):
            phase_lens_family(H, items, out)
        if not args.no_activity and not os.path.exists(os.path.join(out, "activity.json")):
            try:                                               # a diagnostic must never cost the measured run
                phase_activity(H, prose, out)
            except Exception as e:
                log("activity diagnostic failed, carrying on:", repr(e))
                write_json(os.path.join(out, "activity.failed.json"), {"error": repr(e)})
                H.m, H.keep_mean, H.active = c1["m"], False, None
        peak = torch.cuda.max_memory_allocated() / 1e9 if device.type == "cuda" else None
        write_json(os.path.join(out, "done.json"), {"seconds": round(time.time() - t0), "peak_gb": peak})
        log(name, "done", round(time.time() - t0), "s")
        for hnd in H.handles:
            hnd.remove()
        del H, model
        gc.collect()
        if device.type == "cuda":
            torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()


if __name__ == "__main__":
    main()

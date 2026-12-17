"""Tests of step 0's core operations on a tiny random stand-in model, on the Mac's CPU (no download, nothing rented).

1. The removal leaves no activity along the ten directions it chose, and never chooses a spared word's direction.
2. A lens direction's score ranks words exactly as the lens readout's logits do (design section 4).
3. Comparison 1's projection through the Gram matrix equals the projection onto an orthonormal basis of the same
   random directions.
4. Comparison 2 changes the activity by exactly the size the removal would change it, where the bank allows.
5. Gradient pursuit's stripped bank vectors have no part left along their 16 chosen lens directions.
6. Whole-answer scoring of five padded candidates in one batch equals scoring each alone, token by token.
7. The identity check: a removal of zero changes nothing.
Run: <python with torch and transformers> -I src/test_step0.py --cache <hf-cache dir>
"""
import argparse, os, sys
import torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step0_collect as S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--model", default="qwen")
    a = ap.parse_args()
    args = argparse.Namespace(tiny=True, cache=a.cache, quick=False)
    dev = torch.device("cpu")
    model, tok, text, _ = S.load_model(a.model, args, dev)
    cfg = model.config.get_text_config()
    J, _ = S.load_lens(a.model, args, cfg.num_hidden_layers, cfg.hidden_size)
    H = S.Hooked(model, tok, text, J, dev, args)
    l = H.band[0]
    torch.manual_seed(3)
    ok = True

    def check(cond, what):
        nonlocal ok
        print(("pass  " if cond else "FAIL  ") + what)
        ok = ok and bool(cond)

    # 1. the removal
    h = torch.randn(2, 7, H.d)
    H.spare = torch.randint(0, H.V, (2, 7, S.SPARE))
    dirs = H.removal_dirs(l, h)
    new, size = H.project_out_span(h, dirs)
    resid = (new.unsqueeze(-2) * dirs).sum(-1).abs().max()
    check(float(resid) < 1e-3, f"1a. no activity left along the chosen directions (largest {float(resid):.2e})")
    scores = (h @ H.D[l].T)
    idx = scores.scatter(-1, H.spare, float("-inf")).topk(S.K, -1).indices
    check(not bool((idx.unsqueeze(-1) == H.spare.unsqueeze(-2)).any()), "1b. no spared word's direction is chosen")
    H.spare = None

    # 2. ranking by direction score equals ranking by the lens readout's logits
    import copy
    x = torch.randn(5, H.d)
    Jx = x @ J[l].T
    logits = copy.deepcopy(H.lm_head).float()(copy.deepcopy(H.norm).float()(Jx))   # 32-bit, so rounding cannot swap ranks
    ours = x @ H.D[l].T
    check(bool((logits.topk(10, -1).indices == ours.topk(10, -1).indices).all()), "2. direction scores rank words as the lens logits do")

    # 3. Comparison 1's Gram projection equals the orthonormal one
    H.m = 9
    H.rng.manual_seed(11)
    got = H.comp1(h)
    H.rng.manual_seed(11)
    flat = h.reshape(-1, H.d)
    G = torch.randn(flat.shape[0], H.d, H.m, generator=H.rng)
    Q, _ = torch.linalg.qr(G)
    want = (flat - (Q @ (Q.transpose(1, 2) @ flat.unsqueeze(-1))).squeeze(-1)).reshape(h.shape)
    check(float((got - want).abs().max()) < 1e-3, f"3. Comparison 1's projection matches the orthonormal one ({float((got - want).abs().max()):.2e})")

    # 5. gradient pursuit's stripping
    X = torch.randn(50, H.d); X = X / X.norm(dim=-1, keepdim=True)
    Dn = H.D[l] / H.D[l].norm(dim=-1, keepdim=True).clamp_min(1e-9)   # a padding word's direction can be zero
    Xs = S.gradient_pursuit_strip(X, Dn, steps=4, chunk=20)
    check(bool(torch.allclose(Xs.norm(dim=-1), torch.ones(50), atol=1e-4)), "5a. stripped bank vectors have unit length")
    # re-run the pursuit's selection on one vector and check orthogonality to its atoms
    R = X[:1].clone(); sup = []
    for _ in range(4):
        C = R @ Dn.T
        if sup:
            C[0, sup] = 0
        j = int(C.abs().argmax()); sup.append(j)
        A = Dn[sup]
        g = A @ R[0]; c = A.T @ g
        R = R - ((R[0] @ c) / (c @ c)) * c
    left = (Dn[sup] @ Xs[0]).abs().max()
    check(float(left) < 1e-3, f"5b. nothing left along the 4 chosen lens directions ({float(left):.2e})")

    # 4. Comparison 2's size
    H.bank[l] = Xs; H.bank_mean[l] = X.mean(0)
    H.spare = torch.randint(0, H.V, (2, 7, S.SPARE))
    H.c2_scale = 0.05      # a small target, so that the bank can reach it and the size match is actually tested
    out = H.comp2(l, h)
    _, target = H.project_out_span(h, H.removal_dirs(l, h))
    target = target * H.c2_scale
    H.c2_scale = 1.0
    change = (h - out).norm(dim=-1)
    short = H.stats["c2_shortfall"][-1]
    fine = (change - target).abs() < 1e-3
    check(short < 1 and bool(fine.float().mean() >= 1 - short - 1e-6), f"4. Comparison 2's change equals the removal's size where the bank allows (shortfall share {short:.2f})")
    H.spare = None

    # 6. whole-answer scoring, batched against alone
    prompt = S.render(tok, "Read the passage.\n\nA short passage.\n\nName a word.")
    cands = ["Hugo", "Kafka", "Cervantes", "Dante", "Pamuk"]
    batched = S.score_candidates(H, prompt, cands)
    alone = []
    for c in cands:
        p = S.encode(tok, prompt); f = S.encode(tok, prompt + c)
        lg = torch.log_softmax(H.logits(torch.tensor([f])), -1)
        alone.append([float(lg[0, j - 1, f[j]]) for j in range(len(p), len(f))])
    diff = max(abs(a - b) for x, y in zip(batched, alone) for a, b in zip(x, y))
    check(diff < 1e-3 and [len(x) for x in batched] == [len(x) for x in alone], f"6. batched scoring equals scoring alone ({diff:.2e})")

    # 7. identity
    ids = torch.tensor([S.encode(tok, prompt)])
    H.k = 0
    d0 = float((torch.softmax(H.run(ids, mode="removal"), -1) - torch.softmax(H.run(ids), -1)).abs().max())
    H.k = S.K
    check(d0 <= 1e-5, f"7. a removal of zero changes nothing ({d0:.1e})")
    print("ALL PASSED" if ok else "SOME FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

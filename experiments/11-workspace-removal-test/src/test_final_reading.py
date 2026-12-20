"""Free checks made on 2026-12-13, after step 0's four stops fired. They run on the Mac's CPU on tiny random stand-in
models: no download, nothing rented. They change nothing in step0_collect.py; they only call it. Part A was turned
round on 2026-12-20, when the fault it found was fixed: it now passes only if the program reads the model's own scores.

A. Does the program read next-word scores the way the model itself does?
   step0_collect.Hooked.logits computes lm_head(norm(text(...).last_hidden_state)). In transformers 5.14.1 (the version
   the rented run used, step0-run-2026-12-13/packages.txt) both text models already apply their final norm before they
   return last_hidden_state (models/gemma3/modeling_gemma3.py and models/qwen3_5/modeling_qwen3_5.py, the line
   "hidden_states = self.norm(hidden_states)" just before the return). So the program applies the final norm twice.
   A norm of this kind applied twice equals the norm applied once only when its gain is the same in every dimension.
   A freshly made stand-in model has an even gain, which is why src/test_step0.py could not see the difference.
   This test gives the stand-in's final norm an uneven gain and compares three readings of the same input:
     own      the model's own logits, model(input_ids).logits
     once     lm_head(last_hidden_state), the final norm applied once
     program  Hooked.logits, as step 0 reads every clean and altered score (fixed 2026-12-20 to apply the norm once)
   Two spreads of gain are tried, drawn to match the real models' measured spreads
   (free-steps-2026-12-13/final-norm-gain-stats.json): Qwen3.5-4B's, which is nearly even, and Gemma 3 4B's, which is not.
   The stand-in is a random network, so the sizes below show the direction of the effect, not its size on the real models.

B. Is the removal's arithmetic sound at the size of Gemma's layer activity?
   Gemma's mean activity in the band has a length of about 28,000 to 44,000 (step0-run-2026-12-13/out/gemma/bank.json),
   against 7 to 14 on Qwen. This test runs the removal's projection and Comparison 1's projection on made-up activity
   of length 10 and of length 30,000, each a large shared part plus a small varying part, and checks that the two code
   paths agree with each other and with the textbook projection, that nothing is left along the removed directions,
   and that the answers at the two sizes are the same up to the scale.

Run: <python with torch and transformers 5.14.1> -I src/test_final_reading.py --cache <hf-cache dir>
"""
import argparse, json, os, sys
import torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step0_collect as S

SPREADS = {"even, as a fresh stand-in has it": None,
           "Qwen3.5-4B's spread (mean 3.2, standard deviation 0.32)": (3.195, 0.322),
           "Gemma 3 4B's spread (mean 11.0, standard deviation 7.5)": (10.989, 7.523)}


def gains(d, mean, sd, seed):
    """d positive gains with the given mean and standard deviation (a gamma distribution)."""
    g = torch.Generator().manual_seed(seed)
    shape = (mean / sd) ** 2
    return torch._standard_gamma(torch.full((d,), shape), generator=g) * (mean / shape)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", default=None, help="write the numbers to this JSON file")
    a = ap.parse_args()
    args = argparse.Namespace(tiny=True, cache=a.cache, quick=False)
    dev = torch.device("cpu")
    ok, res = True, {"A": {}, "B": {}}

    def check(cond, what):
        nonlocal ok
        print(("pass  " if cond else "FAIL  ") + what)
        ok = ok and bool(cond)

    # ---- A. the final reading ------------------------------------------------------------------------------------
    for name in ("qwen", "gemma"):
        res["A"][name] = {}
        for label, spread in SPREADS.items():
            model, tok, text, _ = S.load_model(name, args, dev)
            cfg = model.config.get_text_config()
            if spread is not None:
                with torch.no_grad():
                    text.norm.weight.copy_(gains(cfg.hidden_size, *spread, seed=5) - 1.0)   # both norms use 1 + weight
            J, _ = S.load_lens(name, args, cfg.num_hidden_layers, cfg.hidden_size)
            H = S.Hooked(model, tok, text, J, dev, args)
            prompt = S.render(tok, "Read the passage.\n\nThe river ran past the old mill and on to the sea.\n\nName a word.")
            ids = torch.tensor([S.encode(tok, prompt)])
            with torch.no_grad():
                own = model(input_ids=ids).logits.float()
                once = model.lm_head(text(input_ids=ids, use_cache=False).last_hidden_state).float()
            program = H.logits(ids)
            lo, lp = torch.log_softmax(own, -1), torch.log_softmax(program, -1)
            r = {"gain_mean": float(H.gain.mean()), "gain_sd": float(H.gain.std()),
                 "own_vs_once_max_diff": float((own - once).abs().max()),
                 "own_vs_program_max_diff": float((own - program).abs().max()),
                 "logit_spread_program_over_own": float(program.std() / own.std()),
                 "same_top_word_share": float((own.argmax(-1) == program.argmax(-1)).float().mean()),
                 "divergence_own_to_program_nats": float((lo.exp() * (lo - lp)).sum(-1).mean())}
            res["A"][name][label] = r
            print(f"{name}, gain {label}: own against once {r['own_vs_once_max_diff']:.1e}; own against program "
                  f"{r['own_vs_program_max_diff']:.2e}; spread of the program's logits {r['logit_spread_program_over_own']:.2f} "
                  f"times the model's own; same top word at {r['same_top_word_share']:.2f} of positions")
            check(r["own_vs_once_max_diff"] < 1e-3, f"A1 {name}: the final norm applied once gives the model's own logits")
            # Until 2026-12-20 this part checked that, with an uneven gain, the program's reading was NOT the model's
            # own: it showed the fault. With the fault fixed, the program's reading must be the model's own whatever
            # the gain, so the same check now fails on the old program and passes on the fixed one.
            check(r["own_vs_program_max_diff"] < 1e-3,
                  f"A2 {name}: the program's reading equals the model's own ({label})")
            for h in H.handles:
                h.remove()

    # ---- B. the removal's arithmetic at Gemma's size ---------------------------------------------------------------
    H = S.Hooked.__new__(S.Hooked)
    d, k, m = 256, 10, 9
    torch.manual_seed(7)
    shared = torch.randn(d); shared = shared / shared.norm()
    varying = torch.randn(2, 6, d); varying = varying / varying.norm(dim=-1, keepdim=True)
    dirs = torch.randn(2, 6, k, d)
    outs = {}
    for size in (10.0, 30000.0):
        h = size * (0.98 * shared + 0.2 * varying)              # a large shared part and a small varying part
        new, change = H.project_out_span(h, dirs * size)          # direction lengths scale too, as lens directions would not matter
        left = float(((new.unsqueeze(-2) * dirs).sum(-1).abs().max()) / size)
        Q, _ = torch.linalg.qr(dirs.double().transpose(-1, -2))
        want = h.double() - (Q @ (Q.transpose(-1, -2) @ h.double().unsqueeze(-1))).squeeze(-1)
        err = float((new.double() - want).abs().max() / size)
        back = float((new.to(torch.bfloat16).float() - new).abs().max() / new.abs().max())
        H.m, H.rng = m, torch.Generator().manual_seed(11)
        got = H.comp1(h)
        H.rng.manual_seed(11)
        G = torch.randn(h.reshape(-1, d).shape[0], d, m, generator=H.rng)
        Qg, _ = torch.linalg.qr(G.double())
        flat = h.reshape(-1, d).double()
        want1 = (flat - (Qg @ (Qg.transpose(1, 2) @ flat.unsqueeze(-1))).squeeze(-1)).reshape(h.shape)
        err1 = float((got.double() - want1).abs().max() / size)
        outs[size] = (new / size, got / size)
        res["B"][str(int(size))] = {"left_along_removed": left, "removal_error": err, "comp1_error": err1,
                                    "bfloat16_round_trip_error": back,
                                    "change_over_varying_part": float((change / (0.2 * size)).mean())}
        check(left < 1e-4 and err < 1e-4, f"B1 length {size:g}: the removal matches the textbook projection (error {err:.1e} of the length; left along the directions {left:.1e})")
        check(err1 < 1e-4, f"B2 length {size:g}: Comparison 1 matches the textbook projection (error {err1:.1e} of the length)")
        check(back < 5e-3, f"B3 length {size:g}: writing the result back in the model's 16-bit format loses {back:.1e} of the largest value")
    same = max(float((outs[10.0][i] - outs[30000.0][i]).abs().max()) for i in (0, 1))
    res["B"]["difference_between_sizes"] = same
    check(same < 1e-4, f"B4 the two sizes give the same answer up to the scale (largest difference {same:.1e})")

    if a.out:
        with open(a.out, "w") as f:
            json.dump(res, f, indent=1)
    print("ALL PASSED" if ok else "SOME FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

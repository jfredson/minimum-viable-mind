"""The free first steps after step 0's four stops (2026-12-13): every number in free-steps-findings-2026-12-13.md
that is not in step0-run-2026-12-13/out/analysis.json or in a test's output is computed here, from files in this
repository only. Nothing is downloaded, rented or changed. Needs only Python's standard library.

Run from the experiment folder:  python3 -I src/free_steps_analyse.py
Writes free-steps-2026-12-13/analysis.json and prints the tables.

Part 1. The lens rates, against a published evaluation on the same model (Qwen3.5-4B) and the same prompt sets
        (free-steps-2026-12-13/published-qwen3.5-4b-lens-eval/, see its SOURCE.md). Three rules are applied to both:
          band     step 0's rule (specification section 11): the share of the band's layers at which the word is in
                   the top 10, averaged over words, then prompts;
          any band the word is in the top 10 at one or more of the band's layers;
          any      the reference repository's rule (data/evaluations/README.md there): the word's best layer among
                   all layers. Step 0 kept only the band's layers, so this one exists for the published lenses only.
Part 2. The multilingual set word by word: the language's name, the relation, the input word, the answer.
Part 3. A cross-check that needs no lens: step 0's probe read each layer with no lens on the first 40 prompts of each
        set (step0-run-2026-12-13/lens-probe/); the published evaluation has the same reading.
Part 4. How much probability each clean model puts on the five offered answers, by family and task.
Part 5. The cost of removing random directions, per direction, on each model.
"""
import collections, csv, json, math, os, statistics as st

EXP = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PUB = os.path.join(EXP, "free-steps-2026-12-13", "published-qwen3.5-4b-lens-eval")
RUN = os.path.join(EXP, "step0-run-2026-12-13")
SETS = ("multilingual", "association", "typo", "poetry")
ROLES = ("language", "relation", "input", "answer")


def load(path):
    with open(path) as f:
        return json.load(f)


def main():
    out = {}
    held = collections.defaultdict(set)
    for task, name in load(os.path.join(PUB, "split.json"))["heldout"]:
        held[task].add(name)

    # the published ranks: (set, lens, item, word) -> {layer: rank}, ranks starting at 1
    ranks = collections.defaultdict(dict)
    for r in csv.DictReader(open(os.path.join(PUB, "heldout_raw_ranks.csv"))):
        ranks[(r["eval"], r["lens"], r["item"], r["intermediate"])][int(r["layer"])] = int(r["rank"])
    n_layers_pub = 1 + max(l for d in ranks.values() for l in d)

    # ---- Part 1 ------------------------------------------------------------------------------------------------
    def published(set_name, lens, band):
        per_item = collections.defaultdict(list)
        for (s, ln, item, word), d in ranks.items():
            if s == set_name and ln == lens:
                per_item[item].append((sum(d[l] <= 10 for l in band) / len(band),
                                       any(d[l] <= 10 for l in band), any(v <= 10 for v in d.values())))
        mean = lambda i: st.mean(st.mean(w[i] for w in ws) for ws in per_item.values())
        return {"n": len(per_item), "band": mean(0), "any_band": mean(1), "any": mean(2)}

    def ours(model, set_name, only=None):
        q = load(os.path.join(RUN, "out", model, "lens_quality.json"))
        rows = [d for d in q["detail"] if d["reading"] == "plain" and d["set"] == set_name
                and (only is None or d["name"] in only)]
        band, anyb = [], []
        for d in rows:
            k = len(d["hits"][0]["intermediates"])
            band.append(st.mean(sum(h["intermediates"]) / k for h in d["hits"]))
            anyb.append(sum(any(h["intermediates"][i] for h in d["hits"]) for i in range(k)) / k)
        return {"n": len(rows), "band": st.mean(band), "any_band": st.mean(anyb),
                "by_layer": {h["layer"]: st.mean(sum(d["hits"][j]["intermediates"]) / len(d["hits"][j]["intermediates"])
                                                 for d in rows) for j, h in enumerate(rows[0]["hits"])}}

    qwen_band = load(os.path.join(RUN, "out", "qwen", "basics.json"))["band"]
    p1 = {"band_layers_qwen": qwen_band, "published_layers": n_layers_pub, "sets": {}}
    for s in SETS:
        p1["sets"][s] = {"published": {ln: published(s, ln, qwen_band) for ln in ("logit", "r", "jpp")},
                         "step0_qwen_same_items": ours("qwen", s, held[s]), "step0_qwen_all_items": ours("qwen", s),
                         "step0_gemma_same_items": ours("gemma", s, held[s]), "step0_gemma_all_items": ours("gemma", s)}
    pooled = lambda f: st.mean(f(s) for s in SETS)
    p1["pooled_four_sets"] = {
        **{f"published_{ln}": {k: pooled(lambda s: p1["sets"][s]["published"][ln][k]) for k in ("band", "any_band", "any")}
           for ln in ("logit", "r", "jpp")},
        "step0_qwen_same_items": {k: pooled(lambda s: p1["sets"][s]["step0_qwen_same_items"][k]) for k in ("band", "any_band")},
        "step0_qwen_all_items": {k: pooled(lambda s: p1["sets"][s]["step0_qwen_all_items"][k]) for k in ("band", "any_band")},
        "step0_gemma_all_items": {k: pooled(lambda s: p1["sets"][s]["step0_gemma_all_items"][k]) for k in ("band", "any_band")}}
    # the published summary's own headline, to show these files give it back
    summ = {(r["eval"], r["lens"]): float(r["pass_at_k"]) for r in csv.DictReader(open(os.path.join(PUB, "heldout_raw_summary.csv")))
            if r["k"] == "10" and r["weighting"] == "item"}
    p1["published_headline_macro_top10_five_sets"] = {ln: summ[("macro", ln)] for ln in ("logit", "r", "jpp")}
    p1["recomputed_any_matches_published_summary"] = all(
        abs(p1["sets"][s]["published"][ln]["any"] - summ[(s, ln)]) < 1e-9 for s in SETS for ln in ("logit", "r", "jpp"))
    # where each published lens reads best, layer by layer, pooled over the four sets
    by_layer = collections.defaultdict(dict)
    for r in csv.DictReader(open(os.path.join(PUB, "heldout_raw_by_layer.csv"))):
        if r["k"] == "10" and r["weighting"] == "item" and r["eval"] in SETS:
            by_layer[r["lens"]].setdefault(int(r["layer"]), []).append(float(r["pass_at_k"]))
    p1["published_best_single_layer_four_sets"] = {
        ln: max((st.mean(v), l) for l, v in d.items()) for ln, d in by_layer.items()}
    multihop = collections.defaultdict(dict)
    for r in csv.DictReader(open(os.path.join(PUB, "heldout_raw_by_layer.csv"))):
        if r["k"] == "10" and r["weighting"] == "item" and r["eval"] == "multihop":
            multihop[r["lens"]][int(r["layer"])] = float(r["pass_at_k"])
    # the two-hop set, which step 0 did not score but whose questions are the kind the positive control uses
    p1["published_multihop_band_mean"] = {ln: st.mean(d[l] for l in qwen_band) for ln, d in multihop.items()}
    p1["published_multihop_best_layer"] = {ln: summ[("multihop", ln)] for ln in multihop}
    p1["published_by_layer_four_sets"] = {ln: {l: st.mean(v) for l, v in sorted(d.items())} for ln, d in by_layer.items()}
    out["part1_lens_rates"] = p1

    # ---- Part 2 ------------------------------------------------------------------------------------------------
    items = {it["name"]: it for it in load(os.path.join(EXP, "data", "lens-eval", "lens-eval-multilingual.json"))["items"]}
    p2 = {"published": {}, "step0": {}}
    for ln in ("logit", "r", "jpp"):
        acc = collections.defaultdict(list)
        for (s, l2, item, word), d in ranks.items():
            if s == "multilingual" and l2 == ln and len(items[item]["intermediates"]) == 4:
                role = ROLES[items[item]["intermediates"].index(word)]
                acc[role].append((sum(d[l] <= 10 for l in qwen_band) / len(qwen_band), any(v <= 10 for v in d.values()),
                                  min(d.values())))
        p2["published"][ln] = {r: {"n": len(v), "band": st.mean(x[0] for x in v), "any": st.mean(x[1] for x in v),
                                   "best_rank_seen": min(x[2] for x in v)} for r, v in acc.items()}
    for model in ("qwen", "gemma"):
        q = load(os.path.join(RUN, "out", model, "lens_quality.json"))
        rows = [d for d in q["detail"] if d["reading"] == "plain" and d["set"] == "multilingual"
                and len(d["hits"][0]["intermediates"]) == 4]
        p2["step0"][model] = {role: {"n": len(rows),
                                     "band": st.mean(st.mean(h["intermediates"][i] for h in d["hits"]) for d in rows),
                                     "any_band": st.mean(any(h["intermediates"][i] for h in d["hits"]) for d in rows)}
                              for i, role in enumerate(ROLES)}
    out["part2_multilingual_by_word"] = p2

    # ---- Part 3 ------------------------------------------------------------------------------------------------
    probe = load(os.path.join(RUN, "lens-probe", "probe_qwen.json"))
    pub_layer = collections.defaultdict(dict)
    for r in csv.DictReader(open(os.path.join(PUB, "heldout_raw_by_layer.csv"))):
        if r["k"] == "10" and r["weighting"] == "item" and r["lens"] == "logit":
            pub_layer[r["eval"]][int(r["layer"])] = float(r["pass_at_k"])
    p3 = {}
    for s in SETS:
        d = pub_layer[s]
        best = max((v, l) for l, v in d.items())
        p3[s] = {"published_no_lens_band_mean": st.mean(d[l] for l in qwen_band), "published_no_lens_best_layer": best,
                 "step0_probe_no_lens_band_mean": probe[s]["logit_out"]["band_mean"],
                 "step0_probe_no_lens_best_layer": probe[s]["logit_out"]["best_layer"],
                 "step0_probe_program_lens_band_mean": probe[s]["J_out"]["band_mean"],
                 "step0_probe_program_lens_best_layer": probe[s]["J_out"]["best_layer"]}
    out["part3_no_lens_cross_check_qwen"] = p3
    out["part3_probe_gemma"] = {s: {"program_lens_band_mean": v["J_out"]["band_mean"], "program_lens_best_layer": v["J_out"]["best_layer"]}
                                for s, v in load(os.path.join(RUN, "lens-probe", "probe_gemma.json")).items()}

    # ---- Part 4 ------------------------------------------------------------------------------------------------
    p4 = {}
    for model in ("qwen", "gemma"):
        agg = collections.defaultdict(list)
        for line in open(os.path.join(RUN, "out", model, "items.jsonl")):
            r = json.loads(line)
            for tname, tw in r["twins"].items():
                tot = [sum(x) for x in tw["clean"]]
                right = tw["right"]
                agg[f"{r['family']}/{tname}"].append(
                    (max(tot), tot[right], sum(math.exp(x[0]) for x in tw["clean"]),
                     tot[right] - max(t for i, t in enumerate(tot) if i != right)))
        p4[model] = {k: {"n": len(v), "median_best_offered_answer_logprob": st.median(x[0] for x in v),
                         "median_right_answer_logprob": st.median(x[1] for x in v),
                         "median_first_token_probability_on_the_five": st.median(x[2] for x in v),
                         "share_right_answer_ranked_first": st.mean(x[3] > 0 for x in v),
                         "share_margin_above_2.2": st.mean(x[3] > 2.2 for x in v)} for k, v in sorted(agg.items())}
    out["part4_probability_on_offered_answers"] = p4

    # ---- Part 5 ------------------------------------------------------------------------------------------------
    p5 = {}
    for model in ("qwen", "gemma"):
        c1 = load(os.path.join(RUN, "out", model, "comp1.json"))
        pr = load(os.path.join(RUN, "out", model, "prose.json"))
        bank = load(os.path.join(RUN, "out", model, "bank.json"))
        norms = [v["mean_norm"] for v in bank["layers"].values()]
        p5[model] = {"one_random_direction_nats": c1["tried"]["1"], "eight_random_directions_nats": c1["tried"]["8"],
                     "sixteen_random_directions_nats": c1["tried"]["16"],
                     "random_directions_matching_the_removal": c1["m"], "removal_nats": pr["removal_damage"],
                     "removal_keeps_top_word": pr["removal_keeps_top_word"],
                     "one_at_a_time_nats": pr["one_at_a_time_damage"], "comparison2_nats": bank["comp2_damage"],
                     "comparison2_keeps_top_word": bank["comp2_keeps_top_word"],
                     "mean_activity_length_band": [min(norms), max(norms)],
                     "nats_per_position_where_top_word_changed": pr["removal_damage"] / (1 - pr["removal_keeps_top_word"])}
    p5["one_random_direction_gemma_over_qwen"] = p5["gemma"]["one_random_direction_nats"] / p5["qwen"]["one_random_direction_nats"]
    out["part5_random_directions"] = p5

    dest = os.path.join(EXP, "free-steps-2026-12-13", "analysis.json")
    with open(dest, "w") as f:
        json.dump(out, f, indent=1)

    # ---- print ---------------------------------------------------------------------------------------------------
    f3 = lambda x: f"{x:.3f}"
    print("Part 1. Top-10 rates on Qwen3.5-4B, the published evaluation's held-out items; band = layers", qwen_band)
    print(f"{'set':13s}{'rule':9s}{'no lens':>9s}{'R lens':>9s}{'J++ lens':>9s}{'step 0':>9s}")
    for s in SETS:
        for rule in ("band", "any_band", "any"):
            o = p1["sets"][s]["step0_qwen_same_items"].get(rule)
            print(f"{s:13s}{rule:9s}" + "".join(f"{p1['sets'][s]['published'][ln][rule]:9.3f}" for ln in ("logit", "r", "jpp"))
                  + (f"{o:9.3f}" if o is not None else f"{'':>9s}"))
    pp = p1["pooled_four_sets"]
    for rule in ("band", "any_band", "any"):
        o = pp["step0_qwen_same_items"].get(rule)
        print(f"{'four sets':13s}{rule:9s}" + "".join(f"{pp['published_' + ln][rule]:9.3f}" for ln in ("logit", "r", "jpp"))
              + (f"{o:9.3f}" if o is not None else ""))
    print("   step 0, all items: Qwen", {k: f3(v) for k, v in pp["step0_qwen_all_items"].items()},
          "Gemma", {k: f3(v) for k, v in pp["step0_gemma_all_items"].items()})
    print("   published headline (five sets, best layer):", {k: f3(v) for k, v in p1["published_headline_macro_top10_five_sets"].items()},
          "| recomputed from the ranks:", p1["recomputed_any_matches_published_summary"])
    print("   published two-hop set, band mean:", {k: f3(v) for k, v in p1["published_multihop_band_mean"].items()},
          "| best layer:", {k: f3(v) for k, v in p1["published_multihop_best_layer"].items()})
    print("   published best single layer, four sets:", {k: (f3(v[0]), v[1]) for k, v in p1["published_best_single_layer_four_sets"].items()})
    print("Part 2. Multilingual set by word, top 10 (band mean | best layer)")
    for ln in ("logit", "r", "jpp"):
        print(f"   published {ln:6s}", {r: (f3(v["band"]), f3(v["any"])) for r, v in sorted(p2["published"][ln].items())})
    for m in ("qwen", "gemma"):
        print(f"   step 0 {m:6s} (band mean | any band layer)", {r: (f3(v["band"]), f3(v["any_band"])) for r, v in p2["step0"][m].items()})
    print("Part 3. No lens at all, Qwen: published against step 0's probe")
    for s, v in p3.items():
        print(f"   {s:13s} band mean {v['published_no_lens_band_mean']:.3f} / {v['step0_probe_no_lens_band_mean']:.3f}; best layer "
              f"{v['published_no_lens_best_layer'][0]:.3f} at {v['published_no_lens_best_layer'][1]} / "
              f"{v['step0_probe_no_lens_best_layer'][0]:.3f} at {v['step0_probe_no_lens_best_layer'][1]}")
    print("Part 4. Clean model, the five offered answers")
    for m in ("qwen", "gemma"):
        for k, v in p4[m].items():
            print(f"   {m:6s}{k:26s} n={v['n']:3d} best offered {v['median_best_offered_answer_logprob']:8.2f} nats; "
                  f"probability on the five {v['median_first_token_probability_on_the_five']:.4f}; right first {v['share_right_answer_ranked_first']:.2f}")
    print("Part 5.", json.dumps(p5, indent=1))
    print("wrote", dest)


if __name__ == "__main__":
    main()

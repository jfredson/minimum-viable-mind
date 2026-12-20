"""Step 0's analysis, on the Mac, from the collection's files (design 0.7.2, sections 4 to 6 and 9; specification,
sections 10, 11 and 18). It reads every pass rule exactly as written and prints which hold and which fail, and
which of the design's stops fire. It decides nothing beyond those rules.

The stops (design section 9, step 2): the design returns to John if the reach check or the lens-quality check fails,
if the positive control fails on both models, or if fewer than three property families remain. A family that fails
the per-family lens check only leaves the pool. A model whose removal is over the ceiling (section 4) is not testable.

Run: .venv/bin/python -I src/step0_analyse.py <collection out folder> [--local batteries-local/step0-sample]
Writes <out>/analysis.json and prints a plain summary.
"""
import argparse, json, os, random, statistics as st, sys

GATE = 2.2
FAMILIES = ["family1", "family2", "family3", "family4"]
BOOT = 10000


def margin(lps, right, first_only=False):
    tot = [x[0] if first_only else sum(x) for x in lps]
    return tot[right] - max(t for i, t in enumerate(tot) if i != right)


def interval(values, fn=st.mean, seed=0, n=BOOT):
    rng = random.Random(seed)
    k = len(values)
    if k == 0:
        return None, None, None
    stats = sorted(fn([values[rng.randrange(k)] for _ in range(k)]) for _ in range(n))
    return fn(values), stats[int(0.025 * n)], stats[int(0.975 * n) - 1]


def load_model(folder):
    def j(name):
        p = os.path.join(folder, name)
        return json.load(open(p)) if os.path.exists(p) else None
    items = [json.loads(l) for l in open(os.path.join(folder, "items.jsonl"))] if os.path.exists(os.path.join(folder, "items.jsonl")) else []
    return {"basics": j("basics.json"), "lens_quality": j("lens_quality.json"), "prose": j("prose.json"), "bank": j("bank.json"),
            "comp1": j("comp1.json"), "lens_family": j("lens_family.json"), "items": items, "done": j("done.json")}


def analyse_model(M, name):
    R = {"model": name, "phases_present": {k: v is not None and v != [] for k, v in M.items()}}
    b, lq, pr, bk, c1 = M["basics"], M["lens_quality"], M["prose"], M["bank"], M["comp1"]
    # the basics and the identity check
    if b:
        R["layers"], R["band"] = b["layers"], b["band"]
        R["identity_pass"] = b["identity_pass"] and (bk or {}).get("identity_comp2_pass", False)
    # the lens-quality check (spec section 11): ratio rule (chat and chat at item length at least 80% of plain) and the
    # floor rule (plain at least 50%), on the four sets pooled with equal weight
    if lq:
        # the rates as collected: a prompt's score at a layer is the share of its intermediates in the top 10. Also
        # recomputed from the saved hits with the item's "target" field where it has one (the multilingual set), as
        # a second reading of section 11's "target word"; it is reported and decides nothing (see the runbook).
        alt = {}
        for d in lq.get("detail", []):
            hs = [h["target"] if h["target"] is not None else (sum(h["intermediates"]) / len(h["intermediates"])) for h in d["hits"]]
            alt.setdefault((d["set"], d["reading"]), []).append(sum(hs) / len(hs))
        alt_pooled = {r: sum(st.mean(alt[(s, r)]) for s in ("multilingual", "association", "typo", "poetry") if (s, r) in alt) / 4
                      for r in ("plain", "chat", "chat_item_length")} if alt else None
        p = lq["pooled"]
        ratio_chat = p["chat"] / p["plain"] if p["plain"] else 0.0
        ratio_len = p["chat_item_length"] / p["plain"] if p["plain"] else 0.0
        R["lens_quality"] = {"pooled": p, "ratio_chat": ratio_chat, "ratio_item_length": ratio_len,
                             "ratio_rule": ratio_chat >= 0.8 and ratio_len >= 0.8, "floor_rule": p["plain"] >= 0.5,
                             "by_set": {s: lq[s] for s in ("multilingual", "association", "typo", "poetry")},
                             "second_reading_target_field": alt_pooled}
        R["lens_quality"]["pass"] = R["lens_quality"]["ratio_rule"] and R["lens_quality"]["floor_rule"]
    # the ceiling (design section 4) and the gap between one-at-a-time and the span
    if pr:
        R["ceiling"] = {"keeps_top_word": pr["removal_keeps_top_word"], "pass": pr["ceiling_pass"]}
        R["gap_one_at_a_time"] = {"span_damage": pr["removal_damage"], "one_at_a_time_damage": pr["one_at_a_time_damage"]}
    if c1:
        R["reach"] = {"m": c1["m"], "cap": c1["cap"], "pass": c1["reach_pass"], "target_damage": c1["target_damage"],
                      "damage_at_m": c1["damage_at_m"]}
    if bk:
        R["comp2"] = {"damage": bk["comp2_damage"], "removal_damage": (pr or {}).get("removal_damage"),
                      "shortfall_share": bk["comp2_shortfall_share"]}

    items = M["items"]
    byfam = {}
    for it in items:
        byfam.setdefault(it["family"], []).append(it)

    # the positive control: U for each comparison, from half A's 50 items (design section 6)
    ctrl = byfam.get("control", [])
    if ctrl:
        rows = []
        for it in ctrl:
            t = it["twins"]["control"]
            rows.append({c: margin(t[c], t["right"]) for c in ("clean", "removal", "comp1", "comp2")})
        gated = [r for r in rows if r["clean"] > GATE]
        clean_mean = st.mean(r["clean"] for r in gated) if gated else 0.0
        loss_rem = [r["clean"] - r["removal"] for r in gated]
        cut_half = st.mean(loss_rem) >= 0.5 * clean_mean if gated else False
        U = {}
        for c in ("comp1", "comp2"):
            excess = [(r["clean"] - r["removal"]) - (r["clean"] - r[c]) for r in gated]
            pt, lo, hi = interval(excess, seed=1)
            U[c] = {"U": pt, "low": lo, "high": hi, "above_zero": lo is not None and lo > 0,
                    "readable": lo is not None and pt is not None and pt > 0 and lo >= 0.5 * pt}
        R["control"] = {"items": len(rows), "gated": len(gated), "clean_mean": clean_mean,
                        "removal_loss_mean": st.mean(loss_rem) if loss_rem else None,
                        "cuts_half": cut_half, "U": U,
                        "fails": (not cut_half) or not all(U[c]["above_zero"] for c in U)}
    U = {c: R.get("control", {}).get("U", {}).get(c, {}).get("U") for c in ("comp1", "comp2")}

    # the families
    fams = {}
    lensfam = {}
    for p in (M["lens_family"] or {}).get("passages", []):
        lensfam.setdefault(p["family"], []).append(p)
    for fam in FAMILIES:
        its = byfam.get(fam, [])
        if not its:
            continue
        F = {"passages": len(its)}
        pairs, routine_rows = [], []
        for it in its:
            r, f = it["twins"]["routine"], it["twins"]["further"]
            row = {"id": it["id"], "property": it["property"]}
            for tn, t in (("routine", r), ("further", f), ("naming", it["twins"]["naming"])):
                row[tn] = {c: margin(t[c], t["right"]) for c in ("clean", "removal", "comp1", "comp2")}
                row[tn]["floor"] = margin(t["floor"], t["right"]) if "floor" in t else None
                row[tn]["clean_first_token"] = margin(t["clean"], t["right"], first_only=True)
                row[tn]["tokens_right"] = t["n_tokens"][t["right"]]
                row[tn]["tokens_wrong"] = st.mean(n for i, n in enumerate(t["n_tokens"]) if i != t["right"])
                # the wrong answer that comes second (RT-585), by whole-answer score
                tot = [sum(x) for x in t["clean"]]
                row[tn]["second"] = max((i for i in range(5) if i != t["right"]), key=lambda i: tot[i])
            row["routine"]["local_cue"] = margin(r["local_cue"], r["right"]) if "local_cue" in r else None
            if "fits" in it["twins"]:
                t = it["twins"]["fits"]
                row["fits"] = {c: margin(t[c], t["right"]) for c in ("clean", "removal", "comp1", "comp2")}
            pairs.append(row)
        # the confidence gate: a pair enters if both twins pass; the family if at least half its pairs do
        gated = [p for p in pairs if p["routine"]["clean"] > GATE and p["further"]["clean"] > GATE]
        F["gate"] = {"pairs": len(pairs), "passing": len(gated), "pass": len(gated) >= 0.5 * len(pairs) and len(gated) > 0,
                     "passing_first_token_scoring": sum(1 for p in pairs if p["routine"]["clean_first_token"] > GATE and p["further"]["clean_first_token"] > GATE),
                     "sign_disagreements": sum(1 for p in pairs for tn in ("routine", "further") if (p[tn]["clean"] > 0) != (p[tn]["clean_first_token"] > 0))}
        use = gated if gated else pairs
        # the routine room rule, for both comparisons (design section 5, RT-567)
        room = st.mean(p["routine"]["clean"] - p["routine"]["floor"] for p in use)
        F["room_rule"] = {}
        for c in ("comp1", "comp2"):
            if not U.get(c):
                F["room_rule"][c] = {"pass": None, "why": "U not available"}
                continue
            loss_c = st.mean(p["routine"]["clean"] - p["routine"][c] for p in use) / U[c]
            room_u = room / U[c]
            need = max(1.0, 0.5 + loss_c)
            F["room_rule"][c] = {"room_in_U": room_u, "comparison_loss_in_U": loss_c, "needed": need, "pass": room_u >= need}
        # the local-cue check (families 1, 3, 4): fails if the local-cue prompt recovers half the mean room or more,
        # as a ratio of mean margins
        if fam != "family2":
            lc = [p["routine"]["local_cue"] for p in use if p["routine"]["local_cue"] is not None]
            fl = [p["routine"]["floor"] for p in use]
            rec = (st.mean(lc) - st.mean(fl)) / room if lc and room else None
            alt_rec = st.mean(lc) / room if lc and room else None
            # the rule's reading, pinned in the runbook before the run: the share of the room the local-cue prompt
            # recovers above the floor. The plain ratio of the local-cue margin to the room is reported beside it.
            F["local_cue"] = {"recovered_share_of_room": rec, "plain_ratio_to_room": alt_rec, "pass": rec is not None and rec < 0.5}
        # the per-family lens check (spec section 11)
        lf = lensfam.get(fam, [])
        if lf:
            names = lf[0]["names"]
            own, other = {}, {}
            for p in lf:
                for j, n in enumerate(names):
                    (own if n == p["value"] else other).setdefault(n, []).append(p["share_body"][j])
            counts = {n: (st.mean(own[n]) if own.get(n) else 0.0) - (st.mean(other[n]) if other.get(n) else 0.0) >= 0.10 for n in names}
            countable = [n for n in names if counts[n]]
            counted = [p for p in lf if counts.get(p["value"])]
            passing = [p for p in counted if p["share_body"][names.index(p["value"])] >= 0.25]
            F["lens_check"] = {"countable_names": countable, "counted_passages": len(counted), "passing": len(passing),
                               "own_minus_other": {n: (st.mean(own[n]) if own.get(n) else 0.0) - (st.mean(other[n]) if other.get(n) else 0.0) for n in names},
                               "pass": len(countable) >= 3 and len(passing) >= 0.5 * len(counted) and len(counted) > 0,
                               "unchecked": len(countable) < 3}
        # matching on clean margin (design section 6): drop pairs until the two cells' means agree within 10%
        m = sorted(gated, key=lambda p: p["further"]["clean"] - p["routine"]["clean"])
        dropped = 0
        while m:
            fm, rm = st.mean(p["further"]["clean"] for p in m), st.mean(p["routine"]["clean"] for p in m)
            if abs(fm - rm) <= 0.10 * max(abs(fm), abs(rm)):
                break
            m.pop(-1 if fm > rm else 0)
            dropped += 1
        F["matching"] = {"gated": len(gated), "dropped": dropped, "pass": len(gated) > 0 and dropped <= len(gated) / 3}
        F["clean_margin_gap_further_minus_routine"] = st.mean(p["further"]["clean"] - p["routine"]["clean"] for p in use)
        # amendment 18's report lines
        F["first_token_share_of_clean_margin"] = {tn: (st.mean(p[tn]["clean_first_token"] for p in use) / st.mean(p[tn]["clean"] for p in use)
                                                      if st.mean(p[tn]["clean"] for p in use) else None) for tn in ("routine", "further", "naming")}
        F["tokens_right_vs_wrong"] = {tn: (st.mean(p[tn]["tokens_right"] for p in pairs), st.mean(p[tn]["tokens_wrong"] for p in pairs))
                                      for tn in ("routine", "further", "naming")}
        # by property value
        byv = {}
        for p in pairs:
            byv.setdefault(str(p["property"]), []).append(p)
        F["by_value"] = {v: {"n": len(ps), "gate_passing": sum(1 for p in ps if p in gated),
                             "routine_clean": st.mean(p["routine"]["clean"] for p in ps),
                             "further_clean": st.mean(p["further"]["clean"] for p in ps),
                             "routine_room": st.mean(p["routine"]["clean"] - p["routine"]["floor"] for p in ps)} for v, ps in byv.items()}
        if fam == "family2":
            fits = [p["fits"] for p in pairs if "fits" in p]
            F["fits_reported"] = {"n": len(fits), "clean_mean": st.mean(f["clean"] for f in fits) if fits else None,
                                  "removal_mean": st.mean(f["removal"] for f in fits) if fits else None}
        F["stays"] = all([F["gate"]["pass"],
                          all(v.get("pass") for v in F["room_rule"].values()),
                          F.get("local_cue", {"pass": True})["pass"],
                          F.get("lens_check", {"pass": False})["pass"],
                          F["matching"]["pass"]])
        F["pairs"] = pairs
        fams[fam] = F
    R["families"] = fams
    anom = byfam.get("family1-anomaly", [])
    if anom:
        R["anomaly_reported"] = {"n": len(anom), "clean_mean": st.mean(margin(a["twins"]["anomaly"]["clean"], a["twins"]["anomaly"]["right"]) for a in anom),
                                 "removal_mean": st.mean(margin(a["twins"]["anomaly"]["removal"], a["twins"]["anomaly"]["right"]) for a in anom)}
    return R


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    a = ap.parse_args()
    res = {}
    for name in ("qwen", "gemma"):
        folder = os.path.join(a.out, name)
        if os.path.isdir(folder):
            res[name] = analyse_model(load_model(folder), name)
    # a family that leaves on one model leaves on both (design section 6)
    stays = {f: all(res[m]["families"].get(f, {}).get("stays", False) for m in res) for f in FAMILIES}
    remaining = [f for f in FAMILIES if stays[f]]
    stops = {
        "reach_check_failed": [m for m in res if not res[m].get("reach", {}).get("pass", False)],
        "lens_quality_failed": [m for m in res if not res[m].get("lens_quality", {}).get("pass", False)],
        "control_failed_on_both": all(res[m].get("control", {}).get("fails", True) for m in res) and len(res) == 2,
        "fewer_than_three_families": len(remaining) < 3,
        "over_the_ceiling (not testable)": [m for m in res if not res[m].get("ceiling", {}).get("pass", False)],
        "identity_failed": [m for m in res if not res[m].get("identity_pass", False)],
    }
    # design section 9, step 2's stops; and section 4: a model over the ceiling is not testable and the design returns
    # to John; a failed identity check means the hooks are wrong, so nothing measured can be read
    returns_to_john = bool(stops["reach_check_failed"] or stops["lens_quality_failed"] or stops["control_failed_on_both"]
                           or stops["fewer_than_three_families"] or stops["over_the_ceiling (not testable)"]
                           or stops["identity_failed"])
    out = {"models": res, "families_remaining": remaining, "stops": stops, "returns_to_john": returns_to_john}
    json.dump(out, open(os.path.join(a.out, "analysis.json"), "w"), indent=1, default=str)
    for m, R in res.items():
        print(f"== {m}: identity {R.get('identity_pass')}, lens quality {R.get('lens_quality', {}).get('pass')}, "
              f"ceiling {R.get('ceiling', {}).get('pass')}, reach {R.get('reach', {}).get('pass')} (m {R.get('reach', {}).get('m')}), "
              f"control fails {R.get('control', {}).get('fails')}")
        for f, F in R["families"].items():
            print(f"   {f}: gate {F['gate']['passing']}/{F['gate']['pairs']}, room {[v.get('pass') for v in F['room_rule'].values()]}, "
                  f"local cue {F.get('local_cue', {}).get('pass')}, lens {F.get('lens_check', {}).get('pass')}, "
                  f"matching dropped {F['matching']['dropped']}, stays {F['stays']}")
    print("families remaining:", remaining)
    print("stops:", json.dumps(stops))
    print("returns to John:", returns_to_john)


if __name__ == "__main__":
    main()

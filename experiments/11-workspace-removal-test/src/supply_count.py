"""The supply count (item authoring spec, sections 1 step 3, and 4, "Supply"; RT-571, RT-582).

Before any item is generated, count how many passages each language family can yield in each slice, filter by
filter and language by language. If a family falls short, apply section 4's two relaxation steps in order and
count again. Families 2 (line length) and 3 (code) are counted by src/fam2.py and the generator.

Writes data/supply/supply-count-families-1-4.json and prints a summary. Nothing written holds FLORES+ text:
only article keys, counts and reasons (section 17).

Run: ../../.venv/bin/python -I src/supply_count.py          (from this experiment's folder, or any folder)
"""
import collections, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wrt, fam14

# The order seed for sharing out articles. Section 1 names the generation seeds: 1 for the reserve slice
# (step 0's sample) and 2 for half A. Half B's seed is written in the registration and is not known yet, so
# the count uses 3 for it; the count, not the exact passages, is what this script reports.
ORDER_SEED = {"reserve": 1, "A": 2, "B": 3}
# What each slice must supply per family: step 0 asks for 40 passages per family (section 10); the design asks
# for at least 60 passages per family in the battery (design section 5, "Item counts"). The count reports
# against 60 in each half, the stricter reading; the sample-size simulation sets the real number later.
NEED = {"reserve": 40, "A": 60, "B": 60}
# A what-if, not a rule of the spec: no Zipf cap at all, matching at 1.5 and at 2.0. Run with --what-if. It
# shows how many passages the other filters (the no-copy rule above all) would leave, for John's ruling when a
# family is still short after section 4's two relaxation steps.
WHAT_IF = [("what-if: no Zipf cap, matching 1.5", 99.0, 1.5), ("what-if: no Zipf cap, matching 2.0", 99.0, 2.0)]
RELAX = [("base", 5.5, 1.5), ("relaxation 1: Zipf cap 6.0", 6.0, 1.5), ("relaxation 2: matching 2.0", 6.0, 2.0)]
RULED = [("ruled 2026-12-11: no Zipf cap, matching 2.0", 99.0, 2.0)]


def count(fam_name, flores, zipf_cap, match):
    F = fam14.Family(fam_name, flores, zipf_cap, match)
    arts = F.articles()
    slices = wrt.cut(arts, seed=0)
    out = {"articles": len(arts), "slices": {}}
    for sl, keys in slices.items():
        passing = {}
        reasons = {L: collections.Counter() for L in F.names}
        for art in keys:
            passing[art] = []
            for li, L in enumerate(F.names):
                r = F.try_passage(art, li, rng_seed=ORDER_SEED[sl])
                if r.get("ok"):
                    passing[art].append(li)
                    reasons[L]["passes"] += 1
                else:
                    reasons[L][fam14.FILTERS[r["stage"]] + ": " + r["why"] if r["stage"] >= 0 else r["why"]] += 1
        got, share = fam14.share_out(passing, ORDER_SEED[sl])
        out["slices"][sl] = {
            "articles": len(keys),
            "usable_by_language": {L: reasons[L]["passes"] for L in F.names},
            "after_sharing_out": {F.names[li]: len(v) for li, v in got.items()},
            "equal_share": share,
            "family_total": 5 * share,
            "need": NEED[sl],
            "short": 5 * share < NEED[sl],
            "rejections_by_language": {L: dict(reasons[L].most_common()) for L in F.names},
        }
    return out


def main():
    t0 = time.time()
    flores = fam14.load_flores()
    report = {"date": time.strftime("%Y-%m-%d"), "flores_revision": open(os.path.join(wrt.CACHE, "flores-plus", "REVISION")).read().strip(),
              "rule": "item authoring spec 2.1 with amendments 17 and 18", "order_seeds": ORDER_SEED, "need": NEED, "families": {}}
    what_if = "--what-if" in sys.argv
    ruled = "--ruled" in sys.argv
    if what_if:
        report["rule"] = "WHAT-IF ONLY, outside the spec: " + report["rule"] + ", with no Zipf cap"
    for fam in ("family1", "family4"):
        report["families"][fam] = {}
        for label, zc, m in (RULED if ruled else WHAT_IF if what_if else RELAX):
            res = count(fam, flores, zc, m)
            report["families"][fam][label] = res
            short = [sl for sl, v in res["slices"].items() if v["short"]]
            print(f"{fam} {label}: " + ", ".join(f"{sl} {v['family_total']} (need {v['need']}; usable by language {list(v['usable_by_language'].values())})" for sl, v in res["slices"].items()), flush=True)
            if not short and not what_if and not ruled:
                break
    os.makedirs(os.path.join(wrt.DATA, "supply"), exist_ok=True)
    path = os.path.join(wrt.DATA, "supply", "supply-count-families-1-4" + ("-ruled-2026-12-11" if ruled else "-what-if-no-cap" if what_if else "") + ("-reserve-" + os.environ["WRT_WHATIF_RESERVE"] if os.environ.get("WRT_WHATIF_RESERVE") else "") + ".json")
    json.dump(report, open(path, "w"), ensure_ascii=False, indent=1)
    print("written", path, f"in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()

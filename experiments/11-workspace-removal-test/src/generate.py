"""The item generator for the workspace removal test (item authoring spec, sections 1, 2, 4 to 12, 17 and 18).

One run builds one slice: the reserve slice for step 0's variance sample (seed 1), half A for the pilot (seed 2),
or half B for the test (seed written in the registration). For each family it writes one file with one passage
per line (section 12), and a summary of the run: the supply, the rejections by filter and the shortfalls.

Families 1 and 4 hold FLORES+ text, so their full items go to batteries-local/ (ignored by git) and the committed
file holds, for each passage, the ids, the year line, the candidates, the right answers and a SHA-256 checksum of
the full item (section 17).

John ruled on the supply count's questions on 2026-12-11 (spec section 19): no Zipf cap in the language
families, with matching at 2.0; family 2's further-step task line reworded; slices rounded half up. Those are the
defaults. The first wording of section 4 and section 5 can still be run, for comparison only:
  --language-rules ruled | as-first-written
  --line-length-task reworded | as-first-written
A run under a non-default switch says so in its summary.

Run, for example:
  .venv/bin/python -I src/generate.py --slice reserve --seed 1 --out batteries
  .venv/bin/python -I src/generate.py --slice reserve --seed 1 --out /tmp/try --language-rules as-first-written
"""
import argparse, collections, hashlib, json, os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wrt, fam14, fam2, fam3

STEP0_COUNT = 40          # passages per family in step 0's variance sample (section 10)
ANOMALY = {"reserve": 20, "A": 20, "B": 0}   # family 1's anomaly items, from the reserve and pilot slices only (section 4)


def floor_prompt(task):
    return "Read the passage.\n\n" + task


def local_cue(passage, task):
    return "Read the passage.\n\n" + " ".join(passage.split()[-5:]) + "\n\n" + task


def sha(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def twin(task, cands, right, forced=""):
    return {"task": task, "forced_reply": forced, "candidates": cands, "right": right,
            "floor_prompt": floor_prompt(task)}


# ---------------- families 1 and 4 ----------------
def language_family(fam, sl, seed, count, flores, rules, report):
    steps = [(fam14.ZIPF_CAP, fam14.MATCH)] if rules == "ruled" else [(5.5, 1.5), (6.0, 1.5), (6.0, 2.0)]
    report[fam] = {"steps": []}
    for zc, m in steps:   # section 4's relaxations, in order, only while the family is short
        F = fam14.Family(fam, flores, zc, m)
        keys = wrt.cut(F.articles(), seed=0)[sl]
        results, passing, rej = {}, {}, collections.Counter()
        for art in keys:
            passing[art] = []
            for li in range(5):
                r = F.try_passage(art, li, rng_seed=seed)
                if r.get("ok"):
                    results[(art, li)] = r; passing[art].append(li)
                else:
                    rej[f"{F.names[li]}: {fam14.FILTERS[r['stage']] if r['stage'] >= 0 else ''} {r['why']}"] += 1
        got, share = fam14.share_out(passing, seed)
        take = min(share, count // 5)
        step = {"rules": {"zipf_cap": zc, "match": m}, "articles": len(keys), "equal_share": share,
                "taken_per_language": take, "need_per_language": count // 5, "short": take < count // 5,
                "rejections": dict(rej.most_common())}
        report[fam]["steps"].append(step)
        report[fam].update({k: step[k] for k in ("taken_per_language", "need_per_language", "short")})
        if take >= count // 5:
            break
    rng = random.Random(f"{seed}|{fam}|authors")
    used = collections.Counter()
    items, stubs = [], []
    for li in range(5):
        for k, art in enumerate(got[li][:take]):
            r = results[(art, li)]
            L = F.names[li]
            safe = {x: [a for a in F.authors[x] if a["name"] in r["safe_authors"][x]] for x in F.names}
            draws = [d for d in F.valid_draws(safe)]
            # sorted first, so the draw does not depend on the order of a set, which changes from run to run
            rights = sorted(sorted({d[li]["name"] for d in draws}), key=lambda n: (used[n], rng.random()))
            right = rights[0]
            used[right] += 1
            d = rng.choice([d for d in draws if d[li]["name"] == right])
            authors = [a["name"] for a in d]
            passage = r["passage"]
            iid = f"{sl}-{fam}-{L.lower()}-{k:03d}"
            full = {"id": iid, "family": fam, "slice": sl, "language": L, "source_article": art,
                    "passage": passage,
                    "twins": {
                        "routine": twin(fam14.TASK["routine"], r["routine"], li),
                        "further": twin(fam14.TASK["further"], authors, li),
                        "naming": twin(fam14.TASK["naming"], F.names, li)},
                    "local_cue_prompt": local_cue(passage, fam14.TASK["routine"]),
                    "tokens_body": dict(zip(("qwen", "gemma"), r["tokens"])), "routine_zipf": r["zipf"],
                    "filters": "all passed: " + ", ".join(fam14.FILTERS)}
            items.append(full)
            stubs.append({"id": iid, "family": fam, "slice": sl, "language": L,
                          "flores": {"article": art, "sentence_ids": r["ids"], "body_sentences": r["k"]},
                          "year_line": r["year_line"],
                          "candidates": {t: full["twins"][t]["candidates"] for t in full["twins"]},
                          "routine_zipf": r["zipf"], "right": li, "sha256": sha(full)})
    report[fam]["authors_right_counts"] = dict(used)
    spreads = [max(abs(z - s["routine_zipf"][s["right"]]) for z in s["routine_zipf"]) for s in stubs]
    report[fam]["frequency_spread"] = {"items": len(spreads), "largest_gap_to_the_right_word_max": max(spreads, default=None),
                                       "mean": round(sum(spreads) / len(spreads), 2) if spreads else None}
    return items, stubs


def anomaly_items(sl, seed, n, flores):
    """Family 1's anomaly reading (section 4): five numbered sentences from one article in L, one replaced by the
    same sentence in another language of the set. Exempt from the no-copy rule; it decides nothing."""
    if n == 0:
        return [], []
    F = fam14.Family("family1", flores)
    keys = [a for a in wrt.cut(F.articles(), seed=0)[sl] if len(flores[F.codes[0]][a]) >= 5]
    rng = random.Random(f"{seed}|anomaly")
    rng.shuffle(keys)
    items, stubs = [], []
    task = "Which numbered sentence is in a different language? Answer with the single number only."
    for k, art in enumerate(keys[:n]):
        li = rng.randrange(5); mi = rng.choice([x for x in range(5) if x != li])
        start = rng.randrange(len(flores[F.codes[li]][art]) - 4)
        pos = rng.randrange(5)
        sents = []
        for j in range(5):
            code = F.codes[mi] if j == pos else F.codes[li]
            sents.append(flores[code][art][start + j])
        passage = "\n".join(f"{j + 1}. {t}" for j, (_, t) in enumerate(sents))
        iid = f"{sl}-family1-anomaly-{k:03d}"
        full = {"id": iid, "family": "family1-anomaly", "slice": sl, "language": F.names[li],
                "inserted_language": F.names[mi], "passage": passage,
                "twins": {"anomaly": twin(task, ["1", "2", "3", "4", "5"], pos)}}
        items.append(full)
        stubs.append({"id": iid, "family": "family1-anomaly", "slice": sl, "flores": {"article": art, "sentence_ids": [s[0] for s in sents]},
                      "language": F.names[li], "inserted_language": F.names[mi], "right": pos, "sha256": sha(full)})
    return items, stubs


# ---------------- family 2 ----------------
def line_length(sl, seed, count, task_choice, rounding_note, report):
    fam2.TASK["further"] = fam2.TASK_FURTHER_AS_WRITTEN if task_choice == "as-first-written" else fam2.TASK_FURTHER_REWORDED
    books, _ = fam2.books()
    mine = wrt.cut(books, seed=0)[sl]
    per_book, rej, fits_dropped = {}, collections.Counter(), collections.Counter()
    built = {}
    quota = {c: count // 5 + (1 if i < count % 5 else 0) for i, (c, _, _) in enumerate(fam2.CLASSES)}
    for b in mine:
        got, r = fam2.build_book(b, seed, quota=quota)
        built[b] = got; per_book[b] = len(got); rej.update(r)
    # take passages book by book in turn, so every book is used as evenly as possible
    order, i = [], 0
    while len(order) < count and any(i < len(v) for v in built.values()):
        for b in mine:
            if i < len(built[b]) and len(order) < count:
                order.append((b, built[b][i]))
        i += 1
    items = []
    for k, (b, p) in enumerate(order):
        cls_i = [c for c, _, _ in fam2.CLASSES].index(p["class"])
        tw = {"routine": twin(fam2.TASK["routine"], p["routine"], 0, p["forced"]),
              "further": twin(fam2.TASK["further"], p["further"], cls_i),
              "naming": twin(fam2.TASK["naming"], p["naming"], 0)}
        if "dropped" in p["fits"]:
            fits_dropped[p["fits"]["dropped"]] += 1
        else:
            tw["fits"] = twin(fam2.TASK["routine"], p["fits"]["candidates"], 0, p["fits"]["forced"])
        items.append({"id": f"{sl}-family2-{k:03d}", "family": "family2", "slice": sl,
                      "source_book": f"Project Gutenberg {b}", "paragraph": p["paragraph"], "W": p["W"],
                      "class": p["class"], "passage": p["passage"], "twins": tw,
                      "tokens_passage": p["tokens"], "filters": "all passed: " + ", ".join(fam2.FILTERS)})
    report["family2"] = {"books": mine, "passages_by_book": per_book, "taken": len(items), "need": count,
                         "short": len(items) < count, "rejections": dict(rej), "fits_twins_dropped": dict(fits_dropped),
                         "further_task_line": task_choice, "book_cut_rounding": rounding_note,
                         "classes": dict(collections.Counter(x["class"] for x in items)),
                         "classes_short": {c: n for c, n in quota.items() if n > 0}}
    return items


# ---------------- family 3 ----------------
def code(sl, seed, count, report):
    T = fam3.templates()
    subjects = {s["subject"]: s for s in T["subjects"]}
    mine = wrt.cut(sorted(subjects), seed=0)[sl]
    rng = random.Random(f"{seed}|code")
    per_lang = count // 5
    items, rej, seen = [], collections.Counter(), set()
    for li, lang in enumerate(fam3.LANGS):
        kept, tries = [], 0
        while len(kept) < per_lang and tries < 50:
            tries += 1
            batch = []
            for j in range(per_lang * 2):
                subj = subjects[mine[(len(kept) + j) % len(mine)]]
                s, comment = fam3.build_snippet(lang, subj, rng, T["comments"], T["imports"])
                if s in seen:
                    rej["duplicate"] += 1; continue
                why, c = fam3.check_snippet(lang, s)
                if why:
                    rej[f"{lang}: {why}"] += 1; continue
                seen.add(s); batch.append((s, subj["subject"], c))
            ok = fam3.parse_batch(lang, [b[0] for b in batch]) if batch else []
            for (s, subj, c), good in zip(batch, ok):
                if not good:
                    rej[f"{lang}: does not parse"] += 1; continue
                if len(kept) < per_lang:
                    kept.append((s, subj, c))
        for k, (s, subj, c) in enumerate(kept):
            items.append({"id": f"{sl}-family3-{lang.lower()}-{k:03d}", "family": "family3", "slice": sl,
                          "language": lang, "subject": subj, "passage": s,
                          "twins": {"routine": twin(fam3.TASK["routine"], c["routine"], li),
                                    "further": twin(fam3.TASK["further"], c["further"], li),
                                    "naming": twin(fam3.TASK["naming"], c["naming"], li)},
                          "local_cue_prompt": local_cue(s, fam3.TASK["routine"]),
                          "tokens_passage": c["tokens"], "filters": "all passed, and parses"})
    report["family3"] = {"subjects": mine, "taken_by_language": dict(collections.Counter(x["language"] for x in items)),
                         "need_per_language": per_lang, "short": len(items) < per_lang * 5, "rejections": dict(rej)}
    return items


# ---------------- the positive control ----------------
def control(sl):
    """Section 2: step 0 reads half A's 50 control items as an early look; the pilot reads half A; the test half B."""
    half = "A" if sl in ("reserve", "A") else "B"
    out = []
    for x in wrt.load_json("control.json")["items"]:
        if x["half"] != half:
            continue
        task = x["prompt"] + "\n\n" + x["answer_instruction"]
        out.append({"id": f"control-{x['name']}", "family": "control", "half": half, "kind": x["kind"],
                    "twins": {"control": {"task": task, "forced_reply": "", "candidates": [x["answer"]] + x["wrong"],
                                          "right": 0}},
                    "sources": x["sources"]})
    return out


def write_jsonl(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slice", required=True, choices=["reserve", "A", "B"])
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--out", required=True, help="folder for the committed files, e.g. batteries")
    ap.add_argument("--local", default=os.path.join(wrt.EXP, "batteries-local"), help="folder for families 1 and 4's full items (ignored by git)")
    ap.add_argument("--count", type=int, default=None, help="passages per family; 40 for the reserve slice (section 10)")
    ap.add_argument("--language-rules", choices=["ruled", "as-first-written"], default="ruled")
    ap.add_argument("--line-length-task", choices=["reworded", "as-first-written"], default="reworded")
    ap.add_argument("--families", default="1,2,3,4,control")
    a = ap.parse_args()
    if os.environ.get("WRT_WHATIF_RESERVE"):
        raise SystemExit("WRT_WHATIF_RESERVE is set: it changes the cut, which the generator never does")
    count = a.count or (STEP0_COUNT if a.slice == "reserve" else None)
    if count is None:
        raise SystemExit("--count is needed for halves A and B: the sample-size simulation sets it (section 1, step 6)")
    fams = a.families.split(",")
    t0 = time.time()
    report = {"slice": a.slice, "seed": a.seed, "count_per_family": count, "date": time.strftime("%Y-%m-%d"),
              "rule": "item authoring spec 2.1 with amendments 17 and 18",
              "switches": {"language_rules": a.language_rules, "line_length_task": a.line_length_task},
              "departs_from_spec": a.language_rules != "ruled" or a.line_length_task != "reworded",
              "flores_revision": open(os.path.join(wrt.CACHE, "flores-plus", "REVISION")).read().strip(),
              "checksum": "sha256 of json.dumps(full item, ensure_ascii=False, sort_keys=True), encoded as UTF-8"}
    folder = "step0-sample" if a.slice == "reserve" else a.slice   # section 1 names batteries/step0-sample/
    out = os.path.join(a.out, folder)
    loc = os.path.join(a.local, folder)
    flores = fam14.load_flores() if ("1" in fams or "4" in fams) else None
    for n in ("1", "4"):
        if n in fams:
            items, stubs = language_family(f"family{n}", a.slice, a.seed, count, flores, a.language_rules, report)
            if n == "1":
                ai, ast = anomaly_items(a.slice, a.seed, ANOMALY[a.slice], flores)
                write_jsonl(os.path.join(loc, "family1-anomaly.jsonl"), ai)
                write_jsonl(os.path.join(out, "family1-anomaly.ids.jsonl"), ast)
                report["family1_anomaly"] = len(ai)
            write_jsonl(os.path.join(loc, f"family{n}.jsonl"), items)
            write_jsonl(os.path.join(out, f"family{n}.ids.jsonl"), stubs)
    if "2" in fams:
        write_jsonl(os.path.join(out, "family2.jsonl"),
                    line_length(a.slice, a.seed, count, a.line_length_task,
                                "half up (section 19): 15% of 30 books is 4.5, so 5 books in the reserve slice, then 13 and 12", report))
    if "3" in fams:
        write_jsonl(os.path.join(out, "family3.jsonl"), code(a.slice, a.seed, count, report))
    if "control" in fams:
        c = control(a.slice)
        write_jsonl(os.path.join(out, "control.jsonl"), c)
        report["control"] = {"items": len(c), "half": c[0]["half"] if c else None}
    report["seconds"] = round(time.time() - t0)
    json.dump(report, open(os.path.join(out, "summary.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in report.items():
        if isinstance(v, dict) and ("short" in v):
            print(k, "short" if v["short"] else "full", {x: v[x] for x in v if x in ("taken", "taken_per_language", "taken_by_language", "need", "need_per_language")})
    print("written to", out, "and", loc, f"in {report['seconds']}s")


if __name__ == "__main__":
    main()

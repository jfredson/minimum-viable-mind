"""Checks on a generated slice, run apart from the generator (item authoring spec, sections 6, 8, 12 and 17).

For one slice folder (committed files) and its batteries-local folder (families 1 and 4's full items):
1. no FLORES+ text in any committed file (every sentence's first 40 characters are searched for);
2. every full item's SHA-256 matches its committed stub (section 17), and every stub has its full item;
3. every twin has five candidates and a right answer among them; the deciding twins' first tokens differ under
   both tokenisers (family 2's routine and fits twins in their context, after the forced reply);
4. every floor prompt is "Read the passage.", a blank line, then the task line (section 6);
5. the local-cue prompt is the passage's last five whitespace-separated pieces in families 1, 3 and 4, and
   absent in family 2;
6. the no-copy rule (section 8) holds for every candidate of every deciding twin, checked against that twin's own
   prompt (opening line, passage, task line and any forced reply); the anomaly items and the line break are exempt;
7. the reply-boundary check (RT-584) holds for every candidate.
It prints a line per check and exits with status 1 if any check fails.

Run: .venv/bin/python -I src/check_battery.py batteries/step0-sample batteries-local/step0-sample
"""
import glob, hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wrt, fam14

DECIDING = ("routine", "further", "naming")


def load(path):
    return [json.loads(l) for l in open(path)] if os.path.exists(path) else []


def sha(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def main():
    out, loc = sys.argv[1], sys.argv[2]
    fails = []

    def check(ok, what):
        if not ok:
            fails.append(what)
        return ok

    # 1. no FLORES+ text in committed files
    flores = fam14.load_flores()
    frags = {t[:40] for arts in flores.values() for ss in arts.values() for _, t in ss if len(t) >= 40}
    committed = sorted(glob.glob(os.path.join(out, "*")))
    hits = [(f, fr) for f in committed for fr in frags if fr in open(f, encoding="utf-8").read()]
    check(not hits, f"FLORES+ text in committed files: {len(hits)}")
    print(f"1. FLORES+ text: {len(committed)} committed files, {len(frags)} sentence openings, {len(hits)} found")

    # 2. checksums
    pairs = [("family1.ids.jsonl", "family1.jsonl"), ("family4.ids.jsonl", "family4.jsonl"),
             ("family1-anomaly.ids.jsonl", "family1-anomaly.jsonl")]
    n_sum = 0
    for stub_f, full_f in pairs:
        stubs = {s["id"]: s for s in load(os.path.join(out, stub_f))}
        fulls = {x["id"]: x for x in load(os.path.join(loc, full_f))}
        check(set(stubs) == set(fulls), f"{stub_f}: stubs and full items differ in ids")
        for i, x in fulls.items():
            n_sum += 1
            check(stubs.get(i, {}).get("sha256") == sha(x), f"{i}: checksum does not match")
    print(f"2. checksums: {n_sum} full items checked against their stubs")

    items = []
    for f in ("family1.jsonl", "family4.jsonl", "family1-anomaly.jsonl"):
        items += load(os.path.join(loc, f))
    for f in ("family2.jsonl", "family3.jsonl", "control.jsonl"):
        items += load(os.path.join(out, f))
    n_tw = n_cand = 0
    for x in items:
        fam = x["family"]
        for tname, tw in x["twins"].items():
            n_tw += 1
            c = tw["candidates"]
            check(len(c) == 5 and 0 <= tw["right"] < 5 and len(set(c)) == 5, f"{x['id']} {tname}: candidates or right answer")
            n_cand += len(c)
            forced = tw.get("forced_reply", "")
            # 3. distinct first tokens
            if fam != "family1-anomaly":
                if forced:
                    check(wrt.distinct_first_tokens_in_context(forced, c), f"{x['id']} {tname}: first tokens not distinct")
                else:
                    check(wrt.distinct_first_tokens(c)[0], f"{x['id']} {tname}: first tokens not distinct")
            # 4. floor prompt
            if "floor_prompt" in tw:
                check(tw["floor_prompt"] == "Read the passage.\n\n" + tw["task"], f"{x['id']} {tname}: floor prompt")
            # 6. no-copy and 7. reply boundary
            if fam == "control":
                user = tw["task"]
            else:
                user = "Read the passage.\n\n" + x["passage"] + "\n\n" + tw["task"]
            if fam != "family1-anomaly":
                P = wrt.Prompt(user + ("\n" + forced if forced else ""))
                for cand in c:
                    if cand == "\n":
                        continue
                    why = wrt.no_copy_fail(P, cand, context=forced) if forced else wrt.no_copy_fail(P, cand)
                    check(why is None, f"{x['id']} {tname}: '{cand.strip()}' fails the no-copy rule ({why})")
            for cand in c:
                check(wrt.reply_boundary_ok(user, cand, forced), f"{x['id']} {tname}: reply boundary for '{cand.strip()}'")
        # 5. local-cue prompt
        if fam in ("family1", "family3", "family4"):
            want = "Read the passage.\n\n" + " ".join(x["passage"].split()[-5:]) + "\n\n" + x["twins"]["routine"]["task"]
            check(x.get("local_cue_prompt") == want, f"{x['id']}: local-cue prompt")
        if fam == "family2":
            check("local_cue_prompt" not in x, f"{x['id']}: family 2 has a local-cue prompt")
    print(f"3-7. {len(items)} items, {n_tw} twins, {n_cand} candidates: first tokens, floor and local-cue prompts, "
          f"no-copy rule, reply boundary")
    if fails:
        print(f"FAILED: {len(fails)} problems; the first ten:")
        for f in fails[:10]:
            print("  ", f)
        sys.exit(1)
    print("All checks passed.")


if __name__ == "__main__":
    main()

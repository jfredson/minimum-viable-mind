#!/usr/bin/env python3
"""A blind second screen of a theory's per-prediction search results (Gemini).

Written 2026-12-10 for the verify entry v-dam-prediction-search-2026-11-21, under John's go of
that day ("Yes, up to $2"). For each search run of 2026-11-21 for the named predictions, the second
reader gets the method's own screening rule (step 2 of data/tracker/searches-2026-11-21.toml, fixed
before any search ran), the prediction with its test wording, and the results in order (up to the
first 40, as screened). It never gets the first screener's calls, reasons or chosen studies.

It answers, for every result, whether the result qualifies, with a reason code:
  A = no new data (review, theory, model, protocol, comment, or a case description that measures
      nothing the test names); B = new data, but it measures something other than what the test
      names; C = a different subject altogether; Q = qualifies.

Spend is tracked as in tracker_second_reader.py (its prices, key handling and ceiling check). Any
error stops the run; nothing is retried. Answers go to data/tracker/second-screen/<prediction>.json;
a prediction already answered is skipped, so the run can resume.

Usage:
    python3 scripts/tracker_second_screen.py --dry-run dam-feeling-required dam-subcortical ...
    python3 scripts/tracker_second_screen.py --ceiling 1.5 dam-feeling-required ...
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tracker_second_reader import PRICE_IN, PRICE_OUT, URL, MODEL, key, cost_of  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "tracker"
RUNS = DATA / "search-runs-2026-11-21"
OUT = DATA / "second-screen"
SCREENED = 40

RULE = (
    "Screening, per query, in order, up to the first 40 results. A result QUALIFIES when its "
    "title or abstract shows that it (a) reports new data, or a reanalysis, from people, animals, "
    "tissue, a physical system or an artificial agent; and (b) measures what the prediction's own "
    "test wording (test_for / test_against) names, so that its result could count for or against it. "
    "Reviews, theory papers, models and simulations with no new data, comments, protocols and "
    "preprints of a paper already listed do not qualify. Whether a paper names the theory does not "
    "matter."
)

INSTRUCTIONS = (
    "You are an independent second screener for a public record that scores theories of "
    "consciousness. Another reader has screened the same list; you do not see that reader's calls. "
    "Apply the screening rule below, written and fixed before the search was run, to every result in "
    "the list, judging from the title and abstract only. For each result give a code: Q if it "
    "qualifies; A if it reports no new data (a review, theory paper, model or simulation, protocol, "
    "comment, guideline, or a case description that measures nothing the test names); B if it "
    "reports new data but measures something other than what the prediction's test wording names; "
    "C if the search words matched a different subject altogether. Give one plain sentence of reason "
    "for each, and say 'borderline' in the reason when you think a fair reader could call it the "
    "other way. Answer in JSON only: {\"rows\": [{\"rank\": n, \"id\": \"...\", \"code\": "
    "\"Q\"|\"A\"|\"B\"|\"C\", \"why\": \"...\"}, ...]} with one row per result, in the order given."
)


def prompt_for(pred, run):
    rows = []
    for r in run["results"][:SCREENED]:
        rows.append({
            "rank": r["rank"], "id": r["id"], "first_publication_date": r.get("first_publication_date"),
            "title": r.get("title"), "journal": r.get("journal"), "publication_types": r.get("pub_types"),
            "abstract": r.get("abstract") or "",
        })
    material = {
        "screening_rule": RULE,
        "prediction": {"id": pred["id"], "statement": pred["statement"],
                       "test_for": pred["test_for"], "test_against": pred["test_against"]},
        "results_in_order": rows,
    }
    return INSTRUCTIONS + "\n\nThe material:\n" + json.dumps(material, indent=2, ensure_ascii=False), len(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("predictions", nargs="+")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--ceiling", type=float, default=1.5)
    ap.add_argument("--max-out", type=int, default=16000)
    a = ap.parse_args()
    preds = {p["id"]: p for p in tomllib.load(open(DATA / "predictions.toml", "rb"))["prediction"]}
    OUT.mkdir(exist_ok=True)
    spent = sum(json.loads(f.read_text()).get("cost_usd", 0) for f in OUT.glob("*.json"))
    k = None if a.dry_run else key()
    for pid in a.predictions:
        dest = OUT / f"{pid}.json"
        if dest.exists():
            print(f"skip {pid}: answered")
            continue
        run = json.loads((RUNS / f"{pid}.json").read_text())
        text, n = prompt_for(preds[pid], run)
        worst = len(text) / 3 / 1e6 * PRICE_IN + a.max_out / 1e6 * PRICE_OUT
        if a.dry_run:
            print(f"would send {pid}: {n} results, {len(text)} characters, worst case ${worst:.4f}")
            continue
        if spent + worst > a.ceiling:
            print(f"STOP before {pid}: spent ${spent:.4f} + worst ${worst:.4f} > ceiling ${a.ceiling}")
            break
        body = json.dumps({"contents": [{"role": "user", "parts": [{"text": text}]}],
                           "generationConfig": {"maxOutputTokens": a.max_out, "responseMimeType": "application/json"}}).encode()
        req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json", "x-goog-api-key": k})
        t0 = time.time()
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                resp = json.loads(r.read())
        except Exception as e:  # network, timeout, HTTP error: stop, no retry
            print(f"ERROR on {pid}: {str(e).replace(k, '[key]')}")
            break
        cand = (resp.get("candidates") or [{}])[0]
        answer = "".join(part.get("text", "") for part in cand.get("content", {}).get("parts", []) if not part.get("thought"))
        usage = resp.get("usageMetadata", {})
        cost, inp, out = cost_of(usage)
        spent += cost
        dest.write_text(json.dumps({
            "prediction": pid, "model_requested": MODEL, "model_version": resp.get("modelVersion"),
            "response_id": resp.get("responseId"), "finish_reason": cand.get("finishReason"),
            "rows_sent": n, "answer_text": answer, "usage": usage, "cost_usd": round(cost, 6),
            "seconds": round(time.time() - t0, 1), "called_on": time.strftime("%Y-%m-%d"),
        }, indent=2, ensure_ascii=False))
        print(f"{pid}: {resp.get('modelVersion')} {cand.get('finishReason')} in {inp} out {out} ${cost:.4f}; total ${spent:.4f}")
    print(f"done; second-screen spend so far ${spent:.4f}")


if __name__ == "__main__":
    main()

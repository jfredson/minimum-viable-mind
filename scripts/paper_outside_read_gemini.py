#!/usr/bin/env python3
"""The paper's mock peer review, outside read (readiness checklist step 2), one call to Gemini.

Written 2026-12-20. Sends one packet to Gemini by API under the outside-review protocol
(docs/outside-review-protocol.md, tier 2): one message, no system prompt, no tools, no web
access. The packet is the protocol's fixed four-part brief with a referee framing, the known-
issues list, the three inside referee reports of the same day, and the paper's reading copy.
The answer is filed word for word with its token counts and cost.

- Go: John, 2026-12-20, ceiling $10 (relayed by the session that started this one).
- Model: gemini-4-carbon, the one the project's other Gemini reads use.
- Price: $4 per million input tokens and $20 per million output tokens including thinking,
  Google's price from 2026-12-01 as recorded in scripts/tracker_second_reader.py.
- One call, no retry. The worst case is checked against the ceiling before the call.
- The key is read from ~/.config/sentient-horizons/gemini-credentials.env (GEMINI_API_KEY)
  and never printed or written.

Usage:
    python3 scripts/paper_outside_read_gemini.py          # dry run: size and worst case, no call
    python3 scripts/paper_outside_read_gemini.py --go     # the call
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "docs" / "reviews" / "2026-12-20-mock-peer-review"
PAPER = ROOT / "drafts" / "paper-read-2026-12-11" / "paper-reading-copy-2026-12-11.md"
PARTS = [
    ("KNOWN ISSUES (the project already knows these; do not spend effort rediscovering them)", DIR / "known-issues.md"),
    ("INSIDE REFEREE REPORT 1: METHOD", DIR / "referee-1-method.md"),
    ("INSIDE REFEREE REPORT 2: STATISTICS", DIR / "referee-2-statistics.md"),
    ("INSIDE REFEREE REPORT 3: WHETHER THE CLAIMS OVERREACH", DIR / "referee-3-claims.md"),
    ("THE PAPER (reading copy of draft version 0.3)", PAPER),
]
OUT = DIR / "outside-read-gemini.json"
OUT_MD = DIR / "outside-read-gemini.md"
ENV = Path.home() / ".config" / "sentient-horizons" / "gemini-credentials.env"
MODEL = "gemini-4-carbon"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
PRICE_IN, PRICE_OUT = 4.0, 20.0
CEILING = 10.0
MAX_OUT = 32768

BRIEF = """You are an outside referee for a research paper that its authors are preparing for a first venue (an arXiv preprint or a machine-learning workshop, before any journal). Write a referee report in the style of a Nature referee.

Three inside referees have already reported, and their reports are included below, along with a list of problems the authors already know about. Do not repeat their points; go looking elsewhere. Where you disagree with an inside referee, say so and why. You see documents only, not the code or data, so every finding of yours is reasoning a reader can dispute.

Answer in four parts, in this order. Begin each part with a table of findings, each marked fatal, serious, or worth noting.

1. Feasibility. For every quantity the paper measures or sets a threshold on: could it be measured at all with the stated instrument, and could the control or comparison condition actually reach the stated threshold? Say whether the paper points to a record that shows so. A claim that something was "verified" or "measured" with no record behind it is a fatal finding on its own.
2. Satisfied by the wrong thing. Every way a result, its baselines, or its threshold could have come out as reported in a model with none of the structure the paper claims to detect.
3. No verdict. Every way an experiment in the paper could have failed, or did fail, to return any verdict, and whether the paper reports that honestly.
4. Over-reading. What the paper will be read as claiming beyond what it measures: by researchers, by the public, and by people assessing whether AI systems are conscious.

Then write:
- A list of major points, numbered G1, G2, ..., each with the passage it concerns and what would fix it.
- A one-paragraph kill case: the strongest argument that this paper should not go out in any form, whether or not you believe it.
- A last line with exactly one word of recommendation, accept, revise or reject, and a sentence why.

Plain language throughout: a reader outside the field should be able to follow you. Do not soften findings to be polite; a paper with nothing serious wrong is a possible finding, but you must earn it."""


def packet() -> str:
    chunks = [BRIEF]
    for title, path in PARTS:
        chunks.append(f"\n\n===== {title} =====\n\n{path.read_text()}")
    return "".join(chunks)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--go", action="store_true")
    a = ap.parse_args(argv)
    text = packet()
    tin = len(text) // 3  # generous: about 4 characters a token in English, counted as 3
    worst = tin / 1e6 * PRICE_IN + MAX_OUT / 1e6 * PRICE_OUT
    print(f"packet: {len(text)} characters, about {tin} input tokens at most; "
          f"worst case ${worst:.4f} against a ${CEILING:.2f} ceiling")
    if worst > CEILING:
        print("STOP: the worst case is past the ceiling")
        return 2
    if not a.go:
        print("dry run: no call made")
        return 0
    k = next((l.split("=", 1)[1].strip().strip('"').strip("'") for l in ENV.read_text().splitlines()
              if l.startswith("GEMINI_API_KEY=")), None)
    if not k:
        raise SystemExit("GEMINI_API_KEY not found")
    body = {"contents": [{"role": "user", "parts": [{"text": text}]}],
            "generationConfig": {"maxOutputTokens": MAX_OUT}}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": k})
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            resp = json.loads(r.read())
    except urllib.error.HTTPError as e:
        print(f"ERROR: HTTP {e.code}\n{e.read().decode(errors='replace').replace(k, '[REDACTED]')}")
        return 1
    u = resp.get("usageMetadata", {})
    inp = u.get("promptTokenCount", 0)
    out = u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0)
    cost = inp / 1e6 * PRICE_IN + out / 1e6 * PRICE_OUT
    cand = (resp.get("candidates") or [{}])[0]
    answer = "".join(p.get("text", "") for p in cand.get("content", {}).get("parts", []) if not p.get("thought"))
    record = {"model_requested": MODEL, "model_version": resp.get("modelVersion"), "date": "2026-12-20",
              "mode": "API, one message, no system prompt, no tools, no web access",
              "finish_reason": cand.get("finishReason"), "packet_files": [str(p.relative_to(ROOT)) for _, p in PARTS],
              "brief": BRIEF, "answer": answer, "input_tokens": inp, "output_tokens_including_thinking": out,
              "price_per_million_in_out_usd": [PRICE_IN, PRICE_OUT], "cost_usd": round(cost, 6)}
    OUT.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    OUT_MD.write_text(
        "# Outside read of the paper: Gemini, word for word (2026-12-20)\n\n"
        f"*Model requested {MODEL}; version returned {resp.get('modelVersion')}; date 2026-12-20; "
        "sent by API as one message with no system prompt, no tools and no web access, by "
        "`scripts/paper_outside_read_gemini.py`. Input "
        f"{inp} tokens, output {out} tokens including thinking, about ${cost:.4f} at ${PRICE_IN:.0f} and "
        f"${PRICE_OUT:.0f} per million. Finish reason {cand.get('finishReason')}. The brief and the packet's "
        "file list are in `outside-read-gemini.json`. The answer below is filed unedited.*\n\n---\n\n" + answer + "\n")
    print(f"saved {OUT.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}; cost ${cost:.4f}; finish {cand.get('finishReason')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

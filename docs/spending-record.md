# The spending record: every dollar spent, every vendor, with the go it was spent under

*Started 2026-10-18 on John's ruling of that day
(`docs/rulings/2026-10-18-spending-ruling.md`): every new spend needs its own
go, and every dollar actually spent is tracked here, all vendors together.
This is a record, not a budget. The detailed sources stay where they are:
the compute ledger for rented machines
(`experiments/06-mvm-0a-constructed-self-index/compute-ledger.md`), and the
TimeAssembler worklog's before and after rows for API runs. A figure here
cites its source.*

*Completed 2026-10-25 (roadmap task "Complete docs/spending-record.md",
`df06b472`) by a working session that ran nothing and spent nothing: every
figure below comes from a committed file, the worklog, or arithmetic on
token counts the providers returned. A dollar that could not be traced to a
source is listed under "Untraced" and is not in the total. Where a figure is
an estimate rather than a bill, the row says so.*

*Brought up to date 2026-12-11 by a working session that ran nothing paid and
spent nothing. It added every spend from 2026-10-25 to 2026-12-11: the rented
machines of the loop removal test (2026-11-21 to 2026-11-24), the storage
charge on days with no machine, and every call to Gemini as the theories
tracker's second reader (2026-11-20 to 2026-12-10). The rented-machine figure
comes from RunPod's balance, read with `runpodctl me` at 12:43 Pacific on
2026-12-11 ($45.22); the Gemini figures come from the token counts Google
returned with each answer, kept in the answer files. Six Gemini rows that had
been filed by mistake in the rented-machine table were moved to the Google
table, unchanged in substance.*

## The total

**About $447 to $466 spent across every vendor, from the first rented
machine on 2026-07-12 to 2026-12-11**, plus the untraced amounts listed
below, which are not in it. Recorded since 2026-12-11 and not yet in this
total: about $0.28 on Google for the paper's outside read of 2026-12-20 (see
"Spends since 2026-10-18").

| Part | Figure | How firm |
|---|---|---|
| Rented machines (RunPod), 2026-07-12 to 2026-12-11 | $324.78 | Measured: money put into the account ($370.00) less the balance read on 2026-12-11 ($45.22); the part to 2026-09-16 checked against RunPod's own billing exports (see "How the rented-machine figure was checked") |
| Google, the Stage 3 grid's Gemini arm, 2026-08-02 | $49.77 | Billed: Google Cloud's August bill |
| Anthropic, the Stage 3 grid's Claude arm, 2026-08-02 | at least $40.56 | Billed in part: two of the three automatic top-ups the run set off; the third is untraced |
| API calls from 2026-10-07 to 2026-10-19 (the poll, Gate A tier 2, the battery rehearsal, the far-end repair) | about $24.72 to $44.32 | Estimated from token counts or the runner's records; the true bills are on the vendors' consoles |
| Google, the theories tracker's second reader, 2026-11-20 to 2026-12-10 (205 answered calls, and 6 more that returned no answer: 5 that used up their output allowance and 1 that timed out) | $6.93 | Worked out from the token counts Google returned with every call, at Google's published price for the day; the true bill is on Google's console |
| **Total traced** | **about $446.76 to $466.36** | the range comes only from the estimates in the fourth line |

Of that, about $415.11 is billed or measured (the rented machines, the
Gemini arm and the two Anthropic top-ups), $6.93 is worked out from the
vendor's own token counts, and the rest is estimated. The low end of the
range assumes Gemini billed no thinking in the battery rehearsal; the high
end assumes the most it could have.

Until 2026-12-11 the record's total stopped at 2026-10-24 (about $419 to
$439). What it adds since then: $20.40 on RunPod (the balance fell from
$65.62 to $45.22: five loop-removal-test machines, about $8.91, and about
$11.49 of storage on days with no machine) and $6.93 on Google.

**Out of pocket and from credits.** Only the battery rehearsal's second
start and the far-end repair are recorded as paying their Anthropic calls
from John's Max-plan credits: a share of the rehearsal's Anthropic total of
about $13.06, and a share of the repair's $1.12. The rehearsal's first start
went through the older key in the default workspace, before the project's
own workspace existed (see "Which key and which pocket" below), so its
Anthropic calls are not recorded as paid from credits. Everything else
in the total is not recorded as paid from credits; the poll's Anthropic call, for one, drew on the same organisation balance the credits now cover.

**Since 2026-12-11, not yet folded into the total above.** RunPod's balance
fell from $45.22 (2026-12-11) to $36.46 (2026-12-20, after the workspace
removal test's rerun), $8.76 in all: the two workspace removal test runs
($3.30 on 2026-12-13 and $2.72 on 2026-12-20) and about $2.74 of storage on
days with no machine. Added 2026-12-20 by the session that ran the rerun.

## Every line, by vendor

### Rented machines (RunPod)

| Dates | What | The go | Spent | Source |
|---|---|---|---|---|
| 2026-07-12 to 2026-08-06 | Before the ledger opened: the removal test (experiment 1) and other early rented work | Before goes were recorded per run; John's own work and approvals. No go is on record for any of it | $42.85 | RunPod billing exports, quoted in `docs/w37-spend-review-2026-09-16.md`, section 6 ("of which before the ledger opened") |
| 2026-08-07 to 2026-09-16 | The ledger's rows from the first pilot to the A3 self-delete test, including the lost pilot of a model with 30 million adjustable numbers ($97.04) and its re-run (about $18.90), plus storage on days with no machine | Each machine row's go is in the compute ledger: the registered caps of 2026-08-07 ($200) and 2026-08-16 ($400, Amendment A2), and John's go per launch, except about $17.82 of the lost pilot, spent after its safety cut-off failed, which no go covered. The storage had no go when it was charged; John approved the volume afterwards, on 2026-12-11 (see the rows below) | $215.33 (machines $194.03, storage $21.31) | the same section 6, "of which ledger era"; the compute ledger's rows |
| 2026-09-17 | Amendment A3's second and third training runs (different random starts), launched together | "Go" (John, quoted in the ledger row) | $20.10, from measured machine lifetimes | compute ledger, row of 2026-09-17 |
| 2026-09-19 | The control-learnability pilot (unregistered) | "Go. Launch the control-learnability pilot as staged…" (John, quoted in the ledger row) | about $9.90 | compute ledger, row of 2026-09-19 and its correction of 2026-09-21 |
| 2026-09-20 | Recovery of that pilot's final checkpoint | "Go, recover the checkpoint, and kill the watchdog." (John) | $0.07 | compute ledger, row of 2026-09-20 |
| 2026-09-20 | The two follow-up reading runs, refused by the instrument's own check and deleted | "Go" (John, quoted in the ledger rows) | $1.90, measured from the balance | compute ledger, the two rows of 2026-09-20 |
| 2026-09-21 and 2026-09-25 | Three attempts at the small rented rehearsal slice | The rehearsal line of the first release, each row quoting John's go | about $0.57 ($0.02, $0.50 and $0.05) | compute ledger, the rows of 2026-09-21 and 2026-09-25 |
| 2026-10-04 | Four development runs of the successor experiment, on models of 10 million adjustable numbers | John's go for the development runs, quoted in the rows | $1.47 | compute ledger, the four rows of 2026-10-04 |
| 2026-10-09 | Three verification reruns of the successor experiment, same size | The registered repair, about $1.14 approved; billed $0.16 over at the $1.19 hourly rate | $1.30 | compute ledger, the three rows of 2026-10-09 |
| 2026-10-24 | The split removal test's two free fixes, moved off the Mac | "Go on RunPod for the rest of the Minimum Viable Mind run, up to $2…" (John, relayed by the fourth weekend master session) | about $0.77 | `experiments/09-split-removal-test/rehearsal/fixes-findings-2026-10-24.md`; the row in the table further down |
| 2026-11-21 | The loop removal test, step 4a, on one RTX PRO 6000 Blackwell (96 GB) | "Go, up to $8" for an RTX 5090, then, with no 5090 free, "Full PRO 6000, $15" (John, 2026-11-21) | $3.61 (balance $59.04 before, $55.43 after; pod `owz9imevb2axdq`, 21:27:01 to 22:47:40 UTC) | `experiments/10-loop-removal-test/step4a-findings-2026-11-21.md`; the row in the table further down |
| 2026-11-21 | The loop removal test, the answer-only scoring trial, on one RTX PRO 6000 Blackwell (96 GB) | "Go, up to $5" (John, 2026-11-21) | $0.56 (balance $55.40 before, $54.84 after; pod `foxsrxnhgmi1xo`, 22:54:45 to 23:07:27 UTC) | `experiments/10-loop-removal-test/scoring-trial-findings-2026-11-21.md`; the row in the table further down |
| 2026-11-21 | The loop removal test, the chained-lookup calibration trial, on one RTX PRO 6000 Blackwell (96 GB) | "Go, up to $3" (John, 2026-11-21) | about $0.28 (6 minutes 19 seconds at $2.69 an hour; pod `bv7fg322jpjvui`, 23:14:51 to 23:21:10 UTC; the balance had fallen $0.10 at first reading) | `experiments/10-loop-removal-test/chain-calibration-findings-2026-11-21.md`; the row in the table further down |
| 2026-11-23 | The loop removal test, step 4b (the measurement rehearsal), on one RTX PRO 6000 Blackwell (96 GB) | "Go, up to $20" (John, 2026-11-23) | about $1.93 (43 minutes at $2.69 an hour; pod `u0sk3t5ioug90x`; the balance had fallen $1.81 at first reading) | `experiments/10-loop-removal-test/step4b-findings-2026-11-23.md`; the row in the table further down |
| 2026-11-24 | The loop removal test, the step-4b rerun on the pilot rebuilt for design version 0.14, scored by margin, on one RTX PRO 6000 Blackwell (96 GB) | "Go, up to $10" (John, 2026-11-24) | about $2.53 (56 minutes at $2.69 an hour; pod `tnkqyhw5g8117e`; the balance had fallen $2.43 at first reading) | `experiments/10-loop-removal-test/step4b-rerun-findings-2026-11-24.md`; the row in the table further down |
| 2026-09-17 to 2026-10-24 | Storage for the network volume on days with no machine, which has no ledger row | **None when charged.** John approved it afterwards, on 2026-12-11, when asked whether to approve the volume or delete it: "Approve it". That is a standing approval for the charge, about $0.31 a day now. It is a standing charge, about $0.24 a day since late September | about $10.12, by subtraction | the balance of $65.62 after the machine of 2026-10-24 ($370.00 − $65.62 = $304.38) less every row above it |
| 2026-10-25 to 2026-12-11 | The same storage charge, on every day with no machine | **John, 2026-12-11, after the fact:** "Approve it", a standing approval for about $0.31 a day, as above. RunPod's account showed a standing charge of $0.013 an hour on 2026-12-11, with no machine running | about $11.49, by subtraction | the balance's fall from $65.62 to $45.22 (`runpodctl me`, 2026-12-11), $20.40, less the five machine rows of 2026-11-21 to 2026-11-24 ($8.91) |
| **All rented machines** | | | **$324.78** | $370.00 put in, less the balance of $45.22 on 2026-12-11 |

### Google (Gemini)

| Date | What | The go | Spent | Source |
|---|---|---|---|---|
| 2026-08-02 | The Stage 3 registered grid (the retained-independence experiment), the part run on Gemini (31 of 360 subjects before Google's quota stopped it), Vertex AI, project "CoWork" | The registered grid, launched 2026-08-02; no spending go is on record, and this was before the all-vendor ruling of 2026-08-30 | $49.77 | Google Cloud's August bill, traced in worklog entry "Cost finding: the Stage 3 Gemini arm cost $49.77…" (`558a695a`) |
| 2026-10-07 | The outside-model poll, Gemini 3.1 Pro, both rounds | "Go" (John, quoted in the poll's method file) | about $0.14, estimated | token counts in `docs/outside-perspective/replies/2026-10-07-manifest.json` (26,228 in; 7,290 out, thinking included) at $2 and $12 per million, the rate the Gate A index used |
| 2026-10-09 | The outside review of the two-sided question text by two other companies' models (Gate A, tier 2), Gemini 3.1 Pro | The review protocol's tier 2 step, run by API. The overseer's brief said to stop before any tier costing more than about $1; the session went ahead on the expected cost, so no go covered the part above $1 | about $0.16, estimated | `docs/reviews/2026-10-09-two-sided-question-gate-a-INDEX.md`, "What it cost" |
| 2026-10-18 and 2026-10-19 | The battery rehearsal, entries 1 and 2, both starts, Gemini share | "Go up to $50" (John) | about $7.83 to $27.43, estimated | `docs/filtered-battery-2026-10-07/rehearsal-run-record-2026-10-19.md`, "Spend". Google's prepaid balance of $20.00 refused no payment in the second start, so the true high end is a little lower |
| 2026-11-20 | The theories tracker's stage 2 pilot: the second reader's blind reading of 48 judgement packets, one standard call each (model `gemini-4-carbon`, the version the API returned) | "Yes, up to $10" (John, 2026-11-20, answering "Go on up to $10 for Gemini to read all 48 packets before December 1st?") | $1.0065 | the runner's arithmetic on the token counts Google returned, at $2 per million input and $10 per million output tokens, thinking included (Google's pricing page, read 2026-11-20); `scripts/tracker_second_reader.py`; the answers with their usage in `data/tracker/second-reading/`; `docs/2026-11-20-stage2-pilot-report.md`, section 5 |
| 2026-11-20 | The same pilot, two more blind readings (the Dellert commitment question with the 2019 registration's passages, and the Bellet outcome) | John's go extended to these two calls ("Yes, as you lean", 2026-11-20), within the same $10 ceiling | $0.0396 | the same arithmetic; `data/tracker/second-reading/com2-dellert-gwt-ignition.json` and `out-bellet-iit-posterior.json` |
| 2026-11-21 | The tracker's cold-reader test: Gemini shown two screenshots of the new first screen and asked what the site is about; one call | "You can go up as high as you need to" (John, 2026-11-21, answering "Go on up to $0.25 for the Gemini cold reader?") | $0.0234 | the script's arithmetic on the token counts returned (2,362 in; 1,865 out); `scripts/cold_reader_gemini.py`; `docs/design/2026-11-21-stage3-site/cold-reader-gemini.json` |
| 2026-11-21 | The tracker's stage 3: blind readings of 113 judgement packets, one call each, none retried | "Yes, cap $15" (John, 2026-11-21, answering "Go for Gemini's reading of 113 packets, about $2.40, with a hard cap of $15?") | $2.3011 | the token counts the API returned; `data/tracker/second-reading/` (run `stage3`); `data/tracker/agreement-stage3.json` |
| 2026-11-21 | The tracker: blind readings of the 20 judgements on studies found by the per-prediction searches, plus two repeat calls whose first answers came back empty (run `stage3b`) | "Yes, cap $10 (Recommended)" (John, 2026-11-21) | $1.0695 (of which $0.33 for the two empty answers) | the token counts the API returned; `data/tracker/second-reading/` (the empty answers kept as `*.maxtokens.json`); `data/tracker/agreement-stage3b.json` |
| 2026-11-21 | The tracker: one blind follow-up question on the XENONnT study | "Re-ask both readers, cap $1 (Recommended)" (John, 2026-11-21) | $0.0185 | the token counts the API returned; `data/tracker/second-reading/com2-xenonnt-orch-dp-collapse.json` |
| 2026-12-10 | The tracker: the Dellert study read again from its journal text, four blind readings | "Yes to both proposals, go ahead" (John, 2026-12-10, to a proposal that put the calls at well under a dollar) | $0.1630 | each answer file's `cost_usd`, worked out from its token counts at $4 per million input and $20 per million output tokens (Google's price from 2026-12-01); `data/tracker/second-reading/out2-dellert-*.json` and `com2-dellert-rpt-no-report-sensory.json`. A fifth call timed out with no answer; see "Untraced" |
| 2026-12-10 | The tracker: Hatamimajoumerd and colleagues 2022, four blind readings | "Go ahead and score Hatamimajoumerd" (John, 2026-12-10, told it would likely cost about 30 cents) | $0.2506 | the same; `data/tracker/second-reading/*-hatam-*.json` |
| 2026-12-10 | The tracker: Lo 2018, two blind readings and one repeat after an empty answer ($0.3972), and a blind second screen of the seven Damasio searches, one call each ($0.8092) | "Yes, up to $2" (John, 2026-12-10, to an estimate of about $1) | $1.2063 | the same; `data/tracker/second-reading/*-lo-ast-covary*.json` and `data/tracker/second-screen/dam-*.json` |
| 2026-12-10 | The tracker: Wilterson 2020 and Bong 2025, three answered blind readings and two calls on one Bong packet that used their whole output allowance with no answer ($0.6498 of it) | "Yes, up to $1" (John, 2026-12-10, to an estimate of about $0.30) | $0.8504 | the same; `data/tracker/second-reading/*-wilterson-2020-*.json` and `*-bong-2025-*.json` |
| **Theories tracker, 2026-11-20 to 2026-12-10** | | | **$6.9289** | the ten rows above |
| 2026-12-20 | The paper's mock peer review (readiness step 2): one outside read of the paper, the known-issues list and three inside referee reports | John's go of 2026-12-20, ceiling $10 (relayed by the session that started the review) | $0.2830 | `docs/reviews/2026-12-20-mock-peer-review/outside-read-gemini.json` (`cost_usd`), worked out from Google's token counts (45,748 in, 5,001 out including thinking) at $4 and $20 per million |

### OpenAI

| Date | What | The go | Spent | Source |
|---|---|---|---|---|
| 2026-10-07 | The outside-model poll, GPT-6 Astra, both rounds | "Go" (John) | about $0.81 at most, estimated | the poll's manifest (32,280 in; 12,250 out) at an assumed $10 and $40 per million, the deliberately high rate the Gate A index used, since no rate for this model is on record |
| 2026-10-09 | The same outside review, GPT-6 Astra | As for the Gemini row of that day | about $0.88 at most, estimated | the Gate A index, "What it cost" |

### Anthropic

| Date | What | The go | Spent | Source |
|---|---|---|---|---|
| 2026-08-02 | The Stage 3 registered grid (the retained-independence experiment), the part run on Claude models (720 of 720 subjects) | As for the Gemini row of that day | at least $40.56: two automatic top-ups of $20.38 and $20.18; a third fired the same day and its amount was never recorded | worklog entries `558a695a` and "RULED 2026-08-30 — the A2 $400 ceiling means ALL MVM compute across vendors…" (`a3834db7`) |
| 2026-10-07 | The outside-model poll, Claude Opus 5.5, both rounds | "Go" (John) | about $0.72, estimated | the poll's manifest (40,681 in; 20,615 out) at $5 and $25 per million, the Opus rate the battery runner uses; no rate for this model is on record in the repository |
| 2026-10-18 and 2026-10-19 | The battery rehearsal, Anthropic share, both starts | "Go up to $50" (John); vendor "Anthropic credits" for the second start, through the key ending 3AAA | about $13.06, estimated | the rehearsal run record, "Spend" |
| 2026-10-19 | Entry 1's far-end gate, repair step 1 (both vendors together) | "Agreed" (John, to option (c)) | about $1.12, estimated | `docs/filtered-battery-2026-10-07/farend-repair-step1-result-2026-10-19.md`, "Cost" |

### Reviews that cost nothing per call

The outside reviews of 2026-09-25 (Amendment A3's closure text) and
2026-10-06 (the successor's registration, version 4) were run by John in the
ChatGPT and Gemini apps under his own subscriptions, and filed word for word
(`experiments/06-mvm-0a-constructed-self-index/reviews/2026-09-21-a3-closure-*.md`
and `2026-10-04-successor-v4-*.md`). The programme review of 2026-09-20 was pasted
in by John through the same two apps and likewise has no row. They added nothing to any bill, so they
carry no row. Every run on the Mac, including the split removal test's
rehearsal on 2026-10-24 before it moved to RunPod, cost $0.

## Untraced

These were found in the record but could not be traced to a bill or a row,
so they are **not in the total**.

1. **The third Anthropic top-up on 2026-08-02.** It fired the same day as
   the two recorded ones, during the Stage 3 grid's Claude arm, and its
   amount was never written down. John's figure of 2026-08-30 allowed up to
   about $18 for it. Anthropic's console, Billing page, holds it.
2. **Experiment 1's judge calls and its outside design review, July 2026.**
   The removal test's self-report battery was scored by Claude Opus through
   the API (`experiments/01-self-indexing-removal-test/src/judge.py`), and its
   design was attacked by Gemini 3.1 Pro and answered by Claude through the
   API (`red_team.py` and `defend.py` beside it). The paper puts the judge
   calls at "low tens of dollars". No bill or worklog row for any of it was
   found.
3. **Any Stage 3 calls before the registered grid of 2026-08-02**, such as
   pilots. None is recorded with a cost.
4. **Google Cloud's July bill of $2.86, and the $2.75 of August's bill
   ($52.52) outside the Gemini arm's $49.77**, which the 2026-08-30 finance
   review did not attribute to anything. They may not be this project's.

5. **One Gemini call of 2026-12-10 that timed out after ten minutes with
   no answer**, during the Dellert re-reading. No usage came back, so its
   cost is not known; whether Google billed it at all is not known either.
   If it was billed in full, it would be at most about $0.17. Google's
   console holds it.
6. **Any top-up of the RunPod account after 2026-08-16.** None is recorded,
   and every balance read since is lower than the one before, so the
   rented-machine figure assumes there was none. RunPod's billing history
   would confirm it; a session could not reach that page from this Mac on
   2026-12-11 (the address RunPod's tool uses for billing did not resolve).

7. **A refund RunPod may still owe.** On 2026-08-16 a request for a $17.82
   credit went to RunPod for the pilot that ran past its safety cut-off
   (worklog entry "RunPod overrun ticket submitted", `6064f708`;
   `experiments/06-mvm-0a-constructed-self-index/runpod-ticket-overrun.md`).
   No outcome is on record, and the balances show no credit landing. If one
   ever lands, it adds to the money put in, and RunPod's charges would then
   be that much more than the $324.78 here.

Together the first four could be roughly $20 to $50, on the paper's own words and
John's 2026-08-30 allowance, but that is a guess and is not counted.

## How the rented-machine figure was checked

Money put into the RunPod account: $150 before the ledger opened, then
$25.00 on 2026-08-12, $75.00 on 2026-08-15 and $120.00 on 2026-08-16, which
is $370.00 (the compute ledger, "Reconciliation baseline"). No top-up is
recorded after 2026-08-16, and every balance the record reads after it is
lower than the one before. The balance after the machine of 2026-10-24 was
deleted was $65.62. So the account has spent **$370.00 − $65.62 = $304.38**.

Two checks agree with it:

- RunPod's own billing exports put all spend from 2026-07-12 to 2026-09-16
  at $258.18. That implies a balance of $111.82 on 2026-09-16, and the
  ledger read $111.74 that day, after the self-delete test: 8 cents apart.
- From 2026-09-26 ($75.86, after the last slice attempt) to 2026-10-24
  ($66.38, before the split-test machine), the balance fell $9.48, of which
  $2.77 is the development runs and reruns. The other $6.71 over 28 days,
  about $0.24 a day, matches one 100 GB network volume's standing charge.

This assumes the RunPod account served only this project, which is what
every record of it says.

**Brought up to date on 2026-12-11.** `runpodctl me` read a balance of
$45.2218597957 at 12:43 Pacific on 2026-12-11, with no machine running. So
the account has spent **$370.00 − $45.22 = $324.78** since it opened, and
$20.40 since the balance of $65.62 on 2026-10-24. A check on it: the five
machine rows of 2026-11-21 to 2026-11-24 come to about $8.91, which leaves
about $11.49 for 48 days with no machine, about $0.24 a day, the same
storage charge as before. The balance just after the last machine of
2026-11-24 read $49.54, and the fall from it to $45.22 over 17 days is about
$0.25 a day, which agrees.

## What changed on 2026-12-11

- **The total runs to 2026-12-11**, not 2026-10-24: about $446.76 to
  $466.36, up $27.33 (RunPod $20.40, Google $6.93). No Anthropic or OpenAI
  spend is recorded since 2026-10-19. The tracker's first reader works in
  the working sessions under John's Claude plan, and the weekly reading
  runs as a routine on the same plan, so neither adds to any bill; the
  downloads for the workspace removal test (2026-11-27) and the loop
  removal test's tokeniser (2026-11-21) were free.
- **Checked the same day by a session that did not build it**
  (`docs/reviews/2026-12-11-spending-record-check.md`, in its own pull
  request). The total stood. Three errors that did not move it were fixed:
  the count of Gemini calls, the sources named for the five loop removal
  test rows, and the site's line that every spend was approved in advance,
  which the storage charge breaks. Later the same day John approved the
  storage charge ("Approve it"), after the fact; the site's line now says
  so.
- **Six Gemini rows moved.** The tracker's readings of 2026-11-20 and
  2026-11-21 had been filed in the rented-machine table. They are now in
  the Google table, with the same figures.
- **The site's spend line counted $0.77 twice.** It read "about $419 to
  $439 … and since then about $0.77 on RunPod and about $4.46 on Google".
  The $0.77 (the split removal test's machine of 2026-10-24) was already
  inside the $419 to $439, because that total runs to the balance read after
  that machine was deleted. The line now gives the total to 2026-12-11.

## Why the total is higher than the range of roughly $335 to $360

The range of 2026-10-18 added the ledger's $230.94 to John's 2026-08-30
estimate less the ledger of that date, plus the API calls logged by then.
Three things were missing from it:

- **The rented machines before the ledger opened, $42.85.** John's
  2026-08-30 figure of about $281 to $300 was the RunPod balance's spend
  since 2026-08-07 (about $191.3), the Gemini arm ($49.77) and the Anthropic
  top-ups (about $40.56 and the third). It did not include the earlier
  RunPod spend.
- **Storage on days with no machine since 2026-08-30, about $20,** which has
  no ledger row.
- **The poll of 2026-10-07 (about $1.67), the battery rehearsal's second
  start and the far-end repair, about $21 to $36 together.** The poll was
  never added, and the other two ran after the range was written. (The
  range's top end also allowed about $19 for the third Anthropic top-up,
  which is now listed as untraced instead.)

The spending review of 2026-09-16 (`docs/w37-spend-review-2026-09-16.md`,
section 6) rebuilt John's 2026-08-30 figure differently, as the earlier
RunPod spend plus the RunPod spend since 2026-08-07 plus the Gemini arm, and
gave a "known all-vendor spend" of $307.95. That rebuild left out the
Anthropic top-ups of 2026-08-02 (at least $40.56), which the ruling of
2026-08-30 counted. This record counts both the earlier RunPod spend and the
Anthropic top-ups, so it supersedes that rebuild.

## What needs John's ruling

1. **Settled 2026-12-11: the network volume's standing charge is approved.**
   It was about $0.24 a day (about $7 a month) through November, and RunPod
   showed $0.013 an hour (about $0.31 a day) on 2026-12-11. Since 2026-09-17
   it had come to about $21.61 of the total ($10.12 to 2026-10-24 and $11.49
   since), with no go. Asked whether to approve it as a standing line or
   delete the volume, John said "Approve it" on 2026-12-11. The approval came
   after the charge, not before it, so the record does not count the charge
   to 2026-12-11 as approved in advance. From 2026-12-11 it is a standing
   approval for about $0.31 a day, for as long as the volume exists.
2. **The third Anthropic top-up of 2026-08-02** can only be read on
   Anthropic's console, which a session cannot see. If John reads it, it
   moves from "Untraced" into the total.
3. **The true Gemini bill for October to December.** Every Gemini figure
   since 2026-10-07 is worked out from token counts, not read from a bill.
   Google Cloud's billing page (Reports, filtered to the Gemini API) has the
   true amounts; a session cannot see it. The same goes for RunPod's billing
   history, which would also confirm that no top-up was made after
   2026-08-16.
4. **The paper's cost sentence** says experiment 1 ran for "about $10 to $20
   of rented consumer GPU time". RunPod's exports show $42.85 of rented
   machines before the ledger opened. Some of that may be other work, but
   the sentence should be checked against this record in the paper's
   readiness steps.

## Anthropic credits (added 2026-10-18)

John said on 2026-10-18 that his Max plan includes $200 of Anthropic API
credits every month, resetting on the 2nd. Anthropic's pages say unused credit
expires at the end of each cycle and does not roll over. His rule for runs paid
from those credits (relayed by the fifth master session, 2026-10-18): a single
job expected to cost more than about $50 comes to him first, with the number
and what it buys; smaller credit-paid runs do not need his go, but each is
recorded here, with the vendor written "Anthropic credits". Spend out of
pocket still needs his go first, as in the spending ruling. Writing the vendor
this way lets the total be read two ways: everything spent, and what came out
of pocket. Minimum Viable Mind has no Console workspace or key of its own yet;
it is proposed to John, and until it exists these runs are not on the credits.
The guide is `timeassembler/docs/session-routing.md`. Outside reviews and
second readers stay on a non-Claude model whatever the credit balance.

## Spends since 2026-10-18, each with its go

| Date | What | Vendor | The go | Estimate and ceiling | Spent | Source |
|---|---|---|---|---|---|---|
| 2026-10-18 | Measurement rehearsal of battery entries 1 and 2, first start | Anthropic and Google, by API | "Go up to $50" (John, relayed by the fifth master session) | $18.26 to $37.86; ceilings $27 for entry 1 and $23 for entry 2 | about $2.88 to $7.13 by the runner's estimate; true bill on the vendors' consoles | the worklog row written before the first start (`4110fb03`) and the one written after it (`255fff69`) |
| 2026-10-19 | The same rehearsal, second start, both entries to the end | Anthropic credits (key ending 3AAA) and Google, by API | the same go and ceilings | as above | the second start alone: about $18.01 to $33.36 by the runner's estimate (the whole run, both starts, is about $20.89 to $40.49: Anthropic about $13.06, Gemini about $7.83 to $27.43); Google refused no payment against a $20.00 prepaid balance; true bill on the vendors' consoles | `docs/filtered-battery-2026-10-07/rehearsal-run-record-2026-10-19.md`; the worklog row after |
| 2026-10-19 | Entry 1's far-end gate, repair step 1 (a diagnosis; 383 calls) | Anthropic credits (key ending 3AAA) and Google, by API | "Agreed" (John, to option (c), relayed by the sixth master session) | about $0.48 to $2.00; ceiling $5 | about $1.12 by the runner's estimate | `docs/filtered-battery-2026-10-07/farend-repair-step1-result-2026-10-19.md`; the worklog row written before the repair's first call (`e45c580e`) |
| 2026-10-24 | The split removal test's two free fixes, the rest of the run (two swap bounds and six removal checks), moved off the Mac because it was running hot | RunPod, one RTX 4090 graphics card, from its cheaper shared pool | "Go on RunPod for the rest of the Minimum Viable Mind run, up to $2. I'll put my Hugging Face token on the pod." (John, relayed by the fourth weekend master session) | about $0.70; ceiling $2.00, enforced by deleting the machine from the laptop 2 hours after creation | about $0.77: the balance fell from $66.38 to $65.62 (machine created 13:31:39 PDT, deleted 14:25:22 PDT at the master session's instruction; a secure-cloud RTX 4090 at $0.89 an hour, because no community-cloud one was free); RunPod's billing row for the day not yet posted | `experiments/09-split-removal-test/rehearsal/fixes-findings-2026-10-24.md`; the worklog rows before and after |
| 2026-11-21 | The loop removal test, step 4a: load the variable-loop research model, confirm the hooks on `message_input`, the reply opening, the noise floor, and the identity and bypass checks, on the 280 pilot items | RunPod, one RTX PRO 6000 Blackwell (96 GB), secure cloud unless a community one is free | "Go, up to $8" (John, 2026-11-21, answering "Go for step 4a on one RTX 5090, up to $8?"). No RTX 5090 was free in either cloud (two create attempts refused at 21:25 UTC, nothing created). Asked which card instead, John chose "Full PRO 6000, $15" (2026-11-21), over a 48 GB slice at $1.39 an hour and waiting for a 5090 | about $4.00 to $8.10 (1.5 to 3 hours at $2.69 an hour, RunPod's pricing page read 2026-11-21); ceiling $15, enforced by deleting the pod 5.5 hours after creation, both by RunPod's own terminate-after setting and by the laptop; balance before: $59.04 (`runpodctl me`, 2026-11-21) | $3.61: the balance fell from $59.04 to $55.43 (`runpodctl me` before and after); pod `owz9imevb2axdq` on an RTX PRO 6000 Blackwell Server Edition, secure cloud at $2.69 an hour, created 21:27:01 UTC and deleted 22:47:40 UTC (1 hour 20 minutes); about $1.35 of it was waste from the author's faulty wait check | `experiments/10-loop-removal-test/step4a-findings-2026-11-21.md`; `experiments/10-loop-removal-test/step4a-run-2026-11-21/` |
| 2026-11-21 | The loop removal test, the scoring trial of the task specification's section 15: accuracy at 1, 2 and 3 passes, the confidence-filter share and the chained-lookup loss, on the pilot and on the two answer-only versions (instruction at the end, and at the start) | RunPod, one RTX PRO 6000 Blackwell (96 GB), secure cloud unless a community one is free | "Go, up to $5" (John, 2026-11-21, answering "Rent the RTX PRO 6000 for the scoring trial, up to $5?", after `experiments/10-loop-removal-test/scoring-trial-priced-proposal-2026-11-21.md`) | about $1.80 (about 40 minutes at $2.69 an hour); ceiling $5, enforced by RunPod's own terminate-after setting 1 hour 45 minutes after creation, and by deleting the pod by hand when done; balance before: $55.4040640211 (`runpodctl me`, 2026-11-21) | $0.56: the balance fell from $55.40 to $54.84 (`runpodctl me` before and after); pod `foxsrxnhgmi1xo` on an RTX PRO 6000 Blackwell Server Edition, secure cloud at $2.69 an hour, created 22:54:45 UTC and deleted 23:07:27 UTC (13 minutes) | `experiments/10-loop-removal-test/scoring-trial-findings-2026-11-21.md`; `experiments/10-loop-removal-test/scoring-trial-run-2026-11-21/` |
| 2026-11-21 | The loop removal test, the chained-lookup calibration trial of the task specification's section 16: four versions of the lookup puzzle, 80 items each, accuracy at 1, 2 and 3 passes | RunPod, one RTX PRO 6000 Blackwell (96 GB), secure cloud unless a community one is free | "Go, up to $3" (John, 2026-11-21, answering "Rent the RTX PRO 6000 for the lookup trial, up to $3?", after `experiments/10-loop-removal-test/chain-calibration-priced-proposal-2026-11-21.md`) | about $0.70 (about 15 minutes at $2.69 an hour); ceiling $3, enforced by RunPod's own terminate-after setting 1 hour after creation, and by deleting the pod by hand when done; balance before: $54.82 (`runpodctl me`, 2026-11-21) | about $0.28 from the time: pod `bv7fg322jpjvui` on an RTX PRO 6000 Blackwell Server Edition, secure cloud at $2.69 an hour, created 23:14:51 UTC and deleted 23:21:10 UTC (6 minutes 19 seconds). The balance read $54.82 before and $54.72 just after, a fall of $0.10, probably because the last minutes were not yet billed; to be confirmed when the balance settles | `experiments/10-loop-removal-test/chain-calibration-findings-2026-11-21.md`; `experiments/10-loop-removal-test/chain-calibration-run-2026-11-21/` |
| 2026-11-23 | The loop removal test, step 4b: the measurement rehearsal on the rebuilt pilot (baseline checks, swap sizes and the dose question, damage matching, the normal-range bound, the bites check's one-pass condition, the change ratio) | RunPod, one RTX PRO 6000 Blackwell (96 GB), secure cloud unless a community one is free | "Go, up to $20" (John, 2026-11-23, answering "Rent the RTX PRO 6000 for step 4b, up to $20?", after `experiments/10-loop-removal-test/step4b-priced-proposal-2026-11-23.md`) | about $7 (range $5 to $12); ceiling $20, enforced by RunPod's own terminate-after setting about 7 hours 20 minutes after creation, and by deleting the pod by hand when done; balance before: $54.06 (`runpodctl me`, 2026-11-23); a standing charge of about $0.01 an hour, with no pod running, is not part of this run | about $1.93 from the time: pod `u0sk3t5ioug90x` on an RTX PRO 6000 Blackwell Server Edition, secure cloud at $2.69 an hour, created 00:16:46 UTC and deleted 00:59:46 UTC on 2026-11-24 (43 minutes). The balance read $54.06 before and $52.25 just after, a fall of $1.81, probably because the last minutes were not yet billed | `experiments/10-loop-removal-test/step4b-findings-2026-11-23.md`; `experiments/10-loop-removal-test/step4b-run-2026-11-23/` |
| 2026-11-24 | The loop removal test, the step-4b rerun: the measurement rehearsal again on `batteries/pilot-v0.14/` (single-step operator, 120 bites items, damage on the prose as the model's reply, the bracketing factor search, the two averages), analysed by margin under design version 0.16 | RunPod, one RTX PRO 6000 Blackwell (96 GB), secure cloud unless a community one is free | "Go, up to $10" (John, 2026-11-24, answering "Rent the step-4b rerun to measure the room properly, up to $10?", after the rerun's priced proposal and its addendum) | about $3 (range $2.50 to $4); ceiling $10, enforced by RunPod's own terminate-after setting about 3 hours 40 minutes after creation, and by deleting the pod by hand when done; balance before: $51.96 (`runpodctl me`, 2026-11-24) | about $2.53 from the time: pod `tnkqyhw5g8117e` on an RTX PRO 6000 Blackwell Server Edition, secure cloud at $2.69 an hour, created 17:58:20 UTC and deleted 18:54:41 UTC on 2026-11-24 (56 minutes). The balance read $51.96 before and $49.54 just after, a fall of $2.43, probably because the last minutes were not yet billed | `experiments/10-loop-removal-test/step4b-rerun-findings-2026-11-24.md`; `experiments/10-loop-removal-test/step4b-rerun-2026-11-24/` |
| 2026-12-10 | The theories tracker, the Dellert study read again from its journal text: four blind second readings (packets out2-dellert-gwt-ignition, out2-dellert-iit-posterior, out2-dellert-hot-pfc-involved, com2-dellert-rpt-no-report-sensory) | Google, by API (Gemini 4 Carbon, standard calls) | "Yes to both proposals, go ahead" (John, 2026-12-10, to a proposal that said the second reader's calls would cost well under a dollar) | about $0.03 to $0.30 at $4 and $20 per million tokens (Google's price from 2026-12-01); ceiling $1 | about $0.16 by the script's count from the usage Google reported for the four answers ($0.078, $0.025, $0.033, $0.028). One further call timed out after ten minutes with no answer; whether Google billed it is not known, and at most it would be about $0.17. True bill on Google's console | `data/tracker/second-reading/` (the four answers); the worklog row after the run |
| 2026-12-10 | The theories tracker, Hatamimajoumerd and colleagues 2022 read for the first time: four blind second readings (packets com-hatam-gwt-pfc-content, com-hatam-iit-posterior, out-hatam-gwt-pfc-content, out-hatam-iit-posterior) | Google, by API (Gemini 4 Carbon, standard calls) | "Go ahead and score Hatamimajoumerd" (John, 2026-12-10, after being told it would likely cost about 30 cents) | about $0.10 to $0.35 at $4 and $20 per million tokens (Google's price from 2026-12-01); ceiling $1 | about $0.25 by the script's count from the usage Google reported ($0.063, $0.087, $0.029, $0.072); true bill on Google's console | `data/tracker/second-reading/` (the four answers); the worklog row after the run |
| 2026-12-10 | The theories tracker: Lo 2018's two blind second readings (packets com-lo-ast-covary, out-lo-ast-covary), and a blind second screen of the seven Damasio searches of 2026-11-21 (one call per search, up to 40 titles and abstracts each) | Google, by API (Gemini 4 Carbon, standard calls) | "Yes, up to $2" (John, 2026-12-10, to an estimate of about $1) | about $1 at $4 and $20 per million tokens (Google's price from 2026-12-01); ceiling $2 for the two runs together | about $1.21 by the scripts' counts: Lo $0.40 (one call ended at its output limit with no answer, $0.17, and was sent again, $0.17, with the commitment call $0.06), the Damasio screen $0.81 for seven calls; true bill on Google's console | `data/tracker/second-reading/` (Lo) and `data/tracker/second-screen/` (Damasio); the worklog row after the runs |
| 2026-12-10 | The theories tracker: Wilterson 2020 and Bong 2025, four blind second readings (packets com-wilterson-2020-ast-control, out-wilterson-2020-ast-control, com-bong-2025-ast-domain, out-bong-2025-ast-domain) | Google, by API (Gemini 4 Carbon, standard calls) | "Yes, up to $1" (John, 2026-12-10, to an estimate of about $0.30) | about $0.30 at $4 and $20 per million tokens; ceiling $1 | about $0.85 by the script's count: three answers ($0.017, $0.044, $0.140) and two calls on com-bong-2025-ast-domain that used their whole output allowance with no answer ($0.405, then $0.245); stopped there, under the $1 ceiling. True bill on Google's console | `data/tracker/second-reading/`; the worklog row after the run |
| 2026-12-13 | The workspace removal test, step 0: the lens checks, the prose and ceiling checks, the two comparisons' builds and the 524 item twins on both models (workspace removal test, step 0) | RunPod, one RTX PRO 6000 Blackwell (96 GB), secure cloud | "Yes, up to $15" (John, 2026-12-11, to "Approve step 0 at up to $15, once its program is written and checked?", relayed by the planning session), confirmed by John in this session on 2026-12-13: "Yes, launch it", to "Rent one 96 GB card for step 0, about $8, stopped automatically at $15?" | about $8 (about 3 hours at $2.69 an hour); ceiling $15, enforced by deleting the pod from the laptop 5.5 hours after creation (or sooner if the rate is higher), and by RunPod's own terminate-after setting; the pod is deleted at once if the rate is above $3.23; balance before: $44.66 (`runpodctl me`, 2026-12-13) | $3.30: the balance fell from $44.66 to $41.36 (`runpodctl me` before and after), on three pods, all RTX PRO 6000 Blackwell Server Edition, secure cloud at $2.69 an hour. Pods `4khoxhy0ooe0ee` (created 17:30:33 UTC, deleted by hand about 17:40 UTC, because RunPod's REST address stopped resolving) and `596hec6kqyzwrx` (17:41:27 to 17:49:50 UTC) were never reachable, because the launcher did not open the SSH port; together about $0.63. Pod `xqu6crt9bk5o65` ran the step (17:50:58 to 18:49:23 UTC), about $2.67. The retries ran with the ceiling lowered to $14.50 and then $14, so that all three stayed inside $15 | `experiments/11-workspace-removal-test/step0-findings-2026-12-13.md`; `experiments/11-workspace-removal-test/step0-run-2026-12-13/`; the worklog rows before and after |
| 2026-12-20 | The workspace removal test, step 0 rerun: step 0 again on both models with the reading fault fixed (the program now reads the models' own next-word scores), plus a diagnostic sample of each model's band activity to settle why removing directions costs Gemma so much (workspace removal test, step 0 rerun) | RunPod, one RTX PRO 6000 Blackwell (96 GB), secure cloud | John's choice on 2026-12-20, of three options put to him: "fix the bug ... then a full step 0 rerun on both models. Estimate about $3 on a rented card, ceiling $6" (TimeAssembler worklog decision "End-of-year push", `67fb2dae`) | about $3 (about 70 minutes at $2.69 an hour); ceiling $6, enforced by deleting the pod from the laptop 2 hours 13 minutes after creation (the ceiling at the rate), by RunPod's own terminate-after setting, and by the launcher's watcher, which fetches and deletes 30 minutes before that; the pod is deleted at once if the rate is above $3.23; balance before: $39.18 (`runpodctl me`, 2026-12-20) | $2.72: the balance fell from $39.18 to $36.46 (`runpodctl me` before and after); one pod, `xkqjo54mylxw31`, an RTX PRO 6000 Blackwell Server Edition, secure cloud at $2.69 an hour, created 17:01:39 UTC and deleted by the launcher's watcher at 18:02:01 UTC (1 hour 0 minutes 22 seconds, about $2.71 from the time); RunPod's pod list read empty afterwards | `experiments/11-workspace-removal-test/step0-rerun-2026-12-20/` |
| 2026-12-20 | The paper's mock peer review, readiness step 2: one outside read of the paper by Gemini under the outside-review protocol, tier 2 (`scripts/paper_outside_read_gemini.py`) | Google, by API (Gemini 4 Carbon, one standard call) | John, 2026-12-20, ceiling $10 (relayed by the session that started the review) | worst case $0.88 by the script's dry run; ceiling $10 | about $0.28 by the script's count from the usage Google reported (45,748 tokens in, 5,001 out including thinking); true bill on Google's console | `docs/reviews/2026-12-20-mock-peer-review/outside-read-gemini.json`; the worklog row after the run |

Later starts of the same rehearsal run under the same go and ceilings, and
each adds a row.

The theories tracker's Gemini readings of 2026-11-20 and 2026-11-21 were
recorded only in the by-vendor tables, not in this log; they are in the
Google table above, each with its go.

**Which key and which pocket.** The first start's Anthropic calls (about 184
of its 437) went through the Anthropic key in `minimum-viable-mind/.env` that
ended GQAA, in the default Console workspace. By the session-routing guide
(`timeassembler/docs/session-routing.md`) that key was Minimum Viable Mind's
own, so no call went through another project's key. From the later starts on,
the key is Minimum Viable Mind's new one, workspace `mvm-judge`, ending 3AAA,
set up on 2026-10-18. Under the addendum to the spending ruling, the
Anthropic share is paid from John's Max-plan credits (vendor "Anthropic
credits": recorded, no go needed below about $50 a job), and the Gemini share
is out of pocket and stays inside his "Go up to $50".


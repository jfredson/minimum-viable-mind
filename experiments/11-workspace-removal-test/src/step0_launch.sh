#!/bin/bash
# step0_launch.sh — launch step 0 of the workspace removal test on ONE rented machine, within John's go.
#
# Creates a billable machine. It runs only after John's go is recorded in docs/spending-record.md (a row naming
# GO_KEY with GO_WORDS), and it refuses otherwise. The go of 2026-12-11 for the first run is "Yes, up to $15" (the
# defaults). For the rerun of 2026-12-20 (John's choice that day: fix the reading fault, rerun both models, about $3,
# ceiling $6), run it as:
#   GO_KEY="workspace removal test, step 0 rerun" GO_WORDS="ceiling \$6," CEILING_USD=6 SCORING_BUDGET_S=3600 ./step0_launch.sh
#
# What keeps money safe, in order (go request, step0-priced-proposal-2026-12-11.md, "The ceiling"):
#   1. before anything is created: the go row exists, the balance covers the ceiling, and this Mac is on power;
#   2. the machine is created with RunPod's own terminate-after setting at the ceiling's time, as a second stop;
#   3. its hourly rate is read from the creation record AT ONCE; above MAX_RATE (20% over $2.69) the machine is
#      deleted again and the launch stops;
#   4. the laptop's machine deadline (experiment 06's machine_deadline.sh, self-tested 20 of 20) is armed at once,
#      under caffeinate, to delete the machine at the ceiling whatever it is doing: the earlier of 5.5 hours and
#      CEILING_USD / rate;
#   5. a watcher (step0_watch.sh) fetches the results when the run ends, or at the ceiling minus 30 minutes at the
#      latest, checks them by SHA-256, deletes the machine and confirms it is gone.
#
# Usage (environment variables only; no arguments):
#   DRYRUN=1 ./step0_launch.sh      checks and prints what it would do; contacts no vendor, creates nothing
#   ./step0_launch.sh               a real launch
# Optional: FAKE_RUNPODCTL=<path> runs everything against a stand-in (the test, src/test_step0_launch.sh).
set -uo pipefail
if [ "$#" -ne 0 ]; then echo "step0_launch.sh takes no arguments (it reads environment variables)" >&2; exit 2; fi

HERE="$(cd "$(dirname "$0")" && pwd)"
EXP="$(cd "$HERE/.." && pwd)"
REPO="$(cd "$EXP/../.." && pwd)"
DEADLINE_SH="$REPO/experiments/06-mvm-0a-constructed-self-index/src/machine_deadline.sh"
RUNPODCTL="${FAKE_RUNPODCTL:-$(cd "$(dirname "$0")" && pwd)/runpod_cli.sh}"
CEILING_USD="${CEILING_USD:-15}"
GO_KEY="${GO_KEY:-workspace removal test, step 0}"
GO_WORDS="${GO_WORDS:-Yes, up to \$15}"
SCORING_BUDGET_S="${SCORING_BUDGET_S:-9000}"   # the quick try's projection of the full scoring must stay under this
EXPECTED_RATE="2.69"
MAX_RATE="3.23"                       # 20% above the priced rate: above it, stop and report
MAX_HOURS="5.5"
GPU_ID="${GPU_ID:-NVIDIA RTX PRO 6000 Blackwell Server Edition}"
IMAGE="runpod/pytorch:1.0.3-cu1281-torch291-ubuntu2404"
RUN="${RUN:-wrt-step0-$(date -u +%Y%m%dT%H%M%SZ)}"
STATE="${STATE:-$EXP/runs/$RUN}"
# the ignored download cache sits in the main checkout; walk up from here to find it
CACHE_DIR="$REPO"; while [ "$CACHE_DIR" != "/" ] && [ ! -d "$CACHE_DIR/.hf-cache.nosync" ]; do CACHE_DIR="$(dirname "$CACHE_DIR")"; done
PADDING_DIR="${PADDING_DIR:-$CACHE_DIR/.hf-cache.nosync/gutenberg-books/texts}"
HF_TOKEN_FILE="${HF_TOKEN_FILE:-$HOME/.cache/huggingface/token}"
SPENDING="${SPENDING_RECORD:-$REPO/docs/spending-record.md}"     # a stand-in only in the launcher's test
SSH_WAIT_TRIES="${SSH_WAIT_TRIES:-32}"

say() { echo "$(date -u +%H:%M:%SZ) $*"; }
fail() { say "REFUSED: $*"; exit 1; }

# ---- 1. before anything is created -------------------------------------------------------------------------
grep -F "$GO_KEY" "$SPENDING" | grep -qF "$GO_WORDS" \
  || fail "no go row in docs/spending-record.md naming '$GO_KEY' with '$GO_WORDS'"
[ -x "$DEADLINE_SH" ] || [ -f "$DEADLINE_SH" ] || fail "machine_deadline.sh not found at $DEADLINE_SH"
[ -s "$HF_TOKEN_FILE" ] || fail "no Hugging Face token file (Gemma is gated)"
[ -s "$EXP/batteries-local/step0-sample/family1.jsonl" ] || fail "the full items for families 1 and 4 are missing (run the generator)"
ls "$PADDING_DIR"/pg39999.txt "$PADDING_DIR"/pg48275.txt >/dev/null 2>&1 || fail "the two padding books are not in $PADDING_DIR"
if [ -z "${FAKE_RUNPODCTL:-}" ]; then
  pmset -g batt 2>/dev/null | grep -q "AC Power" || fail "this Mac is not on wall power: the deadline and watcher must not sleep"
fi
BAL=$("$RUNPODCTL" me -o json 2>/dev/null | python3 -c 'import sys,json; print(json.load(sys.stdin).get("clientBalance",0))' 2>/dev/null || echo 0)
python3 -c "import sys; sys.exit(0 if float('$BAL') >= $CEILING_USD else 1)" || fail "balance \$$BAL is below the ceiling \$$CEILING_USD"
say "go row found; balance \$$BAL; ceiling \$$CEILING_USD; run $RUN"
mkdir -p "$STATE"
echo "$BAL" > "$STATE/balance_before.txt"

CREATED=$(date +%s)
# RunPod's own stop: the earlier of 5.5 hours and the ceiling at the priced rate (2026-12-20: a $6 ceiling needs it sooner)
TERM_S=$(python3 -c "print(int(min(19800, $CEILING_USD / $EXPECTED_RATE * 3600)))")
TERM_AT=$(date -u -r $((CREATED + TERM_S)) +%Y-%m-%dT%H:%M:%SZ)
if [ "${DRYRUN:-0}" = "1" ]; then
  say "DRY RUN: would create one pod: $GPU_ID, secure cloud, image $IMAGE, 80 GB disk, terminate-after $TERM_AT"
  say "DRY RUN: would check its rate against \$$MAX_RATE, arm the machine deadline, copy, start the run and the watcher"
  exit 0
fi

# ---- 2. create one machine, with RunPod's own stop as the second one -----------------------------------------
say "creating one pod"
CREATED=$(date +%s)                     # read before the create call, so the deadline can only come early
"$RUNPODCTL" pod create --name "$RUN" --gpu-id "$GPU_ID" --cloud-type SECURE --image "$IMAGE" \
  --container-disk-in-gb 80 --ports "22/tcp" --terminate-after "$TERM_AT" --ssh -o json > "$STATE/create.json" 2> "$STATE/create.err"
# a lenient read: the first JSON object in the output, else any "id" field
POD=$(python3 - "$STATE/create.json" <<'PY' 2>/dev/null
import json, re, sys
t = open(sys.argv[1]).read()
try:
    print(json.JSONDecoder(strict=False).raw_decode(t[t.index("{"):])[0].get("id", ""))
except Exception:
    m = re.search(r'"id"\s*:\s*"([a-z0-9]+)"', t)
    print(m.group(1) if m else "")
PY
)
if [ -z "$POD" ]; then
  # the pod may exist even though its id could not be read: look for it by its name, and delete it if found
  sleep 20
  POD=$("$RUNPODCTL" pod list --all -o json 2>/dev/null | python3 -c '
import json, sys
try:
    d = json.JSONDecoder(strict=False).decode(sys.stdin.read())
    print(next((p["id"] for p in d if p.get("name") == sys.argv[1]), ""))
except Exception:
    print("")' "$RUN")
  if [ -n "$POD" ]; then
    say "the create output could not be read, but pod $POD exists under this run's name: deleting it"
    "$RUNPODCTL" pod delete "$POD" >> "$STATE/delete.txt" 2>&1
  fi
  say "create failed: $(head -c 300 "$STATE/create.json") $(head -c 300 "$STATE/create.err")"
  say "CHECK THE VENDOR'S POD LIST BY HAND: a pod named $RUN must not be running"
  exit 1
fi
echo "$POD" > "$STATE/pod.txt"
say "pod $POD created"

# ---- 3. the rate, read at once ------------------------------------------------------------------------------
RATE=$(python3 -c 'import sys,json; d=json.load(open(sys.argv[1])); print(d.get("costPerHr") or d.get("adjustedCostPerHr") or "")' "$STATE/create.json" 2>/dev/null)
if [ -z "$RATE" ]; then
  RATE=$("$RUNPODCTL" pod get "$POD" -o json 2>/dev/null | python3 -c 'import sys,json; d=json.load(sys.stdin); print(d.get("costPerHr") or d.get("adjustedCostPerHr") or "")' 2>/dev/null)
fi
if [ -z "$RATE" ] || python3 -c "import sys; sys.exit(0 if float('$RATE') > $MAX_RATE else 1)"; then
  say "rate '${RATE}' is unreadable or above \$$MAX_RATE: deleting the pod and stopping"
  "$RUNPODCTL" pod delete "$POD" >> "$STATE/delete.txt" 2>&1
  echo "rate ${RATE:-unreadable} above the limit; pod $POD deleted at once" > "$STATE/stopped.txt"
  exit 3
fi
echo "$RATE" > "$STATE/rate.txt"

# ---- 4. the laptop's machine deadline, armed at once ---------------------------------------------------------
LIFE=$(python3 -c "print(int(min($MAX_HOURS, $CEILING_USD / float('$RATE')) * 3600))")
DELETE_AT=$((CREATED + LIFE))
FETCH_AT=$((DELETE_AT - 1800))
cat > "$STATE/deadline.env" <<EOF
POD=$POD
OUT=$RUN
CREATED_AT_EPOCH=$CREATED
DELETE_AT_EPOCH=$DELETE_AT
HARD_CAP_USD=$CEILING_USD
RATE_PER_HOUR_USD=$RATE
POSTED_RATE=$RATE
POLL_S=30
RUNPODCTL=$RUNPODCTL
GONE_RECORD=$STATE/machine_gone_$POD
EOF
nohup caffeinate -dimsu sh "$DEADLINE_SH" "$STATE/deadline.env" > "$STATE/deadline.log" 2>&1 &
echo $! > "$STATE/deadline.pid"
say "machine deadline armed: deletes at $(date -u -r $DELETE_AT +%H:%M:%SZ) (rate \$$RATE, life $((LIFE / 60)) min)"

# ---- 5. connect, copy, start ---------------------------------------------------------------------------------
SSH_CMD=""
for i in $(seq 1 "$SSH_WAIT_TRIES"); do
  SSH_CMD=$("$RUNPODCTL" pod get "$POD" -o json 2>/dev/null | python3 -c '
import sys, json
try:
    d = json.JSONDecoder(strict=False).decode(sys.stdin.read())
    print((d.get("ssh") or {}).get("ssh_command") or "")
except Exception:
    print("")')
  [ -n "$SSH_CMD" ] && break
  sleep 15
done
if [ -z "$SSH_CMD" ]; then
  say "no SSH after 8 minutes: deleting the pod"
  "$RUNPODCTL" pod delete "$POD" >> "$STATE/delete.txt" 2>&1
  exit 1
fi
SSH="$SSH_CMD -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o ConnectTimeout=20 -o ServerAliveInterval=30 -o ServerAliveCountMax=4 -o BatchMode=yes"
echo "$SSH" > "$STATE/ssh.txt"
abort() {
  say "$1: deleting the pod"
  "$RUNPODCTL" pod delete "$POD" >> "$STATE/delete.txt" 2>&1
  echo "$1" > "$STATE/stopped.txt"
  exit 1
}
SSH_OK=0
for i in $(seq 1 20); do if $SSH true 2>/dev/null; then SSH_OK=1; break; fi; sleep 15; done
[ "$SSH_OK" = "1" ] || abort "ssh never answered"
say "ssh up"

# the code, the sample (families 1 and 4's full items included; they are deleted with the pod), the lens sets, and
# the two padding books
(cd "$EXP" && COPYFILE_DISABLE=1 tar czf - src/step0_collect.py data/lens-eval batteries/step0-sample batteries-local/step0-sample \
   -C "$PADDING_DIR" pg39999.txt pg48275.txt) | $SSH "mkdir -p /root/wrt/padding && cd /root/wrt && tar xzf - && mv pg39999.txt pg48275.txt padding/"
$SSH "umask 077; cat > /root/.hf_token" < "$HF_TOKEN_FILE"
$SSH "echo $SCORING_BUDGET_S > /root/wrt/scoring_budget_s"
$SSH "cat > /root/wrt/run.sh" <<'EOF'
#!/bin/bash
cd /root/wrt
python -m venv --system-site-packages /root/venv && . /root/venv/bin/activate
pip install -q "transformers==5.14.1" "accelerate" "pyarrow" "huggingface_hub" > pip.log 2>&1
pip freeze > packages.txt
export HF_TOKEN="$(cat /root/.hf_token)"
echo "---quick---" >> run.log
python -I src/step0_collect.py --out out-quick --quick --padding padding >> run.log 2>&1 || { echo "exit quick-failed" > finished.txt; exit 0; }
# the budget check: from the quick try's time per question, project the full run's scoring for both models; stop
# before the full run if it would not fit in the time left under the ceiling (4 hours after setup, less a margin)
python - <<'PY' >> run.log 2>&1 || { echo "exit over-budget" > finished.txt; exit 0; }
import json, sys
full_twins = 474 + 50          # the variance sample's twins and half A's control items
proj = 0
for m in ("qwen", "gemma"):
    d = json.load(open(f"out-quick/{m}/items.done.json"))
    per = d["seconds"] / max(1, d["twins"])
    proj += per * full_twins
print(f"budget check: projected scoring time for both models {proj / 60:.0f} minutes")
sys.exit(0 if proj < float(open("scoring_budget_s").read()) else 1)
PY
echo "---full---" >> run.log
python -I src/step0_collect.py --out out --padding padding >> run.log 2>&1
echo "exit $?" > finished.txt
find out out-quick -type f -exec sha256sum {} + > sums.txt 2>/dev/null
EOF
$SSH "test -f /root/wrt/src/step0_collect.py && test -s /root/wrt/batteries-local/step0-sample/family1.jsonl && test -s /root/wrt/padding/pg39999.txt && test -s /root/.hf_token && test -s /root/wrt/run.sh" \
  || abort "the copy to the pod did not arrive whole"
$SSH -n "chmod +x /root/wrt/run.sh; cd /root/wrt && nohup ./run.sh > /dev/null 2>&1 < /dev/null &"
sleep 20
$SSH "pgrep -f '[r]un.sh' > /dev/null || test -f /root/wrt/finished.txt" || abort "the run did not start on the pod"
say "run started on the pod"

# ---- 6. the watcher ----------------------------------------------------------------------------------------
nohup caffeinate -dimsu bash "$HERE/step0_watch.sh" "$STATE" "$FETCH_AT" > "$STATE/watch.log" 2>&1 &
echo $! > "$STATE/watch.pid"
say "watcher started: fetches when the run ends, or at $(date -u -r $FETCH_AT +%H:%M:%SZ) at the latest, then deletes the pod"
say "state folder: $STATE"

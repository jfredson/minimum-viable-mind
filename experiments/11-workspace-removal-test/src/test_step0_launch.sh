#!/bin/bash
# test_step0_launch.sh — tests step0_launch.sh's money safeguards against a stand-in for RunPod's tool. Nothing is
# rented and no vendor is contacted: FAKE_RUNPODCTL points at a stand-in that logs every call. The stand-in's pod
# never offers SSH, so every launch ends at the "no SSH" deletion, after the deadline is armed.
#   1. no go row in the spending record: refused before any call that could create a machine;
#   2. a rate 30% above the priced one: the pod is deleted at once and the launch stops;
#   4. an unreadable creation output: the pod is found by its run name and deleted;
#   3. the priced rate: the machine deadline is armed at creation + min(5.5 h, $15 / rate), RunPod's terminate-after
#      is passed, and with no SSH the pod is deleted.
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
T=$(mktemp -d)
pass=0; failn=0
ok() { echo "pass: $*"; pass=$((pass+1)); }
bad() { echo "FAIL: $*"; failn=$((failn+1)); }
cat > "$T/runpodctl" <<'STUB'
#!/bin/bash
echo "$*" >> "$STUB_LOG"
case "$1 $2" in
  "me -o") echo '{"clientBalance": 45.0}';;
  "pod create") if [ -n "${STUB_GARBLED:-}" ]; then echo "something went wrong, no JSON here"; else echo "{\"id\": \"fakepod0001\", \"costPerHr\": $STUB_RATE}"; fi;;
  "pod get") echo '{"id": "fakepod0001", "ssh": {}}';;
  "pod delete") echo "deleted";;
  "pod list") if [ -n "${STUB_GARBLED:-}" ]; then echo "[{\"id\": \"fakepod0001\", \"name\": \"$RUN\"}]"; else echo '[]'; fi;;
esac
STUB
chmod +x "$T/runpodctl"
export FAKE_RUNPODCTL="$T/runpodctl" STUB_LOG="$T/calls.log" SSH_WAIT_TRIES=1 HF_TOKEN_FILE="$T/token"
echo "x" > "$T/token"
printf '| 2026-12-11 | workspace removal test, step 0 | "Yes, up to $15" (John) | | |\n' > "$T/go.md"
printf '| nothing here |\n' > "$T/nogo.md"

# 1
: > "$T/calls.log"
SPENDING_RECORD="$T/nogo.md" STATE="$T/s1" "$HERE/step0_launch.sh" > "$T/out1" 2>&1; rc=$?
[ $rc -ne 0 ] && grep -q "REFUSED: no go row" "$T/out1" && ok "1. refused with no go row" || bad "1. not refused: $(tail -2 "$T/out1")"
grep -q "pod create" "$T/calls.log" && bad "1. a create call was made" || ok "1. no create call"

# 2
: > "$T/calls.log"
STUB_RATE=3.50 SPENDING_RECORD="$T/go.md" STATE="$T/s2" "$HERE/step0_launch.sh" > "$T/out2" 2>&1; rc=$?
[ $rc -eq 3 ] && ok "2. stopped with exit 3 at a rate of 3.50" || bad "2. exit $rc: $(tail -3 "$T/out2")"
grep -q "pod delete fakepod0001" "$T/calls.log" && ok "2. the pod was deleted at once" || bad "2. no delete call"
[ ! -f "$T/s2/deadline.env" ] && ok "2. nothing went on to run" || bad "2. it went on"

# 3
: > "$T/calls.log"
STUB_RATE=2.69 SPENDING_RECORD="$T/go.md" STATE="$T/s3" "$HERE/step0_launch.sh" > "$T/out3" 2>&1; rc=$?
grep -q -- "--terminate-after" "$T/calls.log" && ok "3. RunPod's terminate-after was passed" || bad "3. no terminate-after"
if [ -f "$T/s3/deadline.env" ]; then
  . "$T/s3/deadline.env"
  life=$((DELETE_AT_EPOCH - CREATED_AT_EPOCH))
  [ $life -ge 19700 ] && [ $life -le 19800 ] && ok "3. the deadline is 5.5 hours after creation ($life s)" || bad "3. deadline life $life s"
  [ "$HARD_CAP_USD" = "15" ] && ok "3. the hard cap is \$15" || bad "3. cap $HARD_CAP_USD"
  sleep 2
  grep -q "armed for machine fakepod0001" "$T/s3/deadline.log" && ok "3. the machine deadline is running and armed" || bad "3. deadline not running: $(head -3 "$T/s3/deadline.log")"
else
  bad "3. no deadline.env"
fi
grep -q "pod delete fakepod0001" "$T/calls.log" && ok "3. with no SSH the pod was deleted" || bad "3. not deleted"
# 4
: > "$T/calls.log"
STUB_GARBLED=1 RUN=test-run-4 STUB_RATE=2.69 SPENDING_RECORD="$T/go.md" STATE="$T/s4" "$HERE/step0_launch.sh" > "$T/out4" 2>&1; rc=$?
[ $rc -ne 0 ] && ok "4. an unreadable create output stops the launch" || bad "4. exit $rc"
grep -q "pod delete fakepod0001" "$T/calls.log" && ok "4. the pod, found by its name, was deleted" || bad "4. not deleted: $(tail -3 "$T/out4")"
# stop the armed stand-in deadline
[ -f "$T/s3/deadline.pid" ] && kill "$(cat "$T/s3/deadline.pid")" 2>/dev/null; pkill -f "$T/s3/deadline.env" 2>/dev/null
echo "$pass passed, $failn failed. Nothing was rented."
rm -rf "$T"
[ $failn -eq 0 ]

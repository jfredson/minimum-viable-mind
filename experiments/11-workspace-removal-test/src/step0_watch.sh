#!/bin/bash
# step0_watch.sh STATE FETCH_AT — started by step0_launch.sh, under caffeinate.
# Every 2 minutes: if the run on the pod has finished, or the clock has reached FETCH_AT (the ceiling minus 30
# minutes), fetch the results, check them by SHA-256 against the pod's own list, delete the pod, and confirm it is
# gone. The machine deadline stays armed until the deletion is confirmed, and stands down on its own when it sees
# the record this script writes.
set -uo pipefail
STATE="$1"; FETCH_AT="$2"
RUNPODCTL="${FAKE_RUNPODCTL:-$(cd "$(dirname "$0")" && pwd)/runpod_cli.sh}"
POD=$(cat "$STATE/pod.txt"); SSH=$(cat "$STATE/ssh.txt")
say() { echo "$(date -u +%H:%M:%SZ) $*"; }

while :; do
  NOW=$(date +%s)
  FIN=$($SSH "cat /root/wrt/finished.txt 2>/dev/null" 2>/dev/null)
  # a run that has died writes nothing: treat a log unchanged for 45 minutes as finished
  STALE=$($SSH 'f=/root/wrt/run.log; [ -f $f ] && [ $(( $(date +%s) - $(stat -c %Y $f) )) -gt 2700 ] && echo stale' 2>/dev/null)
  [ -n "$STALE" ] && FIN="run.log unchanged for 45 minutes"
  if [ -n "$FIN" ] || [ "$NOW" -ge "$FETCH_AT" ]; then
    say "fetching (${FIN:-the ceiling is near})"
    $SSH "cd /root/wrt && [ -f sums.txt ] || find out out-quick -type f -exec sha256sum {} + > sums.txt 2>/dev/null; true"
    mkdir -p "$STATE/fetched"
    $SSH "cd /root/wrt && tar czf - out out-quick run.log pip.log packages.txt sums.txt finished.txt 2>/dev/null" | tar xzf - -C "$STATE/fetched"
    (cd "$STATE/fetched" && shasum -a 256 -c sums.txt > ../checksums.txt 2>&1) && say "checksums match" || say "CHECKSUM PROBLEM: see checksums.txt"
    break
  fi
  sleep 120
done

for attempt in 1 2 3; do
  "$RUNPODCTL" pod delete "$POD" >> "$STATE/delete.txt" 2>&1 && break
  sleep 20
done
for i in $(seq 1 10); do
  # confirmed only by a list that reads as a list and leaves the pod out (an error answer is never "gone")
  if "$RUNPODCTL" pod list --all -o json 2>/dev/null | python3 -c '
import sys, json
try:
    d = json.JSONDecoder(strict=False).decode(sys.stdin.read())
except Exception:
    sys.exit(1)
if not isinstance(d, list) or not all(isinstance(p, dict) for p in d):
    sys.exit(1)
sys.exit(0 if all(p.get("id") != sys.argv[1] for p in d) else 1)' "$POD"; then
    echo "machine $POD deleted by step0_watch.sh at $(date -u +%Y-%m-%dT%H:%M:%SZ)" > "$STATE/machine_gone_$POD"
    say "pod $POD is gone"
    "$RUNPODCTL" me -o json 2>/dev/null | python3 -c 'import sys,json; print(json.load(sys.stdin).get("clientBalance"))' > "$STATE/balance_after.txt" 2>/dev/null
    exit 0
  fi
  sleep 30
done
say "COULD NOT CONFIRM THE POD IS GONE: the machine deadline is still armed; check the vendor's list now"
exit 1

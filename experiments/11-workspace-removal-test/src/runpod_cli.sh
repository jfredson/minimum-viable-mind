#!/bin/bash
# runpod_cli.sh — runpodctl, with a fallback to RunPod's older GraphQL address when its REST address cannot be reached.
#
# Why: on 2026-12-13 the first step 0 launch created its pod through rest.runpod.io, and minutes later that name
# stopped resolving (NXDOMAIN from RunPod's own name servers). Every later `pod get` and `pod delete` failed, so the
# launcher could neither find the pod's SSH address nor delete it; the pod was deleted by hand through
# api.runpod.io/graphql, which still answered. This wrapper makes that fallback automatic for the commands that keep
# money safe: `pod get <id> -o json`, `pod list --all -o json`, `pod delete <id>` and `me -o json`. `pod create` has
# no fallback: if it fails, nothing new is billing, and the launcher's lookup by name covers a create whose answer
# was lost.
#
# The key is read from ~/.runpod/config.toml and passed to curl through a header file of mode 600, never on a
# command line. Output shapes match what the launcher, the watcher and machine_deadline.sh read.
set -uo pipefail
REAL="${RUNPODCTL_REAL:-runpodctl}"

OUT=$("$REAL" "$@" 2>&1); RC=$?
if [ "$RC" -eq 0 ] && ! printf '%s' "$OUT" | grep -q '"error"'; then printf '%s\n' "$OUT"; exit 0; fi
# fall back only on a failure to reach the address, never on a refusal from RunPod
if ! printf '%s' "$OUT" | grep -q -E 'no such host|dial tcp|connection refused|i/o timeout|TLS handshake'; then
  printf '%s\n' "$OUT"; exit "${RC:-1}"
fi
[ "$RC" -eq 0 ] && RC=1

HDR=$(mktemp); trap 'rm -f "$HDR"' EXIT; chmod 600 "$HDR"
python3 - "$HDR" <<'PY' || { printf '%s\n' "$OUT"; exit "$RC"; }
import sys, tomllib, os
d = tomllib.load(open(os.path.expanduser("~/.runpod/config.toml"), "rb"))
k = d.get("apikey") or d.get("apiKey") or d.get("api_key")
if not k: sys.exit(1)
open(sys.argv[1], "w").write("Authorization: Bearer %s\nContent-Type: application/json\n" % k)
PY
gql() { curl -s -m 30 https://api.runpod.io/graphql -H @"$HDR" -d "$1"; }

case "${1:-} ${2:-}" in
  "pod delete")
    ID="$3"
    A=$(gql "{\"query\":\"mutation { podTerminate(input: {podId: \\\"$ID\\\"}) }\"}")
    printf '%s' "$A" | python3 -c 'import sys,json; d=json.load(sys.stdin); sys.exit(1 if d.get("errors") or "data" not in d else 0)' \
      && { echo "{\"deleted\":\"$ID\",\"via\":\"graphql\"}"; exit 0; }
    echo "graphql delete failed: $A" >&2; exit 1 ;;
  "pod get")
    ID="$3"
    gql "{\"query\":\"query { pod(input: {podId: \\\"$ID\\\"}) { id name desiredStatus costPerHr runtime { ports { ip isIpPublic privatePort publicPort } } } }\"}" \
    | python3 -c '
import sys, json, os
d = json.load(sys.stdin)
p = (d.get("data") or {}).get("pod")
if not p: sys.exit(1)
ssh = {}
for port in ((p.get("runtime") or {}).get("ports") or []):
    if port.get("privatePort") == 22 and port.get("isIpPublic"):
        ssh = {"ssh_command": "ssh root@%s -p %s -i %s" % (port["ip"], port["publicPort"], os.path.expanduser("~/.runpod/ssh/runpodctl-ssh-key"))}
p["ssh"] = ssh
print(json.dumps(p))' ; exit $? ;;
  "pod list")
    gql '{"query":"query { myself { pods { id name desiredStatus costPerHr } } }"}' \
    | python3 -c '
import sys, json
d = json.load(sys.stdin)
pods = ((d.get("data") or {}).get("myself") or {}).get("pods")
if not isinstance(pods, list): sys.exit(1)
print(json.dumps(pods))' ; exit $? ;;
  "me -o"|"me ")
    gql '{"query":"query { myself { clientBalance currentSpendPerHr } }"}' \
    | python3 -c '
import sys, json
d = json.load(sys.stdin)
m = (d.get("data") or {}).get("myself")
if not m: sys.exit(1)
print(json.dumps(m))' ; exit $? ;;
esac
printf '%s\n' "$OUT"; exit "$RC"

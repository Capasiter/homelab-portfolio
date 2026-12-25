#!/usr/bin/env bash
set -euo pipefail

# Bounded API VIP readiness probe. This script only reads /readyz; it does not
# delete pods or change cluster state. Run the failover event separately and
# preserve this output as evidence.

usage() {
  cat <<'EOF'
Usage: api-vip-probe.sh --endpoint SSH_HOST --vip VIP_URL --iterations N --interval SECONDS --output FILE

Runs authenticated readiness checks through a K3s API VIP using the local
k3s kubectl client. Each request has explicit SSH and Kubernetes timeouts.
EOF
}

endpoint=""
vip=""
iterations=60
interval=1
output=""

while (($#)); do
  case "$1" in
    --endpoint) endpoint=${2:?missing endpoint}; shift 2 ;;
    --vip) vip=${2:?missing VIP URL}; shift 2 ;;
    --iterations) iterations=${2:?missing iterations}; shift 2 ;;
    --interval) interval=${2:?missing interval}; shift 2 ;;
    --output) output=${2:?missing output}; shift 2 ;;
    --help|-h) usage; exit 0 ;;
    *) echo "unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
done

[[ -n "$endpoint" && -n "$vip" && -n "$output" ]] || { usage >&2; exit 2; }
[[ "$endpoint" =~ ^[A-Za-z0-9_][A-Za-z0-9_.@-]*$ ]] || {
  echo "endpoint must be a hostname, IP address, or SSH config alias" >&2
  exit 2
}
[[ "$iterations" =~ ^[1-9][0-9]*$ ]] || { echo "iterations must be a positive integer" >&2; exit 2; }
if [[ "$vip" =~ ^https://[A-Za-z0-9.-]+:([0-9]{1,5})$ ]]; then
  vip_port=$((10#${BASH_REMATCH[1]}))
else
  echo "VIP must be an https://host:port URL" >&2
  exit 2
fi
((vip_port >= 1 && vip_port <= 65535)) || { echo "VIP port must be between 1 and 65535" >&2; exit 2; }
[[ "$interval" =~ ^([1-9][0-9]*([.][0-9]+)?|0[.][0-9]*[1-9][0-9]*)$ ]] || {
  echo "interval must be positive numeric seconds" >&2
  exit 2
}

mkdir -p "$(dirname -- "$output")"
if ! (set -o noclobber; : >"$output") 2>/dev/null; then
  echo "output already exists or cannot be created: $output" >&2
  exit 2
fi

for ((i = 1; i <= iterations; i++)); do
  started=$(date --iso-8601=ns)
  started_epoch=$(date +%s%N)
  status=OK
  if ! timeout --kill-after=1s 8s ssh \
      -o BatchMode=yes \
      -o ConnectTimeout=3 \
      "$endpoint" \
      "sudo k3s kubectl --server=$vip --request-timeout=3s get --raw=/readyz" \
      >/dev/null 2>&1; then
    status=FAILED
  fi
  finished=$(date --iso-8601=ns)
  finished_epoch=$(date +%s%N)
  elapsed_ms=$(( (finished_epoch - started_epoch) / 1000000 ))
  printf '%s iteration=%d status=%s elapsed_ms=%d\n' \
    "$finished" "$i" "$status" "$elapsed_ms" | tee -a "$output"
  if ((i < iterations)); then
    sleep "$interval"
  fi
done

if grep -q 'status=FAILED' "$output"; then
  exit 1
else
  grep_status=$?
  if ((grep_status != 1)); then
    echo "could not inspect probe output: $output" >&2
    exit "$grep_status"
  fi
fi

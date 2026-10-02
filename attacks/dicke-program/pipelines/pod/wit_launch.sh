#!/bin/bash
# Launch the witness-search workers listed in wit_workers.txt (pod side).
# Every worker: one single-chain process at nice 19, seeds disjoint by worker
# (seed0 = 1 + 10^6 * worker), unlimited seeds, 7-day budget. Logs in
# /root/wit/logs/wN.log, run records in /root/wit/out/runs_TAG.jsonl.
set -u
ROOT=/root/stabrank-dicke
PY=$ROOT/.venv/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p /root/wit/logs /root/wit/out
LIST=${1:-/root/wit/wit_workers.txt}
cd $ROOT || exit 1
grep -v '^#' "$LIST" | while read -r prio w tag args; do
  [ -z "$prio" ] && continue
  if pgrep -f "witness_search.py.*--worker $w\$" >/dev/null; then echo "worker $w already running"; continue; fi
  seed0=$((1 + 1000000 * w + ${SEED_BASE:-0}))   # SEED_BASE: offset for a relaunch, so seeds are not repeated
  # shellcheck disable=SC2086
  setsid nohup nice -n 19 $PY -u research/private_dicke/witness_search.py $args \
      --tag "$tag" --seed0 $seed0 --budget 604800 --out /root/wit/out --prio "$prio" --worker "$w" \
      >> /root/wit/logs/w$w.log 2>&1 < /dev/null &
  disown
  echo "launched worker $w prio $prio tag $tag"
done
echo "WIT_LAUNCH_DONE $(date -u +%FT%TZ)"

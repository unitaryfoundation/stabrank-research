#!/bin/bash
# Run witness_search.py at a descending list of ranks until the wall-clock
# deadline: a verified hit (exit 0) moves the worker to the next lower rank
# with the remaining time; budget exhaustion (exit 2) or an error stops it.
#   wit_chain.sh DEADLINE_EPOCH TARGET RANKS args...   (RANKS comma-separated)
set -u
deadline=$1; target=$2; ranks=$3; shift 3
PD=${PD:-/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke}
for r in ${ranks//,/ }; do
  rem=$(( deadline - $(date +%s) ))
  [ "$rem" -le 120 ] && { echo "CHAIN_STOP no time left before rank $r"; break; }
  echo "CHAIN_RANK $r remaining ${rem}s $(date -u +%FT%TZ)"
  python -u "$PD/witness_search.py" "$target" "$r" "$@" --budget "$rem"
  rc=$?
  echo "CHAIN_RC $r $rc $(date -u +%FT%TZ)"
  [ "$rc" -eq 0 ] || break
done

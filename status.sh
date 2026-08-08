#!/bin/bash
# Progress snapshot for the frank_3 / staircase campaign.
# Usage: ./status.sh
cd "$(dirname "$0")"
echo "=== repo (newest first) ==="
git log --oneline -6
echo
echo "=== headline state ==="
echo "  r(1..8) = 2,2,4,4,6,6,{6,8},<=8   [staircase, solid]"
echo
echo "=== box: corrected 4-term census of F_3 (true 512-term dict) ==="
ssh -o BatchMode=yes -o ConnectTimeout=8 vrusso@10.0.0.33 '
  cd ~/work 2>/dev/null || exit 1
  n=$(cat t4_*.log 2>/dev/null | grep -c HIT)
  done=$(grep -l "four-term" t4_*.log 2>/dev/null | wc -l)
  procs=$(ps -eo cmd | grep -c "[t]rue4census")
  echo "  decompositions found: $n"
  echo "  shards finished: $done / 14   (workers alive: $procs)"
' 2>/dev/null || echo "  box unreachable"

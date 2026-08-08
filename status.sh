#!/bin/bash
# Campaign status.
#   ./status.sh            one snapshot
#   ./status.sh -w [secs]  live view, refreshing (default 60s)
#   ./status.sh -f         follow the box job logs directly (raw tail)
# Every snapshot also appends a timestamped line to progress.log,
# so the trend is visible even when you were not watching.
cd "$(dirname "$0")"
BOX=vrusso@10.0.0.33

box_stats() {
  ssh -o BatchMode=yes -o ConnectTimeout=8 "$BOX" '
    cd ~/work 2>/dev/null || exit 1
    printf "%s;%s;%s\n" \
      "$(cat t4_*.log 2>/dev/null | grep -c HIT)" \
      "$(grep -l "four-term" t4_*.log 2>/dev/null | wc -l)" \
      "$(ps -eo cmd | grep -c "[t]rue4census")"
  ' 2>/dev/null
}

snapshot() {
  local s hits done procs ts
  ts=$(date '+%Y-%m-%d %H:%M:%S')
  s=$(box_stats)
  echo "=== $ts ==="
  echo
  echo "SOLID (staircase, self-contained, witnesses checkable):"
  echo "  r(1..8) = 2,2,4,4,6,6,{6,8},<=8"
  echo "  pair rigidity theorem: no 4-family with diagonals (0,0,d,d), all odd n"
  echo
  echo "RETRACTED (dictionary erratum, see ERRATUM-dictionary.md):"
  echo "  frank_3(F_4) >= 5  and  frank_3(F_4) = 6"
  echo "  only frank_3(F_4) <= 6 survives on that side"
  echo
  if [ -n "$s" ]; then
    hits=${s%%;*}; rest=${s#*;}; done=${rest%%;*}; procs=${rest##*;}
    echo "RUNNING (corrected 4-term census of F_3, true 512-term dict):"
    echo "  decompositions found : $hits"
    echo "  shards finished      : $done / 14"
    echo "  workers alive        : $procs"
    echo "$ts hits=$hits shards=$done procs=$procs" >> progress.log
  else
    echo "RUNNING: box unreachable (network blip or down)"
    echo "$ts box-unreachable" >> progress.log
  fi
  echo
  echo "recent commits:"
  git log --oneline -4 | sed 's/^/  /'
  if [ -s progress.log ]; then
    echo
    echo "trend (last 5 samples):"
    tail -5 progress.log | sed 's/^/  /'
  fi
}

case "$1" in
  -w|--watch)
    iv=${2:-60}
    while true; do clear; snapshot; echo; echo "(refresh ${iv}s, Ctrl-C to stop)"; sleep "$iv"; done ;;
  -f|--follow)
    ssh -o BatchMode=yes "$BOX" 'cd ~/work && tail -f t4_*.log' ;;
  *) snapshot ;;
esac

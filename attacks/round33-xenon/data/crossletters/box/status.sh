#!/bin/bash
# Progress of the box jobs: running solvers and the informative log lines.
cd ~/stabrank/experiments/crossletters/results 2>/dev/null || { echo "no results dir"; exit 0; }
echo "running: $(pgrep -c -f 'python.*rank_ilp.py') rank_ilp processes; load $(cut -d' ' -f1-3 /proc/loadavg)"
tail -3 ~/stabrank/run_all.log 2>/dev/null
for f in census_*.log enlarge_*.log; do
  if [ -f "$f" ]; then echo "== $f"; grep -v HighsMip "$f" | grep -E "states|letters|closure|Error|Traceback" | tail -4; fi
done
for f in rank_*.log; do
  if [ -f "$f" ]; then echo "== $f"; grep -v HighsMip "$f" | grep -E "^\[|written|Error|Traceback|Assertion" | tail -8; fi
done
exit 0

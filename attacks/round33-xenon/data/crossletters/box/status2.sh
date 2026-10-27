#!/bin/bash
# Queue status plus the informative lines of the eo_*/joint_* logs.
cd ~/stabrank/experiments/crossletters/results 2>/dev/null || { echo "no results dir"; exit 0; }
echo "load $(cut -d' ' -f1-3 /proc/loadavg); solvers $(pgrep -c -f 'python.*(eo_enum|joint|rank_ilp).py')"
tail -q -n 1 ~/stabrank/queue*.log 2>/dev/null
for q in queue_status*.json; do
  if [ -f "$q" ]; then python3 -c "import json,sys;d=json.load(open(sys.argv[1]));print(sys.argv[1]+': '+' '.join(k+':'+v['state'] for k,v in d.items()))" "$q"; fi
done
for f in eo_*.log joint_*.log; do
  if [ -f "$f" ]; then echo "== $f"; grep -v HighsMip "$f" | grep -E "rank\(|orbit [0-9]+:|solutions in|ends:|cap reached|budget|Traceback|Error|best union|re-fit|restricted MILP|exported|written" | tail -6; fi
done
exit 0

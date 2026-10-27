#!/bin/bash
# Pin every rank_ilp.py process (and its threads) to CPUs 0-19 so that the
# cross-letter jobs use at most 20 of the box's cores.
for pid in $(pgrep -f 'python.*rank_ilp.py'); do
  taskset -a -cp 0-19 "$pid" > /dev/null 2>&1 && echo "pinned $pid"
done
echo "load $(cut -d' ' -f1-3 /proc/loadavg)"
exit 0

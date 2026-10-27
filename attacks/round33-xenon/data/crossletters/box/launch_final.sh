#!/bin/bash
# Wind-down: stop every enumeration and the old joint run (their JSON files
# are written incrementally, so what they found so far is on disk), then run
# the final overlap search on the slack-1/2 files.
cd ~/stabrank || exit 1
pkill -f 'eo_enum.py' 2>/dev/null
pkill -f 'joint.py' 2>/dev/null
sleep 3
setsid nohup python3 experiments/crossletters/box/queue.py experiments/crossletters/box/jobs_final.txt --max 3 > ~/stabrank/queue_final.log 2>&1 < /dev/null &
disown
echo "final queue launched pid $!; solvers $(pgrep -c -f 'python.*(eo_enum|joint|rank_ilp).py')"
exit 0

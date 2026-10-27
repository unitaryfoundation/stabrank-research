#!/bin/bash
# Start a second, small queue for the joint jobs (light: pair search and a
# joint MILP restricted to at most a few dozen letters).
cd ~/stabrank || exit 1
setsid nohup python3 experiments/crossletters/box/queue.py experiments/crossletters/box/jobs_joint.txt --max 3 > ~/stabrank/queue_joint.log 2>&1 < /dev/null &
disown
echo "joint queue launched pid $!"
exit 0

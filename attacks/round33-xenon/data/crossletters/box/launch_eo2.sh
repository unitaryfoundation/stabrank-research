#!/bin/bash
# Third queue: the slack-1/2 enumerations, at most 5 at once.
cd ~/stabrank || exit 1
setsid nohup python3 experiments/crossletters/box/queue.py experiments/crossletters/box/jobs_eo2.txt --max 5 > ~/stabrank/queue_eo2.log 2>&1 < /dev/null &
disown
echo "eo2 queue launched pid $!"
exit 0

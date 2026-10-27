#!/bin/bash
# Unpack ~/scripts.tgz over ~/stabrank (scripts only, results untouched) and
# start the E/O job queue detached.
cd ~/stabrank || exit 1
tar xzf ~/scripts.tgz
pkill -f 'rank_ilp.py' 2>/dev/null
JOBS=${JOBS:-experiments/crossletters/box/jobs_eo.txt}
setsid nohup python3 experiments/crossletters/box/queue.py "$JOBS" --max 10 > ~/stabrank/queue.log 2>&1 < /dev/null &
disown
echo "queue launched pid $! with $JOBS"
exit 0

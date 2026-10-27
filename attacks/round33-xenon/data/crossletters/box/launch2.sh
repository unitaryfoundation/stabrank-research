#!/bin/bash
# Start the job queue detached on the box. JOBS defaults to jobs_eo.txt.
cd ~/stabrank
pkill -f 'rank_ilp.py' 2>/dev/null
JOBS=${JOBS:-experiments/crossletters/box/jobs_eo.txt}
setsid nohup python3 experiments/crossletters/box/queue.py "$JOBS" --max 10 > ~/stabrank/queue.log 2>&1 < /dev/null &
disown
echo "queue launched pid $! with $JOBS"
exit 0

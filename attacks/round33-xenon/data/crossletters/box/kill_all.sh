#!/bin/bash
# End of the study: stop every cross-letter process on the box (queues and
# solvers). The box itself is left running for the sibling study.
pkill -f 'experiments/crossletters/box/queue.py' 2>/dev/null
pkill -f 'eo_enum.py' 2>/dev/null
pkill -f 'joint.py' 2>/dev/null
pkill -f 'rank_ilp.py' 2>/dev/null
sleep 2
echo "remaining crossletters processes: $(pgrep -c -f 'crossletters')"
exit 0

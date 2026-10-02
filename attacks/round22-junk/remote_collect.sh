#!/bin/bash
# Launch the weight-2 junk collection on the brev box, fully detached.
# Usage (remote): bash remote_collect.sh SECONDS
cd /home/ubuntu/junk || exit 1
nohup ./junksearch -c sols_m5_w2.txt 5 4 "${1:-7200}" 2 > collect_m5_w2.log 2>&1 < /dev/null &
disown
echo "started pid $!"

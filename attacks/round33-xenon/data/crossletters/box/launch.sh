#!/bin/bash
# Start run_all.sh fully detached on the box (own session, no inherited
# descriptors, so the remote exec returns at once) and report the pid.
cd ~/stabrank
chmod +x experiments/crossletters/box/run_all.sh
setsid nohup bash experiments/crossletters/box/run_all.sh > ~/stabrank/run_all.log 2>&1 < /dev/null &
disown
echo "launched pid $!"
exit 0

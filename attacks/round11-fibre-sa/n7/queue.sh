#!/bin/bash
# remote job queue: each job uses all cores; logs to n7/remote.log
export PATH=$HOME/.local/bin:$PATH
cd ~/work/stabrank
export PYTHONPATH=../attacks/round11-fibre-sa
D=../attacks/round11-fibre-sa/n7; L=$D/remote.log
run() { echo "=== $(date -u +%H:%M) sweep $*" >> $L; uv run python $D/sweep.py "$@" 2>/dev/null >> $L; }
# ---- task 1: T^7 at ranks 10 and 9
run 7 pair ZZIIIII 1 6 4 3000 300 4 200000        # rank 10, family statistics
run 7 pair ZZIIIII 1 6 3 3000 300 6 300000        # rank 9
run 7 pair XXIIIII -1 6 4 3000 300 4 200000       # rank 10, other pair slice
run 7 pair XXIIIII -1 6 3 3000 300 6 300000       # rank 9
run 7 pair ZZIIIII 1 7 3 3000 300 4 200000        # rank 10 from 7-term decompositions of T^5
run 7 pair ZZIIIII 1 7 2 3000 300 6 300000        # rank 9
run 7 w1 XIIIIII 1 6 4 600 200 4 200000           # rank 10, A = c T^6
run 7 w1 XIIIIII -1 6 4 600 200 4 200000
run 7 direct ZZZZZZZ 1 6 4 1500 200 4 200000      # rank 10, cat slice
# ---- task 2: T^8
run 8 pair ZZIIIIII 1 6 6 300 40 2 150000         # rank 12 control / timing
run 8 pair ZZIIIIII 1 6 5 600 200 4 250000        # rank 11
POOL=$D/POOL_T7_r10.npy run 8 w1 XIIIIIII 1 10 1 5 5 40 250000     # rank 11 from the rank-10 decompositions of T^7
POOL=$D/POOL_T7_r10.npy run 8 w1 XIIIIIII -1 10 1 5 5 40 250000
run 8 pair XXIIIIII -1 6 5 600 200 4 250000       # rank 11
run 8 pair ZZIIIIII 1 6 4 600 200 4 300000        # rank 10
echo "=== $(date -u +%H:%M) QUEUE DONE" >> $L

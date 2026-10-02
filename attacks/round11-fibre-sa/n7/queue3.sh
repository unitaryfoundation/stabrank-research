#!/bin/bash
export PATH=$HOME/.local/bin:$PATH
cd ~/work/stabrank
export PYTHONPATH=../attacks/round11-fibre-sa
D=../attacks/round11-fibre-sa/n7; L=$D/remote3.log
run() { echo "=== $(date -u +%H:%M) sweep $* [FAMILY=$FAMILY POOL=$POOL TAG=$TAG]" >> $L; uv run python $D/sweep.py "$@" 2>/dev/null >> $L; }
# T^7 rank 8
run 7 pair ZZIIIII 1 7 1 4000 400 6 300000          # 7-term decompositions of T^5, one killed state
run 7 pair ZZIIIII 1 6 2 6000 600 6 300000          # all families
run 7 pair XXIIIII -1 6 2 4000 400 6 300000
echo "=== $(date -u +%H:%M) QUEUE3 DONE" >> $L

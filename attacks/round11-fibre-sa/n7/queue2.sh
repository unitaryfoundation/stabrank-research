#!/bin/bash
export PATH=$HOME/.local/bin:$PATH
cd ~/work/stabrank
export PYTHONPATH=../attacks/round11-fibre-sa
D=../attacks/round11-fibre-sa/n7; L=$D/remote2.log
run() { echo "=== $(date -u +%H:%M) sweep $* [FAMILY=$FAMILY POOL=$POOL TAG=$TAG]" >> $L; uv run python $D/sweep.py "$@" 2>/dev/null >> $L; }
F1=0.029,0.059,0.059,0.171,0.341,0.341
F2=0.038,0.038,0.038,0.221,0.221,0.443
# ---- T^7 rank 8, targeted at the families that lift
FAMILY=$F1 TAG=_F1 run 7 pair ZZIIIII 1 6 2 40000 200 12 400000
FAMILY=$F2 TAG=_F2 run 7 pair ZZIIIII 1 6 3 40000 200 6 300000      # does F2 reach rank 9?
# ---- T^8
POOL=$D/POOL_T7_r9.npy TAG=_w1p run 8 w1 XIIIIIII 1 9 2 7 7 60 250000     # rank 11 from rank-9 decompositions of T^7
POOL=$D/POOL_T7_r9.npy TAG=_w1m run 8 w1 XIIIIIII -1 9 2 7 7 60 250000
run 8 pair ZZIIIIII 1 6 5 600 200 4 250000                          # rank 11, A = phi x T^6
run 8 pair ZZIIIIII 1 6 4 600 200 4 250000                          # rank 10
POOL=$D/POOL_T7_r9.npy TAG=_w1p run 8 w1 XIIIIIII 1 9 1 7 7 60 250000     # rank 10
# ---- T^7 remaining slices at rank 9
run 7 pair XXIIIII -1 6 3 3000 300 6 300000
run 7 pair ZZIIIII 1 7 2 3000 300 6 300000
echo "=== $(date -u +%H:%M) QUEUE2 DONE" >> $L

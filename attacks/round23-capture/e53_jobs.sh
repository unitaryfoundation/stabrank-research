#!/bin/bash
# route 53 batch 1: E(h) searches (stop at capture 1) and the p^2 prediction test (p = 2,4,8,16)
# args of ptcap: h p seconds seed full D R stop [F]
cd ~/e53
g++ -O3 -march=native -std=c++17 -o ptcap ptcap.cpp
mkdir -p out
T=3300
run() { nohup ./ptcap "$@" < /dev/null > "out/h$1_p$2_s$4_f$5.log" 2>&1 & }
# ---- E(h) ----
for s in $(seq 1 36); do run 6 7 $T $s 0 40 300 1; done
for s in 101 102 103 104 105 106 107 108; do run 6 7 $T $s 1 0 0 1; done
for s in 1 2 3 4 5 6; do run 6 6 $T $s 0 40 300 1; done
for s in 1 2 3 4 5 6; do run 5 6 $T $s 1 0 0 1; done
for p in 8 9 10 11; do for s in $(seq 1 10); do run 7 $p $T $s 0 30 100 1; done; done
for p in 11 12 13 14 15; do for s in $(seq 1 8); do run 8 $p $T $s 0 10 30 1; done; done
# ---- prediction test (stop=0) ----
for h in 3 4; do run $h 2 600 1 1 0 0 0; done
for h in 5 6; do for s in 1 2; do run $h 4 $T $s 1 0 0 0; done; done
for h in 7 8 9 10; do for s in 1 2 3; do run $h 4 $T $s 0 20 50 0; done; done
for h in 7 8; do for s in 1 2 3 4 5 6; do run $h 8 $T $s 0 20 50 0; done; done
for h in 9 10; do for s in 1 2 3 4; do run $h 8 $T $s 0 5 10 0 10; done; done
for h in 9; do for s in 1 2 3 4 5 6; do run $h 16 $T $s 0 5 10 0 8; done; done
for h in 10; do for s in 1 2 3 4; do run $h 16 $T $s 0 2 4 0 4; done; done
echo launched

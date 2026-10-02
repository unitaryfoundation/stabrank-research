#!/bin/bash
# route 53 batch 4: constant-weight quadratic maps (cw) for h = 7..10
cd ~/e53
pkill -f "ptcap 7 " ; pkill -f "ptcap 8 11" ; pkill -f "ptcap 8 12" ; pkill -f "ptcap 8 13" ; pkill -f "ptcap 8 14" ; pkill -f "ptcap 8 15"
g++ -O3 -march=native -std=c++17 -o cw cw.cpp
mkdir -p out4
T=1500
run() { nohup ./cw "$@" < /dev/null > "out4/cw_h$1_m$2_k$3_s$5.log" 2>&1 & }
for m in 6 7 8 9; do for k in 3 4 5 6; do run 7 $m $k $T 1; done; done
for m in 7 8 9 10 11; do for k in 3 4 5 6 7; do run 8 $m $k $T 1; done; done
for m in 9 10 11 12; do for k in 4 5 6 7; do run 9 $m $k $T 1; done; done
for m in 10 12 14; do for k in 5 6 7 8; do run 10 $m $k $T 1; done; done
echo launched4

#!/bin/bash
# route 53 batch 5: constant-weight maps at the 2-adically allowed weight k = 2^{h/2-1} (Lemma 2.3)
cd ~/e53
pkill -f "cw "
g++ -O3 -march=native -std=c++17 -o cw cw.cpp
mkdir -p out5
T=2400
run() { nohup ./cw "$@" < /dev/null > "out5/cw_h$1_m$2_k$3_s$5.log" 2>&1 & }
for s in $(seq 1 24); do run 8 11 8 $T $s 5; done
for s in $(seq 1 24); do run 8 12 8 $T $s 5; done
for s in $(seq 1 10); do run 8 13 8 $T $s 5; done
for s in $(seq 1 6); do run 8 14 8 $T $s 5; done
for m in 22 23 24 26; do for s in 1 2 3; do run 10 $m 16 $T $s 5; done; done
echo launched5

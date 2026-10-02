#!/bin/bash
# route 53 batch 2: structured initial families (padding / tensor of the h=5, p=7 identity)
cd ~/e53
g++ -O3 -march=native -std=c++17 -o ptcap2 ptcap.cpp
mkdir -p out2
T=3000
run() { nohup ./ptcap2 "$@" < /dev/null > "out2/h$1_p$2_s$4_f$5_i.log" 2>&1 & }
for s in $(seq 1 20); do run 6 7 $T $s 0 40 300 1 -1 e53_init_h6p7.txt; done
for s in 1 2 3 4 5 6; do run 7 8 $T $s 0 20 50 0 -1 e53_init_h7p8.txt; done
for s in 1 2 3 4; do run 8 8 $T $s 0 10 20 0 -1 e53_init_h8p8.txt; done
for s in 1 2 3 4; do run 8 14 $T $s 0 5 10 0 12 e53_init_h8p14.txt; done
for s in 1 2 3 4; do run 8 15 $T $s 0 5 10 1 12 e53_init_h8p15.txt; done
for s in 1 2 3 4; do run 9 16 $T $s 0 3 6 0 8 e53_init_h9p16.txt; done
echo launched2

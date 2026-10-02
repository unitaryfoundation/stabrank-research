#!/bin/bash
# batch 1: full searches k=3 n=6..14, k=5 n=10..14, phase-only single-support clusters
cd /home/ubuntu/cap
g++ -O3 -march=native -std=c++17 -pthread capsa.cpp -o capsa || exit 1
L() { nohup ./capsa "$@" > "log_$(basename "$7" .txt).txt" 2>&1 < /dev/null & disown; }
#   n k Mmax secsPerM threads dmax outfile [fixm]
L 6 3 4 20 2 5 sets_k3_n6.txt
L 7 3 5 20 2 6 sets_k3_n7.txt
L 8 3 6 60 8 7 sets_k3_n8.txt
L 9 3 8 60 8 8 sets_k3_n9.txt
L 10 3 10 60 12 9 sets_k3_n10.txt
L 11 3 14 120 16 10 sets_k3_n11.txt
L 12 3 18 120 20 11 sets_k3_n12.txt
L 13 3 24 240 24 12 sets_k3_n13.txt
L 14 3 30 240 32 13 sets_k3_n14.txt
L 10 5 6 60 8 9 sets_k5_n10.txt
L 11 5 8 60 8 10 sets_k5_n11.txt
L 12 5 10 120 12 11 sets_k5_n12.txt
L 13 5 12 240 16 12 sets_k5_n13.txt
L 14 5 16 240 24 13 sets_k5_n14.txt
L 10 3 12 60 6 9 sets_k3_n10_phase.txt 10
L 12 3 16 120 8 11 sets_k3_n12_phase.txt 12
L 14 3 20 240 12 13 sets_k3_n14_phase.txt 14
L 12 5 10 120 4 11 sets_k5_n12_phase.txt 12
L 14 5 14 240 6 13 sets_k5_n14_phase.txt 14
sleep 2
ps aux | grep -c "[c]apsa"

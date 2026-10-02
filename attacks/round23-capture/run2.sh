#!/bin/bash
# batch 2: sparse search, k=3, large n, regime M << 1/F
cd /home/ubuntu/cap
g++ -O3 -march=native -std=c++17 -pthread capsp.cpp -o capsp || exit 1
L() { nohup ./capsp "$@" > "log_$(basename "$7" .txt).txt" 2>&1 < /dev/null & disown; }
#   n k Mmax secsPerM threads dmax outfile
L 16 3 30 90 12 11 sp_k3_n16.txt
L 20 3 40 90 16 11 sp_k3_n20.txt
L 24 3 40 90 16 11 sp_k3_n24.txt
L 28 3 40 90 16 11 sp_k3_n28.txt
sleep 2
ps aux | grep -c "[c]aps"

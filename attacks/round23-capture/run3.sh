#!/bin/bash
# batch 3: power test (can the search find Kerdock-type superlinear capture when it exists?)
# target delta_{x=1}, all states phase-only on the odd cube of F_2^n (d = n-1); Kerdock: 2^{(n-1)/2} states capture exactly
cd /home/ubuntu/cap
g++ -O3 -march=native -std=c++17 -pthread capsa.cpp -o capsa_pt || exit 1
nohup ./capsa_pt 9 1 16 60 16 8 pt_n9.txt 9 1500 150 pt > log_pt_n9.txt 2>&1 < /dev/null & disown
nohup ./capsa_pt 7 1 8 30 8 6 pt_n7.txt 7 1500 150 pt > log_pt_n7.txt 2>&1 < /dev/null & disown
sleep 1
ps aux | grep -c "[c]aps"

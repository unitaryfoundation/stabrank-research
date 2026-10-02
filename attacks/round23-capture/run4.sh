#!/bin/bash
# batch 4: sparse search allowing high-dimensional terms (d <= 15), k=3
cd /home/ubuntu/cap
L() { nohup ./capsp "$@" > "log_$(basename "$7" .txt).txt" 2>&1 < /dev/null & disown; }
L 20 3 24 150 16 15 sp_k3_n20_d15.txt 600 60
L 24 3 24 150 16 15 sp_k3_n24_d15.txt 600 60
sleep 1
ps aux | grep -c "[c]aps"

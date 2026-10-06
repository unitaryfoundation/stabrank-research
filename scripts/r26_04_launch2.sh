#!/bin/bash
# route 04: stop plateaued searches (by exact command match via ps), start more n=4 M=4 seeds
cd ~/stabrank-research
for pat in "search.py 6 6 20000 106" "search.py 6 6 20000 107" "search.py 7 8 3000 108" "search.py 5 5 60000 105"; do
  for pid in $(ps -eo pid,args | grep "r26_04_$pat" | grep -v grep | awk '{print $1}'); do kill $pid; done
done
for seed in 301 302 303 304; do
  nohup python3 scripts/r26_04_search.py 4 4 200000 $seed > logs/r26_04_search_4_4_s$seed.log 2>&1 &
done

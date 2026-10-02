#!/bin/bash
cd /home/ubuntu/cap
for f in sets_k3_n8 sets_k3_n9 sets_k3_n10 sets_k3_n10_phase sets_k5_n10 sets_k5_n11; do
  n=$(echo $f | sed 's/.*_n\([0-9]*\).*/\1/'); k=$(echo $f | sed 's/sets_k\([0-9]\).*/\1/')
  python3 ana.py $n $k $f.txt > ana_$f.txt 2>&1
done
grep -h "^M=\|^n=" ana_sets_*.txt

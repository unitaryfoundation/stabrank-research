#!/bin/bash
# route 53 batch 3: searches seeded by the exact h=6, p=7 identity S6
cd ~/e53
pkill -f "ptcap 6 7" ; pkill -f "ptcap2 6 7" ; pkill -f "ptcap 6 6"
python3 e53_inits.py 3
mkdir -p out3
T=3300
run() { nohup ./ptcap2 "$@" < /dev/null > "out3/h$1_p$2_s$4_i.log" 2>&1 & }
for s in 1 2 3 4 5 6; do run 7 8 $T $s 0 20 50 0 -1 e53_init3_h7p8.txt; done
for p in 9 10 11 12 13; do for s in 1 2 3 4 5 6; do run 7 $p $T $s 0 20 50 1 -1 e53_init3_h7p$p.txt; done; done
for p in 10 11 12 13; do for s in 1 2 3 4 5; do run 8 $p $T $s 0 10 20 1 -1 e53_init3_h8p$p.txt; done; done
for s in 11 12 13 14; do run 8 13 $T $s 0 10 20 1 -1 e53_init3_h8p13t.txt; done
for s in 1 2 3 4; do run 9 16 $T $s 0 3 6 0 8 e53_init3_h9p16.txt; done
for s in 1 2 3 4; do run 9 15 $T $s 0 3 6 0 8 e53_init3_h9p15.txt; done
for s in 1 2 3 4; do run 9 13 $T $s 0 3 6 1 8 e53_init3_h9p13.txt; done
echo launched3

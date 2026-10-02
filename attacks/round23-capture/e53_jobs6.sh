#!/bin/bash
# route 53 batch 6: random-start exact-capture hunts at h=7,8 and more p=8 capture at h=8
cd ~/e53
mkdir -p out6
T=2400
run() { nohup ./ptcap2 "$@" < /dev/null > "out6/h$1_p$2_s$4.log" 2>&1 & }
for s in $(seq 201 260); do run 8 13 $T $s 0 10 30 1; done
for s in $(seq 201 240); do run 8 12 $T $s 0 10 30 1; done
for s in $(seq 201 215); do run 7 11 $T $s 0 20 50 1; done
for s in $(seq 201 215); do run 7 10 $T $s 0 20 50 1; done
for s in $(seq 201 210); do run 8 8 $T $s 0 10 30 0; done
echo launched6

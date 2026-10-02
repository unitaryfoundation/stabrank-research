#!/bin/bash
# route 27 fourth batch: route 37 Q 6.2, phase-twisted layer targets (capsig = 01's capsp with sigma)
cd ~/c1
pkill -f c1_ladder.py
pkill -f c1_c32g.py
g++ -O3 -march=native -std=c++17 -pthread capsig.cpp -o capsig
mkdir -p out4
# fixed sigma: 0 const (baseline), 1 random unimodular, 2 random sign, 3 T on half, 4 controlled-T graph, 6 random w^r
for n in 16 20; do
  for mode in 0 1 2 3 4 6; do
    nohup ./capsig $n 3 16 40 16 11 out4/set_n${n}_m${mode}.txt 1500 150 $mode 1 1 < /dev/null > out4/sig_n${n}_m${mode}.log 2>&1 &
  done
done
# alternating adversary (sigma <- phase of P_S psi_sigma at M=10), 4 rounds, from random and from const
for n in 16 20; do
  for mode in 0 1; do
    nohup ./capsig $n 3 10 30 8 11 out4/set_adv_n${n}_m${mode}.txt 1500 150 $mode 2 4 - out4/sigma_adv_n${n}_m${mode}.txt < /dev/null > out4/adv_n${n}_m${mode}.log 2>&1 &
  done
done
echo launched4

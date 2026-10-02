#!/bin/bash
# route 27 box jobs (c1-sa). One process per job, numpy single-threaded.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd ~/c1
mkdir -p out
# nested ladders: m=16,18, kinds r1,r2, objective full / peeled (T=6), 3 seeds, one L per job
for m in 16 18; do
  for L in $(seq 4 2 $m); do
    for kind in r1 r2; do
      for obj in full peeled; do
        for seed in 1 2 3; do
          nohup python3 c1_ladder.py x $((seed*1000+L)) $kind $m 6 2500 $obj $L < /dev/null > out/ladder_${kind}_m${m}_L${L}_${obj}_s${seed}.log 2>&1 &
        done
      done
    done
  done
done
# 1D chain infimum, longer anneals
for m in 3 4 5 6 8 10; do
  for s in 1 2; do
    nohup python3 c1_gram.py adv $((100+m*10+s)) free lmin $m 32,64 60000 < /dev/null > out/chain_free_m${m}_s${s}.log 2>&1 &
    nohup python3 c1_gram.py adv $((200+m*10+s)) free11 lmin $m 32,64 60000 < /dev/null > out/chain_free11_m${m}_s${s}.log 2>&1 &
  done
done
# D=2 lattices, longer anneals
for m in 2 3 4; do
  for st in rand prodex12_11 stall; do
    nohup python3 c1_lattice.py adv $((300+m)) $st $m 6x6,10x10 60000 < /dev/null > out/lat_${st}_m${m}.log 2>&1 &
  done
done
# looped / long-range chains of general flats, with annealing
for mode in long longnear lfsr10 lfsr11 lfsr12; do
  nohup python3 c1_flats.py $mode 7 8 16,48 const,ex12_11,rand 20000 < /dev/null > out/flats_${mode}.log 2>&1 &
done
echo launched

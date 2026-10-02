#!/bin/bash
# waits for the complex queue, then runs QPG-seeded real rank-8 searches (drop one QPG term, optionally re-draw 2 more)
cd "$(dirname "$0")/.."
until [ -f runs/cplx7.log ] && grep -q RESULT runs/cplx7.log; do sleep 20; done
for d in 0 1 2 3 4 5 6 7 8; do
  INIT=seeds/qpg.bin DROP=$d RAND=0 LNS=15 KMIN=2 KMAX=5 M2=20000 ./cpp/mu8hb 8 8 real 2 20000 0.005 0.0003 70$d runs/seed8_d$d >> runs/seed8.log 2>&1
  INIT=seeds/qpg.bin DROP=$d RAND=2 LNS=15 KMIN=2 KMAX=5 M2=20000 ./cpp/mu8hb 8 8 real 2 20000 0.005 0.0003 71$d runs/seed8r_d$d >> runs/seed8.log 2>&1
done

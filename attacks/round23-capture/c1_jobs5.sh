#!/bin/bash
# route 27 sixth batch: route 43 Q 2.5, hyperplane-state Gram lambda_min under annealed Clifford phases
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd ~/c1
mkdir -p out6
for s in 1 2 3; do
  for kind in rand rand2; do
    nohup python3 c1_hyper.py $((s*10)) 8000 $kind 4,5,6,7,8,9,10,11,12 n,2n,n2/2,n2 < /dev/null > out6/h_${kind}_s${s}.log 2>&1 &
  done
  for kind in coord prefix; do
    nohup python3 c1_hyper.py $((s*10+5)) 8000 $kind 4,5,6,7,8,9,10,11,12 2n < /dev/null > out6/h_${kind}_s${s}.log 2>&1 &
  done
done
echo launched6

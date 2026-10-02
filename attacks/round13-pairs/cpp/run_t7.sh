#!/bin/zsh
# run the 42 classes of T^7 (k=5 -> nu(A_Q) <= 4) with 8 parallel workers
cd "$(dirname "$0")"
cat t7_classes.txt | xargs -P 8 -I{} sh -c './nu_exact 7 5 class {} > ../t7cls/{}.log 2>&1'

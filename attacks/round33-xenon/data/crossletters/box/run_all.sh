#!/bin/bash
# Launch every census, enlargement, and rank ILP of the cross-letter study in
# parallel on the box (HiGHS is single-threaded per MILP). Logs and JSON go
# to experiments/crossletters/results/.
cd ~/stabrank
PY=.venv/bin/python
X=experiments/crossletters
R=$X/results
mkdir -p $R
TL=${TL:-14400}   # time limit per ILP in seconds

$PY $X/census.py --case 8 > $R/census_8.log 2>&1
$PY $X/census.py --case 10 > $R/census_10.log 2>&1

# enlargements (fast)
$PY $X/enlarge.py --case 8 --set dict --closure K > $R/enlarge_8_dictK.log 2>&1
$PY $X/enlarge.py --case 8 --set dict --closure P > $R/enlarge_8_dictP.log 2>&1
$PY $X/enlarge.py --case 8 --set dict --closure K --k-subsets blocks > $R/enlarge_8_dictKb.log 2>&1
$PY $X/enlarge.py --case 8 --set dict --closure KP --k-subsets blocks > $R/enlarge_8_dictKPb.log 2>&1
$PY $X/enlarge.py --case 8 --set sym --closure K > $R/enlarge_8_symK.log 2>&1
$PY $X/enlarge.py --case 8 --set sym --closure P > $R/enlarge_8_symP.log 2>&1
$PY $X/enlarge.py --case 10 --set dict --closure K --k-subsets blocks > $R/enlarge_10_dictKb.log 2>&1
$PY $X/enlarge.py --case 10 --set dict --closure K --k-subsets maxweight:1 > $R/enlarge_10_dictKw1.log 2>&1
$PY $X/enlarge.py --case 10 --set dict --closure K --k-subsets maxweight:2 > $R/enlarge_10_dictKw2.log 2>&1
$PY $X/enlarge.py --case 10 --set dict --closure P > $R/enlarge_10_dictP.log 2>&1

run() {  # name, args...
  name=$1; shift
  # CPUs 0-19 only: the box is shared with a sibling study.
  nohup taskset -c 0-19 $PY $X/rank_ilp.py "$@" --out $R/rank_$name.json > $R/rank_$name.log 2>&1 &
}
run 8_products  --case 8 --set products --time-limit $TL
run 8_dict      --case 8 --set dict --time-limit $TL
run 8_sym       --case 8 --set sym --time-limit $TL
run 10_products --case 10 --set products --time-limit $TL
run 10_dict     --case 10 --set dict --time-limit $TL
run 8_dictKb    --case 8 --letters $R/letters_8_dictKb.npz --time-limit $TL
run 8_dictP     --case 8 --letters $R/letters_8_dictP.npz --targets H --time-limit $TL
run 8_dictK     --case 8 --letters $R/letters_8_dictK.npz --targets H --time-limit $TL
run 8_dictKPb   --case 8 --letters $R/letters_8_dictKPb.npz --targets H --time-limit $TL
run 8_symK      --case 8 --letters $R/letters_8_symK.npz --targets H --time-limit $TL
run 8_symP      --case 8 --letters $R/letters_8_symP.npz --targets H --time-limit $TL
run 10_dictKw1  --case 10 --letters $R/letters_10_dictKw1.npz --targets H --time-limit $TL
run 10_dictKw2  --case 10 --letters $R/letters_10_dictKw2.npz --targets H --time-limit $TL
run 10_dictP    --case 10 --letters $R/letters_10_dictP.npz --targets H --time-limit $TL
wait
echo ALL DONE

#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72-measure
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/measure-%j.out
# Rate measurement (measure5.py) of the given stages on one debug node: each
# job line "STAGE COUNT SEED PARTS" runs PARTS processes over COUNT sampled
# items. JOBS is a file of such lines.
#   sbatch --export=ALL,JOBS=<file> nersc/measure.sbatch
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
: "${JOBS:?}"
cd $PD
mkdir -p $LOGS/measure
echo "MEASURE_START $(date -u +%FT%TZ) $(hostname)"
while read stage count seed parts caps; do
  for i in $(seq 0 $((parts - 1))); do
    echo "$stage $count $seed $i/$parts $caps"
  done
done < $JOBS > $LOGS/measure/procs_$SLURM_JOB_ID.txt
cat $LOGS/measure/procs_$SLURM_JOB_ID.txt | xargs -P 200 -L 1 sh -c '
  stage=$0; count=$1; seed=$2; part=$3; shift 3
  python measure5.py D72 --stage $stage --count $count --seed $seed --part $part "$@" > '"$LOGS"'/measure/${stage}_${seed}_$(echo $part | tr / _).log 2>&1'
echo "MEASURE_DONE $(date -u +%FT%TZ)"
grep -h "^[A-Z0-9]*: .* items, mean" $LOGS/measure/*.log | sort

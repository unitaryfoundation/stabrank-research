#!/bin/bash
# Perlmutter job template for the block-identity family search.
# usage: sbatch --job-name=sd-span-<tag> --export=ALL,PROFILE="4 3",R=5,CASES=codes+codes_single+triples sd_span.sbatch
# (CASES uses + as separator: --export splits at commas)
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH -t 00:30:00
#SBATCH --exclusive
#SBATCH --cpus-per-task=256
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/%x-%j.out
set -euo pipefail
# guard against stale auto-submission scripts: manual submissions pass AUTH=1
[ "${AUTH:-0}" = "1" ] || { echo "unauthorized submission (stale queue script), exiting"; exit 0; }
module load python
BASE=/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke
cd $BASE/repo/spanning_seven
mkdir -p logs $BASE/out/sd-span
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
echo "job $SLURM_JOB_ID profile=$PROFILE r=$R cases=$CASES start $(date -u)"
python3 -u wsearch.py $PROFILE --r=$R --cases=$(echo $CASES | tr "+" ",") --workers=${WORKERS:-120} --rt=${RT:-3}
TAG=$(echo $PROFILE | tr ' ' '_')
cp results_wsearch_${TAG}.json $BASE/out/sd-span/results_wsearch_${TAG}_${SLURM_JOB_ID}.json
cp logs/wsearch_${TAG}.log $BASE/out/sd-span/wsearch_${TAG}_${SLURM_JOB_ID}.log
echo "done $(date -u)"

#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d9/%x-%j.out
# Witness search (upper bounds) on the nine- and ten-qubit Dicke states, one
# full Perlmutter CPU node: one worker per line of LIST (format
# "worker tag target ranks args", 128 lines for 128 cores; ranks is a
# descending comma list, wit_chain.sh moves a worker down one rank after a
# verified hit), each a single-chain annealer at OMP_NUM_THREADS=1 with seeds
# disjoint by worker (seed0 = 1 + 10^6 worker + SEEDBASE), stopping after
# BUDGET seconds from the job start.
# Run records go to out/d9/search/runs_<tag>.jsonl, verified hits to
# out/d9/search/hits/, best bases to out/d9/search/best/, worker logs to
# logs/d9/workers/<jobid>/.
#
#   sbatch -q debug   -t 00:30:00 -J sd-d9-probe --export=ALL,LIST=<file>,BUDGET=1380,SEEDBASE=500000000 wit_d9.sbatch
#   sbatch -q regular -t HH:MM:SS -J sd-d9-<label> --export=ALL,LIST=<file>,BUDGET=<s>,SEEDBASE=<n> wit_d9.sbatch
set -u
D=/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke
module load python/3.13-26.8.1
source $D/venv-d72/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
PD=$D/repo/stabrank/research/private_dicke
OUT=$D/out/d9/search
LOGS=$D/logs/d9/workers/$SLURM_JOB_ID
mkdir -p $OUT/hits $OUT/best $LOGS
: "${LIST:?}" "${BUDGET:?}"
SEEDBASE=${SEEDBASE:-0}
T0=$(date +%s)
echo "START $SLURM_JOB_NAME job $SLURM_JOB_ID node $(hostname) cpus $(nproc) list $LIST budget $BUDGET seedbase $SEEDBASE $(date -u +%FT%TZ)"
echo "$(date -u +%FT%TZ) job $SLURM_JOB_ID $SLURM_JOB_NAME start: list $(basename $LIST) budget $BUDGET seedbase $SEEDBASE" >> $D/out/d9/CAMPAIGN.log
N=0
# process substitution, not a pipeline: the workers must be children of this
# shell so that `wait` below waits for them
DEADLINE=$((T0 + BUDGET))
export PD
while read -r w tag target ranks args; do
  seed0=$((1 + 1000000 * w + SEEDBASE))
  # shellcheck disable=SC2086
  bash $PD/nersc/wit_chain.sh $DEADLINE "$target" "$ranks" $args --tag "$tag" --seed0 $seed0 \
      --out $OUT --worker "$w" > $LOGS/w$w.log 2>&1 &
  N=$((N + 1))
done < <(grep -v '^#' "$LIST" | awk 'NF')
sleep 5
echo "LAUNCHED $N workers, $(pgrep -fc witness_search.py) python processes $(date -u +%FT%TZ)"
wait
T1=$(date +%s)
HITS=$(ls $OUT/hits/*.json 2>/dev/null | wc -l)
echo "END elapsed $((T1 - T0)) s hits-on-disk $HITS $(date -u +%FT%TZ)"
echo "$(date -u +%FT%TZ) job $SLURM_JOB_ID $SLURM_JOB_NAME end: elapsed $((T1 - T0)) s = $(python -c "print(round(($T1 - $T0)/3600, 3))") node-hours, hits on disk $HITS" >> $D/out/d9/CAMPAIGN.log

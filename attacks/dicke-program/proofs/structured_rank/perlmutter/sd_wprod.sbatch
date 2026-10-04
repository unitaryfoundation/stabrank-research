#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/sd-wprod/%x-%j.out
# One full Perlmutter CPU node (128 cores) for one slicedec / avlift command of the sd-wprod
# campaign. The command runs from the repo copy with the project venv; results land in
# repo/proofs/structured_rank/results (copied back to the laptop by hand) and the job log in
# logs/sd-wprod. Usage:
#   sbatch -q debug -t 00:30:00 -J sd-wprod-<label> --export=ALL,CMD="<python args>" sd_wprod.sbatch
#   sbatch -q regular -t HH:MM:SS -J sd-wprod-<label> --export=ALL,CMD="<python args>" sd_wprod.sbatch
# CMD is the argument list after `python`, e.g. "slicedec.py run gg_2_2 5 --workers=128".
set -u
BASE=/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke
cd $BASE/repo/proofs/structured_rank || exit 1
module load python/3.13-26.8.1
source $BASE/venv/bin/activate 2>/dev/null || source /global/cfs/cdirs/gen0030/vrusso/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
# CMDFILE=<file>: the command is read from that file (an --export value cannot contain commas)
if [ -n "${CMDFILE:-}" ]; then CMD="(file $CMDFILE: $(tr '\n' ';' < "$CMDFILE"))"; fi
: "${CMD:?}"
echo "START $SLURM_JOB_NAME job $SLURM_JOB_ID node $(hostname) cpus $(nproc) $(date -u +%FT%TZ)"
echo "CMD python $CMD"
echo "$(date -u +%FT%TZ) job $SLURM_JOB_ID $SLURM_JOB_NAME start: python $CMD" >> $BASE/out/sd-wprod/CAMPAIGN.log
T0=$(date +%s)
if [ -n "${CMDFILE:-}" ]; then
  # one python command per line, stopped at the first failure
  RC=0
  while IFS= read -r LINE || [ -n "$LINE" ]; do
    [ -z "$LINE" ] && continue
    echo "RUN python $LINE $(date -u +%FT%TZ)"
    eval python -u $LINE
    RC=$?
    [ $RC -ne 0 ] && { echo "FAILED rc $RC: $LINE"; break; }
  done < "$CMDFILE"
else
  python -u $CMD
  RC=$?
fi
T1=$(date +%s)
echo "END rc $RC elapsed $((T1 - T0)) s $(date -u +%FT%TZ)"
echo "$(date -u +%FT%TZ) job $SLURM_JOB_ID $SLURM_JOB_NAME end: rc $RC, elapsed $((T1 - T0)) s = $(python -c "print(round(($T1 - $T0)/3600, 3))") node-hours" >> $BASE/out/sd-wprod/CAMPAIGN.log
exit $RC

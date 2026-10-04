#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q regular
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 12:00:00
#SBATCH -J sd-d72-census
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/census-%x-%j.out
# Five-cover census of the D(4,2) base slice at min_depth 2 on one full node:
# the unit lines of UNITS (from `census5.py D72 ranges`; "lo hi" or
# "lo hi pa pb") assigned to this part (PART=i/n: lines i, i+n, ...) run
# WORKERS at a time through xargs, one process per unit, each writing its
# own record data/census5_D72_5_<lo>_<hi>[_p<a>_<b>].json; units whose record
# exists are skipped (resume by presence, no wall-clock logic inside the
# kernel). After 11 h the loop is stopped; if units of this part remain, the
# job resubmits itself (RESUB up to MAXRESUB).
#
#   sbatch --export=ALL,UNITS=<file>,PART=0/2 nersc/census_chain.sbatch
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
: "${UNITS:?}" "${PART:?}"
WORKERS=${WORKERS:-128}; RESUB=${RESUB:-0}; MAXRESUB=${MAXRESUB:-6}
I=${PART%/*}; NP=${PART#*/}
cd $PD
mkdir -p $LOGS/census
echo "CENSUS_START $(date -u +%FT%TZ) job $SLURM_JOB_ID part $PART resub $RESUB node $(hostname) units $(wc -l < $UNITS)"
awk -v i=$I -v n=$NP 'NR % n == i' $UNITS > $LOGS/census/units_part_${I}_${NP}.txt
todo() {
  while read lo hi pa pb; do
    if [ -n "$pa" ]; then f="data/census5_D72_5_${lo}_${hi}_p${pa}_${pb}.json"; else f="data/census5_D72_5_${lo}_${hi}.json"; fi
    [ -s "$f" ] || echo "$lo $hi $pa $pb"
  done < $LOGS/census/units_part_${I}_${NP}.txt | sed 's/ *$//'      # no trailing blanks: xargs -L joins such lines
}
todo > $LOGS/census/todo_${I}_${NP}_$SLURM_JOB_ID.txt
echo "UNITS_TODO $(wc -l < $LOGS/census/todo_${I}_${NP}_$SLURM_JOB_ID.txt)"
timeout -k 60 39600 bash -c '
  cat '"$LOGS/census/todo_${I}_${NP}_$SLURM_JOB_ID.txt"' | xargs -P '"$WORKERS"' -L 1 sh -c '"'"'
    lo=$0; hi=$1; pa=$2; pb=$3
    if [ -n "$pa" ]; then tag="${lo}_${hi}_p${pa}_${pb}"; args="--pivots $lo $hi --partners $pa $pb"; else tag="${lo}_${hi}"; args="--pivots $lo $hi"; fi
    python census5.py D72 5 --min-depth 2 $args > '"$LOGS"'/census/unit_$tag.log 2>&1 || echo "unit $tag rc=$?"
  '"'"''
echo "LOOP_EXIT $? $(date -u +%FT%TZ)"
LEFT=$(todo | wc -l)
echo "UNITS_LEFT $LEFT files $(ls data/census5_D72_5_*.json 2>/dev/null | wc -l)"
if [ "$LEFT" -gt 0 ]; then
  if [ "$RESUB" -lt "$MAXRESUB" ]; then
    echo "RESUBMIT part $PART resub $((RESUB + 1))"
    sbatch --export=ALL,UNITS="$UNITS",PART="$PART",WORKERS="$WORKERS",RESUB=$((RESUB + 1)),MAXRESUB="$MAXRESUB" \
      $PD/nersc/census_chain.sbatch
  else
    echo "RESUB_LIMIT reached"
  fi
else
  echo "PART_DONE $PART $(date -u +%FT%TZ)"
fi
echo "CENSUS_END $(date -u +%FT%TZ)"

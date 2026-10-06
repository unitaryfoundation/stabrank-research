#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72-controls2
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/controls2-%j.out
# The witness control (rank-6 witness minus one term, one process per triple)
# and the all-visible planted controls (abc_controls.py, one process per kind and seed).
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
cd $PD
mkdir -p $LOGS/controls2
echo "CONTROLS2_START $(date -u +%FT%TZ) $(hostname)"
{ for i in $(seq 0 34); do echo "witness $i"; done
  for k in A B1 B2 C2111 C221 C311 C32 C41; do for s in 1 2; do echo "abc $k $s"; done; done; } > $LOGS/controls2/jobs.txt
cat $LOGS/controls2/jobs.txt | xargs -P 60 -L 1 sh -c '
  if [ "$0" = witness ]; then python witness_control.py --part $1/35 --cap 900 > '"$LOGS"'/controls2/witness_$1.log 2>&1
  else python abc_controls.py --kind $1 --seed $2 --count 4 --cap 600 > '"$LOGS"'/controls2/abc_$1_$2.log 2>&1; fi'
echo "CONTROLS2_DONE $(date -u +%FT%TZ)"
grep -h "recovered" $LOGS/controls2/witness_*.log | awk '{c[$1]+=$2; m[$1]+=$4; o[$1]+=$6; r[$1]+=$9} END {for (k in c) print "witness", k, c[k], "recovered", m[k], "missed", o[k], "over cap", r[k], "raised"}'
grep -h "recovered" $LOGS/controls2/abc_*.log | sort

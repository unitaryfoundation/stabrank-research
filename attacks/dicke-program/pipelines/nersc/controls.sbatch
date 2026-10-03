#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72-controls
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/controls-%j.out
# Planted controls of the flat matcher (every kind, several seeds in
# parallel) and the first rate measurements of the hidden stages (H4, H3,
# P3, H2, P2) and of stage A on kernel pivots, all on one debug node.
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
cd $PD
[ -s data/census5_D72_3.json ] || python census5.py D72 3 --min-depth -1 > $LOGS/census3.log 2>&1
HAVE4=1; [ -s data/census5_D72_4.json ] || { echo "MISSING data/census5_D72_4.json: H4, H3, P3 measurements skipped"; HAVE4=0; }
mkdir -p $LOGS/controls $LOGS/measure
echo "CONTROLS_START $(date -u +%FT%TZ) $(hostname)"
for kind in h4 h3 h3same h3par h3cancel h3supp p3 h2 h2cancel p2; do
  for seed in 1 2 3; do echo "$kind $seed"; done
done > $LOGS/controls/jobs.txt
(cat $LOGS/controls/jobs.txt | xargs -P 40 -L 1 sh -c 'python flat_controls.py --kind $0 --seed $1 --count 6 --cap 600 > '"$LOGS"'/controls/$0_$1.log 2>&1') &
# the all-visible planted controls and the witness control in the same job
mkdir -p $LOGS/controls2
{ for i in $(seq 0 34); do echo "witness $i"; done
  for k in A B1 B2 C2111 C221 C311 C32 C41; do for s in 1 2; do echo "abc $k $s"; done; done; } > $LOGS/controls2/jobs.txt
cat $LOGS/controls2/jobs.txt | xargs -P 60 -L 1 sh -c '
  if [ "$0" = witness ]; then python witness_control.py --part $1/35 --cap 900 > '"$LOGS"'/controls2/witness_$1.log 2>&1
  else python abc_controls.py --kind $1 --seed $2 --count 4 --cap 600 > '"$LOGS"'/controls2/abc_$1_$2.log 2>&1; fi'
wait
echo "CONTROLS_DONE $(date -u +%FT%TZ)"
grep -h "recovered" $LOGS/controls/*.log | sort
grep -h "recovered" $LOGS/controls2/witness_*.log | awk '{c[$1]+=$2; m[$1]+=$4; o[$1]+=$6; r[$1]+=$9} END {for (k in c) print "witness", k, c[k], "recovered", m[k], "missed", o[k], "over cap", r[k], "raised"}'
grep -h "recovered" $LOGS/controls2/abc_*.log | sort

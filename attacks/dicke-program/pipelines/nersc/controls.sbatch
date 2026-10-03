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
# measurements: STAGE COUNT SEED PARTS [caps]
{
if [ $HAVE4 = 1 ]; then
  echo "H4 96 1 24 --cover-cap 1500 --config-cap 600"
  echo "H3 48 1 24 --cover-cap 1500 --config-cap 600"
  echo "P3 48 1 24 --cover-cap 1500 --config-cap 600"
fi
echo "H2 6 1 6 --cover-cap 1600 --config-cap 300"
echo "P2 6 1 6 --cover-cap 1600 --config-cap 300"
echo "A 4000 1 8 --cover-cap 600"
} > $LOGS/measure/jobs_1.txt
while read stage count seed parts caps; do
  for i in $(seq 0 $((parts - 1))); do echo "$stage $count $seed $i/$parts $caps"; done
done < $LOGS/measure/jobs_1.txt > $LOGS/measure/procs_$SLURM_JOB_ID.txt
cat $LOGS/measure/procs_$SLURM_JOB_ID.txt | xargs -P 100 -L 1 sh -c '
  stage=$0; count=$1; seed=$2; part=$3; shift 3
  python measure5.py D72 --stage $stage --count $count --seed $seed --part $part "$@" > '"$LOGS"'/measure/${stage}_${seed}_$(echo $part | tr / _).log 2>&1'
wait
echo "CONTROLS_DONE $(date -u +%FT%TZ)"
grep -h "recovered" $LOGS/controls/*.log | sort | uniq -c | sort -rn | head -40
grep -h "items, mean" $LOGS/measure/*.log | sort

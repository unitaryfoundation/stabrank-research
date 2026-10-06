#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72-probe
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/probe-%j.out
# Census controls, the throughput bench (ns per inner step on this node), and
# the complete r = 3 and r = 4 base censuses through the kernel, in parallel
# on one debug node. Records land in $PD/data (census5_D72_{3,4}.json).
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
cd $PD
echo "PROBE_START $(date -u +%FT%TZ) $(hostname) nproc $(nproc)"
python census5.py D72 control > $LOGS/census_control.log 2>&1 &
python census5.py D72 bench --pivots 300 306 > $LOGS/census_bench.log 2>&1 &
python census5.py D72 bench --pivots 100 103 > $LOGS/census_bench_early.log 2>&1 &
python census5.py D72 4 --min-depth -1 > $LOGS/census4.log 2>&1 &
python census5.py D72 3 --min-depth -1 > $LOGS/census3.log 2>&1 &
# work model (needed by ranges), and the rate of a few mid pivots at r = 5 with the filter
python census5.py D72 work > $LOGS/census_work.log 2>&1 &
wait
echo "PROBE_DONE $(date -u +%FT%TZ)"
tail -2 $LOGS/census_control.log; tail -3 $LOGS/census_bench.log; tail -3 $LOGS/census_bench_early.log; tail -1 $LOGS/census4.log; tail -1 $LOGS/census3.log

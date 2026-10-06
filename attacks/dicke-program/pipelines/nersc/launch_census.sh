#!/bin/bash
# Login node: cut the census into units at the measured rate and submit N node jobs.
#   bash nersc/launch_census.sh NS_PER_STEP TARGET_S NODES
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
NS=${1:?ns per step}; TS=${2:-1800}; NODES=${3:-2}
cd $PD
UNITS=$LOGS/census_units_${TS}s.txt
python census5.py D72 ranges --target-s $TS --ns-per-step $NS 2> $LOGS/census_ranges.log | grep -E '^[0-9]' > $UNITS
tail -2 $LOGS/census_ranges.log
echo "units: $(wc -l < $UNITS) -> $UNITS"
for i in $(seq 0 $((NODES - 1))); do
  sbatch --export=ALL,UNITS=$UNITS,PART=$i/$NODES $PD/nersc/census_chain.sbatch
done
squeue -u vrusso -o "%.12i %.20j %.8T %.10M %.6D %R" | grep -v fl-

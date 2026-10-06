#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72b-measure-orb
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/measure_orb-%j.out
# Matcher cost on orbit representatives (measure5.py with MEASURE5_ORBITS):
# COUNT representatives per route tag of class B and per pattern of class C,
# one item per process (PARTS_B, PARTS_C processes), cover cap CAP seconds.
#   sbatch --export=ALL,GROUP=Gp,COUNT=24,PARTS_B=192,PARTS_C=120,CAP=1500 nersc/measure_orbits.sbatch
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
GROUP=${GROUP:-Gp}; COUNT=${COUNT:-24}; PARTS_B=${PARTS_B:-192}; PARTS_C=${PARTS_C:-120}; CAP=${CAP:-1500}; SEED=${SEED:-7}
export MEASURE5_ORBITS=$GROUP
cd $PD
mkdir -p $LOGS/measure_orb
echo "MEASURE_ORB_START $(date -u +%FT%TZ) $(hostname) group=$GROUP count=$COUNT cap=$CAP"
{ for i in $(seq 0 $((PARTS_B - 1))); do echo "B $i/$PARTS_B"; done; for i in $(seq 0 $((PARTS_C - 1))); do echo "C $i/$PARTS_C"; done; } \
  | xargs -P $((PARTS_B + PARTS_C)) -L 1 sh -c 'python measure5.py D72 --stage $0 --count '"$COUNT"' --seed '"$SEED"' --part $1 --cover-cap '"$CAP"' --first-cap 300 --second-cap 300 > '"$LOGS"'/measure_orb/$0_$(echo $1 | tr / _).log 2>&1'
echo "MEASURE_ORB_RUNS_DONE $(date -u +%FT%TZ)"
python - <<PYEOF
import json, glob, numpy as np
from collections import defaultdict
for stage in ("B", "C"):
    items = []
    for fn in glob.glob(f"results/D72_rank5/measure/{stage}_orb${GROUP}_${SEED}_*.json"):
        items += json.load(open(fn))["items"]
    by = defaultdict(list)
    for it in items:
        by[it["note"]].append(it)
    out = {}
    for tag, its in sorted(by.items()):
        secs = np.array([it["seconds"] for it in its])
        alive = [it for it in its if it["runs"] and not str(it["runs"][0]["solutions"]).startswith("0")]
        und = sum(1 for it in its if it["matcher_used"] is None or any("over the cap" in f for f in it.get("fallbacks", [])) )
        out[tag] = {"n": len(its), "mean_s": float(secs.mean()), "median_s": float(np.median(secs)), "max_s": float(secs.max()),
                    "alive_first": len(alive), "over_cap_or_undecided": und, "hits": sum(it["hits"] for it in its)}
        print(stage, tag, out[tag])
    json.dump(out, open(f"results/D72_rank5/measure/{stage}_orb${GROUP}_${SEED}_summary.json", "w"), indent=1)
PYEOF
echo "MEASURE_ORB_DONE $(date -u +%FT%TZ)"

#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72b-firstpoint
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/firstpoint5-%j.out
# First-point statistics (firstpoint5.py) on COUNT orbit representatives per
# route of data/orbits5_D72_<GROUP>.npz, PARTS processes.
#   sbatch --export=ALL,GROUP=Gp,COUNT=4000,PARTS=128,SKIPCHECK=1 nersc/firstpoint5.sbatch   (about 5 s per item on a shared core)
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
GROUP=${GROUP:-Gp}; COUNT=${COUNT:-20000}; PARTS=${PARTS:-200}; SEED=${SEED:-1}
cd $PD
mkdir -p $LOGS/firstpoint
echo "FIRSTPOINT_START $(date -u +%FT%TZ) $(hostname) group=$GROUP count=$COUNT parts=$PARTS"
c++ -O3 -march=native -shared -fPIC -o cpp5/libpoint_filter.so cpp5/point_filter.cpp && echo "filter built"
if [ -z "${SKIPCHECK:-}" ]; then
  python firstpoint5.py D72 --check > $LOGS/firstpoint/check_$SLURM_JOB_ID.log 2>&1; echo "check rc=$? $(tail -1 $LOGS/firstpoint/check_$SLURM_JOB_ID.log)"
fi
seq 0 $((PARTS - 1)) | xargs -P $PARTS -I{} sh -c 'python firstpoint5.py D72 --group '"$GROUP"' --count '"$COUNT"' --seed '"$SEED"' --part {}/'"$PARTS"' > '"$LOGS"'/firstpoint/part_{}.log 2>&1'
python - <<EOF
import json, glob, numpy as np
from collections import defaultdict
items = []
for fn in glob.glob("results/D72_rank5/orbits/firstpoint5_D72_${GROUP}_${SEED}_*.json"):
    items += json.load(open(fn))["items"]
by = defaultdict(list)
for it in items:
    by[it["route"]].append(it)
summary = {}
for r, its in sorted(by.items()):
    alive = [it for it in its if it["count"]]
    bystab = defaultdict(lambda: [0, 0])
    for it in its:
        bystab[it["stabilizer"]][0] += 1
        bystab[it["stabilizer"]][1] += bool(it["count"])
    summary[r] = {"sampled": len(its), "alive": len(alive), "alive_fraction": len(alive) / len(its),
                  "mean_count_alive": float(np.mean([it["count"] for it in alive])) if alive else 0,
                  "median_count_alive": float(np.median([it["count"] for it in alive])) if alive else 0,
                  "mean_seconds": float(np.mean([it["seconds"] for it in its])),
                  "alive_by_stabilizer": {str(k): v for k, v in sorted(bystab.items())},
                  "alive_by_kappa": {str(k): [sum(1 for it in its if it["kappa"] == k), sum(1 for it in its if it["kappa"] == k and it["count"])] for k in sorted({it["kappa"] for it in its})}}
    print(r, {k: v for k, v in summary[r].items() if k not in ("alive_by_stabilizer",)})
json.dump({"group": "$GROUP", "seed": $SEED, "count_per_route": $COUNT, "routes": summary, "n_items": len(items)},
          open("results/D72_rank5/orbits/firstpoint5_D72_${GROUP}_${SEED}_summary.json", "w"), indent=1)
EOF
echo "FIRSTPOINT_DONE $(date -u +%FT%TZ)"

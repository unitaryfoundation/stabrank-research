#!/bin/bash
#SBATCH -A gen0030
#SBATCH -C cpu
#SBATCH -q debug
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=256
#SBATCH --exclusive
#SBATCH -t 00:30:00
#SBATCH -J sd-d72-prod-cache
#SBATCH -o /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/d72/cache_ameas-%j.out
# The per-unit cover caches of the census (census5.py D72 cache), then the
# class-A rate through the production path on a sample of the survivors
# (measure5.py --stage A, 64 processes).
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
cd $PD
echo "CACHE_START $(date -u +%FT%TZ) $(hostname)"
python census5.py D72 cache; echo "CACHE rc=$?"
du -sh data/census5_cache | tail -1
mkdir -p $LOGS/measure
seq 0 63 | xargs -P 64 -I{} sh -c 'python measure5.py D72 --stage A --count 8000 --seed 5 --part {}/64 --cover-cap 600 --first-cap 300 --second-cap 300 > '"$LOGS"'/measure/A_5_{}_64.log 2>&1'
python - <<PYEOF
import json, glob, statistics
secs=[]; used={}
for fn in glob.glob("results/D72_rank5/measure/A_5_*.json"):
    d=json.load(open(fn))
    for it in d["items"]:
        secs.append(it["seconds"]); used[it["matcher_used"]]=used.get(it["matcher_used"],0)+1
print("A: %d covers, mean %.3f s, median %.3f s, max %.1f s, matchers %s; 8.1e8 covers at 192 workers: %.0f node-hours"%(len(secs), statistics.mean(secs), statistics.median(secs), max(secs), used, 810769657*statistics.mean(secs)/192/3600))
PYEOF
echo "CACHE_AMEAS_DONE $(date -u +%FT%TZ)"

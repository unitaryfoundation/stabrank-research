#!/bin/bash
# Login node, after sd-d72-prod-slow has finished: the batches of the slow set
# with undecided items (CoverTimeout at the 7,200 s cap) are listed, an
# overrides file gives their undecided covers the hidden matcher under a
# 36,000 s cover cap, and the batches run again (--force through FLAGS) as the
# job set sd-d72-prod-slow2 (one node, at most one 12 h wave: cap 10 node-hours).
#   bash nersc/slow_longcap.sh
set -e
source /global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank/research/private_dicke/nersc/env.sh
cd $PD
python - <<PYEOF
import json
slow = [int(l) for l in open("data/batches5_slow.txt")]
redo, ov, missing = [], [], []
for k in slow:
    try:
        d = json.load(open(f"results/D72_rank5/batch_{k}.json"))
    except FileNotFoundError:
        missing.append(k); continue
    if d.get("undecided"):
        redo.append(k)
        for u in d["undecided"]:
            ov.append({"cover": u["cover"], "hidden": int(u.get("hidden", 0)), "matcher": "hidden", "cover_cap": 36000,
                       "first_cap": 36000, "second_cap": 0, "note": "slow set, undecided at the 7,200 s cap; third decision set"})
open("data/batches5_slow_undecided.txt", "w").write("".join(f"{k}\n" for k in redo))
json.dump(ov, open("data/overrides5_slow_longcap.json", "w"), indent=1)
print(f"{len(redo)} batches with undecided items ({len(ov)} items), {len(missing)} slow batches without a record")
PYEOF
N=$(wc -l < data/batches5_slow_undecided.txt)
[ "$N" -gt 0 ] || { echo "nothing to redo"; exit 0; }
sbatch -J sd-d72-prod-slow2 --export=ALL,ONLYFILE=$PD/data/batches5_slow_undecided.txt,RANGE=0-0,PART=0/1,WORKERS=192,FLAGS="--force --cover-cap 7200 --first-cap 600 --second-cap 600 --config-cap 3600 --overrides data/overrides5_slow_longcap.json",LISTS5_FILE=lists5_D72_orbits_Gp.json,MAXRESUB=0,SKIPFILE=/dev/null,FORCEALL=1 $PD/nersc/batches.sbatch

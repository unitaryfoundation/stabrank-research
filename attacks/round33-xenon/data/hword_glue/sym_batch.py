"""Sequential batch of symmetric-ansatz MILPs; appends one JSON line per run
to results/sym_batch_<tag>.jsonl and saves every spanning solution found.

Usage: sym_batch.py --tag A --time 600 --threads 2 --runs "7|classconst|Kset:0,1,2 Kset:3,4,5,6" "8|all|shift rev Kall" ...
A run is "k|universe|gens" with universe = all, classconst, or a pool file.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402
import poolilp  # noqa: E402
import run_pool_ilp  # noqa: E402
import symilp  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def universe_words(spec: str, k: int) -> list[str]:
    if spec == "all":
        return core.all_words(k)
    if spec == "classconst":
        return run_pool_ilp.class_constant(k)
    with open(spec) as f:
        return json.load(f)["words"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--time", type=float, default=600.0)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--tag", type=str, default="batch")
    ap.add_argument("--M", type=float, default=8.0)
    args = ap.parse_args()
    out_path = os.path.join(RESULTS, f"sym_batch_{args.tag}.jsonl")
    for run in args.runs:
        kstr, uni, gens_str = run.split("|")
        k = int(kstr)
        gens = gens_str.split()
        try:
            H = symilp.closure([symilp.parse_gen(g, k) for g in gens], k)
            universe = universe_words(uni, k)
            t0 = time.time()
            sums, reps = symilp.orbit_sums(H, universe, k)
            log(f"run {run}: |H|={len(H)}, universe {len(universe)} -> {len(sums)} orbit sums ({time.time()-t0:.0f}s)")
            r = symilp.solve_orbits(sums, k, args.M, args.time, args.threads, False, poolilp.lower_bound(k))
            words = r["words"]
            ok = bool(words) and core.spans(words, core.u_power(k))
            rec = {"run": run, "k": k, "order": len(H), "n_orbits": len(sums), "status": r["status"], "n_words": len(words) if ok else None, "dual_bound": r["lower"], "wall": r["wall"]}
            log(f"  -> {rec['status']}: {rec['n_words']} words, dual {r['lower']:.2f}, {r['wall']:.0f}s")
            if ok:
                name = f"sym_k{k}_{uni.split('/')[-1].replace('.json', '')}_{'_'.join(g.replace(':', '').replace(',', '') for g in gens)}_{len(words)}w"
                core.save_json(os.path.join(RESULTS, name + ".json"), core.decomposition_record(k, words, {"method": f"symmetric ansatz MILP {run}", "status": r["status"], "dual_bound": r["lower"], "wall": r["wall"]}))
                rec["file"] = name + ".json"
                rec["profile"] = core.multiplicity_profile(words)
        except Exception as e:  # keep the batch going
            rec = {"run": run, "error": repr(e)}
            log(f"  -> error {e!r}")
        with open(out_path, "a") as f:
            f.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    main()

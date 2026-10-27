"""Lift a decomposition by pure powers: pool = {w (x) d^m : w in S, d a ray}
(6 |S| words), warm start S (x) V_m (|S| (m+1) words), pool MILP.

Usage: lift_batch.py --tag lifts --time 900 --threads 1 --runs "results/x.json:2" "results/y.json:1" ...
Each run is "<decomposition file>:<m>".  Results in results/lift_batch_<tag>.jsonl.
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

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--tag", type=str, default="lifts")
    ap.add_argument("--time", type=float, default=900.0)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--M", type=float, default=8.0)
    args = ap.parse_args()
    out_path = os.path.join(RESULTS, f"lift_batch_{args.tag}.jsonl")
    for run in args.runs:
        path, mstr = run.rsplit(":", 1)
        m = int(mstr)
        with open(path) as f:
            rec = json.load(f)
        S = rec["words"]
        k = len(S[0]) + m
        pool = [w + d * m for w in S for d in core.LETTERS]
        warm = [w + d * m for w in S for d in core.LETTERS[: m + 1]]
        tgt = core.u_power(k)
        assert core.spans(warm, tgt)
        r = poolilp.solve_pool(pool, k, M=args.M, time_limit=args.time, threads=args.threads, warm=warm)
        ok = bool(r.words) and core.spans(r.words, tgt)
        name = os.path.basename(path).replace(".json", "") + f"_x_pure{m}"
        out = {"run": run, "k": k, "pool_size": len(pool), "warm": len(warm), "status": r.status, "n_words": len(r.words) if ok else None, "dual_bound": r.lower, "wall": r.wall}
        log(f"{name}: k={k} pool {len(pool)} warm {len(warm)} -> {out['n_words']} ({r.status}, dual {r.lower}, {r.wall:.0f}s)")
        if ok:
            fn = f"lift_k{k}_{name}_{len(r.words)}w.json"
            core.save_json(os.path.join(RESULTS, fn), core.decomposition_record(k, r.words, {"method": f"lift pool ILP {run}", "status": r.status, "dual_bound": r.lower, "wall": r.wall}))
            out["file"] = fn
        with open(out_path, "a") as f:
            f.write(json.dumps(out) + "\n")


if __name__ == "__main__":
    main()

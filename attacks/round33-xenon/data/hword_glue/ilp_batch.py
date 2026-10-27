"""Sequential plain pool-ILP batch over pool files; one JSON line per run in
results/ilp_batch_<tag>.jsonl, every spanning solution saved.

Usage: ilp_batch.py --tag blocks --threads 2 --time-small 300 --time-large 900 --pools results/pools/blocks_k7_*.json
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
    ap.add_argument("--pools", nargs="+", required=True)
    ap.add_argument("--tag", type=str, default="batch")
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--time-small", type=float, default=300.0)
    ap.add_argument("--time-large", type=float, default=900.0)
    ap.add_argument("--small", type=int, default=100, help="pools up to this size get time-small")
    ap.add_argument("--M", type=float, default=8.0)
    args = ap.parse_args()
    out_path = os.path.join(RESULTS, f"ilp_batch_{args.tag}.jsonl")
    for path in args.pools:
        with open(path) as f:
            data = json.load(f)
        k, words = int(data["k"]), data["words"]
        name = os.path.basename(path).replace(".json", "")
        tgt = core.u_power(k)
        if not core.spans(words, tgt):
            rec = {"pool": name, "k": k, "pool_size": len(words), "spans": False}
            log(f"{name}: {len(words)} words do not span u^{k}")
        else:
            tl = args.time_small if len(words) <= args.small else args.time_large
            r = poolilp.solve_pool(words, k, M=args.M, time_limit=tl, threads=args.threads)
            ok = bool(r.words) and core.spans(r.words, tgt)
            rec = {"pool": name, "k": k, "pool_size": len(words), "spans": True, "status": r.status, "n_words": len(r.words) if ok else None, "dual_bound": r.lower, "wall": r.wall, "max_abs_coef": r.max_abs_coef}
            log(f"{name}: {len(words)} words -> {rec['n_words']} ({r.status}, dual {r.lower}, {r.wall:.0f}s)")
            if ok:
                fn = f"ilp_{name}_{len(r.words)}w.json"
                core.save_json(os.path.join(RESULTS, fn), core.decomposition_record(k, r.words, {"method": f"pool ILP {name}", "status": r.status, "dual_bound": r.lower, "wall": r.wall}))
                rec["file"] = fn
        with open(out_path, "a") as f:
            f.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    main()

"""Reweighted group-L1 driver over the full word space (or a pool file),
with MILP / local-search polishing of every support found.

Usage: python run_irls.py --k 6 --restarts 24 --workers 4 --threads 3
"""

from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import os
import random
import sys
import time
from typing import Any

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402
import l1  # noqa: E402
import localsearch  # noqa: E402
import poolilp  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def polish(words: list[str], k: int, ilp_time: float, threads: int) -> tuple[list[str], str]:
    """Shrink a spanning support: greedy removal, then MILP on support + neighbours."""
    tgt = core.u_power(k)
    cur = sorted(set(words))
    how = ""
    while True:
        smaller = localsearch.try_remove(cur, k)
        if smaller is None:
            break
        cur = smaller
        how = "+remove"
    pool = sorted(set(cur) | set(localsearch.neighbors(cur)))
    if len(pool) > 2500:
        rng = random.Random(len(cur))
        nb = localsearch.neighbors(cur)
        rng.shuffle(nb)
        pool = sorted(set(cur) | set(nb[: 2500 - len(cur)]))
    r = poolilp.solve_pool(pool, k, time_limit=ilp_time, threads=threads, warm=cur)
    if r.words and len(r.words) < len(cur) and core.spans(r.words, tgt):
        cur = sorted(r.words)
        how += "+ilp"
    return cur, how


def _job(args: tuple[Any, ...]) -> dict[str, Any]:
    k, pool, seed, spread, iters, eps, ilp_time, threads = args
    t0 = time.time()
    solver = l1.GroupL1(pool, k, threads=threads)
    words, hist = solver.irls(iters=iters, eps=eps, seed=seed, init_spread=spread)
    tgt = core.u_power(k)
    ok = core.spans(words, tgt)
    out: dict[str, Any] = {"seed": seed, "history": hist, "raw": len(words), "ok": ok, "wall": time.time() - t0}
    if ok:
        pw, how = polish(words, k, ilp_time, threads)
        out["words"] = pw
        out["n"] = len(pw)
        out["how"] = how
    out["wall"] = time.time() - t0
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--pool", type=str, default=None, help="JSON with 'words' list; default all 6^k words")
    ap.add_argument("--restarts", type=int, default=12)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--threads", type=int, default=3)
    ap.add_argument("--iters", type=int, default=12)
    ap.add_argument("--eps", type=float, default=1e-3)
    ap.add_argument("--spread", type=float, default=0.5)
    ap.add_argument("--ilp-time", type=float, default=300.0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--tag", type=str, default="")
    args = ap.parse_args()
    k = args.k
    os.makedirs(RESULTS, exist_ok=True)
    if args.pool:
        with open(args.pool) as f:
            pool = json.load(f)["words"]
    else:
        pool = core.all_words(k)
    log(f"k={k}: IRLS over {len(pool)} words, {args.restarts} restarts, {args.workers} workers x {args.threads} threads")
    jobs = [(k, pool, args.seed + r, 0.0 if r == 0 else args.spread, args.iters, args.eps, args.ilp_time, args.threads) for r in range(args.restarts)]
    ctx = mp.get_context("fork")
    results: list[dict[str, Any]] = []
    best: list[str] | None = None
    with ctx.Pool(args.workers) as p:
        for out in p.imap_unordered(_job, jobs):
            results.append(out)
            n = out.get("n")
            log(f"seed {out['seed']}: history {out['history']} raw {out['raw']} ok {out['ok']} -> {n} {out.get('how', '')} ({out['wall']:.0f}s)")
            if n is not None and (best is None or n < len(best)):
                best = out["words"]
                rec = core.decomposition_record(k, best, {"method": "irls" + out.get("how", ""), "seed": out["seed"]})
                tag = f"_{args.tag}" if args.tag else ""
                core.save_json(os.path.join(RESULTS, f"irls_k{k}{tag}.json"), rec)
                log(f"  NEW BEST {len(best)} words; profile {core.multiplicity_profile(best)}")
    tag = f"_{args.tag}" if args.tag else ""
    supports = [sorted(o["words"]) for o in results if o.get("words")]
    with open(os.path.join(RESULTS, f"pool_irls_k{k}{tag}.json"), "w") as f:
        json.dump({"k": k, "note": "irls supports", "supports": supports, "results": [{kk: v for kk, v in o.items() if kk != "words"} for o in results]}, f)
    log(f"done: best {len(best) if best else None}; sizes {sorted(len(s) for s in supports)}")


if __name__ == "__main__":
    main()

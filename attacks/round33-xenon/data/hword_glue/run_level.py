"""Level driver: build decompositions of u^{(x)k} from a pool at level k-1.

Steps
  1. orbit-expand the level-(k-1) pool (bounded sample of the symmetry group)
  2. gluing search over all pairs and ray pairs (glue.py)
  3. simulated annealing at sizes best-1, best-2, ... seeded from the glue
     results (multiprocessing, <= --workers processes)
  4. pool MILP (time-limited, warm-started) over the union of the best supports
     and their Hamming-1 neighbourhood
  5. write results/best_k{k}.json (verified) and results/pool_k{k}.json

Usage: python run_level.py --k 6 [--pool results/pool_k5.json] [--workers 12]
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
import glue  # noqa: E402
import localsearch  # noqa: E402
import poolilp  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def load_pool(path: str) -> list[list[str]]:
    with open(path) as f:
        data = json.load(f)
    return [list(s) for s in data["supports"]]


def save_pool(path: str, k: int, supports: list[list[str]], note: str) -> None:
    with open(path, "w") as f:
        json.dump({"k": k, "note": note, "supports": [sorted(s) for s in supports]}, f)


def _sa_job(args: tuple[Any, ...]) -> tuple[float, list[str], int, int]:
    words, k, n, cand, iters, seed, max_mult = args
    f, ws = localsearch.anneal(words, k, n, cand, iters=iters, seed=seed, max_mult=max_mult)
    return f, ws, n, seed


def run_sa(
    starts: list[list[str]],
    k: int,
    sizes: list[int],
    cand: list[str],
    iters: int,
    workers: int,
    restarts: int,
    max_mult: int | None,
    seed0: int,
) -> list[tuple[float, list[str], int]]:
    jobs = []
    s = seed0
    for n in sizes:
        for r in range(restarts):
            words = starts[r % len(starts)]
            jobs.append((words, k, n, cand, iters, s, max_mult))
            s += 1
    ctx = mp.get_context("fork")
    with ctx.Pool(workers) as pool:
        res = pool.map(_sa_job, jobs, chunksize=1)
    out = [(f, ws, n) for f, ws, n, _ in res]
    out.sort(key=lambda t: (t[2], t[0]))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--pool", type=str, default=None)
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--orbit", type=int, default=40, help="orbit samples per pool support")
    ap.add_argument("--max-pool", type=int, default=300)
    ap.add_argument("--glue-keep", type=int, default=200)
    ap.add_argument("--sa-iters", type=int, default=200000)
    ap.add_argument("--sa-restarts", type=int, default=0, help="0 disables SA (it never finds anything at k >= 5)")
    ap.add_argument("--ilp-pool", type=int, default=3000)
    ap.add_argument("--sa-depth", type=int, default=2, help="try sizes best-1 .. best-depth")
    ap.add_argument("--ilp-time", type=float, default=600.0)
    ap.add_argument("--ilp-threads", type=int, default=8)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--tag", type=str, default="")
    args = ap.parse_args()
    k = args.k
    os.makedirs(RESULTS, exist_ok=True)
    rng = random.Random(args.seed)
    t_start = time.time()
    tgt = core.u_power(k)

    # 1. pool at level k-1
    if args.pool:
        prev = load_pool(args.pool)
    elif k - 1 <= 5:
        prev = [core.vandermonde(k - 1)]
    else:
        prev = load_pool(os.path.join(RESULTS, f"pool_k{k-1}.json"))
    supports: dict[tuple[str, ...], list[str]] = {}
    for S in prev:
        for ws in core.orbit_sample(S, k - 1, args.orbit, rng, include_small=True):
            supports[tuple(ws)] = ws
        if len(supports) >= args.max_pool:
            break
    pool = [glue.Decomp.from_words(k - 1, ws) for ws in list(supports.values())[: args.max_pool]]
    log(f"k={k}: level-{k-1} pool {len(prev)} supports -> {len(pool)} after orbit expansion")

    # 2. glue
    t0 = time.time()
    glued = glue.glue_search(pool, max_results=args.glue_keep, slack=2)
    best_cnt = glued[0][0]
    log(f"glue: best {best_cnt} words ({glued[0][2]}); kept {len(glued)}; counts {sorted(set(g[0] for g in glued))}; {time.time()-t0:.1f}s")
    best_words = glued[0][1]
    wall = {"glue": time.time() - t0}
    method = "glue"

    # 3. simulated annealing below the glue count
    t0 = time.time()
    starts = [g[1] for g in glued[:50]]
    cand = sorted({w for g in glued[:50] for w in g[1]})
    sizes = [best_cnt - d for d in range(1, args.sa_depth + 1) if best_cnt - d >= poolilp.lower_bound(k)]
    sa_hits: list[list[str]] = []
    if sizes and args.sa_restarts > 0:
        for max_mult in (None,):
            res = run_sa(starts, k, sizes, cand, args.sa_iters, args.workers, args.sa_restarts, max_mult, args.seed * 1000)
            for f, ws, n in res:
                if f < 1e-8 and core.spans(ws, tgt):
                    sa_hits.append(ws)
            by_size: dict[int, float] = {}
            for f, ws, n in res:
                by_size[n] = min(by_size.get(n, 1e9), f)
            log(f"SA (max_mult={max_mult}): best objective per size {by_size}; hits {len(sa_hits)}")
    if sa_hits:
        sa_hits.sort(key=len)
        if len(sa_hits[0]) < len(best_words):
            best_words = sa_hits[0]
            method = "glue+SA"
    wall["sa"] = time.time() - t0

    # 4. pool MILP over the glue supports, the lift pool (every level-(k-1)
    #    pool word with one letter appended) and part of the neighbourhood
    t0 = time.time()
    top = [g[1] for g in glued] + sa_hits[:20]
    ilp_pool = {w for ws in top for w in ws}
    tails = sorted({w for D in pool for w in D.words})
    lift = [t + l for t in tails for l in core.LETTERS]
    rng.shuffle(lift)
    ilp_pool |= set(lift[: max(0, args.ilp_pool - len(ilp_pool))])
    nb = localsearch.neighbors(best_words)
    rng.shuffle(nb)
    ilp_pool |= set(nb[: max(0, args.ilp_pool - len(ilp_pool))])
    ilp_pool = sorted(ilp_pool)
    r = poolilp.solve_pool(ilp_pool, k, time_limit=args.ilp_time, threads=args.ilp_threads, warm=best_words)
    log(f"pool ILP over {len(ilp_pool)} words: {len(r.words)} words, status {r.status}, lower {r.lower}, {r.wall:.0f}s")
    if r.words and len(r.words) < len(best_words) and core.spans(r.words, tgt):
        best_words = r.words
        method += "+poolILP"
    wall["ilp"] = time.time() - t0

    # 5. save
    assert core.spans(best_words, tgt)
    rec = core.decomposition_record(
        k,
        best_words,
        {"method": method, "wall_seconds": wall, "total_wall": time.time() - t_start, "profile": core.multiplicity_profile(best_words)},
    )
    assert rec["residual"] < 1e-10
    tag = f"_{args.tag}" if args.tag else ""
    core.save_json(os.path.join(RESULTS, f"best_k{k}{tag}.json"), rec)
    keep = [best_words] + sa_hits + [g[1] for g in glued if g[0] <= best_cnt + 1]
    seen: dict[tuple[str, ...], list[str]] = {}
    for ws in keep:
        seen[tuple(sorted(ws))] = sorted(ws)
    save_pool(os.path.join(RESULTS, f"pool_k{k}{tag}.json"), k, list(seen.values())[:400], f"best {len(best_words)} via {method}")
    log(f"k={k}: BEST {len(best_words)} words via {method}; profile {core.multiplicity_profile(best_words)}; total {time.time()-t_start:.0f}s")


if __name__ == "__main__":
    main()

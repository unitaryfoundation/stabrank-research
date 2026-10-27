"""SA calibration: from random starts, how often does annealing at size n find
a decomposition of u^{(x)k}?  Usage: sa_calib.py k n restarts iters [max_mult]"""

from __future__ import annotations

import multiprocessing as mp
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402
import localsearch  # noqa: E402


def job(args: tuple[int, int, int, int, int | None]) -> tuple[int, float, list[str]]:
    k, n, seed, iters, mm = args
    f, ws = localsearch.anneal([], k, n, [], iters=iters, seed=seed, max_mult=mm, p_neighbor=1.0)
    return seed, f, ws


def main() -> None:
    k, n, restarts, iters = (int(a) for a in sys.argv[1:5])
    mm = int(sys.argv[5]) if len(sys.argv) > 5 else None
    t0 = time.time()
    with mp.get_context("fork").Pool(min(12, restarts)) as p:
        res = p.map(job, [(k, n, s, iters, mm) for s in range(restarts)])
    hits = 0
    for seed, f, ws in sorted(res, key=lambda t: t[1]):
        hit = f < 1e-8 and core.spans(ws, core.u_power(k))
        hits += hit
        print(f"seed {seed}: objective {f:.3e} {'HIT ' + ' '.join(ws) if hit else ''}", flush=True)
    print(f"k={k} n={n} max_mult={mm}: {hits}/{restarts} hits, {iters} iters each, {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()

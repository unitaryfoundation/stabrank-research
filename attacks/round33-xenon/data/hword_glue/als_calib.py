"""ALS calibration: random starts at (k, n); report hit rate.
Usage: als_calib.py k n restarts sweeps [max_mult] [workers]"""

from __future__ import annotations

import multiprocessing as mp
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import als  # noqa: E402
import core  # noqa: E402


def job(args: tuple[int, int, int, int, int | None]) -> tuple[int, float, list[str]]:
    k, n, seed, sweeps, mm = args
    f, ws = als.als_run(k, n, sweeps=sweeps, seed=seed, max_mult=mm)
    return seed, f, ws


def main() -> None:
    k, n, restarts, sweeps = (int(a) for a in sys.argv[1:5])
    mm = int(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] != "-" else None
    workers = int(sys.argv[6]) if len(sys.argv) > 6 else min(12, restarts)
    t0 = time.time()
    with mp.get_context("fork").Pool(workers) as p:
        res = p.map(job, [(k, n, s, sweeps, mm) for s in range(restarts)], chunksize=1)
    hits = 0
    for seed, f, ws in sorted(res, key=lambda t: t[1]):
        hit = f < 1e-8 and core.spans(ws, core.u_power(k))
        hits += hit
        print(f"seed {seed}: objective {f:.3e} {'HIT ' + ' '.join(ws) if hit else ''}", flush=True)
    print(f"k={k} n={n} max_mult={mm}: {hits}/{restarts} hits, {sweeps} sweeps each, {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()

"""Level 3 of the coincidence-free n_p = 2 chain (see search_w6_10_np2.py):
lift every canonical 8-word 5-qubit set U8 (results/np2_u8.json) with
first letters != p (multiplicity <= 2) and ask for a rank <= 2 remainder.
Parallel over (U8, p).  Usage: python np2_level3.py [nproc]
"""

from __future__ import annotations

import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

import hword as H
import latin_search as L
import rank3 as R

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")


def job(args: tuple[tuple[str, ...], str]) -> tuple[tuple[str, ...], str, list[tuple[str, ...]], float, str]:
    U, p = args
    t0 = time.time()
    M = np.stack([H.word_vector(w) for w in U], axis=1)
    if np.linalg.matrix_rank(M, tol=1e-9) < len(U):
        return U, p, [], time.time() - t0, "dependent"
    sols = [s for s in R.extend_by_n(U, p, 2, max_mult=2) if len(s) == 10]
    return U, p, sols, time.time() - t0, "ok"


def main() -> None:
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    u8 = [tuple(s) for s in json.load(open(os.path.join(RES, "np2_u8.json")))]
    jobs = [(U, p) for U in u8 for p in "0+-"]
    print(f"{len(jobs)} (U8, p) jobs, {nproc} processes", flush=True)
    t0 = time.time()
    found: list[tuple[str, ...]] = []
    dep = 0
    with mp.Pool(nproc) as pool:
        for i, (U, p, sols, dt, st) in enumerate(pool.imap_unordered(job, jobs, chunksize=4)):
            dep += st == "dependent"
            found += sols
            if sols:
                print(f"  FOUND {len(sols)} ten-word solutions from U8={U}, p={p}", flush=True)
                json.dump([list(s) for s in L.dedup(found)], open(os.path.join(RES, "np2_s10.json"), "w"), indent=1)
            if i % 100 == 0:
                print(f"  {i}/{len(jobs)} done ({dep} dependent skipped), {len(found)} found, {time.time()-t0:.0f}s", flush=True)
    can = L.dedup(found)
    print(f"level 3: {len(found)} solutions, {len(can)} up to symmetry, {dep} dependent U8 skipped, {time.time()-t0:.0f}s", flush=True)
    json.dump({"n_jobs": len(jobs), "dependent_skipped": dep, "solutions": [list(s) for s in can], "wall": time.time() - t0},
              open(os.path.join(RES, "np2_s10.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

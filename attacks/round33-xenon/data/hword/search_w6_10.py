"""Search for 10-word decompositions of u^{(x)6} (W_6 >= 10 is proven by
search_w6.py + pencil.py).  This covers the sub-case in which some column
has a letter p of multiplicity exactly 3 whose removal leaves seven distinct
tails: those tails form one of the 20 canonical 7-word 5-qubit spanning sets
T' (results/t7_sets.json), all linearly independent, so the lifted
coefficients are forced and the three p-words must expand a forced
remainder of word rank <= 3 (exact test, rank3.py).

Not covered here: multiplicity-4 columns (remainder of rank 4) and the
coincident-tail variants; those need rank-4 / pencil rank-3 tests.

Usage: python search_w6_10.py [nproc]
"""

from __future__ import annotations

import itertools
import json
import multiprocessing as mp
import os
import sys
import time

import hword as H
import latin_search as L
import rank3 as R

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")


def job(args: tuple[tuple[str, ...], str]) -> tuple[tuple[str, ...], str, list[tuple[str, ...]], float]:
    T, p = args
    t0 = time.time()
    sols = R.extend_by_n(T, p, 3, max_mult=3, verbose=False)
    return (T, p, sols, time.time() - t0)


def main() -> None:
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    t7 = [tuple(s) for s in json.load(open(os.path.join(RES, "t7_sets.json")))]
    jobs = [(T, p) for T in t7 for p in "0+-"]
    print(f"{len(jobs)} (T', p) jobs, {nproc} processes", flush=True)
    t0 = time.time()
    found: list[tuple[str, ...]] = []
    with mp.Pool(nproc) as pool:
        for i, (T, p, sols, dt) in enumerate(pool.imap_unordered(job, jobs)):
            found += sols
            print(f"  [{i+1}/{len(jobs)}] p={p} T'={T}: {len(sols)} solutions ({dt:.0f}s), total {time.time()-t0:.0f}s", flush=True)
            if sols:
                json.dump([list(s) for s in L.dedup(found)], open(os.path.join(RES, "w6_10word.json"), "w"), indent=1)
    can = L.dedup(found)
    print(f"10-word solutions: {len(found)}, {len(can)} up to symmetry, {time.time()-t0:.0f}s", flush=True)
    for s in can[:20]:
        c, res = H.exact_coefs(s, H.u_power(6))
        print("  ", s, f"res={res:.1e} maxc={max(abs(c)):.2f}")
    json.dump([list(s) for s in can], open(os.path.join(RES, "w6_10word.json"), "w"), indent=1)


if __name__ == "__main__":
    main()

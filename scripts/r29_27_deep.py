#!/usr/bin/env python3
"""Round 29 route 27, Section 4: deep decompositions of 1_{Lambda_2} at small n with EXACT
lattice depth.  Runs the character-family annealer of r29_27_cf.py in layer mode, collects
every distinct candidate with at most MMAX pieces and presented depth >= MINDEPTH, rebuilds it
exactly (r29_27_verify.build: identity checked at every point) and computes e_min(V, t).
Prints every candidate with e_min >= MINDEPTH as a 'DEEP' JSON line, and a histogram.
Usage: r29_27_deep.py n d j iters restarts seed MINDEPTH MMAX AFIX
"""
import json
import math
import sys

import numpy as np

from r29_27_cf import State, subset_table, score
from r29_27_verify import build
from r29_27_lib import check, lattice_report, presented_depth


def collect(n, d, j, iters, seed, mindepth, mmax, afix, pool, limit):
    rng = np.random.default_rng(seed)
    st = State(n, d, j, rng)
    if afix in ("E", "F"):
        st.x0 = 0
        st.rows = [1 | (1 << (i + 1)) for i in range(d)] if afix == "E" else [1 << i for i in range(d)]
        st.fixed = True
        st.refresh()
    tab = subset_table(j)
    cur, info = score(st, tab, "layer", mindepth)
    for it in range(iters):
        T = 2.0 * (0.05 / 2.0) ** (it / iters)
        undo = st.move()
        new, ninfo = score(st, tab, "layer", mindepth)
        if new <= cur or rng.random() < math.exp(-(new - cur) / T):
            cur, info = new, ninfo
            if cur <= mmax:
                cells = tuple(int(sum(int(q[i]) << t for t, q in enumerate(st.q)))
                              for i in range(1 << d))
                key = (info["mask"], cells, tuple(st.X.tolist()))
                if key not in pool and len(pool) < limit:
                    pool[key] = dict(mode="layer", obj=cur, info=info, state=st.dump())
        else:
            undo()


if __name__ == "__main__":
    n, d, j, iters, restarts, seed, mindepth, mmax = map(int, sys.argv[1:9])
    afix = sys.argv[9]
    CAP = int(sys.argv[10]) if len(sys.argv) > 10 else 4000
    pool = {}
    for r in range(restarts):
        collect(n, d, j, iters, seed * 1000 + r, mindepth, mmax, afix, pool,
                CAP * (r + 1) // restarts)
    print("candidates:", len(pool), flush=True)
    hist = {}
    for rec in pool.values():
        try:
            m, states, coeffs, tgt, nT = build(rec)
            assert check(states, coeffs, tgt) == 0
            rep = lattice_report(states, tgt)
        except (ValueError, AssertionError):
            hist["dependent/failed"] = hist.get("dependent/failed", 0) + 1
            continue
        key = (len(states), presented_depth(coeffs), rep["emin"], rep["amax"])
        hist[key] = hist.get(key, 0) + 1
        if rep["emin"] is not None and rep["emin"] >= mindepth:
            rec["exact"] = dict(M=len(states), emin=rep["emin"], exps=rep["exps"],
                                nsigma=rep["nsigma"])
            print("DEEP " + json.dumps(rec), flush=True)
    for k in sorted(hist, key=str):
        print("  (M, presented, e_min, a_max) =", k, ":", hist[k], flush=True)

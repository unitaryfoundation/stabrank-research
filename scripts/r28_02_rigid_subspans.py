#!/usr/bin/env python3
"""Round 28 route 02, part 4: is a_max(V) controlled by the rigid sub-spans of V?
For random stabilizer spans V on n qubits (dimension M) that are NOT rigid, compute exactly
  a_max(V), and  r(V) = max{ a_max(W) : W = span of an independent set of rays of V, W rigid },
where W is rigid iff the only rays of V lying in W are its spanning rays (rays of W are rays of V).
Report spans with a_max(V) > r(V) (the obstruction to a reduction S0131 => S0426 through sub-spans).
Usage: python3 scripts/r28_02_rigid_subspans.py n M iterations seed [kmin]
"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fractions import Fraction
from r26_04_amax import sigma_and_amax, GQ, pick_pivot_rows, I4
from r26_04_search import rand_flat, rand_phase, state_from


def ray_to_state(col, atom):
    """atom-pattern column (list of Gaussian ints in {0}u mu_4) -> int array state."""
    code = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}
    return np.array([code[col[a]] if col[a] != (0, 0) else -1 for a in atom], dtype=np.int64)


def gq_rank(rows):
    N = [[GQ(*e) for e in r] for r in rows]
    return len(pick_pivot_rows(N))


def rigid_subspan_max(res, M):
    """res: output of sigma_and_amax(..., return_sigma=True). Returns (r, best_dim, ndetails)."""
    sigma = res["sigma"]
    atom = res["atom"]
    S = len(sigma)
    best = -1
    bestinfo = None
    for d in range(2, M + 1):
        for sub in itertools.combinations(range(S), d):
            rows = [sigma[j] for j in sub]
            if gq_rank(rows) < d:
                continue
            # rigid iff no other ray of V lies in span(sub)
            rig = True
            for j in range(S):
                if j in sub:
                    continue
                if gq_rank(rows + [sigma[j]]) == d:
                    rig = False
                    break
            if not rig:
                continue
            states = [ray_to_state(sigma[j], atom) for j in sub]
            r = sigma_and_amax(states)
            if r["amax"] is not None and r["amax"] > best:
                best, bestinfo = r["amax"], (d, r["exps"], r["nsigma"])
    return best, bestinfo


if __name__ == "__main__":
    n, M, iters, seed = map(int, sys.argv[1:5])
    kmin = int(sys.argv[6 - 1]) if len(sys.argv) > 5 else max(0, n - 2)
    rng = random.Random(seed)
    hist = {}
    shown = 0
    for it in range(iters):
        cur = []
        for _ in range(M):
            f = rand_flat(n, rng, kmin=kmin)
            cur.append((f, rand_phase(len(f[1]), rng)))
        sts = [state_from(n, *c) for c in cur]
        try:
            res = sigma_and_amax(sts, return_sigma=True)
        except ValueError:
            continue
        if res["amax"] is None or res["nsigma"] == M or res["amax"] == 0:
            continue
        if res["nsigma"] > 14:
            continue
        r, info = rigid_subspan_max(res, M)
        key = (res["amax"], r)
        hist[key] = hist.get(key, 0) + 1
        if res["amax"] > r and shown < 12:
            shown += 1
            print("it %d: a_max(V)=%d exps=%s |Sigma|=%d  rigid-subspan max=%d %s" %
                  (it, res["amax"], res["exps"], res["nsigma"], r, info), flush=True)
            print("   STATES", [(f[0], list(f[1]), list(ph[0]), sorted(k for k, v in ph[1].items() if v))
                                for (f, ph) in cur], flush=True)
    print("histogram (a_max(V), rigid-subspan max) over non-rigid spans with a_max > 0:",
          dict(sorted(hist.items())))

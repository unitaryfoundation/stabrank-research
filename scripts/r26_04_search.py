#!/usr/bin/env python3
"""Round 26 route 04: randomised hill-climbing search for stabilizer spans of dimension M on n
qubits with large a_max (general flats, mu_4 phases).  Every reported value is recomputed by the
exact routine sigma_and_amax of r26_04_amax.py (the search itself is only a heuristic for finding
candidates; the numbers it reports are exact).
Usage: python3 scripts/r26_04_search.py n M iterations seed [singleflat]
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax
import numpy as np


def rand_flat(n, rng, kmin=0):
    k = rng.randint(kmin, n)
    # random k-dim linear subspace via random independent vectors
    basis = []
    lead = {}
    while len(basis) < k:
        v = rng.randrange(1, 1 << n)
        w = v
        while w:
            hb = w.bit_length() - 1
            if hb in lead:
                w ^= lead[hb]
            else:
                lead[hb] = w
                basis.append(v)
                break
    b = rng.randrange(1 << n)
    return b, basis


def rand_phase(k, rng):
    a = [rng.randrange(4) for _ in range(k)]
    B = {(i, j): rng.randrange(2) for i in range(k) for j in range(i + 1, k)}
    return a, B


def state_from(n, flat, phase):
    b, basis = flat
    a, B = phase
    k = len(basis)
    s = np.full(1 << n, -1, dtype=np.int64)
    for y in range(1 << k):
        x = b
        z = 0
        for j in range(k):
            if (y >> j) & 1:
                x ^= basis[j]
                z += a[j]
        for (i, j), bij in B.items():
            if bij and (y >> i) & 1 and (y >> j) & 1:
                z += 2
        s[x] = z % 4
    return s


def score(states):
    try:
        r = sigma_and_amax(states)
    except ValueError:
        return None, None
    if r["amax"] is None:
        return None, r
    return (r["amax"], sum(r["exps"])), r


def search(n, M, iters, seed, singleflat=False):
    rng = random.Random(seed)
    best_overall = None
    common = rand_flat(n, rng, kmin=n - 1)

    def newstate():
        if singleflat:
            return (common, rand_phase(len(common[1]), rng))
        f = rand_flat(n, rng, kmin=max(0, n - 2))
        return (f, rand_phase(len(f[1]), rng))

    cur = [newstate() for _ in range(M)]
    cs, _ = score([state_from(n, *c) for c in cur])
    for it in range(iters):
        if cs is None or rng.random() < 0.02:
            cur = [newstate() for _ in range(M)]
            cs, _ = score([state_from(n, *c) for c in cur])
            continue
        cand = list(cur)
        j = rng.randrange(M)
        if not singleflat and rng.random() < 0.5:
            f = cand[j][0]
            cand[j] = (f, rand_phase(len(f[1]), rng))
        else:
            cand[j] = newstate()
        sc, r = score([state_from(n, *c) for c in cand])
        if sc is not None and sc >= cs:
            cur, cs = cand, sc
            if best_overall is None or sc > best_overall[0]:
                best_overall = (sc, list(cand), r)
                print("it %d: a_max=%d ell=%d |Sigma|=%d exps=%s exps_B=%s" %
                      (it, sc[0], sc[1], r["nsigma"], r["exps"], r["exps_B"]), flush=True)
                print("   STATES", [(f[0], list(f[1]), list(ph[0]), sorted(k for k, v in ph[1].items() if v)) for (f, ph) in cand], flush=True)
    return best_overall


if __name__ == "__main__":
    n, M, iters, seed = map(int, sys.argv[1:5])
    sf = len(sys.argv) > 5 and sys.argv[5] == "singleflat"
    best = search(n, M, iters, seed, sf)
    print("BEST", best[0])
    for (f, ph) in best[1]:
        print("  flat b=%s basis=%s  phase a=%s B=%s" % (format(f[0], "0%db" % n), [format(v, "0%db" % n) for v in f[1]], ph[0], {k: v for k, v in ph[1].items() if v}))

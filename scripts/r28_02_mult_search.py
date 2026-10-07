#!/usr/bin/env python3
"""Round 28 route 02: randomised hill-climbing search for stabilizer spans of dimension M on n
qubits spanned by a basis of multiplicity <= mu (every point in at most mu supports), scored by
the exact a_max of r26_04_amax.sigma_and_amax (every reported number is exact; the search is
only a heuristic).  Tests the K <= 3 lattice lemma S0388.
Usage: python3 scripts/r28_02_mult_search.py n M mu iterations seed [kmin]
   kmin = minimal flat dimension of the random pieces (default 0).
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax
from r26_04_search import rand_flat, rand_phase, state_from
import numpy as np


def multiplicity(states):
    return int(sum((s >= 0).astype(np.int64) for s in states).max())


def score(states, mu):
    if multiplicity(states) > mu:
        return None, None
    try:
        r = sigma_and_amax(states)
    except ValueError:
        return None, None
    if r["amax"] is None:
        return None, r
    return (r["amax"], sum(r["exps"])), r


def search(n, M, mu, iters, seed, kmin=0):
    rng = random.Random(seed)
    best = None
    hist = {}

    def newstate():
        f = rand_flat(n, rng, kmin=kmin)
        return (f, rand_phase(len(f[1]), rng))

    def fresh():
        for _ in range(2000):
            cur = [newstate() for _ in range(M)]
            cs, r = score([state_from(n, *c) for c in cur], mu)
            if cs is not None:
                return cur, cs
        raise RuntimeError("no admissible start")

    cur, cs = fresh()
    for it in range(iters):
        if rng.random() < 0.02:
            cur, cs = fresh()
        cand = list(cur)
        j = rng.randrange(M)
        if rng.random() < 0.5:
            f = cand[j][0]
            cand[j] = (f, rand_phase(len(f[1]), rng))
        else:
            cand[j] = newstate()
        sts = [state_from(n, *c) for c in cand]
        sc, r = score(sts, mu)
        if sc is None:
            continue
        hist[sc[0]] = hist.get(sc[0], 0) + 1
        if sc >= cs:
            cur, cs = cand, sc
            if best is None or sc > best[0]:
                best = (sc, list(cand), r)
                print("it %d: a_max=%d ell=%d |Sigma|=%d exps=%s exps_B=%s mult=%d" %
                      (it, sc[0], sc[1], r["nsigma"], r["exps"], r["exps_B"], multiplicity(sts)), flush=True)
                print("   STATES", [(f[0], list(f[1]), list(ph[0]), sorted(k for k, v in ph[1].items() if v))
                                    for (f, ph) in cand], flush=True)
    print("histogram of exact a_max over admissible candidates:", dict(sorted(hist.items())), flush=True)
    return best


if __name__ == "__main__":
    n, M, mu, iters, seed = map(int, sys.argv[1:6])
    kmin = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    best = search(n, M, mu, iters, seed, kmin)
    print("BEST", best[0] if best else None)
    if best:
        for (f, ph) in best[1]:
            print("  flat b=%s basis=%s  phase a=%s B=%s" % (format(f[0], "0%db" % n), [format(v, "0%db" % n) for v in f[1]],
                                                            ph[0], {k: v for k, v in ph[1].items() if v}))

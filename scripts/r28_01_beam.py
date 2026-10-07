#!/usr/bin/env python3
"""Round 28 route 01: beam search over stabilizer spans on n qubits, exact a_max at every node.

Usage: python scripts/r28_01_beam.py n Mmax beam seed [sample [procs]]   (sample 0 = all states)
Level 1: 1_{A_k} for the coordinate flats A_k (WLOG under the monomial Clifford group, which is
the symmetry group of (L_V, L_S(V))).  Level M+1: every span of the beam is extended by every
stabilizer state (or `sample` random ones when given), scored by (a_max, sum of exponents,
-|Sigma|); the top `beam` distinct spans (distinct Sigma) survive.  All values exact.
"""
import os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r28_01_lib import all_states, state_of, sigma_and_amax

n, Mmax, beam, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
sample = int(sys.argv[5]) if len(sys.argv) > 5 else 0
procs = int(sys.argv[6]) if len(sys.argv) > 6 else 1
rng = random.Random(seed)
t0 = time.time()
pool = [state_of(n, b, bs, a, B) for (b, bs, a, B) in all_states(n)]
print("n=%d states=%d (%.1fs)" % (n, len(pool), time.time() - t0), flush=True)


def key_of(states):
    try:
        r = sigma_and_amax(states, return_sigma=True)
    except ValueError:
        return None, None
    if r["amax"] is None:
        return None, None
    sig = frozenset(tuple(c) for c in r["sigma"])
    return (r["amax"], sum(r["exps"]), -r["nsigma"]), (sig, r)


def describe(s):
    sup = [x for x in range(len(s)) if s[x] >= 0]
    return "supp%d@%s ph%s" % (len(sup), format(sup[0], "0%db" % n), "".join(str(int(s[x])) for x in sup))


level = []
for k in range(n + 1):
    s = np.array([0 if x < (1 << k) else -1 for x in range(1 << n)], dtype=np.int64)
    level.append(((0, 0, -1), [s]))
def extend(args):
    """all extensions of one span (by every pool state or a sample); returns dict sig -> (key, states, r)."""
    states, idx = args
    out = {}
    for i in idx:
        k, info = key_of(states + [pool[i]])
        if k is None:
            continue
        sig, r = info
        if sig not in out or out[sig][0] < k:
            out[sig] = (k, states + [pool[i]], r)
    return out


import multiprocessing
for M in range(2, Mmax + 1):
    cand = {}
    jobs = [(states, list(range(len(pool))) if not sample else rng.sample(range(len(pool)), sample)) for _, states in level]
    if procs > 1:
        with multiprocessing.get_context("fork").Pool(procs) as mp:
            results = mp.map(extend, jobs)
    else:
        results = [extend(j) for j in jobs]
    for out in results:
        for sig, val in out.items():
            if sig not in cand or cand[sig][0] < val[0]:
                cand[sig] = val
    ranked = sorted(cand.values(), key=lambda c: c[0], reverse=True)
    level = [(c[0], c[1]) for c in ranked[:beam]]
    hist = {}
    for c in ranked:
        hist[c[0][0]] = hist.get(c[0][0], 0) + 1
    print("M=%d candidates=%d amax histogram %s (%.0fs)" % (M, len(ranked), sorted(hist.items()), time.time() - t0), flush=True)
    for c in ranked[:3]:
        print("   key=%s exps=%s nsigma=%d K=%d" % (c[0], c[2]["exps"], c[2]["nsigma"], c[2]["K"]))
        for s in c[1]:
            print("      ", describe(s))
print("done %.0fs" % (time.time() - t0))

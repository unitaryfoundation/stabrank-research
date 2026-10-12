#!/usr/bin/env python3
"""Round 29 route 31: is chi(t) = 3 for an M = 6 fan vector t = |0>a + |1>b (6 qubits)?
chi(b) = 3 (S0180 exhaustive + explicit), so by S0373(4) (slices exchanged) chi(t) = 3 iff some
optimal decomposition b = sum c_j v_j lifts: a = sum c_j mu_j P_j v_j, mu_j in {0} u mu_4.
Step 1: ALL 3-dim stabilizer spans containing b (r28_03_spans.spans, M = 3, s1 over rays covering
a fixed x0 in supp b, reduced by the group D of diagonal Clifford phases fixing b, spans expanded
by D afterwards).  Step 2: every independent triple of every span, exact coefficients, all
129^3 twist lifts (r28_03_lift.lifts, hash meet-in-the-middle, exact verification).
Usage: python3 scripts/r29_31_b3.py file.json trial vecidx NPROC
"""
import sys, os, time, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from r29_31_stab5 import enum_stab_fast, keys, normalise
from r26_01_stab import exact_rank
from r28_03_spans import spans
from r28_03_lift import coefficients, lifts

S = None
B = None


def diag_group(b):
    """all exponent vectors f (mod 4, on 32 points) of diagonal Clifford phases i^f, f(x0) = 0,
    constant (= 0) on supp b."""
    xs = np.arange(32)
    bits = (xs[:, None] >> np.arange(5)[None, :]) & 1
    pairs = [(j, k) for j in range(5) for k in range(j + 1, 5)]
    lin = np.array(list(itertools.product(range(4), repeat=5)))           # 1024 x 5
    quad = np.array(list(itertools.product(range(2), repeat=10)))          # 1024 x 10
    mono = np.stack([bits[:, j] * bits[:, k] for j, k in pairs], 1)        # 32 x 10
    FL = lin @ bits.T                                                      # 1024 x 32
    FQ = 2 * (quad @ mono.T)                                               # 1024 x 32
    sup = np.nonzero(np.abs(b) > 0.5)[0]
    out = set()
    for i in range(1024):
        F = (FL[i][None, :] + FQ) % 4
        F = (F - F[:, [sup[0]]]) % 4
        ok = (F[:, sup] == 0).all(axis=1)
        for row in F[ok]:
            out.add(tuple(int(v) for v in row))
    return [np.array(f) for f in out]


def ray_perm(S, hs, order, k1, k2, d):
    new = normalise(S * d[None, :])
    a1, a2 = keys(new)
    hh = a1 * np.int64(1000003) + a2
    pos = np.searchsorted(hs, hh)
    ids = order[pos]
    assert (k1[ids] == a1).all() and (k2[ids] == a2).all()
    return ids


def work(chunk):
    return [sorted(int(i) for i in sig) for sig in spans(B, S, 3, s1_list=chunk)]

#!/usr/bin/env python3
"""Round 28 route 01: every real single-flat family of M = 6 phases on the flat F_2^3 whose
realised pattern set has L_V/L_B-exponent >= 6 (the only ones that could give a_max >= 6 > 2 log2 6),
with the exact a_max of each.  Round 26 (Computation 3.2) tested ONE bijection per 8-row class;
here all 5-subsets of the 63 nonzero quadratics-mod-constants on F_2^3 are enumerated (every
realisation, every bijection, 7-row and 6-row images included) and filtered through the list of
pattern sets with exponent >= 6 (recomputed as in scripts/r26_04_real_M6.py).
Usage: python scripts/r28_01_realM6_F23.py
"""
import itertools, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import smith_exponents, sigma_and_amax

M = 6
t0 = time.time()
ALL = list(range(1 << (M - 1)))


def expo(P):
    cols = [[(1, 0)] * len(P)] + [[((-1) ** ((p >> j) & 1), 0) for p in P] for j in range(M - 1)]
    ex = smith_exponents(cols)
    return ex[-1] if len(ex) == M else None


seen = set()
frontier = []
for rows in itertools.combinations(ALL[1:], M - 1):
    P = frozenset((0,) + rows)
    e = expo(sorted(P))
    if e is not None and e >= 6:
        seen.add(P); frontier.append(P)
while frontier:
    new = []
    for P in frontier:
        for r in ALL:
            if r not in P:
                Q = P | {r}
                if Q not in seen:
                    e = expo(sorted(Q))
                    if e is not None and e >= 6:
                        seen.add(Q); new.append(Q)
    frontier = new
# close under translation (P -> P xor c) so that the family need not contain the phase 1 at 0
deep = set()
for P in seen:
    for c in ALL:
        deep.add(frozenset(p ^ c for p in P))
print("pattern sets with exponent >= 6: %d (translation closure %d) %.0fs" % (len(seen), len(deep), time.time() - t0), flush=True)

# quadratics mod constants on F_2^3 as 8-bit truth tables (bit x = value at point x)
pts = range(8)
def tt(f):
    return sum(f(x) << x for x in pts)
mons = [tt(lambda x, j=j: (x >> j) & 1) for j in range(3)] + \
       [tt(lambda x, j=j, l=l: ((x >> j) & (x >> l)) & 1) for j in range(3) for l in range(j + 1, 3)]
import functools
quads = sorted({functools.reduce(lambda u, w: u ^ w, (m for k, m in enumerate(mons) if (c >> k) & 1), 0) for c in range(1, 64)} - {0})
assert len(quads) == 63 and all(bin(q).count("1") % 2 == 0 for q in quads)
Q = np.array(quads, dtype=np.int64)
count = 0
hits = []
for combo in itertools.combinations(range(63), 5):
    q = [quads[i] for i in combo]
    P = frozenset(sum(((q[j] >> x) & 1) << j for j in range(5)) for x in pts)
    count += 1
    if P in deep:
        hits.append((combo, P))
print("5-subsets %d, with deep image %d (%.0fs)" % (count, len(hits), time.time() - t0), flush=True)
hist = {}
for combo, P in hits:
    states = [np.zeros(8, dtype=np.int64)] + [np.array([2 * ((quads[i] >> x) & 1) for x in pts], dtype=np.int64) for i in combo]
    r = sigma_and_amax(states)
    key = (len(P), r["amax"], tuple(r["exps"]), r["nsigma"])
    hist[key] = hist.get(key, 0) + 1
for k in sorted(hist):
    print("   |P|=%d a_max=%s exps=%s |Sigma|=%d : %d families" % (k[0], k[1], list(k[2]), k[3], hist[k]))
print("max a_max over all deep realisations:", max(k[1] for k in hist) if hist else None, "%.0fs" % (time.time() - t0))

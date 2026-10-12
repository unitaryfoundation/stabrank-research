#!/usr/bin/env python3
"""Round 29 route 25: S0941 on F_2^3, own code.  uv run --with numpy python scripts/r29_25_f23.py
A real family on A = F_2^3, normalised tau_1 = 1, q_l(0) = 0, is a quadratic map Phi : F_2^3 -> F_2^5
with Phi(0) = 0, determined freely by its values on e1, e2, e3, e12, e13, e23 (Phi(e123) = XOR of the
six).  For each deep class representative P: all maps with image exactly P.  Families (unordered
5-sets of columns) = sum_P N(P) / 5!.  a_max = 0 iff rho_2(V) = 6 (S0103: number of vanishing
elementary divisors = F_2-rank of the supports of Sigma(V)); Sigma(V) from the 1080 own 3-qubit rays."""
import itertools, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_25_deep import deep_sets, canon  # noqa: E402
from r29_25_lib import all_states, to_complex  # noqa: E402
from r26_04_amax import sigma_and_amax  # noqa: E402

t0 = time.time()
deep, _, _ = deep_sets()
cls = {}
for P in deep:
    cls.setdefault(canon(P), []).append(P)
print("deep sets %d, classes %d (%.0fs)" % (len(deep), len(cls), time.time() - t0))
S = to_complex(all_states(3))
supp = [sum(1 << x for x in range(8) if abs(r[x]) > 0.5) for r in S]


def f2rank(masks):
    basis = {}
    for m in masks:
        while m:
            h = m.bit_length() - 1
            if h not in basis:
                basis[h] = m
                break
            m ^= basis[h]
    return len(basis)


total, fams = 0, {}
for rep, members in sorted(cls.items()):
    P = np.array(rep)
    inP = np.zeros(32, dtype=bool)
    inP[P] = True
    full = sum(1 << int(p) for p in P)
    G = np.array(list(itertools.product(P, repeat=6)), dtype=np.int64)  # s1 s2 s3 p12 p13 p23
    w = np.bitwise_xor.reduce(G, axis=1)
    phi = np.stack([np.zeros(len(G), dtype=np.int64), G[:, 0], G[:, 1], G[:, 3], G[:, 2], G[:, 4], G[:, 5], w], 1)
    mask = np.bitwise_or.reduce(np.int64(1) << phi, axis=1)
    good = phi[inP[w] & (mask == full)]
    total += len(members) * len(good)
    for row in good:
        cols = frozenset(sum(((int(row[x]) >> j) & 1) << x for x in range(8)) for j in range(5))
        fams.setdefault(cols, len(rep))
print("ordered maps onto deep sets: %d = 120 x %s families; distinct families from the reps: %d (%.0fs)"
      % (total, total / 120, len(fams), time.time() - t0))
hist, sample = {}, []
for cols, size in fams.items():
    B = np.array([np.ones(8)] + [[(-1.0) ** (c >> x & 1) for x in range(8)] for c in sorted(cols)])
    _, sv, vh = np.linalg.svd(B)
    assert sv[-1] > 1e-9
    W = vh[6:].conj().T  # orthogonal complement of V (8 x 2)
    inV = np.nonzero(np.linalg.norm(S @ W.conj(), axis=1) < 1e-9)[0]
    rho2 = f2rank([supp[i] for i in inV])
    key = (size, len(inV), rho2 == 6)
    hist[key] = hist.get(key, 0) + 1
    if len(sample) < 40:
        sample.append(cols)
print("(|P|, |Sigma|, a_max = 0):", dict(sorted(hist.items())), "(%.0fs)" % (time.time() - t0))
ex = [sigma_and_amax([np.zeros(8, dtype=np.int64)] + [np.array([2 * (c >> x & 1) for x in range(8)]) for c in sorted(cols)])
      for cols in sample]
print("cross-check sigma_and_amax on %d families: a_max values %s, |Sigma| %s" %
      (len(ex), sorted({r["amax"] for r in ex}), sorted({r["nsigma"] for r in ex})))

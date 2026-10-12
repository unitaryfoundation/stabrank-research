#!/usr/bin/env python3
"""Round 29 route 25: realisations of the classes J and K (no injective 3-projection) on F_2^4.
uv run --with numpy python scripts/r29_25_jk.py NSAMPLE SEED
Same free parametrisation as r29_25_f24.py (Phi(0) = 0, values on e_i and e_i + e_j free, the rest
forced by degree <= 2).  Exact a_max by sigma_and_amax on a random sample; one a_max = 2 example
printed with its five quadratics (truth tables, bit x = value at x) and atom sizes."""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_25_deep import canon  # noqa: E402
from r26_04_amax import sigma_and_amax  # noqa: E402

nsample, seed = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
J = canon([0] + [31 ^ (1 << j) for j in range(5)])
K = canon([0, 3, 5, 9, 17, 30])
pairs = list(itertools.combinations(range(4), 2))
bit = lambda x, j: x >> j & 1
gens = [[x ^ (bit(x, j) << i) for x in range(16)] for i, j in itertools.permutations(range(4), 2)]
orbit_rep = {}


def rep_of(q):
    if q not in orbit_rep:
        orb, todo = {q}, [q]
        while todo:
            u = todo.pop()
            for g in gens:
                v = sum(bit(u, g[x]) << x for x in range(16))
                if v not in orb:
                    orb.add(v)
                    todo.append(v)
        m = min(orb)
        for u in orb:
            orbit_rep[u] = m
    return orbit_rep[q]
for name, P in (("J", J), ("K", K)):
    Pa = np.array(P)
    inP = np.zeros(32, dtype=bool)
    inP[Pa] = True
    full = sum(1 << int(p) for p in P)
    S1 = np.array(list(itertools.product(Pa, repeat=4)), dtype=np.int64)
    P6 = np.array(list(itertools.product(Pa, repeat=6)), dtype=np.int64)
    found = []
    for s in S1:
        phi = np.zeros((len(P6), 16), dtype=np.int64)
        for i in range(4):
            phi[:, 1 << i] = s[i]
        for c, (i, j) in enumerate(pairs):
            phi[:, (1 << i) | (1 << j)] = P6[:, c]
        for x in range(16):
            if bin(x).count("1") >= 3:
                bits = [i for i in range(4) if x >> i & 1]
                v = np.zeros(len(P6), dtype=np.int64)
                for k in ((1, 2) if len(bits) == 3 else (2,)):  # degree <= 2: f(e_ijk) = sum f_i + sum f_ij, f(1111) = sum f_ij
                    for sub in itertools.combinations(bits, k):
                        v ^= phi[:, sum(1 << i for i in sub)]
                phi[:, x] = v
        ok = inP[phi].all(axis=1) & (np.bitwise_or.reduce(np.int64(1) << phi, axis=1) == full)
        found.extend(phi[ok])
    found = np.array(found)
    print("%s = %s: maps F_2^4 -> P onto, Phi(0)=0: %d" % (name, [format(p, "05b") for p in P], len(found)))
    col0 = [sum((int(phi[x]) & 1) << x for x in range(16)) for phi in found]
    red = [i for i, q in enumerate(col0) if rep_of(q) == q]  # column 0 reduced to its GL(4,2)-orbit rep
    print("   GL(4,2)-reduced (column 0 = least element of its orbit): %d" % len(red))
    hist, ex = {}, None
    for i in (red if nsample == 0 else rng.choice(red, min(nsample, len(red)), replace=False)):
        phi = found[i]
        qs = [[int(phi[x]) >> j & 1 for x in range(16)] for j in range(5)]
        codes = [np.zeros(16, dtype=np.int64)] + [np.array([2 * v for v in q]) for q in qs]
        r = sigma_and_amax(codes)
        hist[r["amax"]] = hist.get(r["amax"], 0) + 1
        if r["amax"] == 2 and ex is None:
            ex = (["".join(map(str, q)) for q in qs], [int((phi == p).sum()) for p in P], r["exps"], r["nsigma"])
    print("   sampled %d: a_max histogram %s" % (sum(hist.values()), dict(sorted(hist.items()))))
    if ex:
        print("   example a_max=2: q_1..q_5 (values at x=0..15) %s; atom sizes over P %s; exps %s |Sigma| %d" % ex)

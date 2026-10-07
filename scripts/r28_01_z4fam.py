#!/usr/bin/env python3
"""Round 28 route 01: Z4-character families with THIN index set S on one flat.
V = span{ i^{sigma . Phi} 1_A : sigma in S },  Phi = (u_1, u_2) : A = F_2^n -> Z4^2 Clifford exponents
(u_j = lambda_j + 2 q_j, lambda_j affine Z4-valued, q_j quadratic), S subset Z4^2 with 0 in S, |S| = M.
For each random (u_1, u_2) every S of size M containing 0 is tested exactly (so both thin images
Phi(A) and thin index sets S are covered).  Also runs the r = 1 case with S subset Z4 (M <= 4).
Usage: python scripts/r28_01_z4fam.py n M trials seed
"""
import itertools, os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import sigma_and_amax

n, M, trials, seed = map(int, sys.argv[1:5])
rng = random.Random(seed)
t0 = time.time()
N = 1 << n


def rand_exponent():
    a = [rng.randrange(4) for _ in range(n)]
    B = {(j, l): rng.randrange(2) for j in range(n) for l in range(j + 1, n)}
    u = np.zeros(N, dtype=np.int64)
    for x in range(N):
        z = sum(a[j] for j in range(n) if (x >> j) & 1)
        z += 2 * sum(b for (j, l), b in B.items() if (x >> j) & 1 and (x >> l) & 1)
        u[x] = z % 4
    return u


Z42 = [(a, b) for a in range(4) for b in range(4)]
best = (-1, None)
hist = {}
for trial in range(trials):
    u1, u2 = rand_exponent(), rand_exponent()
    image = {(int(u1[x]), int(u2[x])) for x in range(N)}
    for rest in itertools.combinations([s for s in Z42 if s != (0, 0)], M - 1):
        S = [(0, 0)] + list(rest)
        states = [np.array([(s[0] * u1[x] + s[1] * u2[x]) % 4 for x in range(N)], dtype=np.int64) for s in S]
        try:
            r = sigma_and_amax(states)
        except ValueError:
            continue
        if r["amax"] is None:
            continue
        hist[r["amax"]] = hist.get(r["amax"], 0) + 1
        if r["amax"] > best[0]:
            best = (r["amax"], (S, sorted(image), r["exps"], r["nsigma"], r["K"], u1.tolist(), u2.tolist()))
            print("trial %d new best a_max=%d S=%s |image|=%d exps=%s |Sigma|=%d K=%d" % (trial, r["amax"], S, len(image), r["exps"], r["nsigma"], r["K"]), flush=True)
    if trial % 5 == 4:
        print("trial %d histogram %s (%.0fs)" % (trial, sorted(hist.items()), time.time() - t0), flush=True)
print("final histogram", sorted(hist.items()))
print("best", best[0], best[1][:5] if best[1] else None)
print("u1 =", best[1][5] if best[1] else None)
print("u2 =", best[1][6] if best[1] else None)
print("done %.0fs" % (time.time() - t0))

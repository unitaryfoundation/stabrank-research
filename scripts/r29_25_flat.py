#!/usr/bin/env python3
"""Round 29 route 25: random single-flat families, checks of S0420 and S0424.
uv run --with numpy python scripts/r29_25_flat.py NFAM SEED
S0420: a_max <= e_B := exp(L_V/L_B) <= v(d_M(N')) <= v(det N') - (M-2) (mu4), - 2(M-2) (real), N' a
nonsingular M-row submatrix of the atom-value matrix (own Bareiss / determinantal divisors).
S0424: full-image character families rho (-1)^{sigma . Phi}: e_B <= 2 ceil(log2 M)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_25_lib import gdet, gval, dd_exps  # noqa: E402
from r26_04_amax import sigma_and_amax  # noqa: E402

nfam, seed = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
G4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def rquad(n):
    c = rng.integers(0, 2, size=(n, n))
    return np.array([sum(c[j, l] * (x >> j & 1) * (x >> l & 1) for j in range(n) for l in range(j, n)) % 2
                     for x in range(1 << n)])


def check420(codes, real):
    M = len(codes)
    pats = sorted({tuple((int(c[x]) - int(codes[0][x])) % 4 for c in codes) for x in range(len(codes[0]))})
    rows, Np = [], []
    for p in pats:  # greedy nonsingular M-row submatrix
        cand = Np + [[1j ** e for e in p]]
        if np.linalg.matrix_rank(np.array(cand)) == len(cand):
            Np, rows = cand, rows + [p]
        if len(Np) == M:
            break
    Ng = [[G4[e] for e in p] for p in rows]
    vdet, ex = gval(gdet(Ng)), dd_exps(Ng)
    r = sigma_and_amax(codes)
    bound = vdet - (2 if real else 1) * (M - 2)
    ok = r["amax"] <= max(r["exps_B"]) <= ex[-1] <= bound
    return ok, (r["amax"], max(r["exps_B"]), ex[-1], bound)


bad, stats = 0, {}
for t in range(nfam):
    n, M, real = int(rng.integers(3, 6)), int(rng.integers(2, 6)), bool(rng.integers(0, 2))
    codes = [np.zeros(1 << n, dtype=np.int64)]
    while len(codes) < M:
        lam = np.zeros(n, dtype=np.int64) if real else rng.integers(0, 2, size=n)
        z = (2 * rquad(n) + np.array([int(np.dot(lam, [(x >> j) & 1 for j in range(n)])) for x in range(1 << n)])) % 4
        if all(np.any(z != c) for c in codes):
            codes.append(z)
    try:
        ok, vals = check420(codes, real)
    except ValueError:
        continue  # dependent family
    bad += (not ok)
    stats[(real, M)] = max(stats.get((real, M), (0,) * 4), vals)
print("S0420 random families: violations %d; max (a_max, e_B, v(d_M), bound) by (real, M):" % bad,
      dict(sorted(stats.items())))
bad, worst = 0, {}
for t in range(nfam):
    n, r = 5, 3
    while True:
        Q = [rquad(n) for _ in range(r)]
        Phi = [sum(Q[j][x] << j for j in range(r)) for x in range(1 << n)]
        if len(set(Phi)) == 1 << r:
            break
    M = int(rng.integers(2, 9))
    S = rng.choice(1 << r, M, replace=False)
    rho = 2 * rquad(n) + np.array([x & 1 for x in range(1 << n)]) * int(rng.integers(0, 2))
    codes = [(rho + 2 * np.array([bin(int(s) & Phi[x]).count("1") % 2 for x in range(1 << n)])) % 4 for s in S]
    res = sigma_and_amax(codes)
    eB = max(res["exps_B"])
    bad += eB > 2 * math.ceil(math.log2(M))
    worst[M] = max(worst.get(M, 0), eB)
print("S0424 random full-image families (n=5, r=3): violations %d; max e_B by M: %s; bound 2ceil(log2 M): %s"
      % (bad, dict(sorted(worst.items())), {M: 2 * math.ceil(math.log2(M)) for M in sorted(worst)}))

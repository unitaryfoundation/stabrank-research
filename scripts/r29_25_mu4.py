#!/usr/bin/env python3
"""Round 29 route 25: S0425 re-derived with own code.  uv run --with numpy python scripts/r29_25_mu4.py
eps(P) = v(d_M) = v(D_M) - v(D_{M-1}), D_k = min varpi-valuation of the k x k minors (determinantal
divisors over the DVR R), minors by batched numpy determinants rounded to Gaussian integers (entries
have modulus 1 and |minor| <= 16, so rounding is exact).  Real part: normalised +-1 matrices of
orders 4 and 5.  mu4 part: all P containing 0 with eps >= 5, then the mod-2 realisability filter."""
import itertools
import numpy as np

UNIT = np.array([1, 1j, -1, -1j])


def vval(z):
    """varpi-valuation of an array of Gaussian integers (complex, rounded); 99 for 0."""
    a = np.rint(z.real).astype(np.int64)
    b = np.rint(z.imag).astype(np.int64)
    out = np.zeros(a.shape, dtype=np.int64)
    zero = (a == 0) & (b == 0)
    a, b = np.where(zero, 1, a), np.where(zero, 0, b)
    for _ in range(12):
        both = (a % 2 == 0) & (b % 2 == 0)
        out += 2 * both
        a, b = np.where(both, a // 2, a), np.where(both, b // 2, b)
    out += ((a - b) % 2 == 0)
    return np.where(zero, 99, out)


def eps(mat):
    """mat: (..., K, M) complex.  Returns v(D_M) - v(D_{M-1}) (99 - .. if singular)."""
    K, M = mat.shape[-2:]
    DM = np.min(np.stack([vval(np.linalg.det(mat[..., list(r), :])) for r in itertools.combinations(range(K), M)]), axis=0)
    D1 = np.min(np.stack([vval(np.linalg.det(mat[..., list(r), :][..., list(c)]))
                          for r in itertools.combinations(range(K), M - 1)
                          for c in itertools.combinations(range(M), M - 1)]), axis=0)
    return np.where(DM >= 99, -1, DM - D1)


for M in (4, 5):  # real normalised +-1 matrices: first row and column all ones
    signs = np.array(list(itertools.product((1.0, -1.0), repeat=(M - 1) ** 2))).reshape(-1, M - 1, M - 1)
    mats = np.ones((len(signs), M, M), dtype=complex)
    mats[:, 1:, 1:] = signs
    e = eps(mats)
    print("real order %d: normalised matrices %d, nonsingular %d, max varpi-exponent of d_M: %d"
          % (M, len(mats), int((e >= 0).sum()), int(e.max())))
ALL = list(itertools.product(range(4), repeat=3))
rowv = lambda p: np.concatenate([[1], UNIT[list(p)]])
seeds = list(itertools.combinations(range(1, 64), 3))
mats = np.array([[rowv(ALL[0])] + [rowv(ALL[i]) for i in s] for s in seeds])
e = eps(mats)
print("mu4 order 4 (row 0 = 000): 4-row sets %d, nonsingular %d, max exponent %d, exponent >= 5: %d"
      % (len(seeds), int((e >= 0).sum()), int(e.max()), int((e >= 5).sum())))
deep = {frozenset([0] + list(s)) for s, x in zip(seeds, e) if x >= 5}
seen, frontier = set(deep), list(deep)
while frontier:
    new = []
    for P in frontier:
        for r in range(64):
            Q = P | {r}
            if r in P or Q in seen:
                continue
            if eps(np.array([rowv(ALL[i]) for i in sorted(Q)]))[()] >= 5:
                seen.add(Q)
                new.append(Q)
    frontier = new
print("all P containing 0 with exponent >= 5: %d, sizes %s" % (len(seen), sorted({len(P) for P in seen})))


def affine_mod2(P):
    S = {tuple(c % 2 for c in ALL[i]) for i in P}
    p0 = next(iter(S))
    D = {tuple((a - b) % 2 for a, b in zip(p, p0)) for p in S}
    return all(tuple((x + y) % 2 for x, y in zip(a, b)) in D for a in D for b in D)


aff = [P for P in seen if affine_mod2(P)]
inj = [P for P in aff if len(P) == 4 and len({tuple(c % 2 for c in ALL[i]) for i in P}) == 4]
print("with P mod 2 an affine subspace: %d; of these |P| = 4 with injective reduction: %d" % (len(aff), len(inj)))

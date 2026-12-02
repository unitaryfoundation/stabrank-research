"""HALF_gen test: affine cost of supports of postselected-Clifford images of
|T>^{(x)a} (x) |R>^{(x)b}, with |T> = |0> + w|1>, |R> = |0> + sqrt2 |1>, w = e^{i pi/4}.

Same reduction as attacks/auto-S42094-half-cost/half_cost.py: every image is
kappa(z) F(phi(z)) with
  F(a, nu) = sum_{u in F_2^d} Psi(a + E u) i^{l.u} (-1)^{q(u) + nu.u},
Psi the product state (03-check-pair.md: the argument of S42095 Lemma 1 never
uses the form of Psi), and the zero set is invariant under the same translations,
so its cost is computed on the k-dimensional quotient R.
Arithmetic is exact in Z[w] (basis 1, w, w^2, w^3; w^4 = -1); sqrt2 = w - w^3.
Usage: half_gen.py mmax   (numpy); prints c(a, b) for all a + b <= mmax.
       half_gen.py --psi m nmax: factors Psi_n = (1+w)^n|+> + (1-w)^n|-> (the
       fusion of n T states, 03-check-pair.md), every multiset of m indices <= nmax.
"""
import itertools
import sys

import numpy as np

sys.path.insert(0, "attacks/auto-S42094-half-cost")
from half_cost import rref_subspaces, pivots, wht, make_tables, cost_mask  # noqa: E402

T1 = np.array([0, 1, 0, 0])
R1 = np.array([0, 1, 0, -1])
ONE = np.array([1, 0, 0, 0])


def mul(x, y):
    z = np.zeros(4, dtype=np.int64)
    for i in range(4):
        for j in range(4):
            z[(i + j) % 4] += (1 if i + j < 4 else -1) * x[i] * y[j]
    return z


def times_w(x, s):
    for _ in range(s):
        x = np.array([-x[3], x[0], x[1], x[2]])
    return x


def psi_table(a, b):
    """Psi8[y, s] = Psi(y) w^s as a 4-vector, y in F_2^k (bit j = coordinate j)."""
    k = a + b
    ones = [T1] * a + [R1] * b
    P = np.zeros((1 << k, 8, 4), dtype=np.int64)
    for y in range(1 << k):
        v = ONE
        for j in range(k):
            if y >> j & 1:
                v = mul(v, ones[j])
        for s in range(8):
            P[y, s] = times_w(v, s)
    return P


def zero_masks(k, E, Psi8):
    d = len(E)
    P = pivots(E, k)
    freec = [j for j in range(k) if j not in P]
    U = np.arange(1 << d)
    Eu = np.zeros(1 << d, dtype=np.int64)
    for i in range(d):
        Eu ^= ((U >> i) & 1) * E[i]
    reps = np.zeros(1 << (k - d), dtype=np.int64)
    for t, j in enumerate(freec):
        reps |= ((np.arange(1 << (k - d)) >> t) & 1) << j
    pc = np.vectorize(lambda v: bin(int(v)).count("1"))
    Y = reps[:, None] ^ Eu[None, :]                                  # (A, U)
    pairs = list(itertools.combinations(range(d), 2))
    Qm = np.arange(1 << len(pairs))
    Q = np.zeros((1 << len(pairs), 1 << d), dtype=np.int64)
    for s, (i, j) in enumerate(pairs):
        Q ^= ((Qm[:, None] >> s) & 1) * (((U >> i) & (U >> j)) & 1)[None, :]
    A = 1 << (k - d)
    idx = (np.arange(A)[:, None] | (np.arange(1 << d)[None, :] << (k - d)))
    weights = (np.uint64(1) << idx.astype(np.uint64))
    out = set()
    for l in range(1 << d):
        lu = pc(U & l) if d else np.zeros(1, dtype=np.int64)
        e = (2 * lu[None, None, :] + 4 * Q[:, None, :]) % 8           # (Q, 1, U)
        e = np.broadcast_to(e, (len(Q), A, 1 << d))
        Yb = np.broadcast_to(Y[None], e.shape)
        ch = np.moveaxis(Psi8[Yb, e], -1, 0).astype(np.int64)        # (4, Q, A, U)
        ch = wht(np.ascontiguousarray(ch))
        zero = np.all(ch == 0, axis=0)
        masks = np.bitwise_or.reduce(
            np.where(zero, weights[None], np.uint64(0)).reshape(len(Q), -1), axis=1)
        out.update(int(m) for m in np.unique(masks))
    return out


def run(a, b, cmax=4):
    k = a + b
    Psi8 = psi_table(a, b)
    H = make_tables(k)
    sets = set()
    for d in range(k + 1):
        for E in rref_subspaces(k, d):
            sets |= zero_masks(k, E, Psi8)
    hist = {}
    for Z in sets:
        c, _ = cost_mask(Z, k, H, cmax)
        if c is not None:
            hist[c] = hist.get(c, 0) + 1
    return max(hist), dict(sorted(hist.items())), len(sets)


def psi_n_amps(n):
    """Psi_n = (1+w)^n |+> + (1-w)^n |->, up to sqrt2: amplitudes at 0 and 1."""
    p, q = ONE, ONE
    for _ in range(n):
        p, q = mul(p, ONE + T1), mul(q, ONE - T1)
    return p + q, p - q


def run_factors(ns, cmax=4):
    """Same as run, with factors Psi_{n_1} (x) ... (x) Psi_{n_m}."""
    k = len(ns)
    amps = [psi_n_amps(n) for n in ns]
    Psi8 = np.zeros((1 << k, 8, 4), dtype=np.int64)
    for y in range(1 << k):
        v = ONE
        for j in range(k):
            v = mul(v, amps[j][y >> j & 1])
        for s in range(8):
            Psi8[y, s] = times_w(v, s)
    H = make_tables(k)
    sets = set()
    for d in range(k + 1):
        for E in rref_subspaces(k, d):
            sets |= zero_masks(k, E, Psi8)
    hist = {}
    for Z in sets:
        c, _ = cost_mask(Z, k, H, cmax)
        if c is not None:
            hist[c] = hist.get(c, 0) + 1
    return max(hist), dict(sorted(hist.items())), len(sets)


def zero_sum_packing(ns):
    """Max number of disjoint sub-multisets of ns, each with a signed sum 0."""
    ns = tuple(sorted(ns))
    m = len(ns)
    zs = [S for S in range(1, 1 << m)
          if any(sum(ns[j] * (1 - 2 * (e >> j & 1)) for j in range(m) if S >> j & 1) == 0
                 for e in range(1 << m))]

    def best(avail):
        return max([1 + best(avail & ~S) for S in zs if S & avail == S] + [0])
    return best((1 << m) - 1)


if __name__ == "__main__" and sys.argv[1] == "--psi":
    # half_gen.py --psi m nmax: every multiset of m indices n_j in 1..nmax
    m, nmax = int(sys.argv[2]), int(sys.argv[3])
    for ns in itertools.combinations_with_replacement(range(1, nmax + 1), m):
        c, hist, n = run_factors(list(ns))
        p = zero_sum_packing(ns)
        flag = "" if c <= m // 2 else "  <-- exceeds floor(m/2)"
        flag += "" if c == p else "  <-- differs from zero-sum packing"
        print(f"n={ns}: max cost {c}, floor(m/2)={m // 2}, zero-sum packing {p}, "
              f"{n} zero sets, histogram {hist}{flag}", flush=True)
elif __name__ == "__main__":
    mmax = int(sys.argv[1])
    for m in range(1, mmax + 1):
        for b in range(m + 1):
            c, hist, n = run(m - b, b)
            print(f"a={m - b} b={b}: max cost {c}, floor(m/2)={m // 2}, "
                  f"floor((a+2b)/2)={(m + b) // 2}, {n} zero sets, histogram {hist}",
                  flush=True)

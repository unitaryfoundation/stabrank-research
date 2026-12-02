"""Maximal affine cost c*(k) of supports of postselected-Clifford images of |T>^k.

Every image is kappa(z) F(phi(z)) with phi affine, where (README, run 15 Lemma 1)
  F(a, nu) = sum_{u in F_2^d} omega^{|a + E u|} i^{l.u} (-1)^{q(u) + nu.u},
E a basis of a subspace D of F_2^k, l in {0,1}^d, q quadratic without linear part.
Quotient reduction (README section 01): the zero set of F is invariant under the
d-dimensional translation group {(E v, (diag l + B_q) v)}, so its affine cost equals
the cost of its trace on the complement R = {(a, nu): a vanishes on d pivot
coordinates of E}, a k-dimensional space with coordinates (free bits of a, nu).
Zero test exact in Z[omega]: four integer channels after a Walsh transform in u.
Cost of a set G = F_2^k minus Z at g: least c with functionals f_1..f_c such that
every w in Z + g has some f_i(w) = 1 (branch on f with f(w0) = 1).
Usage: half_cost.py kmin kmax      (numpy)
"""
import itertools
import sys

import numpy as np


def rref_subspaces(k, d):
    """One basis (list of d ints) per d-dimensional subspace of F_2^k."""
    for piv in itertools.combinations(range(k), d):
        free = [[j for j in range(p + 1, k) if j not in piv] for p in piv]
        slots = [(i, j) for i in range(d) for j in free[i]]
        for bits in range(1 << len(slots)):
            rows = [1 << p for p in piv]
            for s, (i, j) in enumerate(slots):
                if bits >> s & 1:
                    rows[i] |= 1 << j
            yield rows


def pivots(E, k):
    """d coordinates on which the vectors E are independent."""
    d, chosen, basis = len(E), [], []
    for j in range(k):
        row = sum(((E[i] >> j) & 1) << i for i in range(d))
        for b in basis:
            row = min(row, row ^ b)
        if row:
            chosen.append(j)
            basis.append(row)
            basis.sort(reverse=True)
            if len(chosen) == d:
                break
    return chosen


def wht(x):
    """Walsh-Hadamard transform along the last axis (length a power of 2)."""
    n = x.shape[-1]
    h = 1
    while h < n:
        y = x.reshape(x.shape[:-1] + (n // (2 * h), 2, h))
        a, b = y[..., 0, :].copy(), y[..., 1, :].copy()
        y[..., 0, :], y[..., 1, :] = a + b, a - b
        x = y.reshape(x.shape)
        h *= 2
    return x


def zero_masks(k, E):
    """Bitmasks (over the k-dim quotient) of the zero sets for all l, q."""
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
    pc = lambda x: np.vectorize(lambda v: bin(int(v)).count("1"))(x)
    aE = pc(reps[:, None] ^ Eu[None, :])                       # (A, U)
    pairs = list(itertools.combinations(range(d), 2))
    Qm = np.arange(1 << len(pairs))
    Q = np.zeros((1 << len(pairs), 1 << d), dtype=np.int64)
    for s, (i, j) in enumerate(pairs):
        Q ^= ((Qm[:, None] >> s) & 1) * (((U >> i) & (U >> j)) & 1)[None, :]
    A = 1 << (k - d)
    # quotient index of (rep r, nu) is r | nu << (k - d)
    idx = (np.arange(A)[:, None] | (np.arange(1 << d)[None, :] << (k - d)))
    weights = (np.uint64(1) << idx.astype(np.uint64))           # (A, NU)
    out = set()
    for l in range(1 << d):
        lu = pc(U & l)
        e = (aE[None, :, :] + 2 * lu[None, None, :] + 4 * Q[:, None, :]) % 8
        ch = np.zeros((4,) + e.shape, dtype=np.int32)
        for r in range(4):
            ch[r] = (e == r).astype(np.int32) - (e == r + 4).astype(np.int32)
        ch = wht(ch)
        zero = np.all(ch == 0, axis=0)                          # (Q, A, NU)
        masks = np.bitwise_or.reduce(
            np.where(zero, weights[None], np.uint64(0)).reshape(len(Q), -1), axis=1)
        out.update(int(m) for m in np.unique(masks))
    return out


def make_tables(k):
    n = 1 << k
    H = [sum(1 << w for w in range(n) if bin(w & f).count("1") & 1) for f in range(n)]
    return H


def cost_mask(Z, k, H, cmax):
    """max over g outside Z of c_g, capped at cmax + 1; also the arg max g."""
    n = 1 << k
    full = (1 << n) - 1
    if Z == full:
        return None, None

    def ok(R, c):
        if R == 0:
            return True
        if c == 0:
            return False
        w0 = (R & -R).bit_length() - 1
        for f in range(1, n):
            if H[f] >> w0 & 1 and ok(R & ~H[f], c - 1):
                return True
        return False

    pts = [z for z in range(n) if Z >> z & 1]
    best, arg = -1, None
    for g in range(n):
        if Z >> g & 1:
            continue
        W = 0
        for z in pts:
            W |= 1 << (z ^ g)
        c = 0
        while c <= cmax and not ok(W, c):
            c += 1
        if c > best:
            best, arg = c, g
            if best > cmax:
                break
    return best, arg


def hull_dim(G, k):
    pts = [x for x in range(1 << k) if G >> x & 1]
    basis = []
    for x in pts[1:]:
        v = x ^ pts[0]
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return len(basis)


def main(kmin, kmax, cmax=4):
    for k in range(kmin, kmax + 1):
        H = make_tables(k)
        sets, nfun = set(), 0
        for d in range(k + 1):
            for E in rref_subspaces(k, d):
                sets |= zero_masks(k, E)
                nfun += (1 << d) * (1 << (d * (d - 1) // 2))
            print(f"k={k} d={d}: {len(sets)} distinct zero sets so far", flush=True)
        hist, wit = {}, None
        for Z in sorted(sets):
            c, g = cost_mask(Z, k, H, cmax)
            if c is None:
                continue
            hist[c] = hist.get(c, 0) + 1
            if wit is None or c > wit[0]:
                wit = (c, g, Z)
        c, g, Z = wit
        G = ((1 << (1 << k)) - 1) & ~Z
        print(f"k={k}: {nfun} functions, {len(sets)} distinct quotient zero sets, "
              f"cost histogram {dict(sorted(hist.items()))}, max {c}; witness g={g}, "
              f"Z={[z for z in range(1 << k) if Z >> z & 1]}, hull dim of G {hull_dim(G, k)}",
              flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))

"""Probe for the costing of an exact decision of S(7) <= 9 (S7_COSTING.md).

    python s7_probe.py [--count K] [--seed S] [--dims 0,1,...,7]

The excess-one search: nine stabilizer states spanning Sym_7 (dimension 8)
span a nine-dimensional space W = Sym_7 + C t_1 with t_1 one of them,
non-symmetric. The decision S(7) <= 9 is therefore: over every
non-symmetric stabilizer state t_1 (up to the symmetries of Sym_7), do the
stabilizer states inside W_1 = Sym_7 + C t_1 span W_1? This probe measures
the cost of the inner step on random t_1: it enumerates every stabilizer
state in W_1 by restricting to nine coordinates on which W_1 is
determined (each restriction is a vector in {0, 1, i, -1, -i}^9 up to a
scalar: (5^9 - 1)/4 = 488,281 candidates), reconstructs each candidate on
all 128 coordinates, and tests the stabilizer property exactly (affine
support, Z_4-quadratic phase) on the survivors of a floating filter. It
reports, per t_1, the seconds, the number of stabilizer states found in
W_1 (the 18 symmetric ones and t_1 always among them), the number of
non-symmetric companions, and the rank of all stabilizer states in W_1
(9 would be a spanning set of size 9, i.e. S(7) <= 9).

Random t_1: a uniformly random affine subspace of F_2^7 of the requested
dimension d (random full-rank d x 7 generator matrix, random offset) with
a random linear form l in Z_4^d and a random quadratic form q; the state
is i^{l.y} (-1)^{q(y)} on the coset.
"""
from __future__ import annotations

import argparse
import itertools
import sys
import time

import numpy as np

M = 7
DIM = 1 << M
WEIGHTS = np.array([bin(x).count("1") for x in range(DIM)])
UNITS = np.array([1, 1j, -1, -1j])


def random_affine(rng, d):
    while True:
        G = rng.integers(0, 2, size=(d, M))
        # rank over F_2
        A = G.copy()
        r = 0
        for c in range(M):
            piv = [i for i in range(r, d) if A[i, c]]
            if not piv:
                continue
            A[[r, piv[0]]] = A[[piv[0], r]]
            for i in range(d):
                if i != r and A[i, c]:
                    A[i] ^= A[r]
            r += 1
        if r == d:
            break
    a = rng.integers(0, 2, size=M)
    return G, a


def to_int(bits):
    return int("".join(str(int(b)) for b in bits), 2)


def random_state(rng, d):
    G, a = random_affine(rng, d)
    l = rng.integers(0, 4, size=d)
    q = rng.integers(0, 2, size=(d, d))
    v = np.zeros(DIM, dtype=complex)
    for y in itertools.product(range(2), repeat=d):
        y = np.array(y)
        x = (a + y @ G) % 2
        ph = (int(y @ l) + 2 * int(sum(q[i, j] * y[i] * y[j] for i in range(d) for j in range(i + 1, d)))) % 4
        v[to_int(x)] = UNITS[ph]
    return v


def is_stabilizer(v):
    """Exact test of a vector with entries in {0, 1, i, -1, -i} (as complex
    numbers rounded): affine support and Z_4-quadratic phase."""
    supp = np.flatnonzero(v)
    n = len(supp)
    if n == 0 or n & (n - 1):
        return False
    a = int(supp[0])
    V = sorted(int(x) ^ a for x in supp)
    Vset = set(V)
    # linear subspace test: closed under xor
    for x in V:
        for y in V:
            if (x ^ y) not in Vset:
                return False
    # basis by echelon
    basis = []
    for x in V:
        y = x
        for b in basis:
            y = min(y, y ^ b)
        if y:
            basis.append(y)
    d = len(basis)
    assert (1 << d) == n
    code = {1: 0, 1j: 1, -1: 2, -1j: 3}
    L = {}
    for x in supp:
        z = v[x] / v[a]
        key = complex(round(z.real), round(z.imag))
        if key not in code:
            return False
        L[int(x) ^ a] = code[key]
    l = [L[b] for b in basis]
    q = {}
    for i in range(d):
        for j in range(i + 1, d):
            diff = (L[basis[i] ^ basis[j]] - l[i] - l[j]) % 4
            if diff % 2:
                return False
            q[i, j] = diff // 2
    for ybits in itertools.product(range(2), repeat=d):
        y = 0
        for i in range(d):
            if ybits[i]:
                y ^= basis[i]
        ph = sum(l[i] * ybits[i] for i in range(d)) + 2 * sum(q[i, j] * ybits[i] * ybits[j] for (i, j) in q)
        if ph % 4 != L[y]:
            return False
    return True


def sym_basis():
    return np.array([(WEIGHTS == k).astype(complex) for k in range(M + 1)])


def coordinates(Bfull):
    """Nine coordinates on which the rows of Bfull (9 x 128) are determined."""
    cols = []
    for c in range(DIM):
        trial = cols + [c]
        if np.linalg.matrix_rank(Bfull[:, trial]) == len(trial):
            cols = trial
        if len(cols) == Bfull.shape[0]:
            return cols
    raise ValueError("rank deficient")


def candidates():
    """All vectors in {0, 1, i, -1, -i}^9 with first nonzero entry 1."""
    vals = np.array([0, 1, 1j, -1, -1j])
    idx = np.array(list(itertools.product(range(5), repeat=9)), dtype=np.int8)
    R = vals[idx]
    # first nonzero entry equal to 1
    nz = idx != 0
    has = nz.any(1)
    first = np.argmax(nz, axis=1)
    keep = has & (idx[np.arange(len(idx)), first] == 1)
    return R[keep]


def states_in(Bfull, R, cols):
    """Stabilizer states (as rounded vectors) in the span of the rows of Bfull."""
    B = Bfull[:, cols]
    Binv = np.linalg.inv(B)                        # restriction r = c @ B  =>  c = r @ inv(B)
    found = []
    for s in range(0, len(R), 65536):
        C = R[s:s + 65536] @ Binv
        T = C @ Bfull                                # (chunk, 128)
        A = np.abs(T)
        mx = A.max(1)
        nz = A > 1e-7
        cnt = nz.sum(1)
        # equal moduli on the support, power-of-two support
        ok = (np.abs(np.where(nz, A, mx[:, None]) - mx[:, None]).max(1) < 1e-7) & (cnt > 0) & ((cnt & (cnt - 1)) == 0)
        for i in np.flatnonzero(ok):
            t = T[i]
            j = np.flatnonzero(nz[i])[0]
            u = t / t[j]
            ur = np.rint(u.real) + 1j * np.rint(u.imag)
            if np.abs(u - ur).max() > 1e-7:
                continue
            if is_stabilizer(ur):
                found.append(ur)
    return found


def is_symmetric(v):
    for k in range(M + 1):
        vals = v[WEIGHTS == k]
        if np.abs(vals - vals[0]).max() > 1e-9:
            return False
    return True


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=3)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--dims", default="2,3,4,5,6,7")
    a = ap.parse_args(argv[1:])
    rng = np.random.default_rng(a.seed)
    t0 = time.time()
    R = candidates()
    print(f"{len(R)} candidate restrictions, {time.time() - t0:.1f}s", flush=True)
    S = sym_basis()
    for d in (int(v) for v in a.dims.split(",")):
        for n in range(a.count):
            t1 = random_state(rng, d)
            assert is_stabilizer(t1)
            if is_symmetric(t1):
                print(f"d={d} #{n}: symmetric t_1, skipped")
                continue
            Bfull = np.vstack([S, t1[None, :]])
            cols = coordinates(Bfull)
            t = time.time()
            found = states_in(Bfull, R, cols)
            sym = sum(1 for v in found if is_symmetric(v))
            assert sym == 18, sym                    # the eighteen symmetric stabilizer states lie in every W_1
            nonsym = [v for v in found if not is_symmetric(v)]
            rank = np.linalg.matrix_rank(np.array(found)) if found else 0
            print(f"d={d} #{n}: {len(found)} stabilizer states in W_1 ({sym} symmetric, {len(nonsym)} not), "
                  f"rank {rank}, {time.time() - t:.1f}s", flush=True)
    print(f"total {time.time() - t0:.0f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

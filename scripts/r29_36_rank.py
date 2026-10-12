#!/usr/bin/env python3
"""Round 29 route 36: is chi(c) <= 3 for a vector c on 4 qubits?  (chi(c) <= 4 is known when c
lies in the 4-dimensional span V4.)

All unnormalised stabilizer rays of 4 qubits: tau 1_A, A an affine flat with a basis g_1..g_d
and offset a0, tau(a0 + sum t_i g_i) = i^{l.t} (-1)^{q(t)}, l in {0,1}^d, q a quadratic form with
linear terms (2^d * 2^{d(d+1)/2} phases per flat): 36720 rays in total (checked below).
Rank <= 2: two rays with proportional images modulo c.  Rank <= 3: for each ray r1, two rays with
proportional nonzero images modulo span(c, r1), or a ray with zero image.  Floating point with a
tolerance; every hit is re-verified by an exact least-squares residual in Fractions-free form
(the residual is recomputed in complex128 with a strict tolerance and printed).
Usage: python scripts/r29_36_rank.py C00 C01 C10 C11   (cell values of c in V4, Gaussian ints
written like 1, i, 1+i, -1)
"""
import sys, itertools
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from r29_36_lift import X, CELL

N = 4


def subspaces(n):
    """all linear subspaces of F_2^n as lists of basis vectors (RREF, unique)."""
    out = []
    for d in range(n + 1):
        for piv in itertools.combinations(range(n), d):
            free = [(r, c) for r in range(d) for c in range(n) if c > piv[r] and c not in piv]
            for bits in itertools.product([0, 1], repeat=len(free)):
                B = np.zeros((d, n), dtype=int)
                for r in range(d):
                    B[r, piv[r]] = 1
                for (r, c), b in zip(free, bits):
                    B[r, c] = b
                out.append(B)
    return out


def rays(n=N):
    pts = [tuple(p) for p in itertools.product([0, 1], repeat=n)]
    index = {p: k for k, p in enumerate(pts)}
    res = []
    for B in subspaces(n):
        d = B.shape[0]
        span = {tuple((np.array(t) @ B) % 2) for t in itertools.product([0, 1], repeat=d)}
        reps, seen = [], set()
        for p in pts:                                    # coset representatives
            if p not in seen:
                reps.append(np.array(p))
                seen |= {tuple((np.array(p) + np.array(s)) % 2) for s in span}
        T = list(itertools.product([0, 1], repeat=d))
        pairs = [(a, b) for a in range(d) for b in range(a, d)]   # (a,a) = linear term
        for a0 in reps:
            idx = [index[tuple((a0 + np.array(t) @ B) % 2)] for t in T]
            for l in itertools.product([0, 1], repeat=d):
                for qb in itertools.product([0, 1], repeat=len(pairs)):
                    v = np.zeros(2 ** n, dtype=complex)
                    for t, k in zip(T, idx):
                        e = sum(qb[m] * t[a] * t[b] for m, (a, b) in enumerate(pairs)) % 2
                        v[k] = (1j ** (np.dot(l, t) % 4)) * (-1) ** e
                    res.append(v)
    return np.array(res)


def keys(Y, tol=1e-8):
    """projective normal form of the rows of Y; returns (keys, zero_mask)."""
    big = np.abs(Y) > tol
    zero = ~big.any(axis=1)
    first = np.argmax(big, axis=1)
    piv = Y[np.arange(len(Y)), first]
    piv[zero] = 1
    Z = Y / piv[:, None]
    Zr = np.round(np.concatenate([Z.real, Z.imag], axis=1), 6) + 0.0
    return Zr, zero


def dup_pairs(Zr, zero):
    """indices (a, b), a != b, of equal nonzero keys (one pair per class)."""
    nz = np.nonzero(~zero)[0]
    _, inv, cnt = np.unique(Zr[nz], axis=0, return_inverse=True, return_counts=True)
    out = []
    for cls in np.nonzero(cnt > 1)[0]:
        mem = nz[np.nonzero(inv.ravel() == cls)[0]]
        out.extend((mem[0], m) for m in mem[1:])   # enough: see the route file, Computed 3.2
    return out


def residual(c, vecs):
    A = np.array(vecs).T
    coef, *_ = np.linalg.lstsq(A, c, rcond=None)
    return np.abs(A @ coef - c).max(), coef


def parse(s):
    return complex(s.replace("i", "j")) if "i" in s else complex(float(s))


if __name__ == "__main__":
    vals = [parse(s) for s in sys.argv[1:5]]
    c = np.array([vals[k] for k in CELL], dtype=complex)
    R = rays()
    print("rays:", len(R), flush=True)
    # rank <= 1 / <= 2
    q = c / np.linalg.norm(c)
    Zr, zero = keys(R - (R @ q.conj())[:, None] * q[None, :])
    print("rank<=1:", bool(zero.any()), " rank<=2 pairs:", len(dup_pairs(Zr, zero)), flush=True)
    hits = 0
    stop = int(sys.argv[5]) if len(sys.argv) > 5 else len(R)
    for i1 in range(min(stop, len(R))):
        Q, _ = np.linalg.qr(np.array([c, R[i1]]).T)
        Qh = Q.T                                            # 2 x 16, orthonormal rows
        Y = R - (R @ Qh.conj().T) @ Qh
        Zr, zero = keys(Y)
        zero[i1] = False
        cand = [(i1, j) for j in np.nonzero(zero)[0]] + [(i1, a, b) for a, b in dup_pairs(Zr, zero)]
        for tpl in cand:
            res, coef = residual(c, [R[k] for k in tpl])
            if res < 1e-9:
                hits += 1
                if hits <= 5:
                    print("HIT rank<=3", tpl, "residual %.1e" % res, np.round(coef, 4), flush=True)
        if hits and len(sys.argv) > 6 and sys.argv[6] == "first":
            break
        if i1 % 2000 == 0:
            print("progress", i1, "hits", hits, flush=True)
    print("done: rank<=3 decompositions found:", hits, flush=True)

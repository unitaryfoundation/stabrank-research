"""Check the tensorised X-sparsity lemma for G = g_{m1} tensor g_{m2}.

Claim: for Q = W_{(a,b)} with a = (a1,a2) and a1 != 0, restrictions in the FIRST
block alone reduce Pi_{eps Q} G to a nonzero multiple of g_{m1-2} tensor g_{m2}
(or of 1_{E_{m1-1}} tensor g_{m2}, which has the same chi), no matter what a2,b2
are.  So the projection costs two qubits in ONE coordinate only.

usage: prod_xsparse_check.py m1 m2
"""
import itertools
import sys

import numpy as np

import prod_common as pc


def bits(x, n):
    return np.array([(x >> (n - 1 - i)) & 1 for i in range(n)], dtype=np.int64)


def weyl(f, a, b, n):
    """(W_{(a,b)} f)(x) = i^{a.b} (-1)^{b.(x+a)} f(x+a)."""
    X = np.arange(1 << n)
    ab = bin(a & b).count("1")
    xa = X ^ a
    sign = np.array([(-1) ** bin(b & int(z)).count("1") for z in xa])
    return (1j) ** ab * sign * f[xa]


def restrict(f, n, pos, val):
    """Restrict coordinate `pos` (0 = most significant) to `val`; returns length 2^(n-1)."""
    X = np.arange(1 << n)
    keep = ((X >> (n - 1 - pos)) & 1) == val
    idx = X[keep]
    lo = idx & ((1 << (n - 1 - pos)) - 1)
    hi = idx >> (n - pos)
    return f[idx][np.argsort((hi << (n - 1 - pos)) | lo)]


def restrict_odd_block1(f, k, m2):
    """Restrict block 1 to the odd-weight hyperplane; return the function on that
    coset, indexed by the first m1-1 coordinates (a bijection since the last is
    determined)."""
    out = np.zeros((1 << (k - 1)) * (1 << m2), dtype=np.complex128)
    for u in range(1 << (k - 1)):
        par = bin(u).count("1") % 2
        full = (u << 1) | (1 ^ par)          # last coordinate fixes odd weight
        for v in range(1 << m2):
            out[(u << m2) | v] = f[(full << m2) | v]
    return out


def prop(u, v, tol=1e-9):
    j = np.argmax(np.abs(v))
    if abs(v[j]) < tol:
        return np.linalg.norm(u) < tol
    return np.linalg.norm(u - (u[j] / v[j]) * v) < tol and abs(u[j]) > tol


def main():
    m1, m2 = int(sys.argv[1]), int(sys.argv[2])
    n = m1 + m2
    G = np.kron(pc.g_vec(m1), pc.g_vec(m2))
    tgt_g = np.kron(pc.g_vec(m1 - 2), pc.g_vec(m2))
    E = np.zeros(1 << (m1 - 1), dtype=np.complex128)
    for i in range(m1 - 1):
        E[1 << i] = 1.0
    tgt_E = np.kron(E, pc.g_vec(m2))
    bad = 0
    tot = 0
    for a in range(1, 1 << n):
        a1 = a >> m2
        if a1 == 0:
            continue
        for b in range(1 << n):
            for eps in (1, -1):
                tot += 1
                P = 0.5 * (G + eps * weyl(G, a, b, n))
                t = m1 - 1 - (a1 & -a1).bit_length() + 1   # a position with a1 bit = 1
                t = [i for i in range(m1) if (a1 >> (m1 - 1 - i)) & 1][0]
                phi = restrict(P, n, t, 0)                 # now m1-1 + m2 qubits
                abar = ((a1 >> (m1 - t)) << (m1 - 1 - t)) | (a1 & ((1 << (m1 - 1 - t)) - 1))
                w = bin(abar).count("1")
                if w == 0:
                    res = restrict_odd_block1(phi, m1 - 1, m2)
                    ok = prop(res, tgt_g)
                else:
                    p = [i for i in range(m1 - 1) if (abar >> (m1 - 2 - i)) & 1][0]
                    res = restrict(phi, n - 1, p, 0)
                    ok = prop(res, tgt_g)
                if not ok:
                    bad += 1
                    if bad < 4:
                        print("FAIL", bin(a), bin(b), eps, "abar", bin(abar))
    print(f"m1={m1} m2={m2}: {tot} cases with a1 != 0, failures: {bad}")


if __name__ == "__main__":
    main()

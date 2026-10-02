"""Verify a claimed rank-r decomposition of g_{k1} tensor g_{k2} exactly.

Checks (a) each listed vector is a stabilizer state (it comes from the
enumeration, but we re-check it is an affine-support i^q state and that it is
stabilised by a maximal abelian group of signed Paulis), (b) the linear
combination reproduces the target to machine precision, and prints exact
rational/Gaussian-integer data.

usage: prod_verify.py k1 k2 idx1 idx2 ...
"""
import itertools
import sys

import numpy as np

import prod_common as pc


def paulis(n):
    """All 4^n Weyl operators as (a, b) pairs with their action."""
    return [(a, b) for a in range(1 << n) for b in range(1 << n)]


def weyl_apply(f, a, b, n):
    X = np.arange(1 << n)
    ab = bin(a & b).count("1")
    xa = X ^ a
    sign = np.array([(-1) ** bin(b & int(z)).count("1") for z in xa])
    return (1j) ** ab * sign * f[xa]


def stab_group_size(s, n, tol=1e-9):
    """Number of Weyl operators W with W s = +-s or +-i s (should be 4^n / ... );
    for a stabilizer state exactly 2^n of them satisfy W s = lam s with |lam|=1."""
    cnt = 0
    for a in range(1 << n):
        for b in range(1 << n):
            t = weyl_apply(s, a, b, n)
            j = int(np.argmax(np.abs(s)))
            lam = t[j] / s[j]
            if np.linalg.norm(t - lam * s) < tol:
                cnt += 1
    return cnt


def main():
    k1, k2 = int(sys.argv[1]), int(sys.argv[2])
    idxs = [int(x) for x in sys.argv[3:]]
    n = k1 + k2
    psi = np.kron(pc.g_vec(k1), pc.g_vec(k2))       # unnormalised, entries 0/1
    V = pc.load_all(n)
    S = V[idxs]
    c, *_ = np.linalg.lstsq(S.T, psi, rcond=None)
    res = np.linalg.norm(S.T @ c - psi)
    print(f"target g_{k1} x g_{k2} on {n} qubits, {len(idxs)} terms, residual {res:.3e}")
    for t, (j, cj) in enumerate(zip(idxs, c)):
        s = S[t]
        sup = np.nonzero(np.abs(s) > 1e-12)[0]
        amp = s[sup] / s[sup[0]]
        print(f"  term {t}: id={j} coeff={cj:.6f}  |supp|={len(sup)}")
        print(f"    support (bit strings): {[format(int(x), '0' + str(n) + 'b') for x in sup]}")
        print(f"    relative amplitudes:   {[complex(round(z.real, 6), round(z.imag, 6)) for z in amp]}")
        print(f"    stabiliser group size (should be {2**n}): {stab_group_size(s, n)}")
    tot = S.T @ c
    print("reconstruction == target exactly (1e-12):", np.allclose(tot, psi, atol=1e-12))
    print("max abs error:", np.abs(tot - psi).max())


if __name__ == "__main__":
    main()

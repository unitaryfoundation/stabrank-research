"""R22: exact stabilizer fidelity of a flat non-negative target, via affine subspaces.

For psi = N^{-1/2} 1_L (flat, non-negative) and a stabilizer state s = 2^{-d/2} i^q 1_A,
  |<s,psi>|^2 = |sum_{x in A cap L} i^{-q(x)}|^2 2^{-d} / N  <=  |A cap L|^2 2^{-d} / N,
with equality for the trivial phase q = 0, which is always a legal stabilizer phase.
Hence  F(psi) = rho(L) / N  with  rho(L) = max over affine A of |A cap L|^2 2^{-dim A}.
(Proposition 4.1 of attacks/round7/22-robust-dicke.md.)

This script computes rho(L_k) exactly for L_k = {x in F_2^n : |x| = k} by enumerating
ALL affine subspaces of F_2^n: all linear subspaces in RREF, then all 2^n translates
at once by a Walsh-Hadamard XOR-convolution.

Usage:  python r22_fidelity.py NMAX [CHUNK]
Largest array printed before allocation.
"""
import sys
import numpy as np
from itertools import combinations


def rref_subspaces(n, d):
    """Yield every d-dimensional linear subspace of F_2^n as a numpy array of its 2^d points."""
    if d == 0:
        yield np.zeros(1, dtype=np.int64)
        return
    cols = list(range(n))
    for piv in combinations(cols, d):
        free = [[c for c in range(piv[i] + 1, n) if c not in piv] for i in range(d)]
        nfree = [len(f) for f in free]
        total = 1 << sum(nfree)
        for code in range(total):
            rows = np.zeros(d, dtype=np.int64)
            sh = 0
            ok = True
            for i in range(d):
                r = 1 << piv[i]
                for j, c in enumerate(free[i]):
                    if (code >> (sh + j)) & 1:
                        r |= 1 << c
                rows[i] = r
                sh += nfree[i]
            if not ok:
                continue
            # span
            pts = np.zeros(1 << d, dtype=np.int64)
            for i in range(d):
                half = 1 << i
                pts[half:2 * half] = pts[:half] ^ rows[i]
            yield pts


def wht(a):
    """In-place fast Walsh-Hadamard transform along the last axis (length a power of 2)."""
    h = 1
    m = a.shape[-1]
    while h < m:
        for i in range(0, m, 2 * h):
            x = a[..., i:i + h].copy()
            y = a[..., i + h:i + 2 * h].copy()
            a[..., i:i + h] = x + y
            a[..., i + h:i + 2 * h] = x - y
        h *= 2
    return a


def rho_for_n(n, chunk=20000, verbose=True):
    D = 1 << n
    w = np.array([bin(x).count("1") for x in range(D)], dtype=np.int64)
    out = {}
    hat_L = {}
    for k in range(n + 1):
        f = (w == k).astype(np.float64)
        hat_L[k] = wht(f.copy())
    best = {k: (0.0, None) for k in range(n + 1)}
    for d in range(0, n + 1):
        buf = []
        def flush(buf):
            if not buf:
                return
            B = len(buf)
            M = np.zeros((B, D), dtype=np.float64)
            for i, pts in enumerate(buf):
                M[i, pts] = 1.0
            wht(M)
            for k in range(n + 1):
                C = M * hat_L[k][None, :]
                wht(C)
                C /= D                      # C[i,p] = |(p+V_i) cap L_k|
                val = (C * C).max() * (2.0 ** (-d))
                if val > best[k][0] + 1e-12:
                    idx = np.unravel_index(np.argmax(C * C), C.shape)
                    best[k] = (val, (d, int(C[idx]), int(idx[1])))
        cnt = 0
        for pts in rref_subspaces(n, d):
            buf.append(pts)
            cnt += 1
            if len(buf) >= chunk:
                flush(buf)
                buf = []
        flush(buf)
        if verbose:
            print(f"  n={n} d={d}: {cnt} linear subspaces", flush=True)
    for k in range(n + 1):
        out[k] = best[k]
    return out


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    chunk = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    print(f"largest array: {chunk} x {1<<nmax} float64 = "
          f"{chunk * (1 << nmax) * 8 / 2**20:.1f} MiB", flush=True)
    from math import comb
    print("n k   rho = max_A |A cap L_k|^2 2^{-dim A}     F = rho/C(n,k)     (dim, |A cap L|, coset)")
    for n in range(2, nmax + 1):
        res = rho_for_n(n, chunk=chunk)
        for k in range(1, n):
            rho, info = res[k]
            N = comb(n, k)
            print(f"{n} {k}   {rho:14.6f}   {rho/N:14.8f}   {info}", flush=True)
        print(flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Round 29 route 46: quick exact checks for route 36 (S1320, S1328, S1329).
Usage: python scripts/r29_46_checks.py {counts|contract|menu3|s1328}"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r29_46_lib import all_states, vpi, MU4

EPS = 1e-9


def key(v):
    return tuple(int(round(z)) for z in np.concatenate([v.real, v.imag]))


def counts():
    for N in range(1, 5):
        print("N=%d rays=%d" % (N, all_states(N).shape[0]))


def contract():
    """S1320(1): Phi_phi s = 0 or sigma s', s' a ray, sigma = unit * (1+i)^h, for all 4-qubit s."""
    S4 = all_states(4)
    for n, k in [(2, 2), (3, 1), (1, 3)]:
        rays_n = {key(r) for r in all_states(n)}
        Phi = all_states(k)
        T = S4.reshape(-1, 1 << n, 1 << k)
        C = np.einsum('sxy,py->spx', T, Phi).reshape(-1, 1 << n)
        nz = np.abs(C) > EPS
        zero = ~nz.any(axis=1)
        bad = 0
        hv = {}
        for row in np.nonzero(~zero)[0]:
            c = C[row]
            f = np.argmax(nz[row])
            sig = c[f]
            sp = c / sig
            ok = key(sp) in rays_n
            sr, si = int(round(sig.real)), int(round(sig.imag))
            h = vpi(sr, si)
            ok = ok and abs(sig - complex(sr, si)) < EPS and sr * sr + si * si == 2 ** h
            bad += (not ok)
            hv[h] = hv.get(h, 0) + 1
        print("n=%d k=%d: %d contractions, zero %d, bad %d, v(sigma) histogram %s" %
              (n, k, C.shape[0], int(zero.sum()), bad, dict(sorted(hv.items()))))


def menu_count(s, N, label):
    """stabilizer rays t~ = |0>u + |1>v on N+1 qubits (ancilla last) with u + phi1 v = sigma s."""
    S = all_states(N + 1).reshape(-1, 1 << N, 2)
    supp = np.abs(s) > EPS
    for phi1 in MU4:
        P = S[:, :, 0] + phi1 * S[:, :, 1]
        f = np.argmax(supp)
        sig = P[:, f] / s[f]
        ok = (np.abs(sig) > EPS) & np.all(np.abs(P - sig[:, None] * s[None, :]) < EPS, axis=1)
        hist = {}
        for z in sig[ok]:
            h = vpi(round(z.real), round(z.imag))
            hist[h] = hist.get(h, 0) + 1
        print("%s phi1=%s: %d lifts, v(sigma) histogram %s" % (label, phi1, int(ok.sum()),
                                                             dict(sorted(hist.items()))))


def menu3():
    X = np.array(list(itertools.product([0, 1], repeat=3)))
    x0, x1, x2 = X.T
    s_flat = np.where(x0 == 0, (1j) ** x1 * (-1.0) ** (x1 * x2), 0)
    menu_count(s_flat, 3, "2-dim flat {x0=0}, phase i^x1 (-1)^(x1x2)")
    s_full = (1j) ** x0 * (-1.0) ** (x1 * x2 + x0 * x2)
    menu_count(s_full, 3, "full support, phase i^x0 (-1)^(x1x2+x0x2)")


def s1328():
    X = np.array(list(itertools.product([0, 1], repeat=4)))
    x0, x1, x2, x3 = X.T
    a = ((x0 * x1 == 0) & (x2 * x3 == 0)).astype(int)
    s1, s2 = (-1) ** (x0 * x1), (-1) ** (x2 * x3)
    s3 = (X.sum(axis=1) == 4).astype(int)
    print("u'xu': 2a == s1 + s2 + 2 s3:", bool(np.all(2 * a == s1 + s2 + 2 * s3)))
    b = [0.5, 0.5, 1.0]
    g = [(1 + 1j) ** 2 * z for z in b]
    print("  g = varpi^2 b =", g, " v(g) =", [vpi(z.real, z.imag) for z in g])
    c1 = (s1 + s2) / 2
    print("  top carry c_1 = (s1+s2)/2: value at 1111 =", c1[15], " values", sorted(set(c1.tolist())),
          " c_1 == a - s3:", bool(np.all(c1 == a - s3)))
    w = X.sum(axis=1)
    t2 = (w % 4 == 1).astype(int)
    e2 = (w * (w - 1) // 2) % 2
    odd = (w % 2 == 1).astype(int)
    r1, r2 = odd, (-1) ** e2 * odd
    print("sieve: 2 t2 == 1_odd + (-1)^e2 1_odd:", bool(np.all(2 * t2 == r1 + r2)))
    T = np.kron(t2, t2)
    Ssum = sum(np.kron(p, q) for p in (r1, r2) for q in (r1, r2))
    print("  4 t2 x t2 == sum of the 4 products:", bool(np.all(4 * T == Ssum)))
    gg = (1 + 1j) ** 4 / 4
    print("  g = varpi^4 / 4 =", gg, " v =", vpi(gg.real, gg.imag), " so J_0 = all 4, profile (4,4,4,4)")


if __name__ == "__main__":
    {"counts": counts, "contract": contract, "menu3": menu3, "s1328": s1328}[sys.argv[1]]()

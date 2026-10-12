#!/usr/bin/env python3
"""Round 29 route 04: independent build of route 03's two-strand sign chain (Definition 3.1 of
attacks/round29-depth/03-catch-up.md, explicit instance): m = L+3 base bits, r = ceil(log2(L+1))
level bits, point x = base | (level << m).  q0 = x0 x1 + x2 on G_0 = F_2^m; F^0_1 = {x0 = x2 = 0},
F^0_2 = {x0 = 1, x2 = x1}; all translates 0; T^k_a = F^{k-1}_a; H^k_a = T^k_a cap {x_{k+2} = 0};
all signs e = +1, so u'^k_a = (-1)^{x_{k+2}} 1_{T^k_a x k} and B^k_a = 1_{H^k_a x k} + 1_{H^k_a x (k+1)}
(B^0_a = 1_{F^0_a x 0} + 1_{F^0_a x 1}).  M = 4L+2.  Only L = 1 is cheap for the 5^M routine."""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_04_slice import bit  # noqa: E402


def two_strand(L):
    m = L + 3
    r = max(1, math.ceil(math.log2(L + 1)))
    n = m + r
    N = 1 << n

    def pt(base, level):
        return base | (level << m)

    def state(cells):
        """cells: list of (set of base points, level, function base -> Z4 exponent)."""
        s = [-1] * N
        for pts, lev, f in cells:
            for b in pts:
                s[pt(b, lev)] = f(b) % 4
        return s
    G0 = set(range(1 << m))
    F = {1: {b for b in G0 if bit(b, 0) == 0 and bit(b, 2) == 0},
         2: {b for b in G0 if bit(b, 0) == 1 and bit(b, 2) == bit(b, 1)}}
    zero = lambda b: 0
    sts = [state([(G0, 0, zero)]),
           state([(G0, 0, lambda b: 2 * ((bit(b, 0) * bit(b, 1) + bit(b, 2)) % 2))])]
    T = {a: set(F[a]) for a in (1, 2)}          # T^1_a
    for a in (1, 2):
        sts.append(state([(F[a], 0, zero), (T[a], 1, zero)]))   # B^0_a
    for k in range(1, L + 1):
        for a in (1, 2):
            sts.append(state([(T[a], k, lambda b, k=k: 2 * bit(b, k + 2))]))  # u'^k_a
            if k < L:
                H = {b for b in T[a] if bit(b, k + 2) == 0}
                sts.append(state([(H, k, zero), (H, k + 1, zero)]))  # B^k_a
                T[a] = H
    return n, sts


def compressed_L2():
    """Two-strand chain with L = 2 and NO level register: base bits 0..4 plus a half bit 5 (n = 6).
    Level 0 on {x5 = 0}; level 1 = level-0 flats translated by e5; level 2 = H^1_a translated by e2,
    which lands in N_0 + e5 (disjoint from levels 0, 1).  Gluing pieces are unions of two parallel
    cosets, hence flats.  Expected (if route 03's Theorem 3.2 survives the compression) a_max = 6."""
    n = 6
    N = 1 << n
    b = bit
    E5, E2 = 1 << 5, 1 << 2

    def st(pts, f=lambda x: 0):
        s = [-1] * N
        for x in pts:
            s[x] = f(x) % 4
        return s
    G0 = [x for x in range(N) if b(x, 5) == 0]
    F = {1: [x for x in G0 if b(x, 0) == 0 and b(x, 2) == 0],
         2: [x for x in G0 if b(x, 0) == 1 and b(x, 2) == b(x, 1)]}
    sts = [st(G0), st(G0, lambda x: 2 * ((b(x, 0) * b(x, 1) + b(x, 2)) % 2))]
    for a in (1, 2):
        T1 = [x ^ E5 for x in F[a]]
        H1 = [x for x in T1 if b(x, 3) == 0]
        T2 = [x ^ E2 for x in H1]
        sts.append(st(F[a] + T1))                                # B^0_a
        sts.append(st(T1, lambda x: 2 * b(x, 3)))                # u'^1_a
        sts.append(st(H1 + T2))                                  # B^1_a
        sts.append(st(T2, lambda x: 2 * b(x, 4)))                # u'^2_a
    return n, sts


if __name__ == "__main__":
    if sys.argv[1] == "c2":
        from r28_02_exact_support import sigma_amax_support
        n, sts = compressed_L2()
        occ = [sum(1 for s in sts if s[x] >= 0) for x in range(1 << n)]
        print("compressed L=2: n =", n, "M =", len(sts), "max multiplicity", max(occ), flush=True)
        r = sigma_amax_support(sts, restrict=True)
        print({k: r[k] for k in r if k in ("M", "K", "nsigma", "exps", "amax", "exps_B")})
    else:
        n, sts = two_strand(int(sys.argv[1]))
        print("n =", n, "M =", len(sts))

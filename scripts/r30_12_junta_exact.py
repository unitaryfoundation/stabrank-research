#!/usr/bin/env python3
"""Round 30 route 12 (referee of route 03): EXACT version of r30_03_junta.py.

Is 1_{|x|=K} in the span of the spaces S_Delta, |Delta| <= C (functions g(x_Delta, |x_Omega|) with
g(a, .) in V_m, m = N - |Delta|)?  That span is S_N-invariant, so the layer lies in it iff it lies
in the span of the S_N-averages of the generators, which are weight functions on 0..N:
  avg f (w) = C(N-d, w-|a|) f(w-|a|) / C(N, w)   (f a basis function of V_m, slice x_Delta = a).
The row factor 1/C(N,w) is dropped (row scaling). Exact rational elimination; prints numbers.
Usage: r30_12_junta_exact.py N K C"""
import sys
from fractions import Fraction
from math import comb


def basis_V(m):
    out = [[1 if w == 0 else 0 for w in range(m + 1)], [1 if w == m else 0 for w in range(m + 1)]]
    for r in range(4):
        f = [1 if (1 <= w <= m - 1 and w % 4 == r) else 0 for w in range(m + 1)]
        if any(f):
            out.append(f)
    return out


def rank(cols):
    rows = [list(map(Fraction, c)) for c in cols]
    r, piv = 0, []
    basis = []
    for v in rows:
        v = list(v)
        for p, b in basis:
            if v[p] != 0:
                f = v[p]
                v = [x - f * y for x, y in zip(v, b)]
        p = next((i for i, x in enumerate(v) if x != 0), None)
        if p is not None:
            iv = 1 / v[p]
            basis.append((p, [x * iv for x in v]))
            r += 1
    return r


def main(n, k, c):
    cols = []
    for d in range(c + 1):
        m = n - d
        for j in range(d + 1):  # |a| = j; slices with the same |a| average to the same vector
            for f in basis_V(m):
                col = []
                for w in range(n + 1):
                    u = w - j
                    col.append(comb(m, u) * f[u] if 0 <= u <= m else 0)
                cols.append(col)
    t = [1 if w == k else 0 for w in range(n + 1)]
    r0, r1 = rank(cols), rank(cols + [t])
    print("exact n=%d k=%d c=%d: averaged generators=%d rank=%d rank+target=%d -> layer %s the span"
          % (n, k, c, len(cols), r0, r1, "IN" if r1 == r0 else "NOT in"), flush=True)


if __name__ == "__main__":
    main(*[int(a) for a in sys.argv[1:4]])

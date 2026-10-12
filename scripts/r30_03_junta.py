#!/usr/bin/env python3
"""Round 30 route 03: numerical sanity check of Theorem 3.1 (junta exclusion).

Is 1_{|x|=K} in the sum over |Delta| <= C of the spaces S_Delta (functions g(x_Delta, |x_Omega|)
with g(a, .) 4-periodic on the interior 1..m-1)?  S_Delta contains every Omega-symmetric
stabilizer state (Lemma 2.2), so 'not in the sum' implies Theorem 3.1 at (N, K, C).
Rank by numpy SVD on 0/1 matrices (a sanity check, not an exact proof).
Usage: r30_03_junta.py N K C"""
import itertools
import sys

import numpy as np


def basis_V(m):
    """basis of V_m as functions on 0..m: endpoints and the four interior residue classes."""
    out = [[1 if w == 0 else 0 for w in range(m + 1)], [1 if w == m else 0 for w in range(m + 1)]]
    for r in range(4):
        f = [1 if (1 <= w <= m - 1 and w % 4 == r) else 0 for w in range(m + 1)]
        if any(f):
            out.append(f)
    return out


def main(n, k, c):
    pts = np.arange(1 << n)
    bits = ((pts[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)
    cols = []
    for d in range(c + 1):
        for Delta in itertools.combinations(range(n), d):
            Om = [j for j in range(n) if j not in Delta]
            wO = bits[:, Om].sum(axis=1)
            for a in itertools.product((0, 1), repeat=d):
                mask = np.ones(1 << n, dtype=bool)
                for j, aj in zip(Delta, a):
                    mask &= bits[:, j] == aj
                for f in basis_V(len(Om)):
                    cols.append(np.where(mask, np.array(f)[wO], 0))
    G = np.array(cols, dtype=float).T
    t = (bits.sum(axis=1) == k).astype(float)
    r0 = np.linalg.matrix_rank(G)
    r1 = np.linalg.matrix_rank(np.column_stack([G, t]))
    print("n=%d k=%d c=%d: generators=%d rank=%d rank+target=%d -> layer %s the span" % (
        n, k, c, G.shape[1], r0, r1, "IN" if r1 == r0 else "NOT in"), flush=True)


if __name__ == "__main__":
    main(*[int(a) for a in sys.argv[1:4]])

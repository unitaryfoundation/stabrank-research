#!/usr/bin/env python3
"""Round 26 route 04: evidence for Conjecture 3.3 at r = 2.  Over F_2^n (n = 4, 5) enumerate all
pairs of quadratic Boolean functions q2, q3 (truth tables as bitmasks) with q2*q3 == 0 (realised
image inside {00, 01, 10}, i.e. not the full F_2^2) and classify: is q3 = q2 + 1 (image {01,10},
affine), or is one of the two supports an affine flat, or neither?
Usage: python3 scripts/r26_04_disjoint_quadrics.py n
"""
import sys, itertools
import numpy as np

n = int(sys.argv[1])
N = 1 << n
pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
masks = []
for lin in range(1 << n):
    for quad in range(1 << len(pairs)):
        for c in (0, 1):
            m = 0
            for x in range(N):
                v = c ^ (bin(lin & x).count("1") & 1)
                for k, (i, j) in enumerate(pairs):
                    if (quad >> k) & 1 and (x >> i) & 1 and (x >> j) & 1:
                        v ^= 1
                if v:
                    m |= 1 << x
            masks.append(m)
masks = sorted(set(masks))
full = (1 << N) - 1


def is_flat(m):
    pts = [x for x in range(N) if (m >> x) & 1]
    S = len(pts)
    if S == 0 or S & (S - 1):
        return False
    x0 = pts[0]
    D = {x ^ x0 for x in pts}
    return all((a ^ b) in D for a in D for b in D)


flat = {m: is_flat(m) for m in masks}
nz = [m for m in masks if m not in (0, full)]
cnt = {"complement": 0, "a support is flat": 0, "only the 00-cell is flat": 0, "no union of cells is a proper flat": 0}
examples = []
arr = np.array(nz, dtype=object)
for a in nz:
    for b in nz:
        if a < b and (a & b) == 0:
            if a | b == full:
                cnt["complement"] += 1
            elif flat[a] or flat[b]:
                cnt["a support is flat"] += 1
            elif is_flat(full ^ (a | b)):
                cnt["only the 00-cell is flat"] += 1
            else:
                cnt["no union of cells is a proper flat"] += 1
                if len(examples) < 5:
                    examples.append((format(a, "0%db" % N), format(b, "0%db" % N)))
print("n=%d quadratic functions: %d" % (n, len(masks)), cnt)
for e in examples:
    print("  neither:", e)

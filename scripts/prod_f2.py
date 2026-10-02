"""The F_2 shadow: rho_2(g_{k1} tensor g_{k2}).

rho_2(f) = least number of affine indicators summing to f over F_2.  Functions
on F_2^n are Python ints (bit i = value at point i), an affine indicator is the
bitmask of its point set, and a sum over F_2 is an XOR.  Since
rho_2(1_{E_m}) = rho_2(g_{m-1}) (affine restriction + CNOT, writeup Prop 5.3),
rho_2(1_{E_m} tensor 1_{E_m}) = rho_2(g_{m-1} tensor g_{m-1}).

Branch rule: the lowest point p of the residual must lie in an odd number of the
remaining terms, hence in at least one; branch over the affine subspaces
containing p.  Exhaustive.

usage: prod_f2.py k1 k2 rmax
"""
import itertools
import sys
import time

import numpy as np

import dtop_common as dc


def affine_masks(n):
    """All affine subspaces of F_2^n as (dim, bitmask) over the 2^n points."""
    out = []
    for d in range(n + 1):
        for M in dc.rref_subspaces(n, d):
            if d:
                Y = np.array(list(itertools.product([0, 1], repeat=d)), dtype=np.int64)
                pts = ((Y @ M.astype(np.int64)) % 2) @ (1 << np.arange(n - 1, -1, -1))
                pts = sorted(set(int(x) for x in pts))
            else:
                pts = [0]
            seen = set()
            for a in range(1 << n):
                q = tuple(sorted(x ^ a for x in pts))
                if q in seen:
                    continue
                seen.add(q)
                m = 0
                for x in q:
                    m |= 1 << x
                out.append((d, m))
    return out


def gk(k):
    """g_k = 1_{{|x|<=1}} on F_2^k as a bitmask."""
    m = 1
    for i in range(k):
        m |= 1 << (1 << i)
    return m


def tensor(mask1, k1, mask2, k2):
    """Indicator of the product set, on F_2^{k1+k2} with x = (x1,x2)."""
    out = 0
    for i in range(1 << k1):
        if (mask1 >> i) & 1:
            for j in range(1 << k2):
                if (mask2 >> j) & 1:
                    out |= 1 << ((i << k2) | j)
    return out


def search(f, budget, by_point, aff_set, path):
    if f == 0:
        return path
    if budget == 0:
        return None
    if budget == 1:
        return path + [f] if f in aff_set else None
    p = (f & -f).bit_length() - 1
    for m in by_point[p]:
        r = search(f ^ m, budget - 1, by_point, aff_set, path + [m])
        if r is not None:
            return r
    return None


def main():
    k1, k2, rmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    n = k1 + k2
    f = tensor(gk(k1), k1, gk(k2), k2)
    aff = affine_masks(n)
    aff_set = set(m for _, m in aff)
    by_point = [[] for _ in range(1 << n)]
    for _, m in aff:
        mm = m
        while mm:
            b = mm & -mm
            by_point[b.bit_length() - 1].append(m)
            mm ^= b
    print(f"n={n}, |supp f|={bin(f).count('1')}, {len(aff)} affine subspaces, "
          f"{len(by_point[0])} through a point", flush=True)
    for r in range(1, rmax + 1):
        t0 = time.time()
        res = search(f, r, by_point, aff_set, [])
        print(f"rho_2 <= {r}: {'YES' if res else 'no'}  [{time.time()-t0:.0f}s]", flush=True)
        if res:
            chk = 0
            for m in res:
                chk ^= m
            print("  verified:", chk == f, [hex(m) for m in res], flush=True)
            break


if __name__ == "__main__":
    main()

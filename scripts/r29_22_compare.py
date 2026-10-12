"""r29_22_compare.py -- compare two complete decomposition lists of the same w_k (x) w_l
obtained along different lift orders (different bit layouts): map the second layout onto the
first by a factor-preserving bit bijection (w is symmetric in its bits) and compare the sets
of decompositions (as sets of normalised rays) and of spans.
Usage: python scripts/r29_22_compare.py A.pkl B.pkl
"""
import sys, pickle
import numpy as np
sys.path.insert(0, 'scripts')
from r29_22_lib import wvec, ray_norm, rkey


def layout_perm(facA, facB):
    """index map x_B -> x_A sending the i-th bit of factor f in B to the i-th bit of f in A."""
    n = len(facA)
    assert sorted(facA) == sorted(facB)
    bitmap = {}
    for f in set(facA):
        pa = [j for j in range(n) if facA[j] == f]
        pb = [j for j in range(n) if facB[j] == f]
        for ja, jb in zip(pa, pb):
            bitmap[jb] = ja
    xs = np.arange(2 ** n)
    out = np.zeros_like(xs)
    for jb, ja in bitmap.items():
        out |= ((xs >> jb) & 1) << ja
    return out


def keys(decs, perm=None):
    ks = set()
    for rays, _, _ in decs:
        rs = []
        for r in rays:
            if perm is not None:
                v = np.zeros_like(r)
                v[perm] = r
                r = v
            rs.append(rkey(ray_norm(r)[0]))
        ks.add(frozenset(rs))
    return ks


if __name__ == '__main__':
    A = pickle.load(open(sys.argv[1], 'rb'))
    B = pickle.load(open(sys.argv[2], 'rb'))
    perm = layout_perm(A['fac'], B['fac'])
    tA, tB = wvec(A['fac']), wvec(B['fac'])
    tBm = np.zeros_like(tB)
    tBm[perm] = tB
    assert np.array_equal(tA, tBm)
    kA, kB = keys(A['decs']), keys(B['decs'], perm)
    print("A:", len(kA), "B:", len(kB), "equal:", kA == kB, "A-B:", len(kA - kB), "B-A:", len(kB - kA))
    print("spans A:", len(A.get('spans') or {}), "spans B:", len(B.get('spans') or {}))

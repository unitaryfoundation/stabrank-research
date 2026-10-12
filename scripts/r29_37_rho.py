#!/usr/bin/env python3
"""Round 29 route 37: exact F2 flat rank rho_2 of orthogonal target families (n <= 6).

rho_2(g) = least r with g = F_1 + ... + F_r (mod 2), F_i indicators of affine flats of F_2^n.
Method: anchored exhaustive search as in scripts/r29_32_rho.py (the least point of supp g lies
in some F_i, so WLOG in F_1; recurse on g + F_1), with the last two levels replaced by a sorted
table of all sums of <= 2 flats (n <= 5) or <= 1 flat (n = 6), vectorised with numpy.
Complete; every witness is re-verified.  Cross-checked against r29_32_rho.Rho.le on n <= 4.
Targets: mod Q J (|x| = J mod Q), maj (|x| >= ceil(n/2)), ring / path (zero set of the ring /
path cubic sum x_i x_{i+1} x_{i+2}), layer K, quad (zero set of the ladder quadric, r29_32).
Usage: uv run --with numpy python scripts/r29_37_rho.py NMIN NMAX RMAX TARGET [ARGS]
"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from r29_32_rho import Rho, target as quad_target


def wt(x):
    return bin(x).count("1")


def target(name, n, args):
    pts = range(1 << n)
    if name == "mod":
        Q, J = int(args[0]), int(args[1])
        S = [x for x in pts if wt(x) % Q == J % Q]
    elif name == "maj":
        S = [x for x in pts if 2 * wt(x) >= n]
    elif name in ("ring", "path"):
        tri = [(i, (i + 1) % n, (i + 2) % n) for i in range(n if name == "ring" else n - 2)]
        S = [x for x in pts if sum((x >> a) & (x >> b) & (x >> c) & 1 for a, b, c in tri) % 2 == 0]
    elif name == "layer":
        S = [x for x in pts if wt(x) == int(args[0])]
    elif name == "quad":
        return quad_target([(n, int(args[0]))])[1]
    else:
        raise SystemExit("unknown target")
    return sum(1 << x for x in S)


class Fast:
    def __init__(self, n):
        self.n = n
        R = Rho(n)
        self.R = R
        self.thr = [np.array([int(F) for F in R.through[x]], dtype=np.uint64) for x in range(1 << n)]
        flats = np.array(sorted(int(F) for F in R.ok_last if F), dtype=np.uint64)
        self.flats = flats
        base = np.concatenate([flats, np.zeros(1, dtype=np.uint64)])
        if n <= 5:
            pair = (flats[:, None] ^ flats[None, :]).ravel()
            base = np.concatenate([base, pair])
            self.leaf = 2
        else:
            self.leaf = 1
        self.tab = np.unique(base)
        self.calls = 0

    def intab(self, arr):
        i = np.searchsorted(self.tab, arr)
        i[i == len(self.tab)] = 0
        return self.tab[i] == arr

    def split_leaf(self, h):
        """h is a sum of <= leaf flats: return them."""
        if h == 0:
            return []
        if h in self.R.ok_last:
            return [h]
        arr = np.uint64(h) ^ self.flats
        ok = np.isin(arr, self.flats)
        j = int(np.argmax(ok))
        assert ok[j]
        return [int(self.flats[j]), int(arr[j])]

    def le(self, g, r):
        self.calls += 1
        if g == 0:
            return []
        if r == 0:
            return None
        if r <= self.leaf:
            if r == 1:
                return [g] if g in self.R.ok_last else None
            return self.split_leaf(g) if self.intab(np.array([g], dtype=np.uint64))[0] else None
        x = (g & -g).bit_length() - 1
        if r == self.leaf + 1:
            arr = np.uint64(g) ^ self.thr[x]
            hit = self.intab(arr)
            if hit.any():
                j = int(np.argmax(hit))
                return [int(self.thr[x][j])] + self.split_leaf(int(arr[j]))
            return None
        for F in self.thr[x]:
            w = self.le(g ^ int(F), r - 1)
            if w is not None:
                return [int(F)] + w
        return None


def anf_degree(g, n):
    a = [(g >> x) & 1 for x in range(1 << n)]
    for i in range(n):
        for x in range(1 << n):
            if x >> i & 1:
                a[x] ^= a[x ^ (1 << i)]
    return max([wt(x) for x in range(1 << n) if a[x]], default=-1)


if __name__ == "__main__":
    nmin, nmax, rmax, name, args = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5:]
    for n in range(nmin, nmax + 1):
        g = target(name, n, args)
        Fa = Fast(n)
        res = "rho_2 > %d" % rmax
        for r in range(rmax + 1):
            w = Fa.le(g, r)
            if n <= 4:
                assert (w is not None) == (Fa.R.le(g, r) is not None), "cross-check failed"
            if w is not None:
                acc = 0
                for F in w:
                    assert F in Fa.R.ok_last
                    acc ^= F
                assert acc == g and len(w) <= r
                res = "rho_2 = %d (witness verified)" % len(w)
                break
        print("%s %s n=%d |supp|=%d deg=%d flats=%d leaf=%d: %s  (calls %d)"
              % (name, " ".join(args), n, wt(g), anf_degree(g, n), len(Fa.flats), Fa.leaf, res, Fa.calls),
              flush=True)

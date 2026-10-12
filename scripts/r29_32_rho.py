#!/usr/bin/env python3
"""Round 29 route 32 (referee of route 19): independent exact F2 flat rank rho_2 of quadric products.

Method (different from route 19's SAT and meet-in-the-middle): anchored exhaustive search.  If
g = F_1 + ... + F_r (mod 2, r minimal or not), the least point x of supp g lies in an odd number of
the F_i, so WLOG F_1 contains x; recurse on g + F_1 with r - 1.  Flats through x are x + U for the
subspaces U.  The last level tests membership of g + F in {0} u flats (numpy isin).  Complete.
Upper bounds: explicit tensor product of ladder flats, verified pointwise.
Usage: uv run --with numpy python scripts/r29_32_rho.py RMAX B1:c1 [B2:c2 ...]
"""
import sys
import numpy as np


def subspaces(n):
    out, frontier = {1}, [1]                  # mask of a subset of F_2^n: bit p set iff p in set
    while frontier:
        new = []
        for S in frontier:
            pts = [p for p in range(1 << n) if S >> p & 1]
            for v in range(1 << n):
                if S >> v & 1:
                    continue
                T = S
                for p in pts:
                    T |= 1 << (p ^ v)
                if T not in out:
                    out.add(T)
                    new.append(T)
        frontier = new
    return sorted(out)


def translate(S, x, n):
    T = 0
    for p in range(1 << n):
        if S >> p & 1:
            T |= 1 << (p ^ x)
    return T


def block_q(B, y):
    v = 0
    for j in range(B // 2):
        v ^= (y >> (2 * j) & 1) & (y >> (2 * j + 1) & 1)
    return v ^ (y >> (B - 1) & 1 if B % 2 else 0)


def target(blocks):
    n = sum(B for B, _ in blocks)
    g = 0
    for x in range(1 << n):
        off, ok = 0, True
        for B, c in blocks:
            ok &= block_q(B, (x >> off) & ((1 << B) - 1)) == c
            off += B
        if ok:
            g |= 1 << x
    return n, g


def ladder_flats(B, c):
    """flats (as point sets in F_2^B) whose mod-2 sum is [q = c]: q + c + 1 = sum p_j + affine."""
    fl = [{y for y in range(1 << B) if y >> (2 * j) & 1 and y >> (2 * j + 1) & 1} for j in range(B // 2)]
    aff = {y for y in range(1 << B) if ((y >> (B - 1) & 1 if B % 2 else 0) ^ c ^ 1)}
    return [f for f in fl + [aff] if f]


class Rho:
    def __init__(self, n):
        self.n = n
        self.U = subspaces(n)
        self.through = [np.array([translate(S, x, n) for S in self.U], dtype=object) for x in range(1 << n)]
        allf = {translate(S, x, n) for S in self.U for x in range(1 << n)}
        self.nflats = len(allf)
        self.ok_last = set(allf) | {0}
        self.nodes = 0

    def le(self, g, r):
        """is rho_2(g) <= r ?  returns a list of flats (masks) or None."""
        self.nodes += 1
        if g == 0:
            return []
        if r == 0:
            return None
        x = (g & -g).bit_length() - 1
        if r == 1:
            return [g] if g in self.ok_last else None
        if r == 2:
            for F in self.through[x]:
                h = g ^ F
                if h in self.ok_last:
                    return [F] + ([h] if h else [])
            return None
        for F in self.through[x]:
            w = self.le(g ^ F, r - 1)
            if w is not None:
                return [F] + w
        return None


def product_witness(blocks):
    n, g = target(blocks)
    parts = [ladder_flats(B, c) for B, c in blocks]
    offs = np.cumsum([0] + [B for B, _ in blocks])
    acc, out = 0, []
    import itertools
    for combo in itertools.product(*parts):
        pts = [0]
        for f, o in zip(combo, offs):
            pts = [p | (y << int(o)) for p in pts for y in f]
        m = sum(1 << p for p in pts)
        out.append(m)
        acc ^= m
    assert acc == g, "ladder product fails"
    return len(out)


if __name__ == "__main__":
    rmax = int(sys.argv[1])
    blocks = [(int(s.split(":")[0]), int(s.split(":")[1])) for s in sys.argv[2:]]
    n, g = target(blocks)
    R = Rho(n)
    up = product_witness(blocks)
    print("blocks %s: n=%d |supp|=%d, %d subspaces, %d flats; product-of-ladders witness: %d flats (verified)"
          % (sys.argv[2:], n, bin(g).count("1"), len(R.U), R.nflats, up))
    for r in range(0, rmax + 1):
        w = R.le(g, r)
        if w is not None:
            acc = 0
            for F in w:
                assert F in R.ok_last and F
                acc ^= F
            assert acc == g
        print("  rho_2 <= %d: %s  (nodes %d)" % (r, w is not None, R.nodes), flush=True)
        if w is not None:
            break

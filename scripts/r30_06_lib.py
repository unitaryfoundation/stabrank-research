#!/usr/bin/env python3
"""Round 30 route 06: self-contained copy (for the box) of the pieces of route 08's SAT encoder
(scripts/r29_08_f2rank.py: CNF, rref_flat, is_flat, show) and of route 19's quadric-product target
(scripts/r29_19_f2prod.py: block_q, target).  Code copied verbatim up to formatting; kissat -q.
"""

import os
import shutil

_BOX = os.path.expanduser("~/kissat-src/build/kissat")  # the box's kissat is not on PATH
SOLVER = [shutil.which("kissat") or _BOX, "-q"]


class CNF:
    def __init__(self):
        self.nv, self.cl = 0, []

    def var(self):
        self.nv += 1
        return self.nv

    def add(self, *lits):
        self.cl.append(lits)

    def xor(self, lits):
        """fresh variable equal to the XOR of lits (len >= 1)."""
        cur = lits[0]
        for a in lits[1:]:
            t = self.var()
            self.add(-t, cur, a)
            self.add(-t, -cur, -a)
            self.add(t, -cur, a)
            self.add(t, cur, -a)
            cur = t
        return cur

    def conj(self, lits):
        t = self.var()
        for a in lits:
            self.add(-t, a)
        self.add(t, *[-a for a in lits])
        return t

    def dump(self, path):
        with open(path, "w") as fh:
            fh.write("p cnf %d %d\n" % (self.nv, len(self.cl)))
            for c in self.cl:
                fh.write(" ".join(map(str, c)) + " 0\n")


def rref_flat(C, n):
    """variables R[k][l], b[k] with RREF constraints; returns (R, b); C.last_nz[k]: row k nonzero."""
    R = [[C.var() for _ in range(n)] for _ in range(n)]
    b = [C.var() for _ in range(n)]
    nz = []
    for k in range(n):
        t = C.var()
        nz.append(t)
        for l in range(n):
            C.add(t, -R[k][l])
        C.add(-t, *R[k])
        C.add(t, -b[k])
    for k in range(n - 1):
        C.add(nz[k], -nz[k + 1])
    for k in range(n):
        for l in range(n):
            p = C.var()  # p: the leading 1 of row k is in column l
            C.add(-p, R[k][l])
            for m in range(l):
                C.add(-p, -R[k][m])
            C.add(p, -R[k][l], *[R[k][m] for m in range(l)])
            for kk in range(n):
                if kk != k:
                    C.add(-p, -R[kk][l])
            if k + 1 < n:
                for m in range(l + 1):
                    C.add(-p, -R[k + 1][m])
    C.last_nz = nz
    return R, b


def is_flat(F):
    if not F or len(F) & (len(F) - 1):
        return False
    S, x0 = set(F), F[0]
    return all((a ^ b ^ x0) in S for a in F for b in F)


def show(n, fl):
    for F in sorted(fl, key=len):
        print("   dim %d  %s" % (len(F).bit_length() - 1,
                                 " ".join(format(x, "0%db" % n)[::-1] for x in sorted(F))))


def block_q(B, y):
    v = 0
    for j in range(B // 2):
        v ^= ((y >> (2 * j)) & 1) & ((y >> (2 * j + 1)) & 1)
    if B % 2:
        v ^= (y >> (B - 1)) & 1
    return v


def target(specs):
    blocks = [(int(s.split(":")[0]), int(s.split(":")[1])) for s in specs]
    n = sum(B for B, _ in blocks)
    tgt = []
    for x in range(1 << n):
        ok, off = 1, 0
        for B, c in blocks:
            y = (x >> off) & ((1 << B) - 1)
            ok &= int(block_q(B, y) == c)
            off += B
        tgt.append(ok)
    return n, tgt

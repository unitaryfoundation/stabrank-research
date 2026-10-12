#!/usr/bin/env python3
"""Round 30 route 15: diagnostic for the two-strand chain in the cell closure: for every atom
(signature class) print size, flatness, whether it is itself an intersection flat A_T, and the
exponent of its indicator relative to L_{B u cell}.  Usage: r30_15_diag.py L SEED"""
import itertools
import random
import sys

from r29_03_halving import build, is_flat
from r30_15_zi import echelon, exponent
from r30_15_chain import to_vec


def main(L, seed):
    rng = random.Random(seed)
    ch = None
    while ch is None:
        ch = build(L + 3, L, rng, True)
    st = ch["states"]
    N = len(st[0])
    sup = [frozenset(x for x in range(N) if st[l][x] >= 0) for l in range(len(st))]
    inter = {}
    for k in (1, 2, 3):
        for T in itertools.combinations(range(len(st)), k):
            S = frozenset.intersection(*[sup[l] for l in T])
            if S:
                inter[T] = S
    B = [to_vec(s) for s in st]
    cell = [[B[l][x] if x in S else (0, 0) for x in range(N)] for T, S in inter.items() for l in T]
    piv = echelon(B + cell)
    cls = {}
    for x in range(N):
        sig = tuple(int(s[x]) for s in st)
        if any(c >= 0 for c in sig):
            cls.setdefault(sig, []).append(x)
    flats = set(inter.values())
    for sig, pts in cls.items():
        v = [(1, 0) if x in pts else (0, 0) for x in range(N)]
        T = tuple(l for l, c in enumerate(sig) if c >= 0)
        print("atom T=%s size=%d flat=%s is_cell=%s exp_in_cell=%s"
              % (T, len(pts), is_flat(pts), frozenset(pts) in flats, exponent(piv, v)))
    print("pieces: supports sizes", [len(s) for s in sup])


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))

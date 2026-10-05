#!/usr/bin/env python3
"""Round 26 route 04: real single-flat families of M = 6 phases.  Which realised pattern sets
P subset F_2^5 (rows (1, (-1)^p), normalised to contain 0) have L_V/L_B-exponent >= 6 > 2 log2 6?
Prints the maximal such P up to the action of permuting the 5 non-base columns.
Usage: python3 scripts/r26_04_real_M6.py
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import smith_exponents

M = 6
ALL = list(range(1 << (M - 1)))


def expo(P):
    cols = [[(1, 0)] * len(P)] + [[((-1) ** ((p >> j) & 1), 0) for p in P] for j in range(M - 1)]
    ex = smith_exponents(cols)
    return ex[-1] if len(ex) == M else None


seeds = []
for rows in itertools.combinations(ALL[1:], M - 1):
    P = (0,) + rows
    e = expo(P)
    if e is not None and e >= 6:
        seeds.append(frozenset(P))
print("6-row sets with exponent >= 6:", len(seeds))
seen = set(seeds)
frontier = list(seeds)
while frontier:
    new = []
    for P in frontier:
        for r in ALL:
            if r in P:
                continue
            Q = P | {r}
            if Q in seen:
                continue
            e = expo(sorted(Q))
            if e is not None and e >= 6:
                seen.add(Q)
                new.append(Q)
    frontier = new
sizes = {}
for P in seen:
    sizes[len(P)] = sizes.get(len(P), 0) + 1
print("all sets with exponent >= 6 by size:", sizes)


def canon(P):
    best = None
    for perm in itertools.permutations(range(M - 1)):
        Q = tuple(sorted(sum(((p >> j) & 1) << perm[j] for j in range(M - 1)) for p in P))
        if best is None or Q < best:
            best = Q
    return best


reps = sorted({canon(P) for P in seen if len(P) == max(sizes)})
print("largest ones up to column permutation:", len(reps))
for Q in reps[:10]:
    print("   ", [format(p, "05b") for p in Q], "exponent", expo(list(Q)))
reps6 = sorted({canon(P) for P in seeds})
print("6-row ones up to column permutation:", len(reps6))
for Q in reps6:
    print("   ", [format(p, "05b") for p in Q])

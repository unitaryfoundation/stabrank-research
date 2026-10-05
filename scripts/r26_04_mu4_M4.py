#!/usr/bin/env python3
"""Round 26 route 04: which realised pattern sets P (rows (1, i^p1, i^p2, i^p3), p in Z4^3) of a
single-flat mu_4 family of M = 4 phases have L_V/L_B-exponent >= 5, and are any of them
compatible with the mod-2 constraint (P mod 2 must be an affine subspace of F_2^3, because the
mod-2 reduction of a Clifford phase exponent lambda + 2q is the affine function lambda mod 2)?
Usage: python3 scripts/r26_04_mu4_M4.py
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import smith_exponents, I4

ALL = list(itertools.product(range(4), repeat=3))


def expo(P):
    cols = [[(1, 0) for p in P]] + [[I4[p[j]] for p in P] for j in range(3)]
    ex = smith_exponents(cols)
    return ex[-1] if len(ex) == 4 else None


def is_affine_mod2(P):
    S = {tuple(c % 2 for c in p) for p in P}
    p0 = next(iter(S))
    D = {tuple((a - b) % 2 for a, b in zip(p, p0)) for p in S}
    # closed under addition and size power of two
    for a in D:
        for b in D:
            if tuple((x + y) % 2 for x, y in zip(a, b)) not in D:
                return False
    return True


# seeds: all 4-row sets containing the zero pattern with exponent 5
seeds = set()
for rows in itertools.combinations(ALL[1:], 3):
    P = (ALL[0],) + rows
    e = expo(P)
    if e is not None and e >= 5:
        seeds.add(frozenset(P))
print("4-row pattern sets (containing 000) with exponent >= 5:", len(seeds))
# maximal extensions keeping exponent >= 5 (BFS over supersets)
seen = set(seeds)
frontier = list(seeds)
maxsize = 4
affine_hits = []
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
            if e is not None and e >= 5:
                seen.add(Q)
                new.append(Q)
    frontier = new
    if new:
        maxsize = max(maxsize, max(len(Q) for Q in new))
print("pattern sets with exponent >= 5 (all sizes):", len(seen), "max size", maxsize)
aff = [P for P in seen if is_affine_mod2(P)]
print("of which P mod 2 is an affine subspace:", len(aff))
for P in aff[:20]:
    print("   ", sorted(P))

# finer filter: if the mod-2 reduction is injective on P and |P| = M = 4, every atom is a fibre of an
# affine map (a flat), V = rho * (atom-constant functions) contains rho * 1_atom, so L_S = L_V.
fine = [P for P in aff if len({tuple(c % 2 for c in p) for p in P}) < len(P) or len(P) > 4]
print("affine-mod-2 sets with non-injective reduction or more than 4 rows:", len(fine))
for P in fine:
    print("   ", sorted(P), "exponent", expo(sorted(P)))

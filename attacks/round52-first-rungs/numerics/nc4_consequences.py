"""nc4_consequences.py (round 52, NC4): layer-constant records implied by the tiles.

best(k) = min( atom(k), min_{a+b=k} best(a) best(b) )   (S0310 products)
atom(k) = min_s 4*3^((s-3)/4)/C(s,k)                     (S0334, spanning atoms)
Bases: c*_1 = 1/2 (S0030); c*_2 <= 3/16 (S0312) or 19/120 (NC4); c*_3 <= 1/12 (S0312)
or 1/15 (S34761).  Prints the three columns and the decay -log2(best)/k.
"""
from fractions import Fraction as Fr
from math import comb, log2

K = 16


def atom(k):
    return min(4 * 3 ** ((s - 3) / 4) / comb(s, k) for s in range(k, 40 * k))


def table(base):
    best = {}
    for k in range(1, K + 1):
        cands = [(atom(k), "atom")]
        if k in base:
            cands.append((float(base[k]), "tile"))
        for a in range(1, k // 2 + 1):
            cands.append((best[a][0] * best[k - a][0], f"{a}+{k - a}"))
        best[k] = min(cands)
    return best


old = table({1: Fr(1, 2), 2: Fr(3, 16), 3: Fr(1, 12)})
mid = table({1: Fr(1, 2), 2: Fr(3, 16), 3: Fr(1, 15)})
new = table({1: Fr(1, 2), 2: Fr(19, 120), 3: Fr(1, 15)})
print(" k | S0312+S0334        | with S34761 (1/15)  | with NC4 (19/120)   | decay new")
for k in range(1, K + 1):
    o, m, n = old[k], mid[k], new[k]
    print(f"{k:2d} | {o[0]:.6g} ({o[1]:>5}) | {m[0]:.6g} ({m[1]:>5}) | {n[0]:.6g} ({n[1]:>5}) |"
          f" {-log2(n[0]) / k:.4f}")

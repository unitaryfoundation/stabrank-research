#!/usr/bin/env python3
"""Best upper bound b(k) on the layer constant c*_k from the known ingredients.

Ingredients (all exact rationals):
  * tile atoms: c*_1 = 1/2 (W theorem), c*_2 <= 3/16 (sixteen-edge tile),
    c*_3 <= 1/12 (thirty-six-edge tile); their products give 9/256, 1/64,
    27/4096 at k = 4, 5, 6;
  * complete-layer atoms K_s^(k) for s <= 8 with the upper bounds of the
    paper's table of exact values;
  * spanning atoms K_s^(k) for every s >= k with chi(d_{s,k}) <= Sbar(s),
    where Sbar(s) is the least of: S_0(s) for s <= 14 (S(1..6) =
    2,3,4,5,6,8 exact, S(7..14) <= 12,15,18,24,36,45,54,81 certified,
    Note 2d); the lifts 3^a Sbar(s - 4a) for 1 <= a <= s/5 (Note 2e,
    S(5a+q) <= 3^a S(a+q)); and the products Sbar(t) Sbar(s - t).
A product of atoms at layers summing to k has the product of the ratios, so
  b(k) = min( min A(k), min_{0<j<k} b(j) b(k-j) ).

Range of s: with beta = log2(3)/4 and c = 2 x 3^(-1/4) = 1.5197, every
S_0(m) satisfies S_0(m) >= c 2^{beta m} (the ratio is c at m = 1, 5, 9, 13),
lifts preserve the inequality since 3^a = 2^{4 a beta}, and products
preserve it since c > 1; so Sbar(s) >= c 2^{beta s} for all s, with equality
exactly when s = 1 mod 4 (Sbar(s) = 6 x 3^((s-5)/4) there). The ratio
2^{beta s}/binom(s,k) is nondecreasing in s once s + 1 >= k/(1 - 2^-beta)
= 4.1638 k; for k <= 300 this holds from s = 1249 on, so S_MAX = 1301
(= 1 mod 4) covers every spanning atom that can be minimal.

Output: best_bound_bk.json with b(k), its realization, and the rate
-log2 b(k)/k for 1 <= k <= K_MAX, plus the crossover.
"""
from fractions import Fraction
from functools import lru_cache
from math import comb, log2
import json
import os

K_MAX = 300
S_MAX = 1301

S_KNOWN = {1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 8,
           7: 12, 8: 15, 9: 18, 10: 24, 11: 36, 12: 45, 13: 54, 14: 81}

# tile atoms: layer -> (ratio, name)
TILES = {1: (Fraction(1, 2), "W"), 2: (Fraction(3, 16), "tile16"),
         3: (Fraction(1, 12), "tile36")}
# complete-layer atoms (n, k) -> upper bound on chi(d_{n,k}) (paper table)
CELLS = {(4, 2): 2, (5, 2): 2, (6, 2): 3, (7, 2): 6, (8, 2): 6,
         (6, 3): 2, (7, 3): 3, (8, 3): 6, (8, 4): 3}
for s in range(2, 9):
    CELLS[(s, 1)] = (s + 1) // 2


@lru_cache(maxsize=None)
def sbar(s):
    """Least bound on S(s) from the known values, the lift, and products."""
    best = S_KNOWN.get(s)
    for a in range(1, s // 5 + 1):
        v = 3 ** a * sbar(s - 4 * a)
        if best is None or v < best:
            best = v
    for t in range(1, s // 2 + 1):
        v = sbar(t) * sbar(s - t)
        if v < best:
            best = v
    return best


def atoms(k):
    """All atoms at layer k as (ratio, description)."""
    out = []
    if k in TILES:
        out.append(TILES[k])
    for (n, kk), bound in CELLS.items():
        if kk == k:
            out.append((Fraction(bound, comb(n, k)), f"cell({n},{k})"))
    best_span = None
    for s in range(k, S_MAX + 1):
        r = Fraction(sbar(s), comb(s, k))
        if best_span is None or r < best_span[0]:
            best_span = (r, f"span(s={s},Sbar={sbar(s)})")
    out.append(best_span)
    return out


def tile_product(k):
    if k == 1:
        return Fraction(1, 2)
    if k % 2 == 0:
        return Fraction(3, 16) ** (k // 2)
    return Fraction(1, 12) * Fraction(3, 16) ** ((k - 3) // 2)


def main():
    beta = log2(3) / 4
    c = 2 * 3 ** (-0.25)
    # sanity: Sbar(s) >= c 2^{beta s}, equality at s = 1 mod 4
    for s in range(1, S_MAX + 1):
        assert sbar(s) >= c * 2 ** (beta * s) * (1 - 1e-12)
        if s % 4 == 1:
            assert sbar(s) == 6 * 3 ** ((s - 5) // 4) if s >= 5 else sbar(s) == 2
    b = {}
    real = {}
    for k in range(1, K_MAX + 1):
        cands = list(atoms(k))
        for j in range(1, k):
            cands.append((b[j] * b[k - j], f"{real[j]} * {real[k - j]}"))
        r, desc = min(cands, key=lambda t: t[0])
        b[k] = r
        real[k] = desc

    crossover = None
    rows = []
    for k in range(1, K_MAX + 1):
        tp = tile_product(k)
        is_tile = b[k] == tp
        if crossover is None and not is_tile:
            crossover = k
        rows.append({"k": k, "b": f"{b[k].numerator}/{b[k].denominator}",
                     "b_float": float(b[k]), "rate": -log2(b[k]) / k,
                     "tile_product_float": float(tp),
                     "equals_tile_product": is_tile,
                     "realized_by": real[k]})
    gamma = -log2(2 ** beta - 1)
    out = {"K_MAX": K_MAX, "S_MAX": S_MAX, "S_known": S_KNOWN,
           "beta": beta, "gamma": gamma, "lower_envelope_constant": c,
           "first_k_where_tile_product_is_beaten": crossover,
           "Sbar_1_to_40": {s: sbar(s) for s in range(1, 41)},
           "rows": rows}
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "best_bound_bk.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("beta", beta, "gamma", gamma, "c", c)
    print("crossover (first k with b(k) < tile product):", crossover)
    for k in list(range(1, 25)) + [50, 100, 150, 200, 250, 300]:
        print(k, "%.4g" % float(b[k]), "%.4f" % (-log2(b[k]) / k),
              real[k][:40], "tile %.4g" % float(tile_product(k)))
    single = all(rows[k - 1]["realized_by"].startswith("span(")
                 for k in range(crossover, K_MAX + 1))
    print("every k >= crossover is a single spanning atom:", single)
    import re
    svals = {r["k"]: int(re.match(r"span\(s=(\d+)", r["realized_by"]).group(1))
             for r in rows if r["realized_by"].startswith("span(")}
    print("s = 1 mod 4 for all spanning minima:",
          all(s % 4 == 1 for s in svals.values()))
    print("s = 4k+1 for k in:", [k for k, s in svals.items() if s == 4 * k + 1])


if __name__ == "__main__":
    main()

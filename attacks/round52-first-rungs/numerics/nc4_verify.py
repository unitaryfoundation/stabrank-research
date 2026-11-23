"""nc4_verify.py (round 52, NC4): stand-alone exact check of a saved tile record.

    python3 nc4_verify.py RECORD.json [...]

Rebuilds every term from its compact form (a0, gens, L, Q): the vector
sum_y i^{h(y)} |a0 + sum y_i gens_i>, h(y) = sum L_i y_i + 2 sum_{(i,j) in Q} y_i y_j mod 4,
a stabilizer state whenever the gens are F_2-independent (checked).  Sums
sum_j c_j term_j in exact Gaussian rationals (fractions.Fraction) over the union of the
supports (every other point is 0 in every term), and checks that the result is the 0/1
indicator of a k-uniform hypergraph H (all support points of weight k, all values 1).
Prints k, |H|, the number of terms r and r/|H|, an upper bound on c*_k by S0309.
No imports from the other NC4 files.
"""
import json, sys
from fractions import Fraction as Fr

UNIT = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def rank_f2(vs):
    piv = {}
    for v in vs:
        while v and (v.bit_length() - 1) in piv:
            v ^= piv[v.bit_length() - 1]
        if v:
            piv[v.bit_length() - 1] = v
    return len(piv)


def frac(s):
    return Fr(s)


def check(fn):
    rec = json.load(open(fn))
    acc = {}
    for t in rec["terms"]:
        g = t["gens"]
        assert rank_f2(g) == len(g), "dependent generators"
        c = (frac(t["c"][0]), frac(t["c"][1]))
        pts = [(0, t["a0"])]
        for i, v in enumerate(g):
            pts += [(y | (1 << i), x ^ v) for (y, x) in pts]
        for y, x in pts:
            h = sum(t["L"][i] for i in range(len(g)) if (y >> i) & 1)
            h += 2 * sum(1 for (i, j) in t["Q"] if (y >> i) & 1 and (y >> j) & 1)
            u = UNIT[h % 4]
            a = acc.get(x, (Fr(0), Fr(0)))
            acc[x] = (a[0] + c[0] * u[0] - c[1] * u[1], a[1] + c[0] * u[1] + c[1] * u[0])
    supp = {x: v for x, v in acc.items() if v != (0, 0)}
    vals_ok = all(v == (1, 0) for v in supp.values())
    ws = {bin(x).count("1") for x in supp}
    r = len(rec["terms"])
    k = ws.pop() if len(ws) == 1 else None
    ok = vals_ok and k is not None
    print(f"{fn}: terms={r} |supp|={len(supp)} 0/1-valued={vals_ok} uniform weight k={k}"
          f" -> {'VALID' if ok else 'INVALID'} tile, r/|H| = {Fr(r, max(1, len(supp)))}"
          f" = {r / max(1, len(supp)):.6f}")
    return ok


if __name__ == "__main__":
    res = [check(f) for f in sys.argv[1:]]
    sys.exit(0 if all(res) else 1)

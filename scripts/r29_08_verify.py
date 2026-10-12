#!/usr/bin/env python3
"""Round 29 route 08, task C: independent exact verification of a stabilizer decomposition record
(sum_j c_j T_j = 1_{|x| = k} on F_2^n), written without importing any other project script.

LAPTOP ONLY when pointed at a private record; prints only a verdict and numbers.
Record format (keys n, k, witness.terms[{k, x0, W, Q, l}], coeffs_int[[re, im]]): term j is the
unnormalised vector  x0 + sum_r y_r W_r  ->  i^{sum_r l_r y_r} (-1)^{sum_{r<=r'} Q_{r r'} y_r y_r'}.
Checks: (1) the rows W_r are F_2-independent (so the 2^k points are distinct and form an affine
flat, and the phase i^{linear} (-1)^{quadratic} makes T_j a stabilizer state, up to the
normalisation 2^{-k/2}); (2) the identity holds at all 2^n points in exact Gaussian-rational
arithmetic (pairs of Fractions).

Usage: r29_08_verify.py RECORD.json
"""
import json
import sys
from fractions import Fraction


def f2_rank(rows):
    lead = {}
    for v in rows:
        while v:
            hb = v.bit_length() - 1
            if hb not in lead:
                lead[hb] = v
                break
            v ^= lead[hb]
    return len(lead)


def to_int(bits):
    return sum(int(b) << j for j, b in enumerate(bits))


def main(path):
    d = json.load(open(path))
    n, k = int(d["n"]), int(d["k"])
    terms = d["witness"]["terms"]
    coeffs = [(Fraction(a), Fraction(b)) for a, b in d["coeffs_int"]]
    assert len(coeffs) == len(terms)
    acc = [[Fraction(0), Fraction(0)] for _ in range(1 << n)]
    ipow = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    dims = []
    for t, (cr, ci) in zip(terms, coeffs):
        kk = int(t["k"])
        rows = [to_int(w) for w in t["W"]]
        assert len(rows) == kk and len(t["x0"]) == n and all(len(w) == n for w in t["W"])
        assert f2_rank(rows) == kk, "dependent rows"
        Q, l = t["Q"], t["l"]
        assert all(int(Q[a][b]) == 0 for a in range(kk) for b in range(a)), "Q not upper"
        x0 = to_int(t["x0"])
        pts = set()
        for y in range(1 << kk):
            bits = [r for r in range(kk) if (y >> r) & 1]
            x = x0
            for r in bits:
                x ^= rows[r]
            pts.add(x)
            e = sum(int(l[r]) for r in bits) + 2 * sum(int(Q[a][b]) for a in bits for b in bits
                                                      if a <= b)
            ur, ui = ipow[e % 4]
            acc[x][0] += cr * ur - ci * ui
            acc[x][1] += cr * ui + ci * ur
        assert len(pts) == 1 << kk
        dims.append(kk)
    bad = [x for x in range(1 << n)
           if acc[x] != [Fraction(1 if bin(x).count("1") == k else 0), Fraction(0)]]
    print("n=%d k=%d terms=%d dims=%s coefficients=%s: identity %s at all %d points" % (
        n, k, len(terms), sorted(dims), sorted(str(c[0]) + ("" if c[1] == 0 else "+%si" % c[1])
                                                for c in coeffs),
        "HOLDS" if not bad else "FAILS at %d points" % len(bad), 1 << n))


if __name__ == "__main__":
    main(sys.argv[1])

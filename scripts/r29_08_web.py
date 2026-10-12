#!/usr/bin/env python3
"""Round 29 route 08, task A: which sub-web of the 9-term chi(D^10_2) <= 9 witness carries each
exponent-2 divisor of L_V/L_S(V).

LAPTOP ONLY: reads the private witness record locally (path as in scripts/r29_06_layer.py) and
prints only numbers and structural invariants (dimensions, ranks, exponents).  No witness data is
stored in this file.  Conventions of scripts/r26_04_amax.py / scripts/r29_06_layer.py.

Usage: r29_08_web.py [subsets]
"""
import itertools
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax  # noqa: E402
from r29_06_layer import CELLS, ROOT, parse_json, term_vector, validate  # noqa: E402


def load():
    k, path = CELLS["D102"]
    n, terms, coeffs = parse_json(os.path.join(ROOT, path))
    states = [term_vector(n, *t) for t in terms]
    validate(n, k, states, coeffs)
    return n, k, terms, coeffs, states


def f2_kernel(vecs):
    """basis of the F2 relations sum_{j in J} vecs[j] = 0, as bitmasks J."""
    lead, kern = {}, []
    for j, v in enumerate(vecs):
        tag = 1 << j
        while v:
            hb = v.bit_length() - 1
            if hb in lead:
                v ^= lead[hb][0]
                tag ^= lead[hb][1]
            else:
                lead[hb] = (v, tag)
                break
        if not v:
            kern.append(tag)
    return kern


def dir_space(F):
    """F2 basis (list of ints) of the direction space of the flat F (list of points)."""
    x0, lead = F[0], {}
    for x in F:
        d = x ^ x0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                break
    return list(lead.values())


def span(vs):
    S = {0}
    for v in vs:
        S |= {s ^ v for s in S}
    return S


def members(mask):
    return [j for j in range(mask.bit_length()) if (mask >> j) & 1]


def main(argv):
    n, k, terms, coeffs, states = load()
    N = 1 << n
    supp = [[x for x in range(N) if s[x] >= 0] for s in states]
    masks = [sum(1 << x for x in F) for F in supp]
    print("terms: dims", [t[0] for t in terms], "coeffs", [str(c[0]) for c in coeffs],
          "imag parts zero:", all(c[1] == 0 for c in coeffs),
          "phases real:", all(set(int(v) for v in s if v >= 0) <= {0, 2} for s in states))
    kern = f2_kernel(masks)
    print("F2 relations among supports (basis):", [members(J) for J in kern])
    for J in kern:
        js = members(J)
        val = [sum((-1 if states[j][x] == 2 else 1) * coeffs[j][0] * 2 for j in js
                   if states[j][x] >= 0) / 2 for x in range(N)]
        vals = sorted(set(val))
        sup = [x for x in range(N) if val[x] != 0]
        print("  relation", js, "dims", [terms[j][0] for j in js],
              ": (1/2) sum (2c_j) T_j has values", [str(v) for v in vals],
              "|support| =", len(sup), "support is a flat:", len(sup) & (len(sup) - 1) == 0
              and all((a ^ b ^ sup[0]) in set(sup) for a in sup[:64] for b in sup[:64]))
        cov = {}
        for j in js:
            for x in supp[j]:
                cov[x] = cov.get(x, 0) + 1
        hist = {}
        for c in cov.values():
            hist[c] = hist.get(c, 0) + 1
        sets = [set(supp[j]) for j in js]
        print("    coverage multiplicity histogram", hist, "; pairwise |A_i cap A_j|:",
              [[len(a & b) for b in sets] for a in sets],
              "; triple intersections nonempty:",
              sum(1 for a, b, c in itertools.combinations(sets, 3) if a & b & c))
        dirs = [span(dir_space(supp[j])) for j in js]
        U = set.intersection(*dirs)
        print("    common direction space dim", len(U).bit_length() - 1,
              "; each T_j U-periodic up to a character:",
              [all(len({(states[j][x ^ u] - states[j][x]) % 4 for x in supp[j]}) == 1
                   for u in U) for j in js])
    # block structure: q = pair sum, x = web sum, t = point + q + x
    q = [sum(coeffs[j][0] * (-1 if states[j][x] == 2 else 1) for j in members(kern[0])
             if states[j][x] >= 0) for x in range(N)]
    xw = [sum(coeffs[j][0] * (-1 if states[j][x] == 2 else 1) for j in members(kern[1])
              if states[j][x] >= 0) for x in range(N)]
    lay = [bin(x).count("1") == k for x in range(N)]
    qL = [x for x in range(N) if q[x] != 0 and lay[x]]
    Rset = 0
    for x in qL:
        Rset |= x
    B = (N - 1) ^ Rset
    print("q: |supp| %d, layer points %d (values %s), junk points %d (values %s, weights %s)" % (
        sum(1 for v in q if v), len(qL), sorted({str(q[x]) for x in qL}),
        sum(1 for x in range(N) if q[x] and not lay[x]),
        sorted({str(q[x]) for x in range(N) if q[x] and not lay[x]}),
        sorted(bin(x).count("1") for x in range(N) if q[x] and not lay[x])))
    print("  layer points of q = weight-2 points inside a %d-set R of coordinates: %s" % (
        bin(Rset).count("1"), set(qL) == {x for x in range(N) if lay[x] and x & B == 0}))
    xL = [x for x in range(N) if xw[x] and lay[x]]
    print("x: |supp| %d, layer points %d = layer points meeting B = complement of R: %s;"
          " junk %d with weights %s, all with B-part = 1^B: %s" % (
              sum(1 for v in xw if v), len(xL),
              set(xL) == {x for x in range(N) if lay[x] and x & B},
              sum(1 for x in range(N) if xw[x] and not lay[x]),
              sorted(bin(x).count("1") for x in range(N) if xw[x] and not lay[x]),
              all(x & B == B for x in range(N) if xw[x] and not lay[x])))
    U = set.intersection(*[span(dir_space(supp[j])) for j in members(kern[1])])
    print("  web direction space U = even-weight vectors supported on B: %s" % (
        U == {u for u in range(N) if u & Rset == 0 and bin(u).count("1") % 2 == 0}))
    tt = [Fraction(1 if lay[x] else 0) for x in range(N)]
    pt = [x for x in range(N) if states[1][x] >= 0]
    print("t = c_1 T_1 + q + x exactly: %s; the point term has weight %d" % (
        all(tt[x] == coeffs[1][0] * (1 if x in pt else 0) + q[x] + xw[x] for x in range(N)),
        bin(pt[0]).count("1")))
    if "subsets" in argv:
        deep = []
        for size in range(2, len(states) + 1):
            for S in itertools.combinations(range(len(states)), size):
                g = sigma_and_amax([states[j] for j in S])
                if g["exps"] and max(g["exps"]) >= 2:
                    deep.append((S, g["nsigma"], g["exps"]))
        mins = [d for d in deep if not any(set(e[0]) < set(d[0]) for e in deep)]
        print("deep subsets:", len(deep), "; inclusion-minimal:")
        for S, ns, ex in mins:
            print("  ", list(S), "dims", [terms[j][0] for j in S], "|Sigma| =", ns, "exps", ex)
        two = [d for d in deep if d[2].count(2) >= 2]
        print("subsets with two exponent-2 divisors (minimal):",
              [(list(S), ex) for S, ns, ex in two
               if not any(set(e[0]) < set(S) for e in two)])


if __name__ == "__main__":
    main(sys.argv[1:])

#!/usr/bin/env python3
"""Round 29 route 06: exchange depth of the Dicke layer 1_{Lambda_k} in its known spans.

LAPTOP ONLY: reads private witness files (lean/Dicke/*.lean, attacks/dicke-program/) locally
and prints only numbers.  Conventions of scripts/r26_04_amax.py (S0100): a stabilizer state is
an int array of length 2^n, -1 off the support, k in {0,1,2,3} for the value i^k; point x is the
integer sum_j x_j 2^j.  A term (k, x0, W, Q, l) is the unnormalised vector
x0 + y W  ->  i^{sum_j l_j y_j} (-1)^{sum_{j<=j'} Q_{jj'} y_j y_j'},  y in F_2^k
(the coeffs_int convention of the d9 witness records; the Lean modules use the same data).
Coefficients are Gaussian rationals (re, im) as Fractions.

Usage: r29_06_layer.py CELL [CELL ...]   with CELL a key of CELLS below, or 'all'.
"""
import json
import os
import re
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax, smith_exponents, gval  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ---------------------------------------------------------------- term construction
def term_vector(n, k, x0, W, Q, l):
    s = np.full(1 << n, -1, dtype=np.int64)
    base = sum(int(x0[j]) << j for j in range(n))
    rows = [sum(int(W[r][j]) << j for j in range(n)) for r in range(k)]
    for y in range(1 << k):
        bits = [r for r in range(k) if (y >> r) & 1]
        x = base
        for r in bits:
            x ^= rows[r]
        ph = sum(int(l[r]) for r in bits)
        ph += 2 * sum(int(Q[a][b]) for a in bits for b in bits if a <= b)
        assert s[x] == -1, "term points not distinct"
        s[x] = ph % 4
    return s


# ---------------------------------------------------------------- Lean witness parser
def _ints(rhs):
    return [int(t) for t in re.findall(r"-?\d+", rhs)]


def parse_lean(path):
    """returns n, list of (k, x0, W, Q, l), list of coefficients (re, im) as Fractions."""
    txt = open(path).read()
    m = re.search(r"noncomputable def scalar : \S+ := (.*)", txt)
    assert m and m.group(1).strip() == "1", "scalar != 1"
    den = int(re.search(r"def Den : \S+ := (-?\d+)", txt).group(1))
    terms, coeffs = [], []
    for m in re.finditer(r"def t(\d+) : Fin \(2 \^ (\d+)\) → ℂ := stabTerm 2 (\d+) (\d+) "
                         r"x0_(\d+) W(\d+) Q(\d+) l(\d+)", txt):
        J, n, k = m.group(1), int(m.group(3)), int(m.group(4))

        def rhs(name):
            mm = re.search(r"def " + name + r" : [^\n]*?:= (!\[[^\n]*)", txt)
            return mm.group(1)
        x0 = _ints(rhs("x0_" + J))
        Wf = _ints(rhs("W" + J))
        Qf = _ints(rhs("Q" + J))
        l = _ints(rhs("l" + J))
        C = _ints(rhs("C" + J))
        assert len(x0) == n and len(Wf) == k * n and len(Qf) == k * k and len(l) == k
        assert len(C) == 4 and C[1] == 0 and C[3] == 0, "sqrt(2) part in coefficient"
        W = [Wf[r * n:(r + 1) * n] for r in range(k)]
        Q = [Qf[r * k:(r + 1) * k] for r in range(k)]
        terms.append((k, x0, W, Q, l))
        coeffs.append((Fraction(C[0], den), Fraction(C[2], den)))
    return n, terms, coeffs


# ---------------------------------------------------------------- JSON witness parser (d9)
def parse_json(path):
    d = json.load(open(path))
    n = d["n"]
    w = d["witness"]
    terms = [(t["k"], t["x0"], t["W"], t["Q"], t["l"]) for t in w["terms"]]
    coeffs = [(Fraction(c[0]), Fraction(c[1])) for c in d["coeffs_int"]]
    assert d["coeffs_int_convention"].startswith("sum_j (re_j + i im_j) * T_j = indicator")
    return n, terms, coeffs


# ---------------------------------------------------------------- exact checks
I4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def validate(n, k, states, coeffs):
    """exact check sum_j c_j s_j == 1_{|x| = k}; returns True or raises."""
    for x in range(1 << n):
        re_, im_ = Fraction(0), Fraction(0)
        for s, (a, b) in zip(states, coeffs):
            if s[x] >= 0:
                u, w = I4[s[x]]
                re_ += a * u - b * w
                im_ += a * w + b * u
        want = 1 if bin(x).count("1") == k else 0
        assert re_ == want and im_ == 0, "witness fails at x=%d" % x
    return True


def v2(m):
    return (m & -m).bit_length() - 1


def qval(c):
    """varpi-adic valuation of a nonzero Gaussian rational (re, im)."""
    a, b = c
    d = a.denominator * b.denominator // __import__("math").gcd(a.denominator, b.denominator)
    return gval((int(a * d), int(b * d))) - 2 * v2(d)


def varpi_pow(e):
    z = (1, 0)
    for _ in range(e):
        z = (z[0] - z[1], z[0] + z[1])
    return z


def emin_in_span(sigma, tvec, emax=12):
    """least e >= 0 with varpi^e t in L_S(V): adjoining varpi^e t leaves the Smith length."""
    base = sum(smith_exponents(sigma))
    for e in range(emax + 1):
        z = varpi_pow(e)
        col = [(z[0] * t0 - z[1] * t1, z[0] * t1 + z[1] * t0) for (t0, t1) in tvec]
        if sum(smith_exponents(sigma + [col])) == base:
            return e
    return None


def analyse(name, n, k, terms, coeffs):
    states = [term_vector(n, *t) for t in terms]
    validate(n, k, states, coeffs)
    res = sigma_and_amax(states, return_sigma=True)
    atom, sigma = res["atom"], res["sigma"]
    K = res["K"]
    tvec = [None] * K
    for x in range(1 << n):
        val = (1 if bin(x).count("1") == k else 0, 0)
        assert tvec[atom[x]] in (None, val), "t not atom-constant"
        tvec[atom[x]] = val
    e = emin_in_span(sigma, tvec)
    pres = max(0, -min(qval(c) for c in coeffs if c != (0, 0)))
    hist = {}
    for col in sigma:
        sz = sum(1 for x in range(1 << n) if col[atom[x]] != (0, 0))
        hist[sz.bit_length() - 1] = hist.get(sz.bit_length() - 1, 0) + 1
    dims = sorted(t[0] for t in terms)
    print("%-10s n=%d k=%d M=%d K=%d |Sigma|=%d exps=%s a_max=%s exps_B=%s e_min(V,t)=%s "
          "presented=%d termdims=%s raydims=%s" % (
              name, n, k, res["M"], K, res["nsigma"], res["exps"], res["amax"], res["exps_B"],
              e, pres, dims, dict(sorted(hist.items()))), flush=True)
    groups = {}
    for j, s in enumerate(states):
        groups.setdefault(tuple(int(v >= 0) for v in s), []).append(j)
    for js in groups.values():
        if len(js) > 1:
            g = sigma_and_amax([states[j] for j in js])
            ratio = [int((states[js[1]][x] - states[js[0]][x]) % 4)
                     for x in range(1 << n) if states[js[0]][x] >= 0]
            print("    same-flat group dim=%d terms=%s |Sigma|=%d exps=%s ratio-values=%s coeffs=%s"
                  % (terms[js[0]][0], js, g["nsigma"], g["exps"], sorted(set(ratio)),
                     [str(coeffs[j][0]) + ("+%si" % coeffs[j][1] if coeffs[j][1] else "")
                      for j in js]), flush=True)
    return res, e, pres


L = "lean/Dicke/"
D9 = "attacks/dicke-program/pipelines/results/witnesses/d9/"
CELLS = {  # name: (layer k, path)
    "D42": (2, L + "DickeD42Rank2.lean"), "D52": (2, L + "DickeD52Rank2.lean"),
    "D63": (3, L + "DickeD63Rank2.lean"), "D62": (2, L + "DickeD62Rank3.lean"),
    "D73": (3, L + "DickeD73Rank3.lean"), "D84": (4, L + "DickeD84Rank3.lean"),
    "D72": (2, L + "DickeD72Rank6.lean"), "D82": (2, L + "DickeD82Rank6.lean"),
    "D83": (3, L + "DickeD83Rank6.lean"), "D82r7": (2, L + "DickeD82Rank7.lean"),
    "W4": (1, L + "DickeW4Rank2.lean"), "W5p": (1, L + "DickeW5PairsRank3.lean"),
    "W5s": (1, L + "DickeW5SymRank3.lean"), "W6": (1, L + "DickeW6Rank3.lean"),
    "W7": (1, L + "DickeW7Rank4.lean"), "W8": (1, L + "DickeW8Rank4.lean"),
    "D92": (2, D9 + "D9-2-upper-8.json"), "D102": (2, D9 + "D10-2-upper-9.json"),
}
ORDER = ["D42", "D52", "D63", "D62", "D73", "D84", "D72", "D82", "D83", "D82r7",
         "W4", "W5p", "W5s", "W6", "W7", "W8"]


def run(name):
    k, path = CELLS[name]
    path = os.path.join(ROOT, path)
    n, terms, coeffs = (parse_json if path.endswith(".json") else parse_lean)(path)
    return analyse(name, n, k, terms, coeffs)


if __name__ == "__main__":
    names = sys.argv[1:] or ["D52"]
    if names == ["all"]:
        names = ORDER
    for nm in names:
        run(nm)

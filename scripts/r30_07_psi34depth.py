"""Round 30 route 07: pi-adic depth of the optimal decompositions of W_3 (x) W_4 (S0325 list).

Reads the private analysis file (local only; prints counts only): one row per orbit of the
11,208 optimal decompositions, with the coefficients of the representative (states normalised
with first nonzero entry 1, entries in {0, +-1, +-i}, so valuations are intrinsic and constant
on orbits).  usage: uv run --with numpy python scripts/r30_07_psi34depth.py
"""
import json
import re
from fractions import Fraction as Fr
from collections import Counter

FN = "attacks/dicke-program/proofs/structured_rank/results/analysis_psi34.json"


def parse(s):
    s = s.replace(" ", "").replace("I", "i").replace("*", "")
    if s.startswith("(") and s.endswith(")"):
        s = s[1:-1]
    terms = re.findall(r"[+-]?[^+-]+", s)
    re_, im_ = Fr(0), Fr(0)
    for t in terms:
        if t.endswith("i"):
            c = t[:-1]
            c = c + "1" if c in ("", "+", "-") else c
            im_ += Fr(c)
        else:
            re_ += Fr(t)
    return re_, im_


def vpi(z):
    n = z[0] * z[0] + z[1] * z[1]
    num, den, v = n.numerator, n.denominator, 0
    while num % 2 == 0:
        num //= 2
        v += 1
    while den % 2 == 0:
        den //= 2
        v -= 1
    return v


data = json.load(open(FN))
fmts, depths, weighted = set(), Counter(), Counter()
for row in data["rows"]:
    cs = row["coefficients"]
    fmts.update(cs)
    d = max(0, -min(vpi(parse(c)) for c in cs))
    depths[d] += 1
    weighted[d] += row["size"]
print("orbits", len(data["rows"]), "decompositions", sum(weighted.values()))
print("distinct coefficient strings (first 30):", sorted(fmts)[:30], "total", len(fmts))
print("depth by orbits", dict(depths), "by decompositions", dict(weighted))

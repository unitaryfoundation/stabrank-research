"""Route 48: own exact check of the round-11 rank-9 SA decomposition of T^7 (terms from
scripts/r29_35_t7data.py, written by route 35 from attacks/round11-fibre-sa/n7/T7_rank9_exact.json):
stabilizer test of every term, exact coefficients over K, d_pi, cat-part depths, parity bit, and the
pi-adic exponents of L_V/L_B for the presented basis B.
usage: uv run --with numpy python scripts/r29_48_t7.py
"""
import json
from r29_48_span import *
from r29_35_t7data import TERMS

d = json.load(open("attacks/round11-fibre-sa/n7/T7_rank9_exact.json"))
same = [list(zip(t_["support"], t_["phase_exponents"])) for t_ in d["terms"]] == TERMS
codes = []
for tl in TERMS:
    s = [-1] * 128
    for x, e in tl:
        s[x] = e % 4
    codes.append(tuple(s))
print("data module equals the round-11 JSON:", same, "; terms:", len(codes),
      "; all stabilizer:", all(is_stab(c) for c in codes), "; supports:", [sum(c >= 0 for c in s) for s in codes])
r = depth(codes, 7)
print("d_pi:", r["d"], " (e+, e-):", (r["ep"], r["em"]), " delta:", r["delta"], " v_pi of coefficients:", r["vp"])
print("pi-exponents of L_V/L_B:", [v for v in smith_vpi([kvec(c) for c in codes]) if v < INF])

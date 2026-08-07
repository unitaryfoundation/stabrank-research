# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy"]
# ///
"""All 3-term exact decompositions of F_2 = omega_8^{z1+z2} over the
8-term quadratic-phase dictionary at n = 2."""
import sympy as sp
from itertools import product, combinations
I = sp.I
w8 = sp.exp(sp.pi * I / 4)
dict_terms = []
for d1, d2, q in product([0, 1], repeat=3):
    dict_terms.append((d1, d2, q))
def tval(t, z):
    d1, d2, q = t
    return (I ** (d1 * z[0] + d2 * z[1])) * ((-1) ** (q * z[0] * z[1]))
pts = list(product([0, 1], repeat=2))
b = sp.Matrix([w8 ** (z[0] + z[1]) for z in pts])
hits = 0
for S in combinations(range(8), 3):
    A = sp.Matrix([[tval(dict_terms[j], z) for j in S] for z in pts])
    sol = sp.linsolve((A, b))
    if sol != sp.EmptySet:
        v = list(sol)[0]
        if all(sp.simplify(c) != 0 for c in v if not c.free_symbols):
            hits += 1
            if hits <= 3:
                print("terms", [dict_terms[j] for j in S])
                print("  coeffs", [sp.nsimplify(sp.simplify(c)) for c in v])
print("total 3-subsets admitting exact solutions:", hits)

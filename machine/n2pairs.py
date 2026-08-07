# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy"]
# ///
import sympy as sp
from itertools import product, combinations
I = sp.I
w8 = sp.exp(sp.pi * I / 4)
terms = list(product([0,1],repeat=3))
def tval(t, z):
    return (I**(t[0]*z[0]+t[1]*z[1]))*((-1)**(t[2]*z[0]*z[1]))
pts = list(product([0,1],repeat=2))
b = sp.Matrix([w8**(z[0]+z[1]) for z in pts])
bad = 0
for S in combinations(range(8), 2):
    A = sp.Matrix([[tval(terms[j], z) for j in S] for z in pts])
    if sp.linsolve((A, b)) != sp.EmptySet:
        bad += 1
print("2-term pairs admitting exact solutions:", bad, "of 28")

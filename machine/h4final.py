# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy"]
# ///
"""Final step of the (H4) restriction argument: is F_4 in the span of
the four fully symmetric dictionary terms at n = 4?"""
import sympy as sp
from itertools import product
I8 = sp.exp(sp.pi*sp.I/4)
pts = list(product([0,1],repeat=4))
def term(dall, qall, z):
    d = sum(z) if dall else 0
    q = sum(z[a]*z[b] for a in range(4) for b in range(a+1,4)) if qall else 0
    return (sp.I)**d * (-1)**q
A = sp.Matrix([[term(da, qa, z) for da in (0,1) for qa in (0,1)]
               for z in pts])
b = sp.Matrix([I8**sum(z) for z in pts])
print("F_4 in symmetric span:", sp.linsolve((A, b)) != sp.EmptySet)

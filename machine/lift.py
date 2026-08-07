# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy"]
# ///
"""Lift experiment: do the r(n) minimal witnesses lift to exact
quadratic-phase decompositions of F_n(z) = omega_8^{|z|}?
Term i: i^{d_i . z} (-1)^{q_i(z)}, q_i(z) = sum_{a<b} m_ab z_a z_b.
Solve for c in Q(omega_8): A c = b over all 2^n points z."""
import sympy as sp
from itertools import product

I = sp.I
w8 = sp.exp(sp.pi * I / 4)

def term(dvec, edges, z):
    q = sum(z[a] * z[b] for (a, b) in edges) % 2
    d = sum(dvec[k] * z[k] for k in range(len(z)))
    return (I ** d) * ((-1) ** q)

def attempt(n, fams, name):
    A = []
    b = []
    for z in product([0, 1], repeat=n):
        A.append([term(d, e, z) for (d, e) in fams])
        b.append(w8 ** sum(z))
    M = sp.Matrix(A)
    bv = sp.Matrix(b)
    sol, params = M.gauss_jordan_solve(M := sp.Matrix(A), bv) \
        if False else (None, None)
    aug = sp.Matrix(A)
    try:
        s = sp.linsolve((aug, bv))
        if s == sp.EmptySet:
            print(f"{name}: NO LIFT (inconsistent system) -> obstruction")
        else:
            print(f"{name}: LIFT EXISTS:")
            print("   ", list(s)[0])
    except Exception as ex:
        print(f"{name}: error {ex}")

# n=4 minimal witness (2-flat, zero diagonals):
z4 = [0, 0, 0, 0]
attempt(4, [
    (z4, []),
    (z4, [(0, 1)]),
    (z4, [(0, 1), (2, 3)]),
    (z4, [(2, 3)]),
], "n=4 flat")

# n=5 minimal witness (diagonals 0,0,e0,e0,e1,e1):
d0 = [0]*5; e0 = [1,0,0,0,0]; e1 = [0,1,0,0,0]
attempt(5, [
    (d0, [(0, 3), (2, 3)]),
    (d0, [(1, 4), (2, 3)]),
    (e0, [(2, 4)]),
    (e0, [(1, 3), (2, 4)]),
    (e1, [(1, 3), (1, 4)]),
    (e1, [(0, 3)]),
], "n=5 telescope")

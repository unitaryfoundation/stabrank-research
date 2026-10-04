"""Exact verification of a block identity candidate.

Input: a JSON file {"n": n, "terms": [[[re, im], ...] per degree ...]} where
each term is a list of coefficient vectors c_0, c_1, ..., c_d (entries as
[re, im] integers, Gaussian integers), meaning the term T(x) = sum_j x^j c_j.
Decides exactly, over Q(i)(x), whether Phi_n(x) = sum_k x^k delta_{n,k}
lies in the span of the terms, and prints the rational coefficients.
Also checks that every c_j with d <= 1 is a stabilizer state (exact test of
verify_independent.is_stabilizer_vector).
"""
import json, sys
import sympy as sp
sys.path.insert(0, "../spanning_vetting")
import numpy as np
from verify_independent import is_stabilizer_vector

x = sp.symbols("x")


def main(path):
    data = json.load(open(path))
    n = data["n"]
    N = 1 << n
    terms = []
    for t in data["terms"]:
        cols = []
        for cj in t:
            cols.append([sp.Integer(a) + sp.I * sp.Integer(b) for a, b in cj])
        terms.append(sum((x ** j * sp.Matrix(c) for j, c in enumerate(cols)), sp.zeros(N, 1)))
        for cj in t:
            re = np.array([a for a, b in cj], dtype=np.int64)
            im = np.array([b for a, b in cj], dtype=np.int64)
            if np.any(re) or np.any(im):
                ok = is_stabilizer_vector(re, im)
                print("  coefficient vector stabilizer:", bool(ok))
    G = sp.Matrix.hstack(*terms)
    pc = [bin(y).count("1") for y in range(N)]
    Phi = sp.Matrix([x ** k for k in pc])
    # solve G f = Phi over Q(i)(x) by Gaussian elimination
    aug = G.row_join(Phi)
    rG = G.rank(simplify=True)
    rA = aug.rank(simplify=True)
    print("rank G =", rG, " rank [G|Phi] =", rA)
    if rG == rA:
        sol = G.gauss_jordan_solve(Phi)[0]
        sol = sp.simplify(sol)
        print("coefficients f_p(x):")
        for p in range(G.shape[1]):
            print("  f_%d = %s" % (p + 1, sp.factor(sol[p])))
        resid = sp.simplify(G * sol - Phi)
        print("residual zero:", resid == sp.zeros(N, 1))
        return True
    print("NOT in the span")
    return False


if __name__ == "__main__":
    main(sys.argv[1])

"""A six-term stabilizer decomposition of D(8,2), verified exactly.

Construction. Let A = {x in F_2^8 : x_8 = 0, |x| even}, a flat of dimension
6, and let s(x) = (-1)^{binom(|x|, 2)}, an F_2-quadratic phase. Then
(1/2)(1_A - s 1_A) is the indicator of {x in A : |x| = 2 mod 4}, which is
E(K_7) on the first seven coordinates together with the seven weight-6
points p_i = 1^7 0 + e_i. For a pair {i, j} the four points p_i, p_j,
e_i + e_8, e_j + e_8 form a flat, and the vector

    t_{ij} = -|p_i> - |p_j> + |e_i + e_8> + |e_j + e_8>

is a stabilizer state (linear phase on a 2-flat). The pairs {1,2}, {3,4},
{5,6} cancel six of the junk points and add six edges at the vertex 8;
the line -|p_7> + |e_7 + e_8> cancels the last one and adds the seventh
edge. The sum is 1_{E(K_8)} = sqrt(28) D(8,2): six stabilizer terms.

The script rebuilds every term from its (k, x0, W, Q, l) parametrisation
with the challenge verifier's stabilizer_vector (exact sympy arithmetic),
solves for the coefficients, and checks the identity exactly. It writes
d82_rank6_witness.json in the format of the private D8_2_rank7.json.
"""
import itertools
import json
import math
import os
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, "/Users/vincent.russo/Projects/genesis/stabrank/verify_challenge")
from stabrank_verify import stabilizer_vector  # noqa: E402
from to_witness import term_from_vector  # noqa: E402

N_QUBITS = 8


def idx(bits):
    return sum(b << (N_QUBITS - 1 - i) for i, b in enumerate(bits))


def vec(points, signs):
    v = np.zeros(1 << N_QUBITS, dtype=complex)
    for p, s in zip(points, signs):
        v[idx(p)] += s
    return v


def e(*ii):
    x = [0] * N_QUBITS
    for i in ii:
        x[i] = 1
    return tuple(x)


def junk(i):
    x = [1] * 7 + [0]
    x[i] = 0
    return tuple(x)


def build_terms():
    A = [x for x in itertools.product([0, 1], repeat=N_QUBITS)
         if x[7] == 0 and sum(x) % 2 == 0]
    t1 = vec(A, [1] * len(A))
    t2 = vec(A, [(-1) ** (sum(x) * (sum(x) - 1) // 2) for x in A])
    terms = [t1, t2]
    for i, j in [(0, 1), (2, 3), (4, 5)]:
        terms.append(vec([junk(i), junk(j), e(i, 7), e(j, 7)], [-1, -1, 1, 1]))
    terms.append(vec([junk(6), e(6, 7)], [-1, 1]))
    return terms


def main():
    terms = build_terms()
    target = vec([e(i, j) for i in range(N_QUBITS) for j in range(i + 1, N_QUBITS)],
                 [1] * 28)
    # float sanity check first
    coeffs_f = np.array([0.5, -0.5, 1, 1, 1, 1])
    assert np.abs(sum(c * t for c, t in zip(coeffs_f, terms)) - target).max() == 0

    params = [term_from_vector(t, 2, N_QUBITS) for t in terms]
    cols = [stabilizer_vector(p, 2, N_QUBITS) for p in params]
    M = sp.Matrix.hstack(*cols)
    tgt = sp.Matrix([int(a.real) for a in target]) / sp.sqrt(28)
    sol, free = M.gauss_jordan_solve(tgt)
    sol = sol.subs({f: 0 for f in free})
    resid = (M * sol - tgt).applyfunc(sp.simplify)
    exact = resid == sp.zeros(1 << N_QUBITS, 1)
    coeffs = [sp.nsimplify(sp.simplify(c)) for c in sol]
    print("exact identity sum_j c_j t_j = D(8,2):", exact)
    print("coefficients:", coeffs)
    print("supports:", [int(np.count_nonzero(t)) for t in terms])
    print("all terms real:", all(np.allclose(t.imag, 0) for t in terms))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "d82_rank6_witness.json")
    with open(out, "w") as f:
        json.dump({"target": "D(8,2)", "rank": 6, "exact": bool(exact),
                   "terms": params, "coeffs": [str(c) for c in coeffs]}, f, indent=1)
    print("wrote", out)
    return 0 if exact else 1


if __name__ == "__main__":
    raise SystemExit(main())

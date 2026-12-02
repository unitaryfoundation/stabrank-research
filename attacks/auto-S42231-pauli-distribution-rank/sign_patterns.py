"""Pure states with the same Pauli distribution as T^n (n = 2, 3).

rho_s = 2^-n sum_{P in {I,X,Y}^n} s_P 2^(-w(P)/2) P, s_I = 1, s_P = +-1.
tr rho_s = 1 and tr rho_s^2 = 1 for every sign pattern, so rho_s is a pure
state iff it is positive semidefinite, iff its least eigenvalue is >= 0.
Counts the PSD patterns and how many are products of one-qubit T-type states.
"""
import itertools
import sys

import numpy as np

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
SINGLE = [I2, X, Y]


def paulis(n):
    out = []
    for idx in itertools.product(range(3), repeat=n):
        M = np.array([[1]], dtype=complex)
        for i in idx:
            M = np.kron(M, SINGLE[i])
        w = sum(1 for i in idx if i)
        out.append((idx, M * 2 ** (-w / 2)))
    return out


def is_product_pattern(signs, idxs, n):
    # product pattern: s_P = prod_j t_j(P_j) with t_j(I) = 1
    loc = {}
    for s, idx in zip(signs, idxs):
        if sum(1 for i in idx if i) == 1:
            j = next(k for k, i in enumerate(idx) if i)
            loc[(j, idx[j])] = s
    for s, idx in zip(signs, idxs):
        p = 1
        for j, i in enumerate(idx):
            if i:
                p *= loc[(j, i)]
        if p != s:
            return False
    return True


def main(n):
    ps = paulis(n)
    idxs = [p[0] for p in ps]
    mats = [p[1] for p in ps]
    m = len(ps) - 1
    psd = prod = 0
    for bits in itertools.product((1, -1), repeat=m):
        signs = (1,) + bits
        rho = sum(s * M for s, M in zip(signs, mats)) / 2 ** n
        if np.linalg.eigvalsh(rho)[0] > -1e-9:
            psd += 1
            if is_product_pattern(signs, idxs, n):
                prod += 1
    print(f"n={n}: sign patterns {2**m}, PSD (pure) {psd}, product {prod}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2)

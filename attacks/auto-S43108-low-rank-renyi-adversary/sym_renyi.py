"""Exact second stabilizer Renyi moment Psi_2 of symmetric superpositions.

f = sum_j c_j |b_j>^{(x) n},  b_j among the six one-qubit stabilizer states.
<f|P|f> depends only on the letter counts (nI, nX, nY, nZ) of the Pauli string P, so
    Psi_2(f) = 2^{-n} sum_types multinom(n; type) <f|P_type|f>^4 / ||f||^8
is an exact sum over O(n^3) types. Rank chi(f) <= k (number of distinct b_j).
Ratio R = log2(1/Psi_2) / log2(k): f^{(x)N} rules out Renyi degree < R.

usage: sym_renyi.py check | search K NMIN NMAX RESTARTS SEED
"""
import itertools, math, sys
import numpy as np
from scipy.optimize import minimize

s2 = 1 / math.sqrt(2)
B = {"0": np.array([1, 0], complex), "1": np.array([0, 1], complex),
     "+": np.array([s2, s2], complex), "-": np.array([s2, -s2], complex),
     "+i": np.array([s2, 1j * s2], complex), "-i": np.array([s2, -1j * s2], complex)}
PAULI = [np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex),
         np.array([[0, -1j], [1j, 0]], complex), np.diag([1, -1]).astype(complex)]


def types(n):
    t = [(a, b, c, n - a - b - c) for a in range(n + 1) for b in range(n + 1 - a)
         for c in range(n + 1 - a - b)]
    t = np.array(t, dtype=float)
    lg = np.vectorize(math.lgamma)
    logm = math.lgamma(n + 1) - lg(t + 1).sum(axis=1)
    return t, logm


class Model:
    def __init__(self, labels, n):
        self.k, self.n = len(labels), n
        vs = [B[l] for l in labels]
        self.t, self.logm = types(n)
        # pair[i][j] = product over letters of <b_i|P|b_j>^{count}, as complex array over types
        self.pair = np.zeros((self.k, self.k, len(self.t)), complex)
        self.ov = np.zeros((self.k, self.k), complex)
        for i, j in itertools.product(range(self.k), repeat=2):
            m = np.array([vs[i].conj() @ P @ vs[j] for P in PAULI])
            m = np.where(np.abs(m) < 1e-12, 0, m)
            ti = self.t.astype(int)
            self.pair[i, j] = np.prod(np.power(m[None, :], ti), axis=1)
            self.ov[i, j] = (vs[i].conj() @ vs[j]) ** n

    def psi2(self, c):
        norm2 = (c.conj() @ self.ov @ c).real
        ev = np.einsum("i,ijt,j->t", c.conj(), self.pair, c).real
        logs = self.logm - self.n * math.log(2)
        return float(np.sum(np.exp(logs) * ev ** 4) / norm2 ** 4)


def vec(x, k):
    return x[:k] + 1j * x[k:]


def best(model, restarts, rng):
    k = model.k
    out = (np.inf, None)
    for _ in range(restarts):
        x0 = rng.normal(size=2 * k)
        f = lambda x: math.log(max(model.psi2(vec(x, k)), 1e-300))
        r = minimize(f, x0, method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-9, "fatol": 1e-12})
        r = minimize(f, r.x, method="BFGS")
        if r.fun < out[0]:
            out = (r.fun, r.x)
    return math.exp(out[0]), out[1]


def main():
    if sys.argv[1] == "check":
        m = Model(["0"], 5); print("|0^5>:", m.psi2(np.array([1.0 + 0j])))
        m = Model(["0", "+"], 6); p, x = best(m, 20, np.random.default_rng(1))
        print("rank2 |0^6>+c|+^6> min:", p, "coeffs", vec(x, 2) / vec(x, 2)[0])
        return
    K, n0, n1, R, seed = map(int, sys.argv[2:7])
    rng = np.random.default_rng(seed)
    overall = (0, None)
    for labels in itertools.combinations(list(B), K):
        for n in range(n0, n1 + 1):
            m = Model(list(labels), n)
            p, x = best(m, R, rng)
            ratio = math.log2(1 / p) / math.log2(K)
            if ratio > overall[0]:
                overall = (ratio, (labels, n, p, vec(x, K)))
                print(f"NEW k={K} {labels} n={n} psi2={p:.6g} ratio={ratio:.4f}", flush=True)
    print("BEST", overall[0], overall[1])


if __name__ == "__main__":
    main()

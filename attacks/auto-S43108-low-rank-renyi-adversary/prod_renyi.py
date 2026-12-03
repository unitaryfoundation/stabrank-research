"""Exact Psi_2 of superpositions of k product stabilizer states, and an annealing search.

f = sum_j c_j |L[j,1]> (x) ... (x) |L[j,n]>, letters L[j,q] among the six one-qubit
stabilizer states. Since <f|P|f> is real,
  2^n ||f||^8 Psi_2 = sum_P <f|P|f>^4 = sum_{i1..i8} cbar_i1 c_i2 ... cbar_i7 c_i8 prod_q W[L_i1q..L_i8q],
  W[a1..a8] = sum_{P in I,X,Y,Z} <a1|P|a2><a3|P|a4><a5|P|a6><a7|P|a8>.
Cost O(k^8 n) per evaluation. chi(f) <= k, so f^{(x)N} rules out Renyi degree < log2(1/Psi_2)/log2 k.

usage: prod_renyi.py check | anneal K N STEPS SEED
"""
import math, sys
import numpy as np
from scipy.optimize import minimize

s2 = 1 / math.sqrt(2)
ST = np.array([[1, 0], [0, 1], [s2, s2], [s2, -s2], [s2, 1j * s2], [s2, -1j * s2]], complex)
NAMES = ["0", "1", "+", "-", "+i", "-i"]
PA = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
M = np.einsum("ax,pxy,by->abp", ST.conj(), np.array(PA, complex), ST)        # <a|P|b>
W = np.einsum("abp,cdp,efp,ghp->abcdefgh", M, M, M, M)                       # 6^8 table
OV = ST.conj() @ ST.T                                                           # <a|b>


def psi2(L, c):
    k, n = L.shape
    T = np.ones((k,) * 8, complex)
    G = np.ones((k, k), complex)
    for q in range(n):
        l = L[:, q]
        T = T * W[np.ix_(l, l, l, l, l, l, l, l)]
        G = G * OV[np.ix_(l, l)]
    cb = c.conj()
    num = np.einsum("abcdefgh,a,b,c,d,e,f,g,h->", T, cb, c, cb, c, cb, c, cb, c, optimize=True).real
    norm2 = (cb @ G @ c).real
    return num / 2 ** n / norm2 ** 4


def opt_c(L, rng, restarts=3, x0=None):
    k = L.shape[0]
    f = lambda x: math.log(max(psi2(L, x[:k] + 1j * x[k:]), 1e-300))
    best = (np.inf, None)
    starts = ([x0] if x0 is not None else []) + [rng.normal(size=2 * k) for _ in range(restarts)]
    for s in starts:
        r = minimize(f, s, method="BFGS", options={"maxiter": 300})
        if r.fun < best[0]:
            best = (r.fun, r.x)
    return math.exp(best[0]), best[1]


def main():
    rng = np.random.default_rng(int(sys.argv[-1]) if sys.argv[1] != "check" else 1)
    if sys.argv[1] == "check":
        L = np.array([[0] * 6, [2] * 6])
        print("rank2 |0^6>+c|+^6>:", opt_c(L, rng, 10)[0])
        return
    K, N, steps = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    L = rng.integers(0, 6, size=(K, N)); L[0] = 0
    p, x = opt_c(L, rng)
    best = (p, L.copy(), x)
    temp = 0.3
    for s in range(steps):
        L2 = L.copy()
        j, q = rng.integers(1, K), rng.integers(0, N)
        L2[j, q] = rng.integers(0, 6)
        p2, x2 = opt_c(L2, rng, 1, x)
        if p2 < p or rng.random() < math.exp(-(math.log(p2) - math.log(p)) / temp):
            L, p, x = L2, p2, x2
            if p < best[0]:
                best = (p, L.copy(), x)
                print(f"step {s} psi2={p:.6g} ratio={math.log2(1/p)/math.log2(K):.4f}", flush=True)
        temp = max(0.01, temp * 0.999)
    p, L, x = best
    print("BEST ratio", math.log2(1 / p) / math.log2(K), "psi2", p)
    print("letters", [[NAMES[a] for a in row] for row in L])
    print("coeffs", np.round((x[:K] + 1j * x[K:]) / (x[0] + 1j * x[K]), 6))


if __name__ == "__main__":
    main()

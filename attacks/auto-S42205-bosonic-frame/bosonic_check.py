"""Checks for the bosonic form of the fat-point frame (S42205).

Sym^k(C^N), N = 2^n, as homogeneous polynomials with the Bombieri inner product;
orthonormal coordinates c_alpha = a_alpha sqrt(alpha!/k!).  t = d + 1.
  Sigma = sum_s Pi_s,  Pi_s = projector onto (s.x)^t Sym^(k-t)
  M     = binom(k,t) iota^T (Q_t (x) I) iota,  Q_t = sum_s |s^t><s^t|
  K     = iota^T (P_V (x) I) iota,  P_V = projector onto V_t = span{s^t}
Checks Sigma <= M <= binom(k,t) Sigma and prints lambda+(Sigma), lambda+(M)/binom,
kappa = lambda+(K), and ||P_V T^t||^2.
Mode 'gram n tmax': spectrum of the Gram matrix <s|s'>^t and its Gershgorin radius.
Usage: bosonic_check.py frame n t k [t k ...]  |  bosonic_check.py gram n tmax
"""
import itertools
import math
import sys

import numpy as np


def monomials(N, k):
    mons = [a for a in itertools.product(range(k + 1), repeat=N) if sum(a) == k]
    return mons, {a: i for i, a in enumerate(mons)}


def fact_vec(mons):
    return np.array([math.prod(math.factorial(e) for e in a) for a in mons], dtype=float)


def stabilizer_states(n):
    N = 2 ** n
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    S = np.diag([1, 1j])

    def one(g, q):
        M = np.eye(1)
        for p in range(n):
            M = np.kron(M, g if p == q else np.eye(2))
        return M

    gens = [one(H, q) for q in range(n)] + [one(S, q) for q in range(n)]
    for c in range(n):
        for tg in range(n):
            if c != tg:
                P = np.zeros((N, N))
                for x in range(N):
                    P[x ^ ((((x >> (n - 1 - c)) & 1)) << (n - 1 - tg)), x] = 1
                gens.append(P)

    def key(v):
        i = int(np.argmax(np.abs(v) > 1e-9))
        w = v / (v[i] / abs(v[i]))
        return tuple(np.round(w, 6).view(float))

    v0 = np.zeros(N, complex)
    v0[0] = 1
    seen = {key(v0): v0}
    frontier = [v0]
    while frontier:
        new = []
        for v in frontier:
            for g in gens:
                w = g @ v
                kk = key(w)
                if kk not in seen:
                    seen[kk] = w
                    new.append(w)
        frontier = new
    return np.array(list(seen.values()))


def power_poly(s, mons, k):
    """orthonormal coords of s^(tensor k), i.e. of the polynomial (s.x)^k."""
    f = fact_vec(mons)
    a = np.array([math.factorial(k) / fi * np.prod([s[i] ** e for i, e in enumerate(al)])
                  for al, fi in zip(mons, f)])
    return a * np.sqrt(f / math.factorial(k))


def multiply(col, mons_t, t, mons_k, idx_k, k):
    """orthonormal coords of (poly col) * x^beta for all beta of degree k - t."""
    A = col * np.sqrt(math.factorial(t) / fact_vec(mons_t))
    betas, _ = monomials(len(mons_t[0]), k - t)
    G = np.zeros((len(mons_k), len(betas)), dtype=complex)
    for b, be in enumerate(betas):
        for i, al in enumerate(mons_t):
            G[idx_k[tuple(x + y for x, y in zip(al, be))], b] += A[i]
    return G * np.sqrt(fact_vec(mons_k) / math.factorial(k))[:, None]


def iota(mons_t, idx_t, t, mons_k, k):
    """isometric inclusion Sym^k -> Sym^t (x) Sym^(k-t)."""
    N = len(mons_t[0])
    mons_r, _ = monomials(N, k - t)
    fk, ft, fr = fact_vec(mons_k), fact_vec(mons_t), fact_vec(mons_r)
    out = np.zeros((len(mons_t) * len(mons_r), len(mons_k)))
    for g, ga in enumerate(mons_k):
        for b, be in enumerate(mons_r):
            al = tuple(x - y for x, y in zip(ga, be))
            if min(al) < 0:
                continue
            a = idx_t[al]
            out[a * len(mons_r) + b, g] = np.sqrt(
                (math.factorial(t) / ft[a]) * (math.factorial(k - t) / fr[b])
                / (math.factorial(k) / fk[g]))
    return out, len(mons_r)


def compress(X, io, r):
    """iota^T (X (x) I_r) iota for an operator X on Sym^t."""
    D = X.shape[0]
    I3 = io.reshape(D, r, -1)
    XI = np.einsum("ab,brg->arg", X, I3).reshape(io.shape)
    Y = io.T @ XI
    return (Y + Y.conj().T) / 2


def lam_plus(A, tol=1e-9):
    ev = np.linalg.eigvalsh(A)
    return ev, float(ev[ev > tol * max(1.0, ev.max())].min())


def frame(n, t, k, stabs):
    N = 2 ** n
    mons_t, idx_t = monomials(N, t)
    mons_k, idx_k = monomials(N, k)
    D = len(mons_k)
    Sig = np.zeros((D, D), dtype=complex)
    for s in stabs:
        Q, _ = np.linalg.qr(multiply(power_poly(s, mons_t, t), mons_t, t, mons_k, idx_k, k))
        Sig += Q @ Q.conj().T
    Vt = np.array([power_poly(s, mons_t, t) for s in stabs]).T
    Qt = Vt @ Vt.conj().T
    U, sv, _ = np.linalg.svd(Vt, full_matrices=False)
    PV = U[:, sv > 1e-8 * sv[0]] @ U[:, sv > 1e-8 * sv[0]].conj().T
    io, r = iota(mons_t, idx_t, t, mons_k, k)
    b = math.comb(k, t)
    Mop = b * compress(Qt, io, r)
    K = compress(PV, io, r)
    low = np.linalg.eigvalsh(Mop - Sig).min()
    high = np.linalg.eigvalsh(b * Sig - Mop).min()
    evS, lS = lam_plus(Sig)
    _, lM = lam_plus(Mop)
    _, kap = lam_plus(K)
    tv = np.ones(1)
    for _ in range(n):
        tv = np.kron(tv, np.array([1, np.exp(1j * np.pi / 4)]) / np.sqrt(2))
    tq = float(np.linalg.norm(PV @ power_poly(tv, mons_t, t)) ** 2)
    rk = int(np.sum(evS > 1e-9 * evS.max()))
    print(f"n={n} t={t} k={k}: dimSym^k={D} rankSigma={rk} min eig(M-Sigma)={low:.2e} "
          f"min eig(bSigma-M)={high:.2e} | lam+(Sigma)={lS:.5g} lam+(M)/b={lM / b:.5g} "
          f"b={b} kappa={kap:.5g} ||P_V T^t||^2={tq:.5g}")
    sys.stdout.flush()


def gram(n, tmax, stabs):
    O = stabs.conj() @ stabs.T
    A = np.abs(O)
    print(f"n={n}: {len(stabs)} stabilizer states; overlap counts per |<s0|s>|^2:",
          {round(float(v), 4): int(c) for v, c in zip(*np.unique(np.round(A[0] ** 2, 6),
                                                              return_counts=True))})
    for t in range(1, tmax + 1):
        G = O ** t
        ev = np.linalg.eigvalsh((G + G.conj().T) / 2)
        R = float((A ** t).sum(axis=1).max() - 1)
        print(f"  t={t}: eig min={ev.min():.5f} max={ev.max():.5f} Gershgorin R={R:.5f}")
    sys.stdout.flush()


if __name__ == "__main__":
    mode, n = sys.argv[1], int(sys.argv[2])
    stabs = stabilizer_states(n)
    if mode == "gram":
        gram(n, int(sys.argv[3]), stabs)
    else:
        pairs = [int(x) for x in sys.argv[3:]]
        for t, k in zip(pairs[0::2], pairs[1::2]):
            frame(n, t, k, stabs)

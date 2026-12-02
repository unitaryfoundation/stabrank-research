"""Full commutant relaxation of J_(k,d) at small n.

Sym^k(C^N), N = 2^n, is handled as homogeneous polynomials of degree k with the
Bombieri inner product; orthonormal coordinates c_alpha = a_alpha sqrt(alpha!/k!).
V_t  = span{(s.x)^t : s stabilizer}.
W_t  = {v in Sym^t : R(T_b) v = v for |b| = 6, 10, ... <= t}; by slot symmetry one
       b per weight suffices, and v is fixed iff it is a 1-eigenvector of
       M_b = B^T R_b B (B = orthonormal symmetric basis), since R_b is unitary.
J    = span{(s.x)^t x^beta},  J' = span{w x^beta, w in W_t},  t = d + 1.
Prints dims and distances of (T^n)^k to J and J'.
Usage: relaxation_dims.py n t k [t k ...]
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
        ops = [np.eye(2)] * n
        ops[q] = g
        M = ops[0]
        for o in ops[1:]:
            M = np.kron(M, o)
        return M

    gens = [one(H, q) for q in range(n)] + [one(S, q) for q in range(n)]
    for c in range(n):
        for tg in range(n):
            if c != tg:
                P = np.zeros((N, N))
                for x in range(N):
                    bc = (x >> (n - 1 - c)) & 1
                    y = x ^ (bc << (n - 1 - tg))
                    P[y, x] = 1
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
    return list(seen.values())


def power_poly(s, mons, k):
    """orthonormal coords of (s.x)^k, i.e. of s^(tensor k)."""
    f = fact_vec(mons)
    a = np.array([math.factorial(k) / fi * np.prod([s[i] ** e for i, e in enumerate(al)])
                  for al, fi in zip(mons, f)])
    return a * np.sqrt(f / math.factorial(k))


def W_basis(n, t, mons, idx):
    N = 2 ** n
    D = len(mons)
    f = fact_vec(mons)
    orb = math.factorial(t) / f
    tuples = np.stack(np.unravel_index(np.arange(N ** t), (N,) * t), axis=1).astype(np.int8)
    menc = np.zeros(len(mons), dtype=np.int64)
    for i, a in enumerate(mons):
        e = 0
        for x in a:
            e = e * (t + 1) + x
        menc[i] = e
    order = np.argsort(menc)

    def mindex(T):
        enc = np.zeros(T.shape[0], dtype=np.int64)
        for j in range(N):
            enc = enc * (t + 1) + (T == j).sum(axis=1)
        pos = np.searchsorted(menc[order], enc)
        return order[pos]

    m0 = mindex(tuples)
    fixed = np.eye(D)
    for w in range(6, t + 1, 4):
        par = np.zeros(len(tuples), dtype=np.int8)
        for a in range(w):
            par ^= tuples[:, a]
        Tb = tuples.copy()
        Tb[:, :w] ^= par[:, None]
        m1 = mindex(Tb)
        M = np.zeros((D, D))
        np.add.at(M, (m1, m0), 1.0)
        M = M / np.sqrt(np.outer(orb, orb))
        # restrict to current fixed space, take 1-eigenspace
        A = fixed.T @ M @ fixed
        ev, U = np.linalg.eigh((A + A.T) / 2)
        fixed = fixed @ U[:, ev > 1 - 1e-9]
    return fixed  # columns: orthonormal coords in Sym^t


def multiply(cols_t, mons_t, t, mons_k, idx_k, k):
    """all products (column poly) * x^beta, deg beta = k - t; returns orthonormal coords."""
    ft = fact_vec(mons_t)
    fk = fact_vec(mons_k)
    A = cols_t * np.sqrt(math.factorial(t) / ft)[:, None]
    betas, _ = monomials(len(mons_t[0]), k - t)
    out = []
    for be in betas:
        G = np.zeros((len(mons_k), A.shape[1]), dtype=A.dtype)
        for i, al in enumerate(mons_t):
            G[idx_k[tuple(x + y for x, y in zip(al, be))], :] += A[i, :]
        out.append(G)
    G = np.concatenate(out, axis=1)
    return G * np.sqrt(fk / math.factorial(k))[:, None]


def span_dist(G, target):
    U, sv, _ = np.linalg.svd(G, full_matrices=False)
    r = int(np.sum(sv > 1e-8 * sv[0])) if len(sv) else 0
    Q = U[:, :r]
    res = target - Q @ (Q.conj().T @ target)
    return r, float(np.linalg.norm(res))


def k_operator(W, mons_t, idx_t, t, mons_k, k):
    """K = iota^T (P_W (x) I) iota on Sym^k, iota: Sym^k -> Sym^t (x) Sym^(k-t) isometric."""
    N = len(mons_t[0])
    mons_r, idx_r = monomials(N, k - t)
    fk, ft, fr = fact_vec(mons_k), fact_vec(mons_t), fact_vec(mons_r)
    iota = np.zeros((len(mons_t) * len(mons_r), len(mons_k)))
    for g, ga in enumerate(mons_k):
        for b, be in enumerate(mons_r):
            al = tuple(x - y for x, y in zip(ga, be))
            if min(al) < 0:
                continue
            a = idx_t[al]
            iota[a * len(mons_r) + b, g] = np.sqrt(
                (math.factorial(t) / ft[a]) * (math.factorial(k - t) / fr[b])
                / (math.factorial(k) / fk[g]))
    PW = W @ W.T
    I3 = iota.reshape(len(mons_t), len(mons_r), len(mons_k))
    PI = np.einsum("ab,brg->arg", PW, I3).reshape(iota.shape)
    return iota.T @ PI


def run(n, t, k, stabs):
    N = 2 ** n
    mons_t, idx_t = monomials(N, t)
    mons_k, idx_k = monomials(N, k)
    V = np.array([power_poly(s, mons_t, t) for s in stabs]).T
    dimV = span_dist(V, np.zeros(len(mons_t)))[0]
    W = W_basis(n, t, mons_t, idx_t)
    if k <= t:  # dims only: compare V_t with W_t
        PV = span_dist(np.concatenate([V, W.astype(complex)], axis=1), np.zeros(len(mons_t)))[0]
        print(f"n={n} t={t}: dimSym^t={len(mons_t)} dimV={dimV} dimW={W.shape[1]} dim(V+W)={PV}")
        sys.stdout.flush()
        return
    tq =np.array([1, np.exp(1j * np.pi / 4)]) / np.sqrt(2)
    tv = tq
    for _ in range(n - 1):
        tv = np.kron(tv, tq)
    target = power_poly(tv, mons_k, k)
    GJ = multiply(V, mons_t, t, mons_k, idx_k, k)
    GJp = multiply(W.astype(complex), mons_t, t, mons_k, idx_k, k)
    rJ, dJ = span_dist(GJ, target)
    rJp, dJp = span_dist(GJp, target)
    print(f"n={n} t={t} k={k} d={t-1}: dimSym^t={len(mons_t)} dimV={dimV} dimW={W.shape[1]} | "
          f"dimSym^k={len(mons_k)} dimJ={rJ} dimJ'={rJp} | dist(T,J)={dJ:.4f} dist(T,J')={dJp:.4f}")
    K = k_operator(W, mons_t, idx_t, t, mons_k, k)
    ev = np.linalg.eigvalsh((K + K.T) / 2)
    pos = ev[ev > 1e-9]
    kT = float(np.real(target.conj() @ K @ target))
    lam = float(pos.min()) if len(pos) else float("nan")
    bound = 1 - kT / lam if len(pos) else float("nan")
    print(f"    K: rank={len(pos)} lam+min={lam:.4g} lam max={ev.max():.4f} <T|K|T>={kT:.4g} "
          f"frame bound dist^2 >= {bound:.4f} (true dist^2 to J' = {dJp**2:.4f})")
    sys.stdout.flush()


if __name__ == "__main__":
    n = int(sys.argv[1])
    stabs = stabilizer_states(n)
    print(f"n={n}: {len(stabs)} stabilizer states")
    pairs = [int(x) for x in sys.argv[2:]]
    for t, k in zip(pairs[0::2], pairs[1::2]):
        run(n, t, k, stabs)

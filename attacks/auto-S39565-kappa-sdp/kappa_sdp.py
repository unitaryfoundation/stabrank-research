"""Span robustness kappa(V) = tau_sdp^stab(V) of S40642, by SDP, and a search for spans with large kappa.

kappa(V) = min sum_t lam_t  s.t.  lam >= 0,  sum_t lam_t |t><t|  >=  P_V  (t over all n-qubit stabilizer states).
Usage: kappa_sdp.py n k iters seed      (k states per span, or a range a-b; local search with `iters` proposals)
"""
import sys, itertools
import numpy as np
import cvxpy as cp

def stabilizer_states(n):
    d = 2 ** n
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2); S = np.diag([1, 1j])
    def one(v, U, q):
        v = v.reshape([2] * n); v = np.moveaxis(np.tensordot(U, v, axes=([1], [q])), 0, q); return v.reshape(d)
    def cz(v, i, j):
        idx = np.arange(d); m = ((idx >> (n - 1 - i)) & 1) & ((idx >> (n - 1 - j)) & 1)
        return v * np.where(m, -1, 1)
    def key(v):
        a = v[np.argmax(np.abs(v) > 1e-9)]; w = v * (abs(a) / a)
        return (np.round(w * 1e6) + 0.0).tobytes()
    v0 = np.zeros(d, complex); v0[0] = 1
    seen = {key(v0): v0}; frontier = [v0]
    gates = [lambda v, q=q: one(v, H, q) for q in range(n)] + [lambda v, q=q: one(v, S, q) for q in range(n)]
    gates += [lambda v, i=i, j=j: cz(v, i, j) for i, j in itertools.combinations(range(n), 2)]
    while frontier:
        nxt = []
        for v in frontier:
            for g in gates:
                w = g(v); kk = key(w)
                if kk not in seen: seen[kk] = w; nxt.append(w)
        frontier = nxt
    return np.array(list(seen.values()))

class Kappa:
    def __init__(self, T):
        self.T = T; N, d = T.shape; self.d = d
        R = np.einsum('ti,tj->tij', T, T.conj())              # |t><t|
        Re, Im = R.real, R.imag
        top = np.concatenate([Re, -Im], axis=2); bot = np.concatenate([Im, Re], axis=2)
        B = np.concatenate([top, bot], axis=1).reshape(N, -1).T  # (4d^2, N), real embedding
        self.lam = cp.Variable(N, nonneg=True); self.P = cp.Parameter((2 * d, 2 * d), symmetric=True)
        Z = cp.Variable((2 * d, 2 * d), PSD=True)
        self.prob = cp.Problem(cp.Minimize(cp.sum(self.lam)), [Z == cp.reshape(B @ self.lam, (2 * d, 2 * d), order='C') - self.P])
    def __call__(self, V):                                   # V: rows spanning the subspace
        Q, _ = np.linalg.qr(V.T); r = np.linalg.matrix_rank(V, tol=1e-9); Q = Q[:, :r]
        Pc = Q @ Q.conj().T; Pr = np.block([[Pc.real, -Pc.imag], [Pc.imag, Pc.real]])
        self.P.value = (Pr + Pr.T) / 2
        self.prob.solve(solver=cp.CLARABEL)
        return self.prob.value, r                              # the embedding preserves the LMI, so sum(lam) = kappa

def search(n, k, iters, seed):
    rng = np.random.default_rng(seed); T = stabilizer_states(n); kap = Kappa(T); N = len(T)
    G = np.abs(T @ T.conj().T)
    print(f"n={n} states={N} k={k}", flush=True)
    idx = [0] + list(rng.choice(np.arange(1, N), k - 1, replace=False)); best, r = kap(T[idx])
    for it in range(iters):
        cand = list(idx); pos = rng.integers(1, k)
        if rng.random() < 0.7:                                 # near-dependency bias: overlap with a member
            m = cand[rng.integers(k)]; pool = np.where((G[m] > 0.2) & (G[m] < 0.99))[0]
            new = int(rng.choice(pool)) if len(pool) else int(rng.integers(N))
        else:
            new = int(rng.integers(N))
        if new in cand: continue
        cand[pos] = new; val, rr = kap(T[cand])
        if rr == k and val > best + 1e-7:
            idx, best, r = cand, val, rr; print(f"it={it} kappa={best:.6f} idx={idx}", flush=True)
    print(f"FINAL n={n} k={k} kappa={best:.6f} idx={idx}", flush=True)

if __name__ == "__main__":
    n = int(sys.argv[1]); ks = sys.argv[2].split("-"); iters, seed = map(int, sys.argv[3:5])
    for k in range(int(ks[0]), int(ks[-1]) + 1):               # k may be a range "a-b"
        search(n, k, iters, seed)

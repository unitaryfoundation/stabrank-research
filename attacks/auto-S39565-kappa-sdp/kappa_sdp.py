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
        self.T = T; self.d = T.shape[1]
    def __call__(self, V, tol=1e-5, start=64, add=64):
        """Column generation on the dual: max tr(P Y), Y >= 0, <t|Y|t> <= 1 for t in a working set S.
        UB = restricted value (>= kappa); LB = tr(P Y)/max_t <t|Y|t> over ALL t (a feasible dual, <= kappa)."""
        T, d = self.T, self.d
        Q, _ = np.linalg.qr(V.T); r = np.linalg.matrix_rank(V, tol=1e-9); Q = Q[:, :r]; P = Q @ Q.conj().T
        w = np.linalg.norm(T @ Q.conj(), axis=1)                # |P_V t|
        S = list(np.argsort(-w)[:start]); LB = 0.0
        for _ in range(200):
            A = np.array([np.outer(T[t].conj(), T[t]).flatten('F') for t in S])   # row . vec_F(Y) = <t|Y|t>
            Y = cp.Variable((d, d), hermitian=True)
            prob = cp.Problem(cp.Maximize(cp.real(cp.trace(P @ Y))), [Y >> 0, cp.real(A @ cp.vec(Y, order='F')) <= 1])
            UB = prob.solve(solver=cp.CLARABEL); Yv = (Y.value + Y.value.conj().T) / 2
            e, U = np.linalg.eigh(Yv); Yv = (U * np.maximum(e, 0)) @ U.conj().T   # clip to an exactly PSD witness
            vals = np.real(np.einsum('ti,ij,tj->t', T.conj(), Yv, T)); vmax = vals.max()
            LB = max(LB, np.real(np.trace(P @ Yv)) / max(vmax, 1.0))
            if UB <= LB * (1 + tol): break
            new = [t for t in np.argsort(-vals)[:add] if t not in set(S)]
            if not new: break
            S += new
        return LB, r                                           # lower bound from a PSD Y feasible for every stabilizer state

def search(n, k, iters, seed):
    rng = np.random.default_rng(seed); T = stabilizer_states(n); kap = Kappa(T); N = len(T)
    print(f"n={n} states={N} k={k}", flush=True)
    idx = [0] + list(rng.choice(np.arange(1, N), k - 1, replace=False)); best, r = kap(T[idx])
    for it in range(iters):
        cand = list(idx); pos = rng.integers(1, k)
        if rng.random() < 0.7:                                 # near-dependency bias: overlap with a member
            m = cand[rng.integers(k)]; Gm = np.abs(T @ T[m].conj()); pool = np.where((Gm > 0.2) & (Gm < 0.99))[0]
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

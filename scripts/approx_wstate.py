"""R9 / round 6: approximate stabilizer rank of W_n at constant error.

Computes
  F_r(n) = max over r-dim spans V of stabilizer states of || P_V W_n ||^2,
exactly for r <= 2 (full pair scan) and by local search for r >= 3;
and mu(r) = min lambda_min of the Gram matrix of r independent stabilizer states.
"""
import sys, itertools
import numpy as np
sys.path.insert(0, "/Users/farrokhlabib/Documents/github/analytic_rank/scripts")
from dtop_common import all_stab, iter_stab_chunks


def wstate(n):
    v = np.zeros(1 << n, dtype=np.complex128)
    for i in range(n):
        v[1 << i] = 1.0
    return v / np.sqrt(n)


def proj_sq(V, w):
    """|| P_span(V) w ||^2, V rows = vectors (not nec. orthonormal)."""
    B = np.linalg.qr(V.conj().T)[0]
    return float(np.sum(np.abs(B.conj().T @ w) ** 2))


def exact_r1_r2(n, chunk=400):
    S, _ = all_stab(n)
    S = S.astype(np.complex128)
    W = wstate(n)
    w = S.conj() @ W                      # <s_j | W>
    best1 = float(np.max(np.abs(w) ** 2))
    N = S.shape[0]
    best2, arg2 = 0.0, None
    aw2 = np.abs(w) ** 2
    for lo in range(0, N, chunk):
        hi = min(N, lo + chunk)
        G = S[lo:hi].conj() @ S.T          # (hi-lo, N)  <s_j|s_k>
        num = aw2[lo:hi, None] + aw2[None, :] - 2 * np.real(G * np.conj(w[lo:hi, None]) * w[None, :])
        den = 1.0 - np.abs(G) ** 2
        ok = den > 1e-9
        val = np.where(ok, num / np.where(ok, den, 1.0), -1.0)
        m = float(np.max(val))
        if m > best2:
            best2 = m
            k = np.unravel_index(np.argmax(val), val.shape)
            arg2 = (lo + int(k[0]), int(k[1]))
    return best1, best2, arg2, S, w


def local_search(S, w, W, r, rounds=40, restarts=12, seed=0):
    """Greedy + swap local search for the best r-subset."""
    rng = np.random.default_rng(seed)
    N = S.shape[0]
    best, bestset = 0.0, None
    for t in range(restarts):
        idx = list(rng.choice(N, size=r, replace=False))
        cur = proj_sq(S[idx], W)
        for _ in range(rounds):
            improved = False
            for p in range(r):
                base = [idx[q] for q in range(r) if q != p]
                Bv = S[base] if base else np.zeros((0, S.shape[1]), complex)
                # score every candidate by proj of W onto span(base + cand)
                if base:
                    Q = np.linalg.qr(Bv.conj().T)[0]
                    Wr = W - Q @ (Q.conj().T @ W)
                    R = S - (S @ Q.conj()) @ Q.conj().T   # residual of each candidate
                else:
                    Wr, R = W, S
                nr = np.linalg.norm(R, axis=1)
                good = nr > 1e-7
                sc = np.zeros(N)
                sc[good] = np.abs(R[good].conj() @ Wr) ** 2 / nr[good] ** 2
                j = int(np.argmax(sc))
                newv = (proj_sq(Bv, W) if base else 0.0) + float(sc[j])
                if newv > cur + 1e-12:
                    idx[p] = j
                    cur = newv
                    improved = True
            if not improved:
                break
        if cur > best:
            best, bestset = cur, list(idx)
    return best, bestset


def mu_small(n, r, trials=200000, seed=1):
    """min lambda_min over r-subsets of stabilizer states on n qubits."""
    S, _ = all_stab(n)
    S = S.astype(np.complex128)
    N = S.shape[0]
    rng = np.random.default_rng(seed)
    best = 1.0
    if r == 2 or (r == 3 and N <= 80):
        for c in itertools.combinations(range(N), r):
            A = S[list(c)]
            G = A.conj() @ A.T
            ev = np.linalg.eigvalsh(G)
            if ev[0] > 1e-9 and ev[0] < best:
                best = float(ev[0])
        return best
    for _ in range(trials):
        c = rng.choice(N, size=r, replace=False)
        A = S[c]
        G = A.conj() @ A.T
        ev = np.linalg.eigvalsh(G)
        if 1e-9 < ev[0] < best:
            best = float(ev[0])
    return best


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "exact":
        for n in [3, 4]:
            b1, b2, a2, S, w = exact_r1_r2(n)
            print(f"n={n}: F_1={b1:.6f} (4n/9*F_1={4*n*b1/9:.4f})  F_2={b2:.6f} (4n/9*F_2={4*n*b2/9:.4f})", flush=True)
    elif mode == "ls":
        n = int(sys.argv[2])
        S, _ = all_stab(n)
        S = S.astype(np.complex128)
        W = wstate(n)
        w = S.conj() @ W
        for r in range(1, int(sys.argv[3]) + 1):
            v, idx = local_search(S, w, W, r, seed=r)
            print(f"n={n} r={r}: F_r={v:.6f}  (4n/9)*F_r={4*n*v/9:.4f}  1-F_r={1-v:.4f}", flush=True)
    elif mode == "mu":
        for (n, r) in [(1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (3, 5), (3, 6)]:
            print(f"n={n} r={r}: mu={mu_small(n, r):.6f}", flush=True)

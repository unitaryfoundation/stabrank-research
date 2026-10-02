"""Heuristic search for small full-support stabilizer representations of delta_0 = |0^n>.
Dictionary: all quadratic phases s(x) = i^{m.x}(-1)^{q(x)}, m in Z_4^n, q quadratic (4^n 2^{C(n,2)} of them).
Method: alternating optimisation. Keep a set of k phases (the constant always included); for each slot,
scan the WHOLE dictionary for the replacement minimising the distance from delta_0 to the span; repeat until
no improvement; random restarts. Reports any exact representation found (residual < 1e-9).
Run: uv run --with numpy python -u scripts/search_fs_delta0_heuristic.py n k restarts
"""
import itertools, sys, time
import numpy as np


def dictionary(n):
    X = np.array(list(itertools.product([0, 1], repeat=n)), dtype=np.int64)  # (2^n, n)
    pairs = list(itertools.combinations(range(n), 2))
    Mlin = np.array(list(itertools.product(range(4), repeat=n)), dtype=np.int64)  # (4^n, n)
    lin = (Mlin @ X.T) % 4  # exponent of i, (4^n, 2^n)
    Q = np.array(list(itertools.product([0, 1], repeat=len(pairs))), dtype=np.int64)
    Mq = np.array([X[:, i] * X[:, j] for (i, j) in pairs]).T if pairs else np.zeros((2 ** n, 0), dtype=np.int64)
    quad = 2 * ((Q @ Mq.T) % 2)  # exponent of i: 2*q, (2^C, 2^n)
    expo = (lin[:, None, :] + quad[None, :, :]) % 4  # (4^n, 2^C, 2^n)
    expo = expo.reshape(-1, 2 ** n).astype(np.int8)
    return expo  # phase = i^expo


def to_complex(expo):
    return (1j) ** expo.astype(np.int64)


def residual_after_replacement(D, others, target):
    """others: (m, N) complex (current set minus the slot). For every dictionary vector v (rows of D),
    compute squared distance from target to span(others + {v}). Returns (N_dict,) array."""
    # orthonormal basis of span(others)
    if others.shape[0] > 0:
        Qb, _ = np.linalg.qr(others.T)  # (N, m)
        r0 = target - Qb @ (Qb.conj().T @ target)
        Dp = D - (D @ Qb.conj()) @ Qb.T  # project out: D (K,N) minus (D Qb*) Qb^T
    else:
        r0 = target.copy(); Dp = D
    nr = np.einsum('kn,kn->k', Dp, Dp.conj()).real
    ip = Dp.conj() @ r0  # <v', r0>
    gain = np.abs(ip) ** 2 / np.maximum(nr, 1e-12)
    return np.linalg.norm(r0) ** 2 - gain, nr


def search(n, k, restarts, seed=0, verbose=True):
    rng = np.random.default_rng(seed)
    expo = dictionary(n)
    K, N = expo.shape
    D = to_complex(expo)  # (K, N) complex128 -- for n=5: 2^20 x 32 x 16B = 512MB; ok
    target = np.zeros(N, dtype=complex); target[0] = 1.0
    best = np.inf
    for rs in range(restarts):
        idx = [0] + list(rng.integers(1, K, size=k - 1))
        cur = np.inf
        improved = True
        while improved:
            improved = False
            for slot in range(1, k):
                others = D[[idx[t] for t in range(k) if t != slot]]
                res, nr = residual_after_replacement(D, others, target)
                res[nr < 1e-9] = np.inf  # exclude vectors already in the span (no gain)
                j = int(np.argmin(res))
                if res[j] < cur - 1e-12:
                    cur = res[j]; idx[slot] = j; improved = True
            if cur < 1e-9:
                break
        best = min(best, cur)
        if verbose:
            print(f"n={n} k={k} restart {rs}: residual^2 = {cur:.3e} (best {best:.3e})"); sys.stdout.flush()
        if cur < 1e-9:
            print("FOUND exact representation with indices", idx)
            for j in idx:
                print("   ", expo[j])
            return True
    return False


if __name__ == "__main__":
    n = int(sys.argv[1]); k = int(sys.argv[2]); restarts = int(sys.argv[3])
    search(n, k, restarts)

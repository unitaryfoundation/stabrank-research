"""Chunked alternating-optimisation search for small full-support stabilizer representations of |0^n>,
usable for n=6 (dictionary size 4^6 2^15 = 2^27, generated on the fly by blocks of m in Z_4^n).
Run: uv run --with numpy python -u scripts/search_fs_delta0_chunked.py n k restarts [seed]
"""
import itertools, sys, time
import numpy as np


def setup(n):
    X = np.array(list(itertools.product([0, 1], repeat=n)), dtype=np.int64)
    pairs = list(itertools.combinations(range(n), 2))
    Mq = np.array([X[:, i] * X[:, j] for (i, j) in pairs]).T  # (2^n, C)
    Q = np.array(list(itertools.product([0, 1], repeat=len(pairs))), dtype=np.int64)  # (2^C, C)
    quad = (2 * ((Q @ Mq.T) % 2)).astype(np.int8)  # (2^C, 2^n)
    Ms = np.array(list(itertools.product(range(4), repeat=n)), dtype=np.int64)  # (4^n, n)
    return X, quad, Ms


def block(X, quad, Ms, mi_lo, mi_hi):
    """phases for m indices in [mi_lo, mi_hi): returns complex (B*2^C, 2^n) and exponent codes."""
    lin = (Ms[mi_lo:mi_hi] @ X.T) % 4  # (B, 2^n)
    expo = (lin[:, None, :] + quad[None, :, :]) % 4  # (B, 2^C, 2^n)
    expo = expo.reshape(-1, X.shape[0])
    return (1j) ** expo, expo


def phase_from_code(X, quad, Ms, code):
    mi, qi = divmod(code, quad.shape[0])
    lin = (Ms[mi] @ X.T) % 4
    return (1j) ** ((lin + quad[qi]) % 4)


def search(n, k, restarts, seed=0, mblock=64):
    rng = np.random.default_rng(seed)
    X, quad, Ms = setup(n)
    N = X.shape[0]; nq = quad.shape[0]; K = Ms.shape[0] * nq
    target = np.zeros(N, dtype=complex); target[0] = 1.0
    best = np.inf
    for rs in range(restarts):
        codes = [0] + list(rng.integers(1, K, size=k - 1))
        vecs = [phase_from_code(X, quad, Ms, c) for c in codes]
        cur = np.inf; improved = True; sweep = 0
        while improved:
            improved = False; sweep += 1
            for slot in range(1, k):
                others = np.stack([vecs[t] for t in range(k) if t != slot], axis=1)  # (N, k-1)
                Qb, _ = np.linalg.qr(others)
                r0 = target - Qb @ (Qb.conj().T @ target)
                bestres, bestcode = np.inf, None
                for lo in range(0, Ms.shape[0], mblock):
                    D, expo = block(X, quad, Ms, lo, min(lo + mblock, Ms.shape[0]))
                    Dp = D - (D @ Qb.conj()) @ Qb.T
                    nr = np.einsum('kn,kn->k', Dp, Dp.conj()).real
                    ip = Dp.conj() @ r0
                    res = np.linalg.norm(r0) ** 2 - np.abs(ip) ** 2 / np.maximum(nr, 1e-12)
                    res[nr < 1e-9] = np.inf
                    j = int(np.argmin(res))
                    if res[j] < bestres:
                        bestres, bestcode = res[j], lo * nq + j
                if bestres < cur - 1e-12:
                    cur = bestres; codes[slot] = bestcode; vecs[slot] = phase_from_code(X, quad, Ms, bestcode); improved = True
            if cur < 1e-9:
                break
        best = min(best, cur)
        print(f"n={n} k={k} restart {rs}: residual^2 = {cur:.3e} after {sweep} sweeps (best {best:.3e})  [{time.strftime('%H:%M:%S')}]"); sys.stdout.flush()
        if cur < 1e-9:
            print("FOUND exact representation; codes", codes)
            V = np.stack(vecs, axis=1)
            c = np.linalg.lstsq(V, target, rcond=None)[0]
            print("coefficients", np.round(c, 5))
            for v in vecs:
                print("   ", np.round(np.angle(v) / (np.pi / 2)).astype(int) % 4)
            return True
    return False


if __name__ == "__main__":
    n = int(sys.argv[1]); k = int(sys.argv[2]); restarts = int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    search(n, k, restarts, seed)

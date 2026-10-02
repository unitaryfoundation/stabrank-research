"""R9: local search for the best rank-r approximation of W_n over ALL stabilizer states."""
import sys
import numpy as np
sys.path.insert(0, "/Users/farrokhlabib/Documents/github/analytic_rank/scripts")
from dtop_common import iter_stab_chunks


def wstate(n):
    v = np.zeros(1 << n, dtype=np.complex128)
    for i in range(n):
        v[1 << i] = 1.0
    return v / np.sqrt(n)


def load(n):
    Vs = []
    for V, _ in iter_stab_chunks(n):
        Vs.append(V.astype(np.complex64))
    return np.concatenate(Vs)


def best_add(S, Q, Wr, chunk=200000):
    """argmax over s of |<P_{Q^perp} s , Wr>|^2 / ||P_{Q^perp} s||^2 ; Q orthonormal cols."""
    N = S.shape[0]
    bj, bv = -1, -1.0
    Wr32 = Wr.astype(np.complex64)
    for lo in range(0, N, chunk):
        hi = min(N, lo + chunk)
        B = S[lo:hi]
        if Q.shape[1]:
            C = B @ Q.conj()
            num = B.conj() @ Wr32 - C.conj() @ (Q.conj().T @ Wr32)
            nr2 = 1.0 - np.sum(np.abs(C) ** 2, axis=1)
        else:
            num = B.conj() @ Wr32
            nr2 = np.ones(hi - lo, dtype=np.float32)
        good = nr2 > 1e-5
        sc = np.zeros(hi - lo)
        sc[good] = np.abs(num[good]) ** 2 / nr2[good]
        k = int(np.argmax(sc))
        if sc[k] > bv:
            bv, bj = float(sc[k]), lo + k
    return bj, bv


def proj_sq(S, idx, W):
    if not idx:
        return 0.0
    B = np.linalg.qr(S[idx].conj().T.astype(np.complex128))[0]
    return float(np.sum(np.abs(B.conj().T @ W) ** 2))


def search(S, W, r, restarts=6, seed=0, rounds=8):
    rng = np.random.default_rng(seed)
    N = S.shape[0]
    best, bidx = 0.0, None
    for t in range(restarts):
        idx = [] if t == 0 else list(rng.choice(N, size=r, replace=False))
        while len(idx) < r:           # greedy start
            Q = np.linalg.qr(S[idx].conj().T.astype(np.complex128))[0] if idx else np.zeros((1 << 0, 0))
            if idx:
                Wr = W - Q @ (Q.conj().T @ W)
                Qc = Q.astype(np.complex64)
            else:
                Wr, Qc = W, np.zeros((S.shape[1], 0), dtype=np.complex64)
            j, _ = best_add(S, Qc, Wr)
            idx.append(j)
        cur = proj_sq(S, idx, W)
        for _ in range(rounds):
            imp = False
            for p in range(r):
                base = [idx[q] for q in range(r) if q != p]
                if base:
                    Q = np.linalg.qr(S[base].conj().T.astype(np.complex128))[0]
                    Wr = W - Q @ (Q.conj().T @ W)
                    Qc = Q.astype(np.complex64)
                    b0 = proj_sq(S, base, W)
                else:
                    Q, Wr, Qc, b0 = None, W, np.zeros((S.shape[1], 0), dtype=np.complex64), 0.0
                j, v = best_add(S, Qc, Wr)
                if b0 + v > cur + 1e-9:
                    idx[p], cur, imp = j, b0 + v, True
            if not imp:
                break
        if cur > best:
            best, bidx = cur, list(idx)
        print(f"   restart {t}: {cur:.6f} (best {best:.6f})", flush=True)
    return best, bidx


if __name__ == "__main__":
    n = int(sys.argv[1]); rmax = int(sys.argv[2])
    S = load(n)
    W = wstate(n)
    print(f"n={n}: {S.shape[0]} stabilizer states", flush=True)
    for r in range(1, rmax + 1):
        v, idx = search(S, W, r, seed=100 + r)
        print(f"RESULT n={n} r={r}: F_r={v:.6f}  err^2=1-F_r={1-v:.6f}  idx={idx}", flush=True)

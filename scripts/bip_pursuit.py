"""R11: matching pursuit with greedy stabilizer projection, for
psi = g_{a-1} tensor g_{b-1} (= W_a tensor W_b up to Clifford; R4's Reduction R).

Key primitive: the nearest-stabilizer heuristic.  For a vector v, compute the full
Pauli expectation table <P> = <v|P|v>/|v|^2 by a fast transform (cost n*4^n), project
onto the +-1 eigenspace of the Pauli with the largest |<P>| (breaking ties/randomising
over the top-k), and repeat until all |<P>| in {0,1}: the result is a stabilizer state
(that criterion IS the stabilizer test, so every term produced is certified).

Alternating optimisation: for slot j the replacement maximises
|<v,r0>|^2/(|v|^2-sum_b|<q_b,v>|^2) with r0 the target component orthogonal to the
other slots; candidates = randomised greedy projections of r0 and of r0 + noise.
Run: uv run --with numpy python -u scripts/bip_pursuit.py a b r [--iters N] [--restarts R]
"""
import argparse, sys, time
import numpy as np


def g_vec(k):
    v = np.zeros(1 << k, dtype=np.complex128); v[0] = 1.0
    for i in range(k): v[1 << i] = 1.0
    return v


def target(a, b):
    return np.kron(g_vec(a - 1), g_vec(b - 1))


def wht(M):
    """Walsh-Hadamard transform along the last axis (length 2^n)."""
    N = M.shape[-1]; h = 1
    M = M.copy()
    while h < N:
        M = M.reshape(M.shape[:-1] + (N // (2 * h), 2, h))
        a = M[..., 0, :].copy(); b = M[..., 1, :].copy()
        M[..., 0, :] = a + b; M[..., 1, :] = a - b
        M = M.reshape(M.shape[:-3] + (N,))
        h *= 2
    return M


def pauli_table(v, n):
    """E[a, b] = <v|P_{a,b}|v> / |v|^2 with P = i^{a.b} Z^b X^a (Hermitian, P^2=I)."""
    N = 1 << n
    x = np.arange(N)
    A = (np.conj(v)[None, :] * v[x[:, None] ^ x[None, :]]).astype(np.complex64)     # A[a, x] = conj(v(x)) v(x^a)
    E = wht(A)                                               # E[a, b] = sum_x (-1)^{b.x} ...
    E = E * _phase(n)                                        # i^{a.b}
    return np.real(E) / np.real(np.vdot(v, v))


_PH = {}
_POP = {}


def _popcount(N):
    if N not in _POP:
        p = np.zeros(N, dtype=np.int64)
        for k in range(1, N):
            p[k] = p[k >> 1] + (k & 1)
        _POP[N] = p
    return _POP[N]


def _phase(n):
    if n not in _PH:
        N = 1 << n; pc = _popcount(N)
        _PH[n] = (1j) ** (pc[np.arange(N)[:, None] & np.arange(N)[None, :]])
    return _PH[n]


def apply_pauli(v, a, b, n):
    N = 1 << n; x = np.arange(N)
    pc = _popcount(N)
    s = (-1.0) ** (pc[x & b] % 2)
    return (1j) ** int(pc[a & b]) * s * v[x ^ a]


def greedy_stab(v, n, rng=None, topk=1, tol=1e-9):
    v = v / np.linalg.norm(v)
    for _ in range(n + 2):
        E = pauli_table(v, n)
        A = np.abs(E)
        A[0, 0] = 0.0
        mask = A < 1 - 1e-7
        if not mask.any():
            return v
        Am = np.where(mask, A, -1.0)
        flat = Am.ravel()
        k = min(topk, int((flat > 1e-9).sum()))
        if k <= 0:
            return v                      # every |<P>| is 0 or 1: v is a stabilizer state
        idx = np.argpartition(-flat, k - 1)[:k]
        pick = int(idx[0] if (rng is None or k == 1) else idx[int(rng.integers(0, k))])
        a, b = divmod(pick, 1 << n)
        sgn = 1.0 if E[a, b] >= 0 else -1.0
        w = 0.5 * (v + sgn * apply_pauli(v, a, b, n))
        nw = np.linalg.norm(w)
        if nw < 1e-12:
            return None
        v = w / nw
    return v


def is_stab(v, n, tol=1e-7):
    E = np.abs(pauli_table(v, n))
    return bool(np.all((E < tol) | (E > 1 - tol)))


def residual2(psi, S):
    c, *_ = np.linalg.lstsq(S.T, psi, rcond=None)
    return float(np.linalg.norm(S.T @ c - psi) ** 2), c


def run(psi, n, r, iters, rng, tag="", log=sys.stdout, ncand=6):
    S = []
    res = psi.copy()
    for _ in range(r):                                   # greedy initialisation
        s = greedy_stab(res + 0.3 * (rng.standard_normal(1 << n) + 1j * rng.standard_normal(1 << n)) * np.linalg.norm(res) / np.sqrt(1 << n), n, rng, topk=3)
        if s is None: s = greedy_stab(psi, n, rng, topk=5)
        if s is None:
            s = np.zeros(1 << n, dtype=np.complex128); s[int(rng.integers(0, 1 << n))] = 1.0
        S.append(np.asarray(s).ravel())
        M = np.array(S); _, c = residual2(psi, M); res = psi - M.T @ c
    S = np.array(S)
    best, _ = residual2(psi, S); t0 = time.time(); stall = 0
    for it in range(iters):
        j = it % r
        O = np.delete(S, j, axis=0)
        q, _ = np.linalg.qr(O.T)
        r0 = psi - q @ (q.conj().T @ psi)
        if np.linalg.norm(r0) < 1e-9:
            print("%s rank %d suffices" % (tag, r - 1), file=log, flush=True)
            return 0.0, O
        cands = [S[j]]
        scale = np.linalg.norm(r0) / np.sqrt(1 << n)
        for t in range(ncand):
            noise = scale * (rng.standard_normal(1 << n) + 1j * rng.standard_normal(1 << n)) * (0.0 if t == 0 else 0.15 * t)
            s = greedy_stab(r0 + noise, n, rng, topk=(1 if t == 0 else 1 + t))
            if s is not None: cands.append(s)
        V = np.array(cands)
        num = np.abs(V.conj() @ r0) ** 2
        den = np.maximum(1.0 - np.sum(np.abs(V.conj() @ q) ** 2, axis=1).real, 1e-12)
        S[j] = V[int(np.argmax(num / den))]
        if j == r - 1:
            cur, _ = residual2(psi, S)
            if cur < best - 1e-13: best = cur; stall = 0
            else: stall += 1
            if best < 1e-18:
                print("%s FOUND residual^2=%.3e it=%d (%.1fs)" % (tag, best, it, time.time() - t0), file=log, flush=True)
                return best, S
            if stall > 25:
                k = int(rng.integers(0, r))
                s = greedy_stab(rng.standard_normal(1 << n) + 1j * rng.standard_normal(1 << n), n, rng, topk=4)
                if s is not None: S[k] = s
                stall = 0
    return best, S


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("a", type=int); p.add_argument("b", type=int); p.add_argument("r", type=int)
    p.add_argument("--iters", type=int, default=2000)
    p.add_argument("--restarts", type=int, default=10)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--ncand", type=int, default=6)
    A = p.parse_args()
    n = A.a + A.b - 2
    psi = target(A.a, A.b); nrm2 = float(np.linalg.norm(psi) ** 2)
    print("(a,b)=(%d,%d) n=%d r=%d |psi|^2=%.1f" % (A.a, A.b, n, A.r, nrm2), flush=True)
    gbest = 1e9
    for s in range(A.restarts):
        rng = np.random.default_rng(A.seed + 7919 * s)
        val, S = run(psi, n, A.r, A.iters, rng, tag="[r%d]" % s, ncand=A.ncand)
        print("restart %d: residual^2 = %.10f (rel %.6f)" % (s, val, val / nrm2), flush=True)
        if val < gbest:
            gbest = val
            if gbest < 1e-18:
                np.save("attacks/round6/logs/bip_%d_%d_%d.npy" % (A.a, A.b, A.r), S); break
    print("BEST residual^2 = %.10f for (a,b,r)=(%d,%d,%d)" % (gbest, A.a, A.b, A.r), flush=True)

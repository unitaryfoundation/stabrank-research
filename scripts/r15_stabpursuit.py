"""R15 (round 7): matching pursuit with a *certified* nearest-stabilizer primitive.

WHY THIS EXISTS.  `bip_pursuit.greedy_stab` (round 6, route R11) is documented as certifying every
term, but it does not: `bip_pursuit.pauli_table` accumulates the Walsh-Hadamard transform in
complex64, so a Pauli with |<P>| = 1 is read as 1 - 1e-5, fails the test `A < 1 - 1e-7`, and the
loop spends all of its n+2 iterations re-projecting onto an already-stabilised Pauli.  The vector it
returns is then NOT a stabilizer state, and `run()` uses it anyway.  Verified on 12 Sept 2026: the
"exact rank-4 decomposition of D^8_3" that bip_pursuit reported has three terms with
|<P>| strictly between 1e-6 and 1-1e-6 for up to 32766 Paulis (scripts/r15_verify.py,
attacks/round7/logs/r15_d83_verify.log).  **Every bip_pursuit "FOUND" result must be re-verified.**

Here: complex128 throughout, tolerance 1e-9, the projection loop runs until certified (at most
2n+4 steps, since each successful projection adds an independent stabilizer generator) and returns
None otherwise, and every candidate is re-checked before use.

usage: uv run --with numpy python -u scripts/r15_stabpursuit.py dicke:8:3 4 --restarts 20
"""
import argparse, sys, time
import numpy as np
from r15_pursuit import make_target
from dicke_common import is_stabilizer

_POP, _PH = {}, {}


def _popcount(N):
    if N not in _POP:
        p = np.zeros(N, dtype=np.int64)
        for k in range(1, N):
            p[k] = p[k >> 1] + (k & 1)
        _POP[N] = p
    return _POP[N]


def _phase(n):
    if n not in _PH:
        N = 1 << n
        pc = _popcount(N)
        _PH[n] = (1j) ** (pc[np.arange(N)[:, None] & np.arange(N)[None, :]])
    return _PH[n]


def wht(M):
    N = M.shape[-1]
    h = 1
    M = M.copy()
    while h < N:
        M = M.reshape(M.shape[:-1] + (N // (2 * h), 2, h))
        a = M[..., 0, :].copy()
        b = M[..., 1, :].copy()
        M[..., 0, :] = a + b
        M[..., 1, :] = a - b
        M = M.reshape(M.shape[:-3] + (N,))
        h *= 2
    return M


def pauli_table(v, n):
    """<v|P_{a,b}|v>/<v|v> for P = i^{a.b} Z^b X^a, in complex128."""
    N = 1 << n
    x = np.arange(N)
    A = (np.conj(v)[None, :] * v[x[:, None] ^ x[None, :]]).astype(np.complex128)
    E = wht(A) * _phase(n)
    return np.real(E) / float(np.real(np.vdot(v, v)))


def apply_pauli(v, a, b, n):
    N = 1 << n
    x = np.arange(N)
    pc = _popcount(N)
    s = (-1.0) ** (pc[x & b] % 2)
    return (1j) ** int(pc[a & b]) * s * v[x ^ a]


def certified_stab(v, n, rng=None, topk=1, tol=1e-9):
    """Greedy projection onto stabilizer states; returns a CERTIFIED stabilizer state or None."""
    nv = np.linalg.norm(v)
    if nv < 1e-14:
        return None
    v = v / nv
    for _ in range(2 * n + 4):
        E = pauli_table(v, n)
        A = np.abs(E)
        A[0, 0] = 0.0
        undone = (A > tol) & (A < 1 - 1e-8)
        if not undone.any():
            return v if is_stabilizer(v, n) else None
        Am = np.where(undone, A, -1.0)
        flat = Am.ravel()
        cnt = int((flat > tol).sum())
        k = min(topk, cnt)
        idx = np.argpartition(-flat, k - 1)[:k]
        pick = int(idx[0] if (rng is None or k == 1) else idx[int(rng.integers(0, k))])
        a, b = divmod(pick, 1 << n)
        sgn = 1.0 if E[a, b] >= 0 else -1.0
        w = 0.5 * (v + sgn * apply_pauli(v, a, b, n))
        nw = np.linalg.norm(w)
        if nw < 1e-12:
            return None
        v = w / nw
    return None


def residual2(psi, S):
    c, *_ = np.linalg.lstsq(S.T, psi, rcond=None)
    return float(np.linalg.norm(S.T @ c - psi) ** 2), c


def run(psi, n, r, iters, rng, ncand=6, log=sys.stdout, tag=""):
    N = 1 << n
    S = []
    res = psi.copy()
    tries = 0
    while len(S) < r and tries < 200 * r:
        tries += 1
        noise = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) * np.linalg.norm(res) / np.sqrt(N)
        s = certified_stab(res + 0.3 * noise, n, rng, topk=3)
        if s is None:
            s = certified_stab(rng.standard_normal(N) + 1j * rng.standard_normal(N), n, rng, topk=3)
        if s is None:
            continue
        S.append(s)
        M = np.array(S)
        _, c = residual2(psi, M)
        res = psi - M.T @ c
    if len(S) < r:
        return 1e9, None
    S = np.array(S)
    best, _ = residual2(psi, S)
    t0 = time.time()
    stall = 0
    for it in range(iters):
        j = it % r
        O = np.delete(S, j, axis=0)
        q, _ = np.linalg.qr(O.T)
        r0 = psi - q @ (q.conj().T @ psi)
        if np.linalg.norm(r0) < 1e-9:
            print(f"{tag} rank {r-1} suffices", file=log, flush=True)
            return 0.0, O
        cands = [S[j]]
        scale = np.linalg.norm(r0) / np.sqrt(N)
        for t in range(ncand):
            noise = scale * (rng.standard_normal(N) + 1j * rng.standard_normal(N)) * (0.0 if t == 0 else 0.2 * t)
            s = certified_stab(r0 + noise, n, rng, topk=(1 if t == 0 else 1 + t))
            if s is not None:
                cands.append(s)
        V = np.array(cands)
        num = np.abs(V.conj() @ r0) ** 2
        den = np.maximum(1.0 - np.sum(np.abs(V.conj() @ q) ** 2, axis=1).real, 1e-12)
        S[j] = V[int(np.argmax(num / den))]
        if j == r - 1:
            cur, _ = residual2(psi, S)
            if cur < best - 1e-13:
                best, stall = cur, 0
            else:
                stall += 1
            if best < 1e-18:
                print(f"{tag} FOUND residual^2={best:.3e} it={it} ({time.time()-t0:.1f}s)",
                      file=log, flush=True)
                return best, S
            if stall > 30:
                s = certified_stab(rng.standard_normal(N) + 1j * rng.standard_normal(N), n, rng, topk=4)
                if s is not None:
                    S[int(rng.integers(0, r))] = s
                stall = 0
    return best, S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("r", type=int)
    ap.add_argument("--iters", type=int, default=3000)
    ap.add_argument("--restarts", type=int, default=15)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--ncand", type=int, default=6)
    ap.add_argument("--save", default="")
    a = ap.parse_args()
    psi, n = make_target(a.target)
    nrm2 = float(np.linalg.norm(psi) ** 2)
    print(f"target {a.target}: n={n}, |supp|={int((np.abs(psi)>0).sum())}, |psi|^2={nrm2:.1f}, r={a.r}",
          flush=True)
    gbest = 1e9
    for s in range(a.restarts):
        rng = np.random.default_rng(a.seed + 7919 * s)
        val, S = run(psi, n, a.r, a.iters, rng, ncand=a.ncand, tag=f"[r{s}]")
        print(f"restart {s}: residual^2 = {val:.12f} (rel {val/nrm2:.8f})", flush=True)
        if val < gbest:
            gbest = val
        if gbest < 1e-18 and S is not None:
            ok = all(is_stabilizer(S[i], n) for i in range(S.shape[0]))
            print(f"EXACT at r={a.r}; ALL TERMS CERTIFIED STABILIZER: {ok}", flush=True)
            if a.save:
                np.save(a.save, S)
            break
    print(f"BEST residual^2 = {gbest:.12f} for {a.target} at r={a.r}", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()

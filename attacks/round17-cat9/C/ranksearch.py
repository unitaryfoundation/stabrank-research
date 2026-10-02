"""Exact rank of psi in a finite dictionary A (rows): DFS over k-2 fixed elements with incremental Gram-Schmidt,
last fixed level batched, final two elements by collinearity of residuals (mod psi).  All hits verified by lstsq."""
import numpy as np, time, itertools
EPS = 1e-8
_rng = np.random.default_rng(5); RV = _rng.normal(size=4096) + 1j * _rng.normal(size=4096)
def verify(psi, A, idx):
    M = A[list(idx)].T; c = np.linalg.lstsq(M, psi, rcond=None)[0]
    return np.linalg.norm(M @ c - psi) < 1e-9 * max(1, np.linalg.norm(psi)), c
def leaf_batch(psi, A, fixed, R, r, start, log=None):
    """R: residual pool rows (N x d) orthogonal to span(fixed); r: residual of psi.  try every last fixed f >= start, then pairs > f.
    if fixed level is absent (k==2) call with f=None semantic via leaf_single."""
    N = len(R); out = None
    fs = np.arange(start, N - 1)
    if len(fs) == 0: return None
    nf = np.linalg.norm(R[fs], axis=1); fs = fs[nf > EPS]
    if len(fs) == 0: return None
    Bf = R[fs] / np.linalg.norm(R[fs], axis=1)[:, None]                         # F x d
    rr = r[None, :] - (Bf.conj() @ r)[:, None] * Bf                              # F x d  psi residual
    nr = np.linalg.norm(rr, axis=1)
    for z in np.flatnonzero(nr < EPS):
        idx = list(fixed) + [fs[z]]
        if verify(psi, A, idx)[0]: return idx
    ok = nr >= EPS; fs, Bf, rr, nr = fs[ok], Bf[ok], rr[ok], nr[ok]
    if len(fs) == 0: return None
    rh = rr / nr[:, None]
    coef = R @ Bf.conj().T                                                        # N x F
    RR = R[None, :, :] - coef.T[:, :, None] * Bf[:, None, :]                      # F x N x d
    c2 = np.einsum('fnd,fd->fn', RR, rh.conj()); RR = RR - c2[:, :, None] * rh[:, None, :]
    nn = np.linalg.norm(RR, axis=2)                                               # F x N
    valid = (nn > EPS) & (np.arange(N)[None, :] > fs[:, None])
    # single extra element: nn ~ 0 but original residual nonzero
    single = (nn <= EPS) & (np.arange(N)[None, :] > fs[:, None])
    for fi, a in zip(*np.nonzero(single)):
        idx = list(fixed) + [fs[fi], a]
        if verify(psi, A, idx)[0]: return idx
    Rn = np.where(valid[:, :, None], RR / np.maximum(nn, 1e-300)[:, :, None], 0)
    k1 = np.abs(Rn @ RV[:Rn.shape[2]]); k1 = np.where(valid, k1, -1.0 - np.arange(N)[None, :])           # F x N, invalid entries far apart
    o = np.argsort(k1, axis=1); ks = np.take_along_axis(k1, o, axis=1); close = (np.diff(ks, axis=1) < 1e-7) & (ks[:, :-1] > -0.5)
    for fi, e in zip(*np.nonzero(close)):
        ff = e + 1
        while ff < N and ks[fi, ff] - ks[fi, e] < 1e-7:
            a, b = o[fi, e], o[fi, ff]
            if abs(abs(Rn[fi, a] @ Rn[fi, b].conj()) - 1) < 1e-7:
                idx = list(fixed) + [fs[fi]] + sorted([a, b])
                if verify(psi, A, idx)[0]: return idx
            ff += 1
    return None
def rank_le(psi, A, k, log=None, tag=''):
    """returns index list or None: psi in span of <= k rows of A (tests exactly-k-style search; call with ascending k)."""
    t0 = time.time(); N, d = A.shape
    if np.linalg.norm(psi) < EPS: return []
    if k == 1:
        for a in range(N):
            if verify(psi, A, [a])[0]: return [a]
        return None
    if k == 2:
        # pairs: collinearity mod psi
        rh = psi / np.linalg.norm(psi); RR = A - (A @ rh.conj())[:, None] * rh[None, :]; nn = np.linalg.norm(RR, axis=1)
        for a in np.flatnonzero(nn < EPS):
            if verify(psi, A, [a])[0]: return [a]
        Rn = RR / np.maximum(nn, 1e-300)[:, None]; Rn[nn < EPS] = 0; G = np.abs(Rn @ Rn.conj().T)
        for a, b in zip(*np.nonzero(np.triu(G > 1 - 1e-7, 1))):
            if verify(psi, A, [a, b])[0]: return [a, b]
        return None
    cnt = [0]
    def dfs(fixed, R, r, start, depth):
        if depth == k - 3:
            cnt[0] += 1
            if log and cnt[0] % 20000 == 0: log(f'   {tag} k={k}: {cnt[0]} batches, fixed={fixed} ({time.time()-t0:.0f}s)')
            return leaf_batch(psi, A, fixed, R, r, start)
        for f in range(start, N - (k - depth) + 1):
            nf = np.linalg.norm(R[f])
            if nf < EPS: continue
            b = R[f] / nf
            R2 = R - (R @ b.conj())[:, None] * b[None, :]; r2 = r - (b.conj() @ r) * b
            if np.linalg.norm(r2) < EPS:
                idx = list(fixed) + [f]
                if verify(psi, A, idx)[0]: return idx
            s = dfs(fixed + [f], R2, r2, f + 1, depth + 1)
            if s is not None: return s
        return None
    return dfs([], A.astype(complex).copy(), psi.astype(complex).copy(), 0, 0)

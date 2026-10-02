"""Alternating-optimisation search for rank-k stabilizer decompositions of u_m = 1_{1<=|y|<=2} (chi(D^{m+1}_2))
or t_m = 1_{|y|<=1} (chi(W_{m+1}), validation), scanning the COMPLETE dictionary of stabilizer states on m qubits.

For a slot, the best replacement v maximises |<v, r0>|^2 / (|v|^2 - sum_b |<q_b, v>|^2), r0 = residual of the target
orthogonal to the other slots, q_b an orthonormal basis of their span.  For a support A (local coords z in F_2^d),
v = i^{l.z} (-1)^{Q(z)} 1_A with Q pure quadratic (2^{C(d,2)} of them) and l in Z_4^d: the inner products with a
fixed vector w are  sum_z (-1)^{Q(z)} w(z) i^{-l.z}, i.e. a Z_4-Fourier transform (tensor product of 4x2 matrices)
of (-1)^Q w, vectorised over all Q.  All 26387 (m=6) affine supports are scanned; total per slot ~ 3e8 complex ops.
Run: uv run --with numpy python -u scripts/dicke_local_search.py m k restarts [--target u|t] [--seed S] [--dmin d]
"""
import sys, time, argparse, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from wstate_common import affine_subspaces

I4 = np.array([1, 1j, -1, -1j])


def quad_signs(d):
    """(2^C(d,2), 2^d) float32 signs (-1)^{Q(z)} for pure quadratics Q (no linear/constant part)."""
    pairs = list(itertools.combinations(range(d), 2))
    zb = np.arange(1 << d)
    Zb = ((zb[:, None] >> np.arange(d)[None, :]) & 1).astype(np.int64)
    if not pairs:
        return np.ones((1, 1 << d), np.float32)
    mono = np.stack([Zb[:, i] * Zb[:, j] for i, j in pairs], axis=1)                # (2^d, P)
    cb = ((np.arange(1 << len(pairs))[:, None] >> np.arange(len(pairs))[None, :]) & 1).astype(np.int64)
    return (1 - 2 * ((cb @ mono.T) % 2)).astype(np.float32)


T42 = np.array([[1, 1], [1, -1j], [1, -1], [1, 1j]], dtype=np.complex64)             # T[l, z] = i^{-l z}


def z4_transform(M, d):
    """M: (..., 2^d) complex; returns (..., 4^d): sum_z M[z] i^{-l.z}, index l = sum l_k 4^k."""
    X = M.reshape(M.shape[:-1] + (2,) * d)
    ax = M.ndim - 1                     # the first untransformed z-axis (transformed axes are appended at the end)
    for k in range(d):
        X = np.tensordot(X, T42, axes=([ax], [1]))
    # trailing axes are now l_{d-1}, ..., l_0 (size 4 each); C-order flattening gives index sum_k l_k 4^k
    return X.reshape(M.shape[:-1] + (4 ** d,))


def unpack_l(idx, d):
    return [(idx >> (2 * k)) & 3 for k in range(d)]


def search(m, k, restarts, target_kind="u", seed=0, dmin=0, log=print, target_vec=None):
    rng = np.random.default_rng(seed)
    D = 1 << m
    w = np.array([bin(y).count("1") for y in range(D)])
    target = ((w >= 1) & (w <= 2)).astype(np.complex128) if target_kind == "u" else (w <= 1).astype(np.complex128)
    if target_vec is not None:
        target = np.asarray(target_vec, dtype=np.complex128)
    subs = [A for A in affine_subspaces(m) if A.d >= dmin]
    QS = {d: quad_signs(d) for d in range(m + 1)}
    log(f"m={m} k={k} target={target_kind}: {len(subs)} supports; dictionary size "
        f"{sum(QS[A.d].shape[0] * 4 ** A.d for A in subs)} (mod global phase)")

    def vec(A, qi, li):
        v = np.zeros(D, dtype=np.complex128)
        Q = QS[A.d][qi].astype(np.complex128)
        l = np.array(unpack_l(li, A.d), dtype=np.int64)
        Zb = ((np.arange(1 << A.d)[:, None] >> np.arange(A.d)[None, :]) & 1)
        v[A.pts] = Q * I4[(Zb @ l) % 4]
        return v

    def best_replacement(others):
        if others.shape[0]:
            Qb, _ = np.linalg.qr(others.T)
            r0 = target - Qb @ (Qb.conj().T @ target)
            basis = Qb.T                                   # (b, D)
        else:
            r0, basis = target.copy(), np.zeros((0, D), dtype=np.complex128)
        cur = np.linalg.norm(r0) ** 2
        best = (cur, None)
        for A in subs:
            d = A.d
            S = QS[d]                                       # (nq, 2^d)
            W = np.concatenate([r0[None, A.pts], basis[:, A.pts]], axis=0).astype(np.complex64)   # (1+b, 2^d)
            step = max(1, (1 << 26) // ((1 + basis.shape[0]) * (4 ** d)))       # chunk over Q to bound memory
            for q0 in range(0, S.shape[0], step):
                M = S[q0:q0 + step, None, :] * W[None, :, :]                       # (chunk, 1+b, 2^d)
                F = z4_transform(M, d)                                               # (chunk, 1+b, 4^d)
                ip0 = F[:, 0, :]
                nr = (1 << d) - (np.abs(F[:, 1:, :]) ** 2).sum(axis=1) if basis.shape[0] else np.full(ip0.shape, float(1 << d))
                gain = np.abs(ip0) ** 2 / np.maximum(nr, 1e-6)
                gain[nr < 1e-6] = -1
                j = int(np.argmax(gain))
                val = cur - float(gain.ravel()[j])
                if val < best[0] - 1e-9:
                    best = (val, (A, q0 + j // (4 ** d), j % (4 ** d)))
        return best

    overall = np.inf
    for rs in range(restarts):
        slots = []
        for _ in range(k):
            A = subs[int(rng.integers(len(subs)))]
            slots.append(vec(A, int(rng.integers(QS[A.d].shape[0])), int(rng.integers(4 ** A.d))))
        cur = np.inf
        for sweep in range(30):
            improved = False
            for s in range(k):
                others = np.array([slots[t] for t in range(k) if t != s])
                val, rep = best_replacement(others)
                if rep is not None and val < cur - 1e-9:
                    slots[s] = vec(*rep)
                    cur = val
                    improved = True
            log(f"  restart {rs} sweep {sweep}: residual^2 = {cur:.4e}  [{time.time()-T0:.0f}s]")
            if cur < 1e-8 or not improved:
                break
        overall = min(overall, cur)
        if cur < 1e-8:
            X = np.array(slots).T
            c, *_ = np.linalg.lstsq(X, target, rcond=None)
            log(f"FOUND rank-{k} decomposition (residual {np.linalg.norm(X @ c - target):.1e}):")
            for s in range(k):
                pts = np.flatnonzero(np.abs(slots[s]) > 1e-9)
                log(f"   term {s}: coeff {np.round(c[s], 4)}, support dim {int(np.log2(len(pts)))}, pts {pts.tolist()}, "
                    f"phases {[int(round(np.angle(slots[s][p]) / (np.pi / 2))) % 4 for p in pts]}")
            return True
    log(f"no exact decomposition found in {restarts} restarts; best residual^2 {overall:.4e}")
    return False


T0 = time.time()
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int); ap.add_argument("k", type=int); ap.add_argument("restarts", type=int)
    ap.add_argument("--target", default="u"); ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--k7comp", default=None, help="comma list i-j of edges REMOVED from K_{m+1} (target = graph tile)")
    ap.add_argument("--gg", default=None, help="a,b : target g_a (x) g_b on a+b qubits (chi(W_{a+1} (x) W_{b+1}))")
    ap.add_argument("--dmin", type=int, default=0)
    a = ap.parse_args()
    tv = None
    if a.k7comp is not None:
        import numpy as _np
        m = a.m; n = m + 1
        rem = set()
        if a.k7comp:
            for tok in a.k7comp.split(","):
                i, j = (int(t) for t in tok.split("-"))
                rem.add((min(i, j), max(i, j)))
        tv = _np.zeros(1 << m, dtype=_np.complex128)
        for i in range(1, n + 1):
            for j in range(i + 1, n + 1):
                if (i, j) in rem:
                    continue
                y = (1 << (i - 1)) if j == n else ((1 << (i - 1)) | (1 << (j - 1)))
                tv[y] = 1.0
    if a.gg:
        ga, gb = (int(t) for t in a.gg.split(","))
        assert ga + gb == a.m
        import numpy as _np
        def g(k):
            x = _np.arange(1 << k); w = _np.zeros(1 << k, dtype=_np.int64)
            for i in range(k): w += (x >> i) & 1
            return (w <= 1).astype(_np.complex128)
        tv = _np.kron(g(ga), g(gb))
    search(a.m, a.k, a.restarts, ("K7-%s" % a.k7comp if a.k7comp is not None else ("g%s" % a.gg if a.gg else a.target)), a.seed, a.dmin,
           log=lambda s: print(s, flush=True), target_vec=tv)

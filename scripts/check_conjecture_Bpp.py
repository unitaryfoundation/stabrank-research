"""Numerical test of Conjecture B'' (route 2, attacks/round2/02-affine-supports.md) and of a sharp form.

Symmetric trilinear T on F_2^d, given by t[i,j,k] (fully symmetric 0/1 array).
  bias(T) = E_{h,k,l} (-1)^{T(h,k,l)} = E_h 2^{-rk T_h} = Pr_{h,k}[T(h,k,.) = 0]
  AR(T)   = -log2 bias(T)
  D_T(h,k) = T(h,h,k), a bilinear form; matrix D[a,b] = t[a,a,b].
Conjecture B'':  AR(T) >= c * rk(D_T).
Sharp candidate: bias(T) <= (3/4)^{rk D_T}   (equality for T = sum_i e_i^{(x)3}).

Also the subspace form (what route 2 actually needs): for V <= F_2^n,
  beta(V) = Pr_{h,k in V}[h*k in V^perp]  (coordinatewise product),  R(V) = dim V - dim(V cap V^perp),
  candidate: beta(V) <= (3/4)^{R(V)}.
"""
import itertools, sys, math
import numpy as np

rng = np.random.default_rng(12345)


def all_vectors(d):
    return np.array(list(itertools.product([0, 1], repeat=d)), dtype=np.uint8)  # (2^d, d)


def rank_f2_batch(M):
    """M: (N, r, c) uint8 array of matrices over F_2. Returns (N,) ranks via vectorised elimination."""
    M = M.copy().astype(np.uint8)
    N, r, c = M.shape
    rank = np.zeros(N, dtype=np.int64)
    row_used = np.zeros((N, r), dtype=bool)
    for col in range(c):
        # candidate pivot rows: unused rows with a 1 in this column
        cand = (M[:, :, col] == 1) & (~row_used)
        has = cand.any(axis=1)
        piv = np.argmax(cand, axis=1)  # first candidate row (valid where has)
        idx = np.nonzero(has)[0]
        if idx.size == 0:
            continue
        prow = M[idx, piv[idx], :]  # (n, c)
        # eliminate this column from all other rows having a 1 there
        others = (M[idx, :, col] == 1)
        others[np.arange(idx.size), piv[idx]] = False
        M[idx] ^= (others[:, :, None] & prow[:, None, :]).astype(np.uint8)
        row_used[idx, piv[idx]] = True
        rank[idx] += 1
    return rank


def sym_tensor_from_coeffs(coeffs, d):
    """coeffs: (N, m) bits for the m = C(d+2,3) monomials i<=j<=k. Returns (N,d,d,d) symmetric arrays."""
    N = coeffs.shape[0]
    t = np.zeros((N, d, d, d), dtype=np.uint8)
    for idx, (i, j, k) in enumerate(itertools.combinations_with_replacement(range(d), 3)):
        v = coeffs[:, idx]
        for p in set(itertools.permutations((i, j, k))):
            t[:, p[0], p[1], p[2]] = v
    return t


def bias_and_rkD(t):
    """t: (N,d,d,d) symmetric. Returns bias (N,) as exact fractions of 2^{2d}, and rk D_T (N,)."""
    N, d = t.shape[0], t.shape[1]
    H = all_vectors(d)  # (2^d, d)
    # T_h[j,k] = sum_i h_i t[i,j,k]  -> (N, 2^d, d, d)
    Th = np.einsum('hi,nijk->nhjk', H, t) % 2
    ranks = rank_f2_batch(Th.reshape(N * (2 ** d), d, d)).reshape(N, 2 ** d)
    bias_num = (2 ** (d - ranks)).sum(axis=1)  # bias = bias_num / 4^d  (since E_h 2^{-rk} = sum_h 2^{d-rk}/4^d)
    D = np.stack([t[:, a, a, :] for a in range(d)], axis=1)  # D[n,a,b] = t[a,a,b]
    rkD = rank_f2_batch(D)
    return bias_num, rkD


def check_tensors(d, N=None, label=""):
    m = math.comb(d + 2, 3)
    if N is None:  # exhaustive
        coeffs = all_vectors(m)
        label = label or f"exhaustive d={d} ({2**m} tensors)"
    else:
        coeffs = rng.integers(0, 2, size=(N, m), dtype=np.uint8)
        label = label or f"random d={d} ({N} tensors)"
    worst = (0.0, None)  # max of bias / (3/4)^rkD
    minratio = (np.inf, None)  # min of AR / rkD over rkD>0
    chunk = 20000
    tot = 0
    for s in range(0, coeffs.shape[0], chunk):
        c = coeffs[s:s + chunk]
        t = sym_tensor_from_coeffs(c, d)
        bnum, rkD = bias_and_rkD(t)
        bias = bnum / 4.0 ** d
        ratio = bias / (0.75 ** rkD)
        i = int(np.argmax(ratio))
        if ratio[i] > worst[0]:
            worst = (float(ratio[i]), (c[i].copy(), float(bias[i]), int(rkD[i])))
        pos = rkD > 0
        if pos.any():
            AR = -np.log2(bias[pos])
            rr = AR / rkD[pos]
            j = int(np.argmin(rr))
            if rr[j] < minratio[0]:
                cc = c[pos][j]
                minratio = (float(rr[j]), (cc.copy(), float(bias[pos][j]), int(rkD[pos][j])))
        tot += c.shape[0]
    print(f"[{label}] max bias/(3/4)^rkD = {worst[0]:.6f}  (bias={worst[1][1]:.5f}, rkD={worst[1][2]})")
    print(f"[{label}] min AR/rkD = {minratio[0]:.6f}  (bias={minratio[1][1]:.5f}, rkD={minratio[1][2]}, log2(4/3)={math.log2(4/3):.6f})")
    if worst[0] > 1 + 1e-9:
        print("  *** SHARP FORM VIOLATED by coefficients", worst[1][0])
    return worst, minratio


# ---------- subspace form ----------
def rref_basis_all(n, d):
    """All d-dim subspaces of F_2^n via RREF generator matrices (exhaustive, small n)."""
    for pivots in itertools.combinations(range(n), d):
        free = [(r, c) for r in range(d) for c in range(n) if c > pivots[r] and c not in pivots]
        for bits in itertools.product([0, 1], repeat=len(free)):
            M = np.zeros((d, n), dtype=np.uint8)
            for r, p in enumerate(pivots):
                M[r, p] = 1
            for (r, c), b in zip(free, bits):
                M[r, c] = b
            yield M


def beta_and_R(M):
    """M: (d,n) generator matrix. Returns beta(V) (exact rational as float) and R = rk(M M^T)."""
    d, n = M.shape
    Y = all_vectors(d)
    Vv = (Y @ M) % 2  # all vectors of V, (2^d, n)
    # h*k in V^perp  <=>  M (h*k) = 0
    prod = (Vv[:, None, :] & Vv[None, :, :])  # (2^d, 2^d, n)
    Mp = np.einsum('abn,dn->abd', prod.astype(np.int64), M.astype(np.int64)) % 2
    ok = (Mp.sum(axis=2) == 0)
    beta = ok.mean()
    G = (M.astype(np.int64) @ M.T.astype(np.int64)) % 2
    R = int(rank_f2_batch(G[None].astype(np.uint8))[0])
    return beta, R


def check_subspaces_exhaustive(n):
    worst = 0.0
    minr = np.inf
    cnt = 0
    for d in range(1, n + 1):
        for M in rref_basis_all(n, d):
            beta, R = beta_and_R(M)
            cnt += 1
            worst = max(worst, beta / 0.75 ** R)
            if R > 0:
                minr = min(minr, -math.log2(beta) / R)
    print(f"[subspaces n={n}, {cnt} subspaces] max beta/(3/4)^R = {worst:.6f}, min rho/R = {minr:.6f}")


def check_subspaces_random(n, N):
    worst = (0.0, None)
    minr = (np.inf, None)
    for _ in range(N):
        d = int(rng.integers(1, n + 1))
        M = rng.integers(0, 2, size=(d, n), dtype=np.uint8)
        if rank_f2_batch(M[None])[0] < d:
            continue
        beta, R = beta_and_R(M)
        r = beta / 0.75 ** R
        if r > worst[0]:
            worst = (r, (d, R, beta))
        if R > 0 and -math.log2(beta) / R < minr[0]:
            minr = (-math.log2(beta) / R, (d, R, beta))
    print(f"[random subspaces n={n}, {N} samples] max beta/(3/4)^R = {worst[0]:.6f} {worst[1]}, min rho/R = {minr[0]:.6f} {minr[1]}")


if __name__ == "__main__":
    print("=== tensor form: bias(T) <= (3/4)^rk(D_T) ? ===")
    check_tensors(2)
    check_tensors(3)
    check_tensors(4)
    check_tensors(5, N=200000)
    check_tensors(6, N=100000)
    check_tensors(7, N=20000)
    print("=== subspace form: beta(V) <= (3/4)^{dim V - dim(V cap V^perp)} ? ===")
    for n in range(2, 8):
        check_subspaces_exhaustive(n)
    check_subspaces_random(10, 3000)
    check_subspaces_random(12, 1000)

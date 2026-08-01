"""
Task 2, items 1-3: exact verification of the r^2-term decomposition

    F(x,y) = (-1)^{q_x(y)},   x in F_2^t,  y = (y^(0),...,y^(r-1)),  r = 2^t,
    y^(i) in F_2^{2k},  q_i(y) = y^(i)_1 y^(i)_2 + ... + y^(i)_{2k-1} y^(i)_{2k},

    F(x,y) = sum_{alpha in F_2^t} sum_{x' in F_2^t}
             2^{-t} (-1)^{<alpha,x'>} * (-1)^{<alpha,x> + q_{x'}(y)}.

All arithmetic is exact: we verify   2^t * F(z) = sum of +-1 signs   over the
integers, at every point z in F_2^n, n = t + 2k*2^t.

Also:
  - verifies the r^2 phase-vectors are pairwise distinct and linearly
    independent (rank of the r^2 x 2^n sign matrix = r^2, via exact Gram),
  - drop-one least-squares residuals (minimality within this dictionary
    subset): residual_j = |c_j| / sqrt((G^{-1})_{jj}), cross-checked by
    direct lstsq for the small cases.

Cases: (t,k) = (1,1), (2,1), (2,2), (3,1).
"""
import numpy as np

def popcount_parity(a):
    """parity of popcount, elementwise, a: int64 array, entries < 2^32"""
    a = a.copy()
    a ^= a >> 16
    a ^= a >> 8
    a ^= a >> 4
    a ^= a >> 2
    a ^= a >> 1
    return (a & 1).astype(np.int64)

def run_case(t, k, direct_lstsq_check=True):
    r = 1 << t
    n = t + 2 * k * r
    N = 1 << n
    print(f"\n=== case (t,k)=({t},{k}):  r={r}, n={n}, 2^n={N}, r^2={r*r} terms ===")
    z = np.arange(N, dtype=np.int64)

    # q_i(z): parity of sum_j y^(i)_{2j-1} y^(i)_{2j}, block i at bit offset t + 2k*i
    evenmask = 0
    for j in range(k):
        evenmask |= 1 << (2 * j)          # bits 0,2,4,... within the block
    Q = np.empty((N, r), dtype=np.int64)  # Q[z, i] = q_i(y(z))
    for i in range(r):
        block = (z >> (t + 2 * k * i)) & ((1 << (2 * k)) - 1)
        Q[:, i] = popcount_parity(block & (block >> 1) & evenmask)

    xidx = (z & (r - 1)).astype(np.int64)          # x read as index in [r]
    Fexp = Q[np.arange(N), xidx]                   # q_x(y)  in F_2
    F = 1 - 2 * Fexp                               # (-1)^{q_x(y)}, values +-1

    # build the r^2 terms: term (alpha, x'), coefficient 2^{-t}(-1)^{<alpha,x'>},
    # phase vector v_{alpha,x'}(z) = (-1)^{<alpha,x> + q_{x'}(y)}
    terms = [(alpha, xp) for alpha in range(r) for xp in range(r)]
    M = np.empty((r * r, N), dtype=np.int8)        # phase vectors, entries +-1
    csign = np.empty(r * r, dtype=np.int64)        # sign of coefficient (x 2^{-t})
    for row, (alpha, xp) in enumerate(terms):
        lin = popcount_parity(z & np.int64(alpha))         # <alpha, x> (alpha on x-bits)
        M[row] = (1 - 2 * ((lin ^ Q[:, xp]) & 1)).astype(np.int8)
        csign[row] = 1 - 2 * (bin(alpha & xp).count("1") & 1)

    # --- exact verification:  sum_row csign[row] * M[row] == 2^t * F  (integers)
    S = np.zeros(N, dtype=np.int64)
    for row in range(r * r):
        S += csign[row] * M[row].astype(np.int64)
    exact = np.array_equal(S, (1 << t) * F)
    print(f"exact identity  sum_j c_j v_j == F  at all {N} points:  {exact}")
    assert exact

    # --- pairwise distinct phase vectors
    Mu = np.unique(M, axis=0)
    distinct = (Mu.shape[0] == r * r)
    # also check no row is the negation of another
    neg = False
    for a in range(r * r):
        for b in range(a + 1, r * r):
            if np.array_equal(M[a], -M[b]):
                neg = True
    print(f"phase vectors pairwise distinct: {distinct};  any pair equal up to sign: {neg}")

    # --- rank via exact Gram matrix (entries are integers, computed in chunks)
    G = np.zeros((r * r, r * r), dtype=np.int64)
    chunk = 1 << 16
    for lo in range(0, N, chunk):
        B = M[:, lo:lo + chunk].astype(np.int64)
        G += B @ B.T
    eig = np.linalg.eigvalsh(G.astype(np.float64))
    rank = int(np.sum(eig > 1e-6 * eig.max()))
    print(f"rank of the {r*r} x {N} phase matrix = {rank}  (full rank: {rank == r*r})")

    # --- drop-one residuals:  F = sum c_j v_j exactly, coefficients c_j = csign*2^{-t};
    # residual after removing term j:  |c_j| / sqrt((G^{-1})_{jj})
    Ginv = np.linalg.inv(G.astype(np.float64))
    cj = csign.astype(np.float64) * (2.0 ** (-t))
    drop = np.abs(cj) / np.sqrt(np.diag(Ginv))
    print(f"drop-one residuals ||F - proj_span(rest)||_2:  min = {drop.min():.6f}, "
          f"max = {drop.max():.6f}  (all > 0 => no term removable)")

    if direct_lstsq_check:
        A = M.T.astype(np.float64)                 # N x r^2
        Ff = F.astype(np.float64)
        res_direct = []
        for j in range(r * r):
            Aj = np.delete(A, j, axis=1)
            sol, *_ = np.linalg.lstsq(Aj, Ff, rcond=None)
            res_direct.append(np.linalg.norm(Aj @ sol - Ff))
        res_direct = np.array(res_direct)
        print(f"direct lstsq drop-one residuals: min = {res_direct.min():.6f}; "
              f"max |formula - direct| = {np.abs(res_direct - drop).max():.2e}")

    # sanity: coefficient recovery from the full system is unique (full rank)
    b = np.zeros(r * r, dtype=np.int64)
    for lo in range(0, N, chunk):
        b += M[:, lo:lo + chunk].astype(np.int64) @ F[lo:lo + chunk]
    c_rec = np.linalg.solve(G.astype(np.float64), b.astype(np.float64))
    print(f"recovered coefficients match +-2^-t construction: "
          f"{np.allclose(c_rec, cj, atol=1e-10)}")
    return exact and distinct and (rank == r * r) and drop.min() > 1e-9

if __name__ == "__main__":
    ok = True
    ok &= run_case(1, 1, direct_lstsq_check=True)
    ok &= run_case(2, 1, direct_lstsq_check=True)
    ok &= run_case(2, 2, direct_lstsq_check=True)
    ok &= run_case(3, 1, direct_lstsq_check=False)   # n=19: formula only
    print(f"\nALL CASES PASS: {ok}")

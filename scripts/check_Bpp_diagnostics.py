"""Diagnostics for the sharp form of Conjecture B'' (bias(T) <= (3/4)^{rk D_T}).
(A) Level sets: N_{<=r} = #{h : rk T_h <= r}  vs  Bin(r) := 2^{d-R} sum_{k<=r} C(R,k) (value for the diagonal tensor).
    Report max over T,r of N_{<=r}/Bin(r).  (>1 would refute "binomial domination".)
(B) Existence of a good hyperplane: max over T of min over hyperplanes phi of ratio/(3/4)^{drop}.
(C) Rule: u minimising rk T_u among C(u)=1, E' = ker D(u,.): max ratio/(3/4).
(D) For C == 0 but D != 0: u minimising rk T_u among u with D(u,.) != 0, E' = ker D(u,.): max ratio/(3/4)^{drop}.
"""
import itertools, math, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_conjecture_Bpp import all_vectors, rank_f2_batch, sym_tensor_from_coeffs
from check_Bpp_induction_step import kernel_basis

rng = np.random.default_rng(11)


def ranks_Th(t):
    N, d = t.shape[0], t.shape[1]
    H = all_vectors(d)
    Th = np.einsum('hi,nijk->nhjk', H, t) % 2
    return rank_f2_batch(Th.reshape(N * 2 ** d, d, d)).reshape(N, 2 ** d)  # (N, 2^d)


def analyse(d, N=None, chunk=40000):
    m = math.comb(d + 2, 3)
    coeffs = all_vectors(m) if N is None else rng.integers(0, 2, size=(N, m), dtype=np.uint8)
    funcs = all_vectors(d)[1:]
    Hs = all_vectors(d)
    A_worst = (0.0, None); B_worst = (0.0, None); C_worst = (0.0, None); D_worst = (0.0, None)
    for s in range(0, coeffs.shape[0], chunk):
        c = coeffs[s:s + chunk]
        n = c.shape[0]
        t = sym_tensor_from_coeffs(c, d)
        rk = ranks_Th(t)  # (n, 2^d)
        bias = (2.0 ** (-rk)).mean(axis=1)
        D = np.stack([t[:, a, a, :] for a in range(d)], axis=1)
        R = rank_f2_batch(D)
        uD = np.einsum('ui,nij->nuj', Hs, D) % 2  # (n,2^d,d): D(u,.)
        Cu = np.einsum('nuj,uj->nu', uD, Hs) % 2  # C(u)=D(u,u)
        # (A)
        for r in range(0, d + 1):
            Nle = (rk <= r).sum(axis=1)
            Bin = np.array([2 ** (d - Ri) * sum(math.comb(Ri, k) for k in range(0, min(r, Ri) + 1)) for Ri in R])
            ratio = Nle / Bin
            i = int(np.argmax(ratio))
            if ratio[i] > A_worst[0]:
                A_worst = (float(ratio[i]), (c[i].copy(), int(R[i]), r, int(Nle[i]), int(Bin[i])))
        # hyperplanes
        norm = np.full((n, len(funcs)), np.inf)
        ratio_all = np.zeros((n, len(funcs)))
        drop_all = np.zeros((n, len(funcs)), dtype=int)
        for fi, phi in enumerate(funcs):
            B = kernel_basis(phi)
            if d > 1:
                tp = (np.einsum('nijk,ia,jb,kc->nabc', t.astype(np.int64), B, B, B) % 2).astype(np.uint8)
                rkp = ranks_Th(tp)
                bias_p = (2.0 ** (-rkp)).mean(axis=1)
                Dp = np.stack([tp[:, a, a, :] for a in range(d - 1)], axis=1)
                Rp = rank_f2_batch(Dp)
            else:
                bias_p = np.ones(n); Rp = np.zeros(n, dtype=int)
            drop = R - Rp
            ratio = bias / bias_p
            norm[:, fi] = ratio / 0.75 ** drop
            ratio_all[:, fi] = ratio
            drop_all[:, fi] = drop
        pos = R > 0
        # (B)
        best = norm.min(axis=1)
        if pos.any():
            i = int(np.argmax(np.where(pos, best, -1)))
            if best[i] > B_worst[0]:
                B_worst = (float(best[i]), (c[i].copy(), int(R[i]), float(bias[i])))
        # (C): u with C(u)=1 minimising rk T_u
        rk_masked = np.where(Cu == 1, rk, 10 ** 6)
        has = (Cu == 1).any(axis=1)
        ustar = np.argmin(rk_masked, axis=1)
        phi_star = uD[np.arange(n), ustar]  # (n,d)
        # index of phi_star in funcs
        idx = np.array([int(''.join(map(str, p)), 2) - 1 for p in phi_star])
        for i in np.nonzero(has & pos)[0]:
            val = ratio_all[i, idx[i]] / 0.75 ** drop_all[i, idx[i]]
            if val > C_worst[0]:
                C_worst = (float(val), (c[i].copy(), int(R[i]), int(rk[i, ustar[i]]), int(drop_all[i, idx[i]]), float(bias[i])))
        # (D): C == 0, D != 0
        nonzero_row = (uD.sum(axis=2) > 0)  # (n,2^d)
        rk_masked2 = np.where(nonzero_row, rk, 10 ** 6)
        ustar2 = np.argmin(rk_masked2, axis=1)
        phi2 = uD[np.arange(n), ustar2]
        idx2 = np.array([max(int(''.join(map(str, p)), 2) - 1, 0) for p in phi2])
        for i in np.nonzero((~has) & pos)[0]:
            val = ratio_all[i, idx2[i]] / 0.75 ** drop_all[i, idx2[i]]
            if val > D_worst[0]:
                D_worst = (float(val), (c[i].copy(), int(R[i]), int(rk[i, ustar2[i]]), int(drop_all[i, idx2[i]]), float(bias[i])))
    print(f"--- d={d} ({'exhaustive' if N is None else f'random {N}'}) ---")
    print(f" (A) max N_<=r / Bin(r) = {A_worst[0]:.5f}  {A_worst[1]}")
    print(f" (B) max_T min_phi ratio/(3/4)^drop = {B_worst[0]:.5f}  {B_worst[1]}")
    print(f" (C) rule 'min rk T_u with C(u)=1': max ratio/(3/4)^drop = {C_worst[0]:.5f}  {C_worst[1]}")
    print(f" (D) C==0 rule 'min rk T_u with D(u,.)!=0': max ratio/(3/4)^drop = {D_worst[0]:.5f}  {D_worst[1]}")
    sys.stdout.flush()


if __name__ == "__main__":
    for d in (2, 3, 4):
        analyse(d)
    analyse(5, N=60000)
    analyse(6, N=8000)

"""Batched test of candidate induction steps for the sharp form of Conjecture B'':
   bias(T) <= (3/4)^{rk D_T},  T symmetric trilinear over F_2,  D_T(h,k) = T(h,h,k).

For every symmetric T on F_2^d and every hyperplane E' = ker(phi):
   T' = T|_{E'},  R = rk D_T, R' = rk D_{T'},  drop = R - R',  ratio = bias(T)/bias(T').
Sharp step would need ratio <= (3/4)^{drop}.  Reported: max ratio per drop over all hyperplanes, over
"canonical" hyperplanes phi = D(u,.) with D(u,u)=1, and for tensors with no canonical hyperplane
(C(u)=T(u,u,u)=0 for all u) the max over T of the min over hyperplanes of ratio/(3/4)^drop.
"""
import itertools, math, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_conjecture_Bpp import all_vectors, rank_f2_batch, sym_tensor_from_coeffs, bias_and_rkD

rng = np.random.default_rng(7)


def kernel_basis(phi):
    d = len(phi)
    p = int(np.argmax(phi))
    B = np.zeros((d, d - 1), dtype=np.uint8)
    col = 0
    for j in range(d):
        if j == p:
            continue
        B[j, col] = 1
        if phi[j]:
            B[p, col] = 1
        col += 1
    return B


def analyse(d, N=None, chunk=50000):
    m = math.comb(d + 2, 3)
    coeffs = all_vectors(m) if N is None else rng.integers(0, 2, size=(N, m), dtype=np.uint8)
    funcs = all_vectors(d)[1:]
    Hs = all_vectors(d)
    worst_any = {0: 0.0, 1: 0.0, 2: 0.0}
    worst_canon = {0: 0.0, 1: 0.0, 2: 0.0}
    ex_any = {}
    ex_canon = {}
    n_alt = 0
    worst_alt = (0.0, None)
    for s in range(0, coeffs.shape[0], chunk):
        c = coeffs[s:s + chunk]
        t = sym_tensor_from_coeffs(c, d)
        bnum, R = bias_and_rkD(t)
        bias = bnum / 4.0 ** d
        D = np.stack([t[:, a, a, :] for a in range(d)], axis=1)  # (n,d,d)
        uD = np.einsum('ui,nij->nuj', Hs, D) % 2  # (n, 2^d, d)
        uDu = np.einsum('nuj,uj->nu', uD, Hs) % 2  # (n, 2^d)
        best_norm = np.full(c.shape[0], np.inf)
        for fi, phi in enumerate(funcs):
            B = kernel_basis(phi)
            if d > 1:
                tp = np.einsum('nijk,ia,jb,kc->nabc', t.astype(np.int64), B, B, B) % 2
                bnum_p, Rp = bias_and_rkD(tp.astype(np.uint8))
                bias_p = bnum_p / 4.0 ** (d - 1)
            else:
                bias_p = np.ones(c.shape[0]); Rp = np.zeros(c.shape[0], dtype=int)
            drop = R - Rp
            ratio = bias / bias_p
            canon = ((uD == phi).all(axis=2) & (uDu == 1)).any(axis=1)  # (n,)
            for dr in (0, 1, 2):
                sel = (drop == dr) & (R > 0)
                if sel.any():
                    i = np.argmax(np.where(sel, ratio, -1))
                    if ratio[i] > worst_any[dr]:
                        worst_any[dr] = float(ratio[i]); ex_any[dr] = (c[i].copy(), phi.copy(), int(R[i]), int(Rp[i]), float(bias[i]), float(bias_p[i]))
                    selc = sel & canon
                    if selc.any():
                        j = np.argmax(np.where(selc, ratio, -1))
                        if ratio[j] > worst_canon[dr]:
                            worst_canon[dr] = float(ratio[j]); ex_canon[dr] = (c[j].copy(), phi.copy(), int(R[j]), int(Rp[j]), float(bias[j]), float(bias_p[j]))
            best_norm = np.minimum(best_norm, ratio / 0.75 ** drop)
        has_canon = (uDu == 1).any(axis=1)
        alt = (R > 0) & (~has_canon)
        n_alt += int(alt.sum())
        if alt.any():
            i = np.argmax(np.where(alt, best_norm, -1))
            if best_norm[i] > worst_alt[0]:
                worst_alt = (float(best_norm[i]), (c[i].copy(), int(R[i]), float(bias[i])))
    print(f"--- d={d} ({'exhaustive' if N is None else f'random {N}'}) ---")
    for dr in (0, 1, 2):
        print(f" drop {dr}: max ratio ALL hyperplanes = {worst_any[dr]:.5f} (sharp step needs <= {0.75**dr:.5f});"
              f" CANONICAL hyperplanes = {worst_canon[dr]:.5f}")
        if worst_any[dr] > 0.75 ** dr + 1e-12:
            print("    example (all):", ex_any[dr])
        if worst_canon[dr] > 0.75 ** dr + 1e-12:
            print("    example (canon):", ex_canon[dr])
    print(f" tensors with rk D>0 and C==0 (no canonical hyperplane): {n_alt}; max_T min_phi ratio/(3/4)^drop = {worst_alt[0]:.5f}")
    if worst_alt[1] is not None:
        print("    worst such T:", worst_alt[1])
    sys.stdout.flush()


if __name__ == "__main__":
    for d in (1, 2, 3, 4):
        analyse(d)
    analyse(5, N=100000)
    analyse(6, N=20000)

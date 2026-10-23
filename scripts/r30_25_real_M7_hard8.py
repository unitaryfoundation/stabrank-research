"""Inspect the 8 hard maximal sets P_z for Real M=7 at k=3 (e=6)."""
import itertools
import numpy as np
from r30_25_real_M7 import snf_2_exponents

def inspect_hard8():
    pts = np.array(list(itertools.product([0, 1], repeat=6)), dtype=np.int64)
    N_full = np.ones((64, 7), dtype=np.int64)
    N_full[:, 1:] = 1 - 2 * pts

    hard_z = [
        (1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 2),
        (1, 1, 1, 1, 2, 3),
        (1, 1, 1, 1, 3, 3),
        (1, 1, 1, 2, 3, 3),
        (1, 1, 2, 3, 3, 3),
        (1, 1, 3, 3, 3, 3),
        (1, 2, 3, 3, 3, 3),
    ]
    for z_tup in hard_z:
        z = np.array(z_tup, dtype=np.int64)
        mask = ((pts @ z) % 4) == 0
        P = pts[mask]
        NP = N_full[mask]
        # Check what rays in {-1, 0, 1}^16 lie in col_span(NP)!
        # Wait: any stabilizer state in Sigma(V) has values in {-1, 0, 1} on P!
        # Let's find ALL {-1, 0, 1}-valued vectors in col_span(NP)!
        K = len(P)
        piv = [0]
        for r in range(1, K):
            if np.linalg.matrix_rank(NP[piv + [r]].astype(float)) > len(piv):
                piv.append(r)
                if len(piv) == 7:
                    break
        T = NP.astype(float) @ np.linalg.inv(NP[piv].astype(float))
        rays = []
        for gp in itertools.product([-1, 0, 1], repeat=7):
            first_nz = next((x for x in gp if x != 0), 0)
            if first_nz != 1:
                continue
            g = T @ np.array(gp, dtype=float)
            gi = np.rint(g).astype(np.int64)
            if np.allclose(g, gi, atol=1e-6) and np.all(np.abs(gi) <= 1):
                rays.append(gi)
        Y_all = np.column_stack(rays)
        exps_all = snf_2_exponents(Y_all)
        # Also filter rays whose support is defined by a linear equation a . p == b on P
        lin_rays = []
        for gi in rays:
            supp_mask = (gi != 0)
            ns = int(np.sum(supp_mask))
            # Check if supp_mask is an affine hyperplane or codim-2 flat in P
            # Specifically, check if there is alpha in F2^6, b in F2 such that supp_mask == ((P @ alpha) % 2 == b)
            is_lin_supp = False
            if ns == K:
                is_lin_supp = True
            else:
                for alpha in pts:
                    for b in [0, 1]:
                        if np.array_equal(supp_mask, ((P @ alpha) % 2) == b):
                            is_lin_supp = True
                            break
                    if is_lin_supp:
                        break
            if is_lin_supp:
                lin_rays.append(gi)
        Y_lin = np.column_stack(lin_rays)
        exps_lin = snf_2_exponents(Y_lin)
        print(f"z={z_tup}: |rays|={len(rays)}, snf2(all_rays)={exps_all}, |lin_rays|={len(lin_rays)}, snf2(lin_rays)={exps_lin}")

if __name__ == "__main__":
    inspect_hard8()

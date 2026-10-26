import itertools
import time
import numpy as np
from r30_25_real_M7 import snf_2_exponents

def test_real_M8_complete():
    M = 8
    dim = 7
    pts = np.array(list(itertools.product([0, 1], repeat=dim)), dtype=np.int64)  # 128 x 7
    N_full = np.ones((128, 8), dtype=np.int64)
    N_full[:, 1:] = 1 - 2 * pts

    for k in [5, 4]:
        t0 = time.time()
        mod = 1 << (k - 1)  # 16 for k=5, 8 for k=4
        seen_P = set()
        deep_P = []
        max_eps_Pz = 0
        for z_rest in itertools.combinations_with_replacement(range(mod), dim - 1):
            z = np.array([1] + list(z_rest), dtype=np.int64)
            mask = ((pts @ z) % mod) == 0
            if np.sum(mask) < M:
                continue
            P_idx = tuple(np.where(mask)[0])
            if P_idx in seen_P:
                continue
            seen_P.add(P_idx)
            NP = N_full[list(P_idx)]
            if np.linalg.matrix_rank(NP.astype(float)) == M:
                exps = snf_2_exponents(NP)
                if 2 * max(exps) > max_eps_Pz:
                    max_eps_Pz = 2 * max(exps)
                if max(exps) >= 4:  # i.e. eps(P_z) >= 8 > 6
                    deep_P.append((z, P_idx, exps))
        print(f"=== Real M=8 at k={k} (e={2*k}) [{time.time()-t0:.2f}s]: total rk-8 P_z={len(seen_P)}, max eps(P_z)={max_eps_Pz}, sets with eps(P_z)>=8: {len(deep_P)} ===")
        char_hist = {}
        for z, P_idx, exps in deep_P:
            NP = N_full[list(P_idx)]
            H_P = 1 - 2 * ((pts[list(P_idx)] @ pts.T) % 2)
            C_sol, _, _, _ = np.linalg.lstsq(NP.astype(float), H_P.astype(float), rcond=None)
            err = np.max(np.abs(NP @ C_sol - H_P), axis=0)
            good_alpha = np.where(err < 1e-7)[0]
            Y_mat = H_P[:, good_alpha]
            y_exps = snf_2_exponents(Y_mat)
            mx_e = 2 * max(y_exps)
            char_hist[(2 * max(exps), mx_e)] = char_hist.get((2 * max(exps), mx_e), 0) + 1
        print(f"  (eps(P_z), eps_char(P_z)) histogram on all sets with eps(P_z)>=8 at k={k}: {sorted(char_hist.items())}")

if __name__ == "__main__":
    test_real_M8_complete()

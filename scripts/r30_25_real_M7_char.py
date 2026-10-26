"""Compute exact character-ray exponent eps_char(P) for Real M=6 (e=6) and M=7 (e=8, 6)."""
import itertools
import numpy as np
from r30_25_real_M7 import snf_2_exponents

def test_real_char(M, k_list):
    dim = M - 1
    pts = np.array(list(itertools.product([0, 1], repeat=dim)), dtype=np.int64)
    N_full = np.ones((1 << dim, M), dtype=np.int64)
    N_full[:, 1:] = 1 - 2 * pts

    for k in k_list:
        mod = 1 << (k - 1)
        seen_P = set()
        survivors = []
        for z_rest in itertools.combinations_with_replacement(range(mod), dim - 1):
            z = np.array([1] + list(z_rest), dtype=np.int64)
            mask = ((pts @ z) % mod) == 0
            P_idx = tuple(np.where(mask)[0])
            if P_idx in seen_P or len(P_idx) < M:
                continue
            seen_P.add(P_idx)
            NP = N_full[list(P_idx)]
            if np.linalg.matrix_rank(NP.astype(float)) == M:
                exps = snf_2_exponents(NP)
                survivors.append((z, P_idx, exps))

        print(f"=== Real M={M} at k={k} (e={2*k}): {len(survivors)} distinct maximal rank-{M} P_z ===")
        char_hist = {}
        hard = []
        for z, P_idx, exps in survivors:
            NP = N_full[list(P_idx)]
            y_cols = []
            for alpha in pts:
                chi = 1 - 2 * ((pts[list(P_idx)] @ alpha) % 2)
                c, _, _, _ = np.linalg.lstsq(NP.astype(float), chi.astype(float), rcond=None)
                if np.max(np.abs(NP @ c - chi)) < 1e-7:
                    y_cols.append(chi)
            Y_mat = np.column_stack(y_cols)
            y_exps = snf_2_exponents(Y_mat)
            mx_e = 2 * max(y_exps)
            char_hist[(2 * max(exps), mx_e)] = char_hist.get((2 * max(exps), mx_e), 0) + 1
            if mx_e >= 6:
                hard.append((z, P_idx, exps, y_exps, len(y_cols)))
        print(f"  (eps(P_z), eps_char(P_z)) histogram at k={k}: {sorted(char_hist.items())}")
        for z, P_idx, exps, y_exps, nc in hard:
            print(f"    hard z={tuple(z)}: |P_z|={len(P_idx)}, snf2(N_P)={exps}, snf2(Y_char)={y_exps}, |char|={nc}")

if __name__ == "__main__":
    test_real_char(6, [3])
    test_real_char(7, [4, 3])

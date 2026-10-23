"""Exact dual enumeration & character-ray analysis for Real single-flat M=6, 7."""
import itertools
import numpy as np

def v2_int(x):
    x = abs(int(x))
    if x == 0:
        return 99
    v = 0
    while x % 2 == 0:
        v += 1
        x //= 2
    return v

def snf_2_exponents(A):
    M = A.astype(np.int64).copy()
    rows, cols = M.shape
    exps = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        best_val = 99
        best_pos = None
        for i in range(r, rows):
            for j in range(c, cols):
                v = v2_int(M[i, j])
                if v < best_val:
                    best_val = v
                    best_pos = (i, j)
                    if v == 0:
                        break
            if best_val == 0:
                break
        if best_val == 99:
            break
        pi, pj = best_pos
        if pi != r:
            M[[r, pi]] = M[[pi, r]]
        if pj != c:
            M[:, [c, pj]] = M[:, [pj, c]]
        exps.append(best_val)
        piv = M[r, c]
        for i in range(r + 1, rows):
            if M[i, c] != 0:
                g = np.gcd(piv, M[i, c])
                M[i] = (piv // g) * M[i] - (M[i, c] // g) * M[r]
                row_g = np.gcd.reduce(M[i])
                if row_g > 1:
                    odd_g = row_g >> v2_int(row_g)
                    if odd_g > 1:
                        M[i] //= odd_g
        r += 1
    return exps

def analyze_real_M7():
    # All points in F2^6
    pts = np.array(list(itertools.product([0, 1], repeat=6)), dtype=np.int64)
    # Full +/-1 evaluation matrix on F2^6: first col 1, cols 2..7 are (-1)^p_l
    N_full = np.ones((64, 7), dtype=np.int64)
    N_full[:, 1:] = 1 - 2 * pts

    for k in [5, 4]:  # k=5 -> e=10, k=4 -> e=8
        mod = 1 << (k - 1)  # 16 for k=5, 8 for k=4
        # z_2 = 1, z_3 <= z_4 <= z_5 <= z_6 <= z_7 in Z/mod Z
        survivors = []
        for z_rest in itertools.combinations_with_replacement(range(mod), 5):
            z = np.array([1] + list(z_rest), dtype=np.int64)
            # p . z == 0 mod 2^(k-1)
            mask = ((pts @ z) % mod) == 0
            P_idx = np.where(mask)[0]
            if len(P_idx) >= 7:
                NP = N_full[P_idx]
                if np.linalg.matrix_rank(NP.astype(float)) == 7:
                    exps = snf_2_exponents(NP)
                    survivors.append((z, P_idx, exps))
        print(f"Real M=7 at k={k} (e={2*k}): {len(survivors)} sorted z-tuples with rank(N_P)=7")
        for z, P_idx, exps in survivors[:10]:
            print(f"  z={tuple(z)}, |P|={len(P_idx)}, v2_exps={exps} (e={2*max(exps)})")
        if survivors:
            # Check character sub-lattice L_char(P_z) for each survivor
            max_char_e = 0
            for z, P_idx, exps in survivors:
                NP = N_full[P_idx]
                # Find all alpha in F2^6 such that (-1)^(alpha . p) is in col_span(NP)
                # Since rank(NP) = 7, solve NP c = chi_alpha
                char_vecs = []
                for alpha in pts:
                    chi = 1 - 2 * ((pts[P_idx] @ alpha) % 2)
                    c, res, _, _ = np.linalg.lstsq(NP.astype(float), chi.astype(float), rcond=None)
                    if np.max(np.abs(NP @ c - chi)) < 1e-7:
                        # Scale by 2^k to integer
                        c_int = np.round(c * (1 << k)).astype(np.int64)
                        char_vecs.append(c_int)
                # c_z is (-sum z_l, z_2, ..., z_7) scaled so entries are mod 2^k
                # Check SNF of char_vecs (which represent 2^k * L_char(P))
                C_mat = np.array(char_vecs, dtype=np.int64)
                c_exps = snf_2_exponents(C_mat)
                print(f"    z={tuple(z)}: |char_rays|={len(char_vecs)}, v2(2^{k} L_char)={c_exps}")

if __name__ == "__main__":
    analyze_real_M7()

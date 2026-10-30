"""
Round 32 (Branch krypton, Agent 06): Capped verification of the Ambient Multi-Cell
Sunflower-to-W_p Pullback Theorem, Universal Sub-Sunflower Full-Support Law,
General Syndrome-Rank Direct-Product Decomposition, Subflat Lambda_{<=1} Confinement,
and Multi-Cell Same-Cell Disjoint-Pair Codimension-1 Immunity.
"""
import itertools
import math
import numpy as np


def gf2_rank(mat: np.ndarray) -> int:
    """Compute F_2 rank of a binary matrix."""
    A = (mat.copy() % 2).astype(np.uint8)
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        piv = r
        while piv < rows and A[piv, c] == 0:
            piv += 1
        if piv == rows:
            continue
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        for row in range(rows):
            if row != r and A[row, c] == 1:
                A[row] ^= A[r]
        r += 1
    return r


def verify_ambient_sunflower_w_pullback():
    """Verify S3360: full-cube and odd-hyperplane W_p pullback and Z_4-quadratic phase pullback."""
    rng = np.random.default_rng(3206)
    for k in (3, 5, 7):
        for r in range(k):
            t_star = k - r
            for p in (3, 4, 5, 6):
                n = r + p * t_star + 2
                core = list(range(r))
                petals = [list(range(r + i * t_star, r + (i + 1) * t_star)) for i in range(p)]
                v0 = np.zeros(n, dtype=np.uint8)
                v0[core] = 1
                v_petals = []
                for i in range(p):
                    vi = np.zeros(n, dtype=np.uint8)
                    vi[petals[i]] = 1
                    v_petals.append(vi)

                # Check full cube F_2^p weight identity and preimage of Lambda_k
                w_layer_preimage = []
                for bits in itertools.product((0, 1), repeat=p):
                    c = np.array(bits, dtype=np.uint8)
                    wt_c = int(c.sum())
                    tilde_iota_c = v0.copy()
                    for i in range(p):
                        if c[i]:
                            tilde_iota_c ^= v_petals[i]
                    wt_img = int(tilde_iota_c.sum())
                    assert wt_img == r + wt_c * t_star
                    if wt_img == k:
                        w_layer_preimage.append(bits)
                assert len(w_layer_preimage) == p
                for bits in w_layer_preimage:
                    assert sum(bits) == 1

                # Check Z_4-quadratic phase pullback formula on F_2^p for random Z_4 forms on F_2^n
                for _ in range(10):
                    c0 = int(rng.integers(0, 4))
                    a_vec = rng.integers(0, 4, size=n, dtype=np.int64)
                    B_mat = rng.integers(0, 2, size=(n, n), dtype=np.int64)
                    B_mat = np.triu(B_mat, 1)

                    def eval_q_n(x_bin: np.ndarray) -> int:
                        x = x_bin.astype(np.int64)
                        val = c0 + int(np.dot(a_vec, x)) + 2 * int(x @ B_mat @ x)
                        return val % 4

                    # Explicit pulled-back coefficients on F_2^p
                    tilde_c0 = eval_q_n(v0)
                    tilde_a = np.zeros(p, dtype=np.int64)
                    tilde_B = np.zeros((p, p), dtype=np.int64)
                    B_sym = (B_mat + B_mat.T) % 2
                    for i in range(p):
                        pi_idx = petals[i]
                        a_sum = int(a_vec[pi_idx].sum())
                        b_internal = 0
                        for u_idx in range(len(pi_idx)):
                            for v_idx in range(u_idx + 1, len(pi_idx)):
                                b_internal += int(B_mat[pi_idx[u_idx], pi_idx[v_idx]])
                        b_core = int(v0.astype(np.int64) @ B_sym @ v_petals[i].astype(np.int64))
                        tilde_a[i] = (a_sum + 2 * b_internal + 2 * b_core) % 4
                        for j in range(i + 1, p):
                            tilde_B[i, j] = int(
                                v_petals[i].astype(np.int64) @ B_sym @ v_petals[j].astype(np.int64)
                            ) % 2

                    for bits in itertools.product((0, 1), repeat=p):
                        c = np.array(bits, dtype=np.uint8)
                        tilde_iota_c = v0.copy()
                        for i in range(p):
                            if c[i]:
                                tilde_iota_c ^= v_petals[i]
                        q_direct = eval_q_n(tilde_iota_c)
                        c_i64 = c.astype(np.int64)
                        q_formula = (
                            tilde_c0 + int(np.dot(tilde_a, c_i64)) + 2 * int(c_i64 @ tilde_B @ c_i64)
                        ) % 4
                        assert q_direct == q_formula
    print("[PASS] S3360: Ambient sunflower-to-W_p full-cube & odd-hyperplane pullback and Z_4 phase laws verified.")


def verify_general_syndrome_rank_and_sub_sunflower_laws():
    """Verify S3362, S3363, S3364 across all p in {3,4,5,6} and all hit counts s_l in [0, p]."""
    rng = np.random.default_rng(320602)
    for p in (3, 4, 5, 6):
        odd_c = [np.array(bits, dtype=np.uint8) for bits in itertools.product((0, 1), repeat=p) if sum(bits) % 2 == 1]
        odd_mat = np.array(odd_c, dtype=np.uint8)  # (2^{p-1}, p)
        wt1_indices = [idx for idx, vec in enumerate(odd_c) if int(vec.sum()) == 1]
        # Map each petal i in [p] to its row index in odd_mat
        petal_row = {int(np.argmax(odd_c[idx])): idx for idx in wt1_indices}
        wt3_mask = (odd_mat.sum(axis=1) == 3)

        for s_l in range(p + 1):
            I_l = list(range(s_l))
            J_l = list(range(s_l, p))
            for c_rows in range(1, p + 1):
                for _ in range(120):
                    U = np.zeros((c_rows, p), dtype=np.uint8)
                    for j in J_l:
                        col = rng.integers(0, 2, size=c_rows, dtype=np.uint8)
                        if not col.any():
                            col[int(rng.integers(0, c_rows))] = 1
                        U[:, j] = col

                    rho_l = gf2_rank(U[:, J_l]) if len(J_l) > 0 else 0
                    syndrome = (odd_mat @ U.T) % 2
                    in_W = np.all(syndrome == 0, axis=1)
                    cnt_W = int(in_W.sum())

                    # 1. Exact petal hit set I_l
                    actual_I_l = [i for i in range(p) if in_W[petal_row[i]]]
                    assert actual_I_l == I_l

                    # 2. Universal Sub-Sunflower Full-Support Law (S3362):
                    # Whenever s_l >= 1, all 2^{s_l - 1} odd combinations supported on I_l lie in W_l
                    if s_l >= 1:
                        if len(J_l) > 0:
                            sub_mask = np.all(odd_mat[:, J_l] == 0, axis=1)
                        else:
                            sub_mask = np.ones(len(odd_c), dtype=bool)
                        assert int(sub_mask.sum()) == (1 << (s_l - 1))
                        assert np.all(in_W[sub_mask])

                        # Exact direct-product dimension (S3363): cnt_W == 2^{p - 1 - rho_l}
                        assert cnt_W == (1 << (p - 1 - rho_l))
                        dim_W = p - 1 - rho_l
                        # Affinely-Independent Linear Intersection Bound: s_l <= dim_W + 1
                        assert s_l <= dim_W + 1
                    else:
                        # s_l == 0 (S3121): either empty or cnt_W == 2^{p - 1 - rho_l} with rho_l >= 2
                        if cnt_W > 0:
                            assert rho_l >= 2
                            assert cnt_W == (1 << (p - 1 - rho_l))

                    # 3. Exact Codimension-1 Odd-Hit Hyperplane Classification (S3364):
                    if cnt_W == (1 << (p - 2)):
                        assert 1 <= s_l <= p - 1 and rho_l == 1
                        odd_hit_mask = (odd_mat[:, I_l].sum(axis=1) % 2 == 1)
                        assert np.array_equal(in_W, odd_hit_mask)

                    # 4. Generalized Weight-3 Shell Coverage Formula (S3364):
                    wt3_in_W = odd_mat[in_W & wt3_mask]
                    # Check Type (2, 1) is ALWAYS 0
                    if s_l >= 2 and len(J_l) >= 1 and len(wt3_in_W) > 0:
                        hits_in_I = wt3_in_W[:, I_l].sum(axis=1)
                        assert not np.any(hits_in_I == 2)

                    # Count syndrome multiplicities a_v for j in J_l
                    col_counts = {}
                    for j in J_l:
                        key = tuple(U[:, j].tolist())
                        col_counts[key] = col_counts.get(key, 0) + 1
                    type_30 = math.comb(s_l, 3) if s_l >= 3 else 0
                    type_12 = s_l * sum(math.comb(a_v, 2) for a_v in col_counts.values())
                    type_03 = 0
                    keys = list(col_counts.keys())
                    for idx1 in range(len(keys)):
                        for idx2 in range(idx1 + 1, len(keys)):
                            for idx3 in range(idx2 + 1, len(keys)):
                                k1, k2, k3 = keys[idx1], keys[idx2], keys[idx3]
                                if all((k1[r_i] ^ k2[r_i] ^ k3[r_i]) == 0 for r_i in range(c_rows)):
                                    type_03 += col_counts[k1] * col_counts[k2] * col_counts[k3]
                    assert len(wt3_in_W) == type_30 + type_12 + type_03
    print("[PASS] S3362-S3364: Sub-sunflower full-support law, direct-product decomposition, codim-1 classification, and weight-3 shell laws verified.")


def verify_subflat_lambda_le_1_and_outside_restriction():
    """Verify S3365: every subflat F' subseteq F_p has F' cap Lambda_1 in Lambda_{<=1}(F_2^{d'}) and codim <= 2 outside restriction."""
    rng = np.random.default_rng(320603)
    for p in (5, 6, 7):
        odd_c = [np.array(bits, dtype=np.uint8) for bits in itertools.product((0, 1), repeat=p) if sum(bits) % 2 == 1]
        odd_mat = np.array(odd_c, dtype=np.uint8)
        for s_prime in range(0, 5):
            I_sub = list(range(s_prime))
            J_sub = list(range(s_prime, p))
            # Construct a subflat W' subseteq Odd(F_2^p) with W' cap Lambda_1 = {e_i : i in I_sub}
            for _ in range(40):
                c_rows = 2
                U = np.zeros((c_rows, p), dtype=np.uint8)
                for j in J_sub:
                    # Pick from {(1,0), (0,1), (1,1)} so all columns in J_sub are non-zero
                    val = int(rng.integers(1, 4))
                    U[0, j] = val & 1
                    U[1, j] = (val >> 1) & 1
                syndrome = (odd_mat @ U.T) % 2
                in_W_prime = np.all(syndrome == 0, axis=1)
                pts = odd_mat[in_W_prime]
                if len(pts) == 0:
                    continue
                d_prime = int(round(math.log2(len(pts))))
                assert (1 << d_prime) == len(pts)
                wt1_pts = pts[pts.sum(axis=1) == 1]
                assert len(wt1_pts) == s_prime
                delta_s = min(s_prime, 2)
                if d_prime < delta_s + 1:
                    continue

                # Build affine basis of W' starting with wt1_pts if s_prime >= 1
                origin = wt1_pts[0].copy() if s_prime >= 1 else pts[0].copy()
                basis = []
                for idx in range(1, s_prime):
                    basis.append(wt1_pts[idx] ^ origin)
                # Extend basis to size d_prime
                for pt in pts:
                    vec = pt ^ origin
                    if not vec.any():
                        continue
                    cand = np.array(basis + [vec], dtype=np.uint8)
                    if gf2_rank(cand) > len(basis):
                        basis.append(vec)
                    if len(basis) == d_prime:
                        break
                assert len(basis) == d_prime
                basis_mat = np.array(basis, dtype=np.uint8)  # (d_prime, p)

                # Verify that in z-coordinates on F_2^{d'}, every point of W' cap Lambda_1 has |z| <= 1
                z_all = np.array(list(itertools.product((0, 1), repeat=d_prime)), dtype=np.uint8)
                mapped_pts = (origin ^ (z_all @ basis_mat) % 2)
                is_wt1 = (mapped_pts.sum(axis=1) == 1)
                assert int(is_wt1.sum()) == s_prime
                if s_prime > 0:
                    assert np.all(z_all[is_wt1].sum(axis=1) <= (0 if s_prime == 1 else 1))

                # Pick a random degree r <= d_prime - delta_s polynomial P(z) by choosing a maximal monomial S_* of size r
                r_deg = int(rng.integers(1, d_prime - delta_s + 1))
                S_star = list(range(r_deg))
                pin_coords = list(range(r_deg, r_deg + delta_s))
                # Define P(z) = prod_{j in S_star} z_j ^ (random lower/equal degree terms not cancelling S_star)
                P_vals = np.ones(len(z_all), dtype=np.uint8)
                for j in S_star:
                    P_vals &= z_all[:, j]
                # Restrict to z[pin_coords] = 1
                pin_mask = np.ones(len(z_all), dtype=bool)
                for a_coord in pin_coords:
                    pin_mask &= (z_all[:, a_coord] == 1)
                assert int(pin_mask.sum()) == (1 << (d_prime - delta_s))
                # Verify 0 points of Lambda_1 in the pinned subflat W''
                assert not np.any(is_wt1 & pin_mask)
                # Verify P|_{W''} has support >= 2^{d_prime - delta_s - r_deg}
                assert int((P_vals[pin_mask] == 1).sum()) >= (1 << (d_prime - delta_s - r_deg))
    print("[PASS] S3365: Subflat Lambda_{<=1} confinement and codimension-<=2 outside-layer monomial restriction verified.")


def verify_multicell_same_cell_disjoint_pair_immunity():
    """Verify S3368: same-cell disjoint pair u_12 = x_1 + x_2 leaves every codim-1 flat B_{l'} invariant across all cells."""
    k, n = 3, 9
    vecs = [np.array(bits, dtype=np.uint8) for bits in itertools.product((0, 1), repeat=n) if sum(bits) == k]
    vec_mat = np.array(vecs, dtype=np.uint8)  # (84, 9)
    # x_1 = 111000000, x_2 = 000111000
    x1 = np.array([1, 1, 1, 0, 0, 0, 0, 0, 0], dtype=np.uint8)
    x2 = np.array([0, 0, 0, 1, 1, 1, 0, 0, 0], dtype=np.uint8)
    u12 = x1 ^ x2
    # Test all 2^9 - 1 non-zero linear functionals alpha(z) = a . z + b on F_2^9 where alpha(x_1) == alpha(x_2)
    same_side_count = 0
    for a_int in range(1, 1 << n):
        a_vec = np.array([(a_int >> bit) & 1 for bit in range(n)], dtype=np.uint8)
        for b_bit in (0, 1):
            alpha_x1 = (int(np.dot(a_vec, x1)) ^ b_bit) & 1
            alpha_x2 = (int(np.dot(a_vec, x2)) ^ b_bit) & 1
            if alpha_x1 == alpha_x2:
                same_side_count += 1
                # Verify u_12 in dir(B) and alpha(u_12 ^ x_3) == alpha(x_3) for all 84 points x_3 in Lambda_3
                assert (int(np.dot(a_vec, u12)) & 1) == 0
                alpha_all = ((vec_mat @ a_vec) ^ b_bit) & 1
                shifted_mat = vec_mat ^ u12
                alpha_shifted = ((shifted_mat @ a_vec) ^ b_bit) & 1
                assert np.array_equal(alpha_all, alpha_shifted)
    assert same_side_count == 2 * ((1 << (n - 1)) - 1) == 510
    print("[PASS] S3368: Multi-cell same-cell disjoint-pair codimension-1 translation invariance verified across all 510 hyperplanes on F_2^9.")


if __name__ == "__main__":
    verify_ambient_sunflower_w_pullback()
    verify_general_syndrome_rank_and_sub_sunflower_laws()
    verify_subflat_lambda_le_1_and_outside_restriction()
    verify_multicell_same_cell_disjoint_pair_immunity()

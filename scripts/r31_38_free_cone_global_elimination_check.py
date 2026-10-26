"""
Round 31 Wave 3 — Agent 38 Verification Script:
Lower-Shell Free-Cone Pinning, Odd-k Directional Star Reconstruction,
k=7 Origin-Free Lambda_1 u Lambda_2 u Lambda_3 Pinning,
Downward k-Cube Point-Indicator Degree Law, and Upward Free-Cone Subcube Elimination.

Run via:
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_38_free_cone_global_elimination_check.py
"""

import itertools
import numpy as np


def random_z4_quadratic(rng, m):
    c0 = int(rng.integers(0, 4))
    a = rng.integers(0, 4, size=m)
    B = rng.integers(0, 2, size=(m, m))
    B = np.triu(B, 1)
    return c0, a, B


def eval_z4_quad(c0, a, B, X):
    # X has shape (N, m) with entries in {0, 1}
    lin = X @ a
    quad = 2 * np.sum((X @ B) * X, axis=1)
    return (c0 + lin + quad) % 4


def all_vertices(m):
    # Returns (2^m, m) uint8 array
    idx = np.arange(1 << m, dtype=np.uint32)[:, None]
    bits = ((idx >> np.arange(m, dtype=np.uint32)) & 1).astype(np.int64)
    return bits


def check_directional_star_reconstruction():
    rng = np.random.default_rng(2026102238)
    for k in (3, 5, 7):
        m = k + 1  # S = {0, ..., k-1}, i_* = k
        X = all_vertices(m)
        idx_1S = (1 << k) - 1
        idx_1S_istar = (1 << (k + 1)) - 1
        idx_er = [1 << r for r in range(k)]
        idx_er_istar = [(1 << r) | (1 << k) for r in range(k)]

        for _ in range(1000):
            c0, a, B = random_z4_quadratic(rng, m)
            q_vals = eval_z4_quad(c0, a, B, X)
            lhs = q_vals[idx_1S] % 4
            diff_sum = sum((q_vals[idx_er_istar[r]] - q_vals[idx_er[r]]) for r in range(k))
            rhs = (q_vals[idx_1S_istar] - k * diff_sum) % 4
            assert lhs == rhs, f"Mismatch at k={k}: lhs={lhs}, rhs={rhs}"
    print("[PASS] Universal odd-k directional derivative reconstruction verified for k=3, 5, 7 (3000 forms).")


def check_k7_origin_free_lambda123():
    rng = np.random.default_rng(2026102239)
    k = 7
    X = all_vertices(k)
    weights = np.sum(X, axis=1)
    idx_top = (1 << k) - 1
    idx_w1 = [1 << r for r in range(k)]
    idx_w2 = [(1 << r) | (1 << s) for r in range(k) for s in range(r + 1, k)]

    # Pick any S_3 subset of size 3, say {0, 1, 2}, and test all 35 subsets S_3
    s3_subsets = list(itertools.combinations(range(k), 3))
    for _ in range(500):
        c0, a, B = random_z4_quadratic(rng, k)
        q_vals = eval_z4_quad(c0, a, B, X)
        for S3 in s3_subsets:
            idx_S3 = sum(1 << r for r in S3)
            S3_set = set(S3)
            term1 = -2 * sum(q_vals[1 << r] for r in S3)
            term2 = -sum(q_vals[1 << r] for r in range(k) if r not in S3_set)
            term3 = 2 * sum(q_vals[(1 << r) | (1 << s)] for r, s in itertools.combinations(S3, 2))
            term4 = sum(
                q_vals[(1 << r) | (1 << s)]
                for r, s in itertools.combinations(range(k), 2)
                if not (r in S3_set and s in S3_set)
            )
            lhs = (q_vals[idx_top] + q_vals[idx_S3]) % 4
            rhs = (term1 + term2 + term3 + term4) % 4
            assert lhs == rhs, f"k=7 origin-free S3 identity failed for S3={S3}"

    # Also test all Z4-quadratic forms on F_2^7 that are constant on Lambda_1 u Lambda_2:
    # They have a_r = alpha in {0, 2} for all r, and 2*b_rs = -alpha = alpha (mod 4) for all r<s.
    for q0 in range(4):
        for alpha in (0, 2):
            c0 = (q0 - alpha) % 4
            a = np.full(k, alpha, dtype=np.int64)
            B = np.triu(np.full((k, k), alpha // 2, dtype=np.int64), 1)
            q_vals = eval_z4_quad(c0, a, B, X)
            assert np.all(q_vals[weights == 1] == q0)
            assert np.all(q_vals[weights == 2] == q0)
            # At w=3 and w=7 and w=0, value is (q0 + alpha) % 4
            assert q_vals[0] == (q0 + alpha) % 4
            assert np.all(q_vals[weights == 3] == (q0 + alpha) % 4)
            assert q_vals[idx_top] == (q0 + alpha) % 4
    print("[PASS] k=7 origin-free Lambda_1 u Lambda_2 u Lambda_3 reconstruction & constant forms verified.")


def check_3term_directional_and_k7_pinning():
    rng = np.random.default_rng(2026102240)
    mu4 = np.array([1.0 + 0.0j, 0.0 + 1.0j, -1.0 + 0.0j, 0.0 - 1.0j])

    # Test 3-term vanishing propagation from directional star D(S, i_*) for k=3, 5, 7
    # including cases where g(0) != 0!
    for k in (3, 5, 7):
        m = k + 1
        X = all_vertices(m)
        idx_1S = (1 << k) - 1
        idx_1S_istar = (1 << (k + 1)) - 1
        star_indices = [1 << r for r in range(k)] + [(1 << r) | (1 << k) for r in range(k)] + [idx_1S_istar]

        # Test both Case 1 (c_1 + c_2 + c_3 = 0 with |Z|=1) and Case 2 (c_2 = -c_1, c_3 = -(1-i)c_1 with |Z|=2)
        # including forms where q(y) = 2 * 1_{|y| == 0, 3 (mod 4)} on S so g(0) != 0 when we only pin Lambda_1 u Lambda_2
        for _ in range(500):
            # Construct random l(y) = l0 ^ sum_{r=0}^k lr * y_r
            l0 = int(rng.integers(0, 2))
            l_vec = rng.integers(0, 2, size=m)
            # Make l(y) vanish or vary on star_indices, and construct q12, q13 satisfying Case 2 on star_indices
            # Any q12, q13 that satisfy q12 = 1 + 2*l (mod 4) and q13 = l (mod 4) on star_indices:
            # Let delta_12, delta_13 be random Z4-quadratic forms that vanish on star_indices!
            # Wait: a Z4-quadratic form vanishing on star_indices must vanish at 1_S by our theorem!
            c0, a, B = random_z4_quadratic(rng, m)
            q_vals = eval_z4_quad(c0, a, B, X)
            if all(q_vals[idx] == 0 for idx in star_indices):
                assert q_vals[idx_1S] == 0

            # Explicitly construct a form vanishing on star_indices with q(0) = 2 != 0!
            # Take q(y) = 2 * (1 + sum_{r=0}^{k-1} y_r + sum_{0<=r<s<k} y_r y_s + y_k * (1 + sum_{r=0}^{k-1} y_r)) mod 4
            # Wait: let's check if any Z4-quadratic form can vanish on star_indices while q(0) = 2!
            # On star_indices:
            # q(e_r) = c0 + a_r = 0 => a_r = -c0 (for r in S)
            # q(e_r + e_k) = c0 + a_r + a_k + 2 b_{rk} = a_k + 2 b_{rk} = 0 => a_k in {0, 2}, 2 b_{rk} = a_k
            # q(1_S + e_k) = q(1_S) + a_k + 2 sum_{r in S} b_{rk} = q(1_S) + (1 + k) a_k = q(1_S) = 0!
            c0_star = 2
            a_star = np.array([2] * k + [2], dtype=np.int64)
            B_star = np.zeros((m, m), dtype=np.int64)
            for r in range(k):
                B_star[r, k] = 1
            # For r < s < k, set B_star[r, s] so that q(1_S) = 0
            # q(1_S) = 2 + 2*k + 2*sum_{r<s<k} B_star[r,s] = 2*(k+1) + 2*sum B_star[r,s] = 0 mod 4 when sum B_star = 0
            q_star = eval_z4_quad(c0_star, a_star, B_star, X)
            assert q_star[0] == 2  # Non-zero at origin!
            assert all(q_star[idx] == 0 for idx in star_indices)
            assert q_star[idx_1S] == 0  # Forced to vanish at 1_S even though q_star(0) = 2 != 0!

            # Now plug q_star into a Case-2 3-term phase sum g(y) = tau_1(y) - tau_2(y) - (1-i)*tau_3(y)
            q1 = eval_z4_quad(*random_z4_quadratic(rng, m), X)
            l_vals = (l0 + (X @ l_vec)) % 2
            q2 = (q1 + 1 + 2 * l_vals + q_star) % 4
            q3 = (q1 + l_vals + q_star) % 4
            g_vals = mu4[q1] - mu4[q2] - (1.0 - 1.0j) * mu4[q3]
            assert np.all(np.abs(g_vals[star_indices]) < 1e-12)
            assert np.abs(g_vals[0]) > 0.5  # g(0) != 0!
            assert np.abs(g_vals[idx_1S]) < 1e-12  # Yet g(1_S) == 0 is still forced!

    print("[PASS] 3-term directional star vanishing propagation verified for k=3, 5, 7 (even when g(0) != 0).")


def check_downward_kcube_and_upward_subcube_rm():
    rng = np.random.default_rng(2026102241)
    for k in (3, 5, 7):
        X = all_vertices(k)
        idx_top = (1 << k) - 1
        # Test random degree <= 2 polynomials on F_2^k with P(1_k) = 1
        for _ in range(500):
            c0 = int(rng.integers(0, 2))
            a = rng.integers(0, 2, size=k)
            B = np.triu(rng.integers(0, 2, size=(k, k)), 1)
            P = (c0 + (X @ a) + np.sum((X @ B) * X, axis=1)) % 2
            if P[idx_top] == 0:
                c0 ^= 1
                P ^= 1
            assert P[idx_top] == 1
            lower_ones = int(np.sum(P[:idx_top]))
            assert lower_ones >= (1 << (k - 2)) - 1, f"Failed RM lower bound at k={k}: {lower_ones}"
    print("[PASS] Downward k-cube degree-<=2 RM lower bound (>= 2^(k-2) - 1 lower-weight ones) verified for k=3, 5, 7.")


def check_puncture_inequalities_and_lucas_degree():
    rng = np.random.default_rng(2026102242)
    from math import comb

    # Verify odd-k directional star puncture bound on s0-cubes for k=3, 5 (s0=8) and k=7 (s0=9)
    for k, s0 in ((3, 8), (5, 8), (7, 9)):
        X = all_vertices(s0)
        weights = np.sum(X, axis=1)
        for _ in range(200):
            # Random degree-<=2 polynomial P on F_2^{s0} (representing non-vanishing indicator of g_T^H)
            c0 = int(rng.integers(0, 2))
            a = rng.integers(0, 2, size=s0)
            B = np.triu(rng.integers(0, 2, size=(s0, s0)), 1)
            P = (c0 + (X @ a) + np.sum((X @ B) * X, axis=1)) % 2

            # Any active k-cone point x = 1_S has P(1_S) = 1 AND all unpunctured outside-layer points have P(y) = 0.
            # So every y in Lambda_w (w != k) with P(y) = 1 MUST be externally punctured (W_w^ext >= sum_{w} P(y)).
            W1 = int(np.sum(P[weights == 1]))
            W2 = int(np.sum(P[weights == 2]))
            W3 = int(np.sum(P[weights == 3]))
            Wk1 = int(np.sum(P[weights == k + 1]))
            act_k = int(np.sum(P[weights == k]))

            rhs_star = (
                W1 * comb(s0 - 1, k - 1)
                + (2.0 / (k - 1)) * W2 * comb(s0 - 2, k - 2)
                + ((k + 1.0) / (s0 - k)) * Wk1
            )
            assert act_k <= rhs_star + 1e-9, f"Star bound failed at k={k}: {act_k} > {rhs_star}"

            if k == 5:
                rhs_k5 = W1 * comb(s0 - 1, 4) + W2 * comb(s0 - 2, 3)
                assert act_k <= rhs_k5
            if k == 7:
                rhs_k7 = W1 * comb(s0 - 1, 6) + W2 * comb(s0 - 2, 5) + (1.0 / 35.0) * W3 * comb(s0 - 3, 4)
                assert act_k <= rhs_k7 + 1e-9

    # Verify Lucas degree of 1_{|y|=k} on F_2^r for k=3,5,7 and r=k..10
    for k in (3, 5, 7):
        for r in range(k, 11):
            X = all_vertices(r)
            f = (np.sum(X, axis=1) == k).astype(np.int64)
            # Fast Mobius transform over F_2^r to get ANF coefficients
            anf = f.copy()
            for bit in range(r):
                step = 1 << bit
                for i in range(0, 1 << r, 2 * step):
                    anf[i + step : i + 2 * step] ^= anf[i : i + step]
            weights = np.sum(X, axis=1)
            deg_actual = int(np.max(weights[anf == 1]))
            deg_lucas = max(w for w in range(k, r + 1) if (comb(w, k) % 2) == 1)
            assert deg_actual == deg_lucas
            assert deg_actual >= max(k, (1 << (r.bit_length() - 1)) - 1, r - k)

    # Verify hull compression of Lambda_k^cone(A_T) on F_2^{s0} (s0 >= k+1):
    # aff(Lambda_k(F_2^{s0})) = {y in F_2^{s0} : |y| == k (mod 2)} of dimension s0 - 1,
    # and all pairs e_i + e_j lie in dir(aff(Lambda_k(F_2^{s0}))).
    for k, s0 in ((3, 6), (5, 7), (7, 8)):
        X = all_vertices(s0)
        Lk = X[np.sum(X, axis=1) == k]
        x0 = Lk[0]
        diffs = (Lk[1:] ^ x0).astype(np.int64)
        # GF(2) rank of diffs
        M = diffs.copy()
        rank = 0
        for col in range(s0):
            piv = np.where(M[rank:, col] == 1)[0]
            if len(piv) > 0:
                p = rank + piv[0]
                M[[rank, p]] = M[[p, rank]]
                for row in range(len(M)):
                    if row != rank and M[row, col] == 1:
                        M[row] ^= M[rank]
                rank += 1
        assert rank == s0 - 1, f"Expected rank {s0 - 1}, got {rank}"

    print("[PASS] Universal odd-k star & k=7 puncture inequalities, Lucas degree law, and free-cone hull swap compression verified.")


if __name__ == "__main__":
    print("Max array shape: (1024, 10) int64 (< 80 KiB)")
    check_directional_star_reconstruction()
    check_k7_origin_free_lambda123()
    check_3term_directional_and_k7_pinning()
    check_downward_kcube_and_upward_subcube_rm()
    check_puncture_inequalities_and_lucas_degree()

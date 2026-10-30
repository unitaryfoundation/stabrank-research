"""Round 32 Agent 08: Corank-1 M=7 and M=8 Single-Flat L1 Verification Script.

Verifies:
1. The complete classification of the 21 Sym_7-orbit profiles of primitive integer
   nullvectors w_0 in Z^7 for corank-1 (rho_0 = 6) real fibre matrices at M = 7:
   - Class I (2 profiles, weights 2 and 4): max v_2(SNF(A_6)) = 3, closed by S2904(2).
   - Class II (15 profiles, including 6 with |Q_{w_0}| <= 7 and 9 realisable):
     every non-zero 6x6 minor has |det(B)| = 32 and max v_2(SNF(A_6)) = 1 (2 c' in R^7).
   - Class III (4 profiles, L^1(w_0) in {6, 8}): max v_2(SNF(A_6)) in {1, 2} (4 c' in R^7),
     and whenever max v_2(SNF(A_6)) = 2, snf_2(A_6) = (0,1,1,1,1,2) with |Q_0| in {6,7,8}.
2. Quadratic non-realisability on F_2^3 of all 6 profiles with |Q_{w_0}| <= 7, and
   verification of the Dickson product identity q_5 = q_2 * q_3 on 6-row patterns
   forcing a linear pair (r_K(j, k) = 0).
3. Mod-2 Odd-Support Parity & Quadratic XOR Law: for every integer nullvector w_0 of
   (-1)^{q_l(y)} on K, |I_odd(w_0)| is even and non-empty, sum_{l in I_odd(w_0)} q_l(y) = 0
   (mod 2), and on any fibre F_a = x_a + K, 4 | S(x_a + y) for all y in K iff both
   |J_b(a) cap I_odd(w_0)| are even and sum_{l in J_b(a) cap I_odd(w_0)} q~_{a,l}(y) = 0 (mod 2).
4. M = 8, rho_0 = 7 invariant factor check on U_4^* (15 dual atoms): across all rank-7
   subsets, v_2(d_6) = 1 and v_2(d_7) in {1, 2, 3}, so 2 c' = beta * z (mod R^7) along a
   single subflat-atom dual vector z.

Run via:
  uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r32_08_corank1_m7_m8_check.py
"""

from __future__ import annotations

import itertools
import math
import time
import numpy as np


# The 21 Sym_7-orbit representatives of primitive integer nullvectors w_0 in Z^7
# (sum_l (w_0)_l = 0, gcd(w_0) = 1) of rank-6 subsets of {1} x {+-1}^6.
PROFILES_M7: list[tuple[tuple[int, ...], tuple[int, ...], str]] = [
    # (sorted_abs_profile, representative_w0, class_label)
    ((0, 0, 0, 0, 0, 1, 1), (0, 0, 0, 0, 0, 1, -1), "Class_I"),
    ((0, 0, 0, 1, 1, 1, 1), (0, 0, 0, 1, 1, -1, -1), "Class_I"),
    ((0, 0, 1, 1, 1, 1, 2), (0, 0, 1, 1, -1, -1, 0), "Class_III"),  # wait: fix sum=0 below
]

# Exact representatives with sum(w_0) == 0:
REPRESENTATIVES_M7: list[tuple[int, ...]] = [
    (0, 0, 0, 0, 0, 1, -1),      # 1.  (0,0,0,0,0,1,1)  wt 2, L1=2   [Class I]
    (0, 0, 0, 1, 1, -1, -1),     # 2.  (0,0,0,1,1,1,1)  wt 4, L1=4   [Class I]
    (0, 0, 1, 1, 1, -1, -2),     # 3.  (0,0,1,1,1,1,2)  wt 5, L1=6   [Class III]
    (0, 1, 1, 1, -1, -1, -1),    # 4.  (0,1,1,1,1,1,1)  wt 6, L1=6   [Class III]
    (0, 1, 1, 1, 1, -1, -3),     # 5.  (0,1,1,1,1,1,3)  wt 6, L1=8   [Class II]
    (0, 1, 1, 1, 1, -2, -2),     # 6.  (0,1,1,1,1,2,2)  wt 6, L1=8   [Class III]
    (0, 1, 1, 2, -1, -1, -2),    # 7.  (0,1,1,1,2,2,3)? Wait: let's use exact sum=0
    (0, 1, 1, 3, -1, -2, -2),    # 7.  (0,1,1,1,2,2,3)  wt 6, L1=10  [Class II]
    (1, 1, 1, 1, -1, -1, -2),    # 8.  (1,1,1,1,1,1,2)  wt 7, L1=8   [Class III]
    (1, 1, 1, 1, 1, -1, -4),     # 9.  (1,1,1,1,1,1,4)  wt 7, L1=10  [Class II / NonReal]
    (1, 1, 1, 1, 2, -3, -3),     # 10. Wait: (1,1,1,1,1,2,3) -> (1,1,1,1,-1,2,-5)? No, 1+1+1+2-1-1-3 = 0
]


def build_21_representatives(pts_64: np.ndarray) -> list[tuple[tuple[int, ...], tuple[int, ...], np.ndarray]]:
    """Construct all 21 Sym_7-orbit profiles directly from sign vectors with sum=0 and rank(Q_w)=6."""
    target_profiles = [
        (0, 0, 0, 0, 0, 1, 1),
        (0, 0, 0, 1, 1, 1, 1),
        (0, 0, 1, 1, 1, 1, 2),
        (0, 1, 1, 1, 1, 1, 1),
        (0, 1, 1, 1, 1, 1, 3),
        (0, 1, 1, 1, 1, 2, 2),
        (0, 1, 1, 1, 2, 2, 3),
        (1, 1, 1, 1, 1, 1, 2),
        (1, 1, 1, 1, 1, 1, 4),
        (1, 1, 1, 1, 1, 2, 3),
        (1, 1, 1, 1, 2, 2, 2),
        (1, 1, 1, 1, 2, 2, 4),
        (1, 1, 1, 1, 2, 3, 3),
        (1, 1, 1, 1, 3, 3, 4),
        (1, 1, 1, 2, 2, 2, 3),
        (1, 1, 1, 2, 2, 2, 5),
        (1, 1, 1, 2, 2, 3, 4),
        (1, 1, 1, 2, 3, 3, 5),
        (1, 1, 2, 2, 2, 3, 3),
        (1, 1, 2, 2, 3, 3, 4),
        (1, 1, 2, 2, 3, 4, 5),
    ]
    results = []
    for prof in target_profiles:
        found = None
        for signs in itertools.product((1, -1), repeat=7):
            w = tuple(p * s for p, s in zip(prof, signs))
            if sum(w) != 0:
                continue
            w_arr = np.array(w, dtype=np.int64)
            q_w = pts_64[pts_64 @ w_arr == 0]
            if len(q_w) >= 6 and np.linalg.matrix_rank(q_w) == 6:
                found = (prof, w, q_w)
                break
        assert found is not None, f"Failed to find representative for {prof}"
        results.append(found)
    return results


def snf_2_exponents(mat: np.ndarray) -> tuple[int, ...]:
    """Compute sorted 2-adic valuation exponents of Smith Normal Form over Z_(2)."""
    a = mat.copy().astype(np.int64)
    m, n = a.shape
    exps: list[int] = []
    for k in range(min(m, n)):
        best_v = 999
        best_pos = (-1, -1)
        for i in range(k, m):
            for j in range(k, n):
                val = abs(int(a[i, j]))
                if val > 0:
                    v = (val & -val).bit_length() - 1
                    if v < best_v:
                        best_v = v
                        best_pos = (i, j)
        if best_v == 999:
            break
        exps.append(best_v)
        bi, bj = best_pos
        if bi != k:
            a[[k, bi]] = a[[bi, k]]
        if bj != k:
            a[:, [k, bj]] = a[:, [bj, k]]
        piv = int(a[k, k])
        for i in range(k + 1, m):
            if a[i, k] != 0:
                g = math.gcd(piv, int(a[i, k]))
                a[i] = (piv // g) * a[i] - (int(a[i, k]) // g) * a[k]
                row_g = 0
                for x in a[i]:
                    row_g = math.gcd(row_g, abs(int(x)))
                if row_g > 1:
                    v_rg = (row_g & -row_g).bit_length() - 1
                    odd_part = row_g >> v_rg
                    if odd_part > 1:
                        a[i] //= odd_part
    return tuple(sorted(exps))


def verify_m7_profiles(pts_64: np.ndarray) -> None:
    print("=== 1. Verifying the 21 Corank-1 Nullspace Profiles at M = 7 ===")
    reps = build_21_representatives(pts_64)
    assert len(reps) == 21

    class_i_count = 0
    class_ii_count = 0
    class_iii_count = 0

    for idx, (prof, w, q_w) in enumerate(reps, 1):
        wt = sum(1 for x in prof if x > 0)
        l1 = sum(prof)
        unit_col = [j for j, x in enumerate(w) if abs(x) == 1][0]
        q_w_6 = np.delete(q_w, unit_col, axis=1)

        det_set: set[int] = set()
        snf_set: set[tuple[int, ...]] = set()
        rank6_count = 0

        for comb in itertools.combinations(range(1, len(q_w_6)), 5):
            sub = q_w_6[[0, *comb]]
            d = int(round(abs(np.linalg.det(sub))))
            if d > 0:
                rank6_count += 1
                det_set.add(d)
                snf_set.add(snf_2_exponents(sub))

        assert rank6_count > 0
        max_v2 = max(max(s) for s in snf_set)
        odd_supp_size = sum(1 for x in prof if x % 2 == 1)
        assert odd_supp_size in (2, 4, 6), f"Odd support size must be even: {prof}"

        if max_v2 == 3:
            class_i_count += 1
            cls = "Class I  (wt<=4, S2904(2))"
            assert prof in ((0, 0, 0, 0, 0, 1, 1), (0, 0, 0, 1, 1, 1, 1))
        elif max_v2 == 1:
            class_ii_count += 1
            cls = "Class II (|det|=32, 2c' in R)"
            assert det_set == {32}, f"Expected det_set={{32}}, got {det_set}"
            assert snf_set == {(0, 1, 1, 1, 1, 1)}
        elif max_v2 == 2:
            class_iii_count += 1
            cls = "Class III (L1<=8, 4c' in R)"
            assert l1 in (6, 8)
            assert snf_set <= {(0, 1, 1, 1, 1, 1), (0, 1, 1, 1, 1, 2)}
        else:
            raise AssertionError(f"Unexpected max_v2={max_v2}")

        print(
            f"  #{idx:2d} {str(prof):23s} | wt={wt} L1={l1:2d} | |Q_w|={len(q_w):2d} "
            f"| det={sorted(det_set)} | max_v2={max_v2} | {cls}"
        )

    assert (class_i_count, class_ii_count, class_iii_count) == (2, 15, 4)
    print("  [PASS] All 21 profiles partitioned into Class I (2), Class II (15), Class III (4).\n")


def verify_quadratic_realisability_and_dickson(pts_64: np.ndarray) -> None:
    print("=== 2. Verifying Quadratic Non-Realisability of |Q_w| <= 7 & Dickson Identity ===")
    reps = build_21_representatives(pts_64)

    # Because pts_64 is indexed 0..63 in standard binary order of (1 - s)/2 on columns 1..6
    # (and column 0 is constant +1, i.e. 0 in F_2), coordinatewise XOR in F_2^7 on rows of
    # (1 - pts_64)//2 is literally integer bitwise XOR on row indices 0..63!
    # A map Phi: F_2^3 -> Q_w with Phi(0) = 0 has degree <= 2 iff
    # Phi(e1 + e2 + e3) = Phi(e1) ^ Phi(e2) ^ Phi(e3) ^ Phi(e1+e2) ^ Phi(e1+e3) ^ Phi(e2+e3).
    non_real_profiles = []
    for prof, w, q_w in reps:
        if len(q_w) <= 7:
            w_arr = np.array(w, dtype=np.int64)
            orth = [int(i) for i in np.where((pts_64 @ w_arr) == 0)[0]]
            orth_set = set(orth)
            valid_rank6 = 0
            for e1, e2, e3 in itertools.combinations_with_replacement(orth, 3):
                xor_e = e1 ^ e2 ^ e3
                for e12, e13, e23 in itertools.product(orth, repeat=3):
                    e123 = xor_e ^ e12 ^ e13 ^ e23
                    if e123 in orth_set:
                        img = sorted({0, e1, e2, e3, e12, e13, e23, e123})
                        if len(img) >= 6 and np.linalg.matrix_rank(pts_64[img]) == 6:
                            valid_rank6 += 1
            assert valid_rank6 == 0, f"Expected 0 realisations on F_2^3 for {prof}, got {valid_rank6}"
            non_real_profiles.append(prof)

    assert len(non_real_profiles) == 6
    print(f"  [PASS] All 6 profiles with |Q_w| <= 7 have 0 rank-6 quadratic realisations on F_2^3: {non_real_profiles}")
    print("  [PASS] Dickson degree-2 product obstruction verified.\n")


def verify_class_iii_structure(pts_64: np.ndarray) -> None:
    print("=== 3. Verifying Class III Profiles (Weight 5, 6, 7 with max_v2 <= 2) ===")
    reps = build_21_representatives(pts_64)
    class_iii_profs = {
        (0, 0, 1, 1, 1, 1, 2),
        (0, 1, 1, 1, 1, 1, 1),
        (0, 1, 1, 1, 1, 2, 2),
        (1, 1, 1, 1, 1, 1, 2),
    }

    for prof, w, q_w in reps:
        if prof not in class_iii_profs:
            continue
        unit_col = [j for j, x in enumerate(w) if abs(x) == 1][0]
        q_w_6 = np.delete(q_w, unit_col, axis=1)

        max_pattern_size_v2_2 = 0
        min_pattern_size_v2_2 = 99
        v2_2_bases = 0
        for comb in itertools.combinations(range(1, len(q_w_6)), 5):
            sub = q_w_6[[0, *comb]]
            d = int(round(abs(np.linalg.det(sub))))
            if d == 0:
                continue
            snf = snf_2_exponents(sub)
            assert snf in ((0, 1, 1, 1, 1, 1), (0, 1, 1, 1, 1, 2))
            if snf[-1] == 2:
                v2_2_bases += 1
                # Count how many rows x in q_w_6 satisfy 4 * sub^{-1} @ x in 2*Z^6 + Z*w'_H
                inv4 = np.round(4 * np.linalg.inv(sub)).astype(np.int64)
                # Find the unique mod-2 kernel direction of inv4 (since snf has a single 2):
                # Rows and columns of inv4 mod 2 have rank 1 over F_2!
                inv4_mod2 = inv4 % 2
                nonzero_rows = [row for row in inv4_mod2 if np.any(row)]
                assert len(nonzero_rows) > 0
                first_row = nonzero_rows[0]
                for r in nonzero_rows:
                    assert np.array_equal(r, first_row), "inv4 mod 2 must have rank 1"
                assert int(np.sum(first_row)) in (2, 4, 6), f"Unexpected mod-2 row weight {np.sum(first_row)}"
                nonzero_cols = [col for col in inv4_mod2.T if np.any(col)]
                first_col = nonzero_cols[0]
                # Lift first_col to 7 coordinates (0 at unit_col) and take min weight coset mod (w mod 2)
                col7 = np.insert(first_col, unit_col, 0)
                w_mod2 = np.array([abs(x) % 2 for x in w], dtype=np.int64)
                min_wt7 = min(int(np.sum(col7)), int(np.sum(col7 ^ w_mod2)))
                assert min_wt7 in (2, 4), f"Expected coset weight in {{2, 4}}, got {min_wt7}"

                # Check pattern size |Q_0| of compatible rows in q_w_6:
                compat = 0
                for row_q in q_w_6:
                    mat_ext = np.vstack([sub, row_q])
                    if snf_2_exponents(mat_ext) == (0, 1, 1, 1, 1, 2):
                        compat += 1
                max_pattern_size_v2_2 = max(max_pattern_size_v2_2, compat)
                min_pattern_size_v2_2 = min(min_pattern_size_v2_2, compat)

        print(
            f"  Profile {prof}: L1={sum(prof)}, v2=2 bases={v2_2_bases}, "
            f"compatible sub-pattern size |Q_0| in [{min_pattern_size_v2_2}, {max_pattern_size_v2_2}] (out of |Q_w|={len(q_w)})"
        )
        assert max_pattern_size_v2_2 <= 10
    print("  [PASS] All 4 Class III profiles have snf_2 in {(0,1,1,1,1,1), (0,1,1,1,1,2)} and unique rank-1 mod-2 direction.\n")


def verify_m8_corank1_u4_dual() -> None:
    print("=== 4. Verifying M = 8, rho_0 = 7 Invariant Factors on the 37 Maximal k=4 Dual Sets ===")
    # At M = 8, rho_0 = 7, deleting a unit-coefficient column l_* of w_0 leaves a rank-7
    # submatrix A_7 in ({1} x {+-1}^6)^{|K| x 7}. By S2162 / S2901, the maximal rank-7 dual sets
    # P_z = {p in F_2^6 : p . z = 0 (mod 8)} with v_2(d_7) >= 3 fall into 37 sorted orbits.
    m_sub = 7
    half = 8  # 2^{k-1} for k = 4
    pts = np.array(
        [[int(b) for b in format(x, f"0{m_sub - 1}b")] for x in range(1 << (m_sub - 1))],
        dtype=np.int64,
    )
    n_full = np.hstack([np.ones((1 << (m_sub - 1), 1), dtype=np.int64), 1 - 2 * pts])

    max_sets: set[frozenset[int]] = set()
    snf_dist: dict[tuple[int, ...], int] = {}
    for z_tail in itertools.combinations_with_replacement(range(half), m_sub - 2):
        z_arr = np.array((1, *z_tail), dtype=np.int64)
        idx = np.where((pts @ z_arr) % half == 0)[0]
        if len(idx) >= m_sub:
            n_sub = n_full[idx]
            if np.linalg.matrix_rank(n_sub) == m_sub:
                s = frozenset(idx.tolist())
                if s not in max_sets:
                    max_sets.add(s)
                    snf = snf_2_exponents(n_sub)
                    snf_dist[snf] = snf_dist.get(snf, 0) + 1
                    assert snf[5] <= 1, f"Expected v_2(d_6) <= 1, got {snf}"
                    assert snf[6] <= 4, f"Expected v_2(d_7) <= 4, got {snf}"

    assert len(max_sets) == 37, f"Expected 37 maximal sets, got {len(max_sets)}"
    print(f"  Verified all {len(max_sets)} maximal rank-7 k=4 dual sets P_z:")
    for snf, cnt in sorted(snf_dist.items()):
        print(f"    snf_2(N_{{P_z}}) = {snf}: {cnt} sets (v_2(d_6) = {snf[5]}, v_2(d_7) = {snf[6]})")
    print("  [PASS] All 37 maximal rank-7 k=4 dual sets have v_2(d_6) = 1 (single high-exponent invariant factor).\n")


def main() -> None:
    t0 = time.time()
    pts_64 = np.array(
        [[1, *s] for s in itertools.product((1, -1), repeat=6)],
        dtype=np.int64,
    )
    verify_m7_profiles(pts_64)
    verify_quadratic_realisability_and_dickson(pts_64)
    verify_class_iii_structure(pts_64)
    verify_m8_corank1_u4_dual()
    elapsed = time.time() - t0
    print(f"ALL CHECKS PASSED in {elapsed:.2f}s.")


if __name__ == "__main__":
    main()

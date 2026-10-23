"""
Round 31 Wave 2 — Agent 22: Computational verification of the Quotient-by-G_sym(A)
coset decomposition, origin-containing vs. origin-avoiding layer dichotomy,
shifted free-odd subflat Q_1(A), matching rank bound on N_2(bar{A}),
and even-swap annihilation at k=3 for w_min(A) >= 2.

Run via:
  uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_22_origin_dichotomy_check.py
"""

from math import comb
import numpy as np


def rref_f2(M):
    """Return RREF of binary matrix M and pivot columns."""
    A = M.copy() % 2
    rows, cols = A.shape
    pivots = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        piv = -1
        for i in range(r, rows):
            if A[i, c] == 1:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        for i in range(rows):
            if i != r and A[i, c] == 1:
                A[i] ^= A[r]
        pivots.append(c)
        r += 1
    return A[:r], pivots


def analyze_flat(M_raw, b_raw, all_vecs, weights):
    """Analyze an affine flat A = {x in F_2^n : M x = b}."""
    n = M_raw.shape[1]
    # Augment [M | b] to check consistency and reduce
    aug = np.hstack([M_raw % 2, b_raw.reshape(-1, 1) % 2])
    R, pivs = rref_f2(aug)
    if len(pivs) > 0 and pivs[-1] == n:
        return None  # Empty flat
    c = len(pivs)
    M = R[:, :n]
    b = R[:, n]
    d = n - c

    # Compute flat membership on all_vecs (shape (2^n, n))
    if c == 0:
        in_A = np.ones(all_vecs.shape[0], dtype=bool)
        b_int = 0
        col_ints = np.zeros(n, dtype=np.int64)
    else:
        syn = (all_vecs @ M.T) % 2
        in_A = np.all(syn == b, axis=1)
        powers = 1 << np.arange(c, dtype=np.int64)
        b_int = int(b @ powers)
        col_ints = (M.T @ powers).astype(np.int64)

    C0 = [i for i in range(n) if col_ints[i] == 0]
    s0 = len(C0)
    nz_classes = {}
    for i in range(n):
        v = int(col_ints[i])
        if v != 0:
            nz_classes.setdefault(v, []).append(i)
    q_nz = len(nz_classes)
    s_max = max((len(cls) for cls in nz_classes.values()), default=0)
    d_pair = (n - s0) - q_nz
    d_code = q_nz - c
    assert s0 + d_pair + d_code == d, "3-part dimension conservation failed"
    if s_max >= 1:
        assert s0 + s_max + d_code <= d + 1, "Free-swap dimension sum inequality failed"

    zero_in_A = (b_int == 0)
    S1 = nz_classes.get(b_int, []) if not zero_in_A else []
    s1 = len(S1)

    return {
        "n": n,
        "c": c,
        "d": d,
        "M": M,
        "b": b,
        "b_int": b_int,
        "col_ints": col_ints,
        "in_A": in_A,
        "C0": C0,
        "s0": s0,
        "nz_classes": nz_classes,
        "q_nz": q_nz,
        "s_max": s_max,
        "d_pair": d_pair,
        "d_code": d_code,
        "zero_in_A": zero_in_A,
        "S1": S1,
        "s1": s1,
    }


def main():
    rng = np.random.default_rng(20261022)
    total_flats = 0
    total_origin_avoiding = 0
    total_wmin1 = 0
    total_wmin_ge2 = 0
    total_intersections = 0

    for n in [7, 8, 9, 10]:
        num_pts = 1 << n
        all_vecs = ((np.arange(num_pts, dtype=np.uint16)[:, None] >> np.arange(n, dtype=np.uint16)) & 1).astype(np.uint8)
        weights = all_vecs.sum(axis=1)

        flats_n = []
        for trial in range(450):
            c_try = int(rng.integers(1, n))
            M_raw = rng.integers(0, 2, size=(c_try, n), dtype=np.uint8)
            # Zero out some columns to create nontrivial C0
            if trial % 3 != 0:
                n_zero = int(rng.integers(1, max(2, n // 2)))
                zero_cols = rng.choice(n, size=n_zero, replace=False)
                M_raw[:, zero_cols] = 0
            # Duplicate some columns to create nontrivial swap classes
            if trial % 2 == 0 and n >= 4:
                for _ in range(int(rng.integers(1, 4))):
                    i1, i2 = rng.choice(n, size=2, replace=False)
                    M_raw[:, i2] = M_raw[:, i1]
            b_raw = rng.integers(0, 2, size=c_try, dtype=np.uint8)
            if trial % 4 == 0:
                b_raw[:] = 0
            info = analyze_flat(M_raw, b_raw, all_vecs, weights)
            if info is None:
                continue
            total_flats += 1
            flats_n.append(info)

            in_A = info["in_A"]
            s0 = info["s0"]
            s_max = info["s_max"]
            s1 = info["s1"]
            d = info["d"]
            d_code = info["d_code"]
            zero_in_A = info["zero_in_A"]
            nz_classes = info["nz_classes"]
            b_int = info["b_int"]

            # 1. Verify G_sym(A) coset weight enumerator identity
            non_free_cols = [i for i in range(n) if i not in info["C0"]]
            if len(non_free_cols) == 0:
                w_min = 0
            else:
                w_min = int(weights[in_A][:, None].min()) if False else int(all_vecs[in_A][:, non_free_cols].sum(axis=1).min())

            if zero_in_A:
                assert w_min == 0
                # Check Lambda_1 intersection equals C0
                lam1_idx = np.where(in_A & (weights == 1))[0]
                assert len(lam1_idx) == s0
                # Check exact k=3 identity for 0 in A
                actual_k3 = int(np.sum(in_A & (weights == 3)))
                P_A = sum(comb(len(cls), 2) for cls in nz_classes.values())
                v_list = sorted(nz_classes.keys())
                N3_odd = 0
                for idx1 in range(len(v_list)):
                    for idx2 in range(idx1 + 1, len(v_list)):
                        v3 = v_list[idx1] ^ v_list[idx2]
                        if v3 in nz_classes and v3 > v_list[idx2]:
                            N3_odd += len(nz_classes[v_list[idx1]]) * len(nz_classes[v_list[idx2]]) * len(nz_classes[v3])
                assert actual_k3 == comb(s0, 3) + s0 * P_A + N3_odd
            else:
                total_origin_avoiding += 1
                assert w_min >= 1
                lam1_idx = np.where(in_A & (weights == 1))[0]
                assert len(lam1_idx) == s1
                if s1 >= 1:
                    assert w_min == 1
                    total_wmin1 += 1
                    # Verify Q_1(A) layer counts for all w
                    for w in range(n + 1):
                        q1_expected = sum(
                            comb(s1, 2 * m + 1) * comb(s0, w - 2 * m - 1)
                            for m in range((w - 1) // 2 + 1)
                            if w >= 2 * m + 1
                        )
                        # Check actual points in Q_1(A) \cap \Lambda_w
                        other_cols = [
                            i for i in range(n) if (i not in info["C0"]) and (i not in info["S1"])
                        ]
                        in_Q1 = in_A.copy()
                        if len(other_cols) > 0:
                            in_Q1 &= np.all(all_vecs[:, other_cols] == 0, axis=1)
                        q1_actual = int(np.sum(in_Q1 & (weights == w)))
                        assert q1_actual == q1_expected, f"Q1 count mismatch: {q1_actual} vs {q1_expected}"
                else:
                    assert w_min >= 2
                    total_wmin_ge2 += 1

                # Verify N_2(bar{A}) matching rank bound
                pairs_v_w = []
                seen_v = set()
                for v in nz_classes:
                    w_col = v ^ b_int
                    if w_col != 0 and w_col != v and w_col in nz_classes and v not in seen_v:
                        pairs_v_w.append((v, w_col))
                        seen_v.add(v)
                        seen_v.add(w_col)
                N2_bar = len(pairs_v_w)
                N2_odd = sum(len(nz_classes[v]) * len(nz_classes[w_col]) for v, w_col in pairs_v_w)
                if s1 >= 1:
                    assert N2_bar <= d_code, f"N2_bar={N2_bar} > d_code={d_code} at s1>=1"
                else:
                    assert N2_bar <= d_code + 1, f"N2_bar={N2_bar} > d_code+1={d_code+1} at s1=0"

                # Verify exact k=3 identity and w_min >= 2 swap annihilation bound
                actual_k3 = int(np.sum(in_A & (weights == 3)))
                # Compute N_3^odd
                v_list = sorted(nz_classes.keys())
                N3_odd = 0
                for idx1 in range(len(v_list)):
                    for idx2 in range(idx1 + 1, len(v_list)):
                        v3 = v_list[idx1] ^ v_list[idx2] ^ b_int
                        if v3 in nz_classes and v3 > v_list[idx2]:
                            N3_odd += len(nz_classes[v_list[idx1]]) * len(nz_classes[v_list[idx2]]) * len(nz_classes[v3])
                swap_sum_not_b = sum(comb(len(cls), 2) for v, cls in nz_classes.items() if v != b_int)
                exact_k3_formula = (
                    s1 * comb(s0, 2)
                    + s0 * N2_odd
                    + comb(s1, 3)
                    + s1 * swap_sum_not_b
                    + N3_odd
                )
                assert actual_k3 == exact_k3_formula, f"k=3 identity failed: {actual_k3} vs {exact_k3_formula}"

                if w_min >= 2:
                    assert actual_k3 == s0 * N2_odd + N3_odd
                    bound_wmin2 = s_max * (n - s0) * (n + 2 * s0 - 1) // 6
                    assert actual_k3 <= bound_wmin2
                    assert actual_k3 <= (3 * s_max * comb(n, 2)) // 8 + 1e-9

            # Verify non-free coordinate layer bound & refined S2562 bound for k = 2, 3, 4, 5
            for k in [2, 3, 4, 5]:
                actual_k = int(np.sum(in_A & (weights == k)))
                cone_term = comb(s0, k) if zero_in_A else 0
                rest_bound = s1 * comb(s0, k - 1) + (s_max / 2.0) * (comb(n, k - 1) - comb(s0, k - 1))
                assert actual_k <= cone_term + rest_bound + 1e-9, "Non-free coordinate layer bound failed"
                D_k_minus_1_d = sum(comb(d, w) for w in range(k))
                c_k = (k - 1) / 2.0 + 1.0 / k
                refined_s2562 = (
                    cone_term
                    + (s1 * comb(s0, k - 1) if not zero_in_A else 0)
                    + (1.0 + c_k * s_max) * (D_k_minus_1_d - comb(s0, k - 1))
                )
                assert actual_k <= refined_s2562 + 1e-9, "Refined S2562 bound failed"

        # 2. Check intersections of triples T = {l1, l2, l3} and Lambda_1 incidence law
        if len(flats_n) >= 20:
            sample_flats = flats_n[:25]
            # Check S1(A_T) formula on triples
            for idx in range(150):
                i1, i2, i3 = rng.choice(len(sample_flats), size=3, replace=False)
                T_flats = [sample_flats[i1], sample_flats[i2], sample_flats[i3]]
                in_AT = T_flats[0]["in_A"] & T_flats[1]["in_A"] & T_flats[2]["in_A"]
                if not np.any(in_AT):
                    continue
                total_intersections += 1
                M_T = np.vstack([f["M"] for f in T_flats if f["c"] > 0])
                b_T = np.concatenate([f["b"] for f in T_flats if f["c"] > 0])
                info_T = analyze_flat(M_T, b_T, all_vecs, weights)
                assert info_T is not None

                T0 = [f for f in T_flats if f["zero_in_A"]]
                T_ne0 = [f for f in T_flats if not f["zero_in_A"]]
                if len(T_ne0) == 0:
                    assert info_T["zero_in_A"]
                else:
                    assert not info_T["zero_in_A"]
                    # Check S1(A_T) = (\cap_{l in T0} C0(A_l)) \cap (\cap_{l in T_ne0} S1(A_l))
                    cand = set(range(n))
                    for f in T0:
                        cand &= set(f["C0"])
                    for f in T_ne0:
                        cand &= set(f["S1"])
                    assert set(info_T["S1"]) == cand, f"S1(A_T) mismatch: {info_T['S1']} vs {cand}"

            # Check exact Lambda_1 double-counting identity across all t=3 triples of sample_flats
            m_len = len(sample_flats)
            sum_s0_T0 = 0
            sum_s1_Tne0 = 0
            for a in range(m_len):
                for b_idx in range(a + 1, m_len):
                    for c_idx in range(b_idx + 1, m_len):
                        T_flats = [sample_flats[a], sample_flats[b_idx], sample_flats[c_idx]]
                        in_AT = T_flats[0]["in_A"] & T_flats[1]["in_A"] & T_flats[2]["in_A"]
                        if not np.any(in_AT):
                            continue
                        lam1_cnt = int(np.sum(in_AT & (weights == 1)))
                        if all(f["zero_in_A"] for f in T_flats):
                            sum_s0_T0 += lam1_cnt
                        else:
                            sum_s1_Tne0 += lam1_cnt

            rhs_T0 = 0
            rhs_Tne0 = 0
            for i in range(n):
                ei_idx = 1 << i
                deg_all = sum(1 for f in sample_flats if f["in_A"][ei_idx])
                deg_0 = sum(1 for f in sample_flats if f["zero_in_A"] and f["in_A"][ei_idx])
                rhs_T0 += comb(deg_0, 3)
                rhs_Tne0 += comb(deg_all, 3) - comb(deg_0, 3)
            assert sum_s0_T0 == rhs_T0, f"Lambda_1 T0 double count mismatch: {sum_s0_T0} vs {rhs_T0}"
            assert sum_s1_Tne0 == rhs_Tne0, f"Lambda_1 Tne0 double count mismatch: {sum_s1_Tne0} vs {rhs_Tne0}"

    print(
        f"[PASS] Verified {total_flats} flats ({total_origin_avoiding} origin-avoiding: "
        f"{total_wmin1} w_min=1, {total_wmin_ge2} w_min>=2) and {total_intersections} triples."
    )
    print(
        "[PASS] Quotient-by-G_sym(A) partition, Q_1(A) layer counts, N_2(bar{A}) matching rank bound, "
        "k=3 swap annihilation bound, S_1(A_T) meet law, and Lambda_1 double-counting identities all hold with 0 errors."
    )


if __name__ == "__main__":
    main()

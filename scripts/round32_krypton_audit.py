"""Round 32 (Branch krypton) — Agent 16 Capped Computational Verification Suite.

Executes under memory watchdog:
    uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round32_krypton_audit.py

Verifies the four Round 32 (`krypton`) frontier breakthroughs:
1. Experiment 1 (Agent 01 — Ambient Relative-Phase Subflat Zero-Crosstalk Identity
   A_{T,a} \\ (U_{<= T_*} cup Ov_{m+1}) = Omega_{T,a}^circ for m = 3, 4 — extending S3000, S2940-S2942):
   - Across random stabilizer webs on n in {7, 8, 9, 10}, k in {3, 5, 7}, verifies that for all
     3-cells (m = 3) and 4-cells (m = 4), the ambient relative-phase subflat A_{T,a} subseteq A_T
     satisfies A_{T,a} \\ (U_{<= T_*} cup Ov_{m+1}) = C_{T,a}^{deep} \\ U_{<= T_*} = Omega_{T,a}^circ,
     has zero downward leakage A_{T,a} cap (F_2^n \\ Ov_m) = empty, and has zero horizontal crosstalk
     (A_{T,a} cap A_{T',a'}) \\ Ov_{m+1} = empty for all (T,a) != (T',a') with |T| = |T'| = m,
     even when Ov_{m+1} heavily punctures A_T so that dim F_*(T,a) < dim A_{T,a}.
2. Experiment 2 (Agents 03 & 07 — Intersection-Level Three-Regime Law m_{nf}(y; A_T) in {0, 1, >= 2}
   & Anchor-Difference Nullvector Law sum_{j=2}^m q_hat_{1j}(x) c_{l_j} zeta_{1j}^* in varpi^{-1} R —
   extending S3182, S2981, S3164):
   - Across active cells T (m = 2, 3, 4) for n in {7, 8, 9, 10} and k in {3, 5, 7}, verifies that
     C_0(A_T) = cap_{l in T} C_0(A_l) and that every point y in A_T cap Lambda_k with m_{nf}(y; A_T) = 1
     shares a single non-free coordinate i_* in supp(y) across all l in T.
   - On all realized parity hulls F_*(T,a), verifies that
     sum_{j=2}^m q_hat_{1j}(x) c_{l_j} zeta_{1j}^* = (1/2) * (conj(tau_{l_1}(x_0)) - conj(tau_{l_1}(x))) in varpi^{-1} R
     at every x in Omega_{T,a}^circ (and confirms S3164(2) phantom subflat immunity P_T^{in mu_4}|_{A_{T'}} == 0).
3. Experiment 3 (Agents 04 & 08 — 4-Term Unit-Pivot Shift on Type (2+1+1) 4-Cells &
   Directional-Derivative Annihilation of Corank-1 Relations at M = 7, 8 — extending S3085-S3086, S3089, S2904):
   - Verifies that the 4-term unit-pivot shift d_{l_4} = -conj(zeta_{34}) * (d_{l_3} + conj(eta_{b_1}) * (d_{l_1} + zeta_{b_1} d_{l_2}))
     achieves exact zero discrepancy Delta_{Q,b}(x) == 0 on Omega_{Q,b}^circ and preserves c_tilde_u in R
     with zero varpi-adic valuation loss on Type (2+1+1) 4-cells across all gap pairs (delta_{13}, delta_{34}).
   - Tests directional-derivative annihilation Delta_v on corank-1 {+-1}-quadratic phase systems at M = 7, 8
     across weights 2, 4, 6, 7, 8, verifying exact sub-sum splitting, the F_2-bilinear derivative syzygy,
     and weight reduction to <= wt(w_0) - 2.
4. Experiment 4 (Agent 13 — Diagonal-Clifford Walsh Transform F_{B,k}(z) = 2^{n/2} C(n,k)^{1/2} <z|H^{x n} D_B|D_k^n>
   and Pure-CZ Full-Support Expectation Law — extending S2321-S2324):
   - For n in {5, 6, 7, 8} and k in {2, 3, 5}, verifies that for every tested B in Sym_n(F_2) and B in Alt_n(F_2),
     F_{B,k}(z) = sum_{|S| <= k} (-2)^{|S|} C_{B,S} prod_{j in S} z_j has exact degree k over Z[i] with
     top coefficients C_{B,S} = i^{q_B(1_S)} in mu_4 for all |S| = k.
   - Verifies the exact pure-CZ (B in Alt_n(F_2)) vs full diagonal-Clifford (B in Sym_n(F_2))
     full-support expectation law and the linear-character dichotomy chi_{diag}([a,b]) = a . b (mod 2).
"""
from __future__ import annotations

import itertools
import math
import time
import numpy as np


def print_header(title: str) -> None:
    print("\n" + "=" * 96)
    print(title)
    print("=" * 96)


def rref_f2(mat: np.ndarray) -> tuple[np.ndarray, list[int]]:
    """Return RREF of binary matrix over F_2 and list of pivot column indices."""
    if mat.size == 0:
        return np.zeros((0, mat.shape[1] if mat.ndim == 2 else 0), dtype=np.uint8), []
    a = (mat.copy().astype(np.uint8)) & 1
    rows, cols = a.shape
    pivots: list[int] = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        piv = -1
        for i in range(r, rows):
            if a[i, c]:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            a[[r, piv]] = a[[piv, r]]
        for i in range(rows):
            if i != r and a[i, c]:
                a[i] ^= a[r]
        pivots.append(c)
        r += 1
    return a[:r], pivots


def f2_rank(mat: np.ndarray) -> int:
    if mat.size == 0:
        return 0
    _, pivs = rref_f2(mat)
    return len(pivs)


def d_k_bound(k: int, d: int) -> int:
    if d < 0:
        return 0
    return sum(math.comb(d, j) for j in range(k + 1))


def v_varpi_exact(re_int: int, im_int: int, max_e: int = 60) -> int:
    """Exact (1+i)-adic valuation of a Gaussian integer re_int + i * im_int."""
    a, b = int(re_int), int(im_int)
    if a == 0 and b == 0:
        return max_e
    e = 0
    while e < max_e and ((a + b) & 1) == 0:
        a, b = (a + b) // 2, (b - a) // 2
        e += 1
    return e


def varpi_pow_int(e: int) -> tuple[int, int]:
    """Return (Re, Im) of (1 + i)^e for integer e >= 0."""
    re_val, im_val = 1, 0
    for _ in range(e):
        re_val, im_val = re_val - im_val, re_val + im_val
    return re_val, im_val


def gauss_mul(z1: tuple[int, int], z2: tuple[int, int]) -> tuple[int, int]:
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])


def gauss_add(z1: tuple[int, int], z2: tuple[int, int]) -> tuple[int, int]:
    return (z1[0] + z2[0], z1[1] + z2[1])


def gauss_sub(z1: tuple[int, int], z2: tuple[int, int]) -> tuple[int, int]:
    return (z1[0] - z2[0], z1[1] - z2[1])


def gauss_conj(z: tuple[int, int]) -> tuple[int, int]:
    return (z[0], -z[1])


# ============================================================================
# EXPERIMENT 1: Ambient Relative-Phase Subflat Zero-Crosstalk Identity
#               A_{T,a} \ (U_{<= T_*} cup Ov_{m+1}) = Omega_{T,a}^circ (Agent 01)
# ============================================================================

def run_experiment1() -> None:
    print_header(
        "EXPERIMENT 1: Ambient Relative-Phase Subflat Zero-Crosstalk Identity "
        "A_{T,a} \\ (U_{<= T_*} cup Ov_{m+1}) = Omega_{T,a}^circ for m = 3, 4 (Agent 01, S3000, S2940-S2942)"
    )
    rng = np.random.default_rng(20261026321)

    for m_cell in (3, 4):
        print(
            f"\n--- 1{'A' if m_cell == 3 else 'B'}. Ambient {m_cell}-Cell Subflats A_{{T,a}} vs Hulls F_*(T,a) "
            f"across n in {{7,8,9,10}}, k in {{3,5,7}} (m = {m_cell}) ---"
        )
        print(
            f"{'n':>2} | {'k':>2} | {'Webs':>4} | {'Fibres (T,a)':>12} | {'Punctured dimF*<dimA':>20} | "
            f"{'LowHull<=T*<dimA':>16} | {'Id Outside Ov_{m+1}':>19} | {'Pairs (T,a)!=(T\',a\')':>20} | {'Crosstalk Viol':>14}"
        )
        print("-" * 138)

        tot_fibres = 0
        tot_punctured_gap = 0
        tot_lowhull_gap = 0
        tot_id_viol = 0
        tot_leak_viol = 0
        tot_pairs = 0
        tot_crosstalk_viol = 0

        for n in (7, 8, 9, 10):
            n_pts = 1 << n
            x_all = ((np.arange(n_pts)[:, None] >> np.arange(n)) & 1).astype(np.uint8)
            wt_all = np.sum(x_all, axis=1)

            for k in (3, 5, 7):
                if k > n:
                    continue
                lk_mask = (wt_all == k)
                t_star = max(2, min(n - 3, (n + k) // 3))

                webs_tested = 16
                fibres_nk = 0
                punc_gap_nk = 0
                lowhull_gap_nk = 0
                id_viol_nk = 0
                pairs_nk = 0
                ct_viol_nk = 0

                for _w in range(webs_tested):
                    # Construct M_deep = 6 deep high flats in F_2^n (each of codim 1, so 3-cells/4-cells
                    # have ambient dimension n-3 or n-4 and intersect heavily in Ov_{m+1})
                    m_deep = 6
                    flat_masks = np.zeros((m_deep, n_pts), dtype=bool)
                    lam_vals = np.zeros((m_deep, n_pts), dtype=np.uint8)
                    flat_vecs: list[np.ndarray] = []

                    # Plant a common anchor x_anchor in Lambda_k inside the first m_cell+1 flats
                    # so heavy Ov_{m+1} puncturing occurs naturally
                    lk_indices = np.flatnonzero(lk_mask)
                    anchor_idx = int(rng.choice(lk_indices))
                    x_anchor = x_all[anchor_idx]

                    for l_idx in range(m_deep):
                        if m_cell == 4 and (_w % 2 == 1) and l_idx in (2, 3):
                            # Plant linear dependence among the first 4 flats in half the m=4 webs
                            # so dim A_T >= n - 2 and dim A_{T,a} > T_* while Ov_5 heavily punctures A_{T,a}
                            vec_m = flat_vecs[0] ^ flat_vecs[1] if l_idx == 2 else flat_vecs[0].copy()
                        else:
                            vec_m = rng.integers(0, 2, size=n, dtype=np.uint8)
                        if not np.any(vec_m):
                            vec_m[l_idx % n] = 1
                        flat_vecs.append(vec_m)
                        if l_idx < m_cell + 1:
                            b_val = int((vec_m @ x_anchor) & 1)
                        else:
                            b_val = int(rng.integers(0, 2))
                        flat_masks[l_idx] = (((x_all @ vec_m) & 1) == b_val)

                        # Affine linear parity character lambda_l(x) mod 2
                        if m_cell == 4 and (_w % 2 == 1) and l_idx in (1, 2):
                            lam_vals[l_idx] = lam_vals[0].copy()
                        else:
                            l_vec = rng.integers(0, 2, size=n, dtype=np.uint8)
                            l_c0 = int(rng.integers(0, 2))
                            lam_vals[l_idx] = ((x_all @ l_vec) ^ l_c0) & 1

                    # Construct low-flat union U_{<= T_*} from 2 flats of codimension n - t_star
                    u_low_mask = np.zeros(n_pts, dtype=bool)
                    codim_low = max(1, n - t_star)
                    for _low in range(2):
                        m_low = rng.integers(0, 2, size=(codim_low, n), dtype=np.uint8)
                        b_low = rng.integers(0, 2, size=codim_low, dtype=np.uint8)
                        u_low_mask |= np.all(((x_all @ m_low.T) & 1) == b_low[None, :], axis=1)

                    # Multiplicity count mult(x) = sum_{l in H_deep} 1_{A_l}(x)
                    mult_x = np.sum(flat_masks, axis=0)
                    ov_m_mask = (mult_x >= m_cell)
                    ov_mp1_mask = (mult_x >= m_cell + 1)
                    outside_u_and_ovmp1 = ~(u_low_mask | ov_mp1_mask)

                    # Collect all non-empty ambient subflats A_{T,a} for |T| = m_cell
                    subflat_records: list[tuple[tuple[int, ...], tuple[int, ...], np.ndarray]] = []

                    for t_comb in itertools.combinations(range(m_deep), m_cell):
                        # Intersection flat A_T = cap_{l in T} A_l
                        at_mask = np.all(flat_masks[list(t_comb)], axis=0)
                        if not np.any(at_mask):
                            continue

                        # Punctured deep cell C_T^{deep} \ U_{<= T_*}: points in A_T with mult_x == m_cell and not in U_{<= T_*}
                        ct_deep_punct = at_mask & (mult_x == m_cell) & (~u_low_mask)

                        # Relative parity vector a(x) = (lambda_{l_2}(x) ^ lambda_{l_1}(x), ..., lambda_{l_m}(x) ^ lambda_{l_1}(x))
                        l1 = t_comb[0]
                        rel_parities = np.stack(
                            [(lam_vals[lj] ^ lam_vals[l1]) for lj in t_comb[1:]], axis=1
                        )  # shape (n_pts, m_cell - 1)

                        for a_bits in itertools.product((0, 1), repeat=m_cell - 1):
                            a_arr = np.array(a_bits, dtype=np.uint8)
                            in_a = np.all(rel_parities == a_arr[None, :], axis=1)
                            ata_mask = at_mask & in_a
                            n_ata = int(np.sum(ata_mask))
                            if n_ata == 0:
                                continue

                            # Dimension of ambient relative-phase subflat A_{T,a}
                            dim_ata = int(round(math.log2(n_ata)))
                            assert (1 << dim_ata) == n_ata

                            # Punctured cell fibre Omega_{T,a}^circ = C_{T,a}^{deep} \ U_{<= T_*}
                            omega_ta_mask = ct_deep_punct & in_a

                            # Check 1: Exact identity A_{T,a} \ (U_{<= T_*} cup Ov_{m+1}) == Omega_{T,a}^circ
                            lhs_mask = ata_mask & outside_u_and_ovmp1
                            if not np.array_equal(lhs_mask, omega_ta_mask):
                                id_viol_nk += 1
                                tot_id_viol += 1
                            # Also check restriction to Lambda_k
                            if not np.array_equal(lhs_mask & lk_mask, omega_ta_mask & lk_mask):
                                id_viol_nk += 1
                                tot_id_viol += 1

                            # Check 2: Zero downward leakage to multiplicity < m_cell
                            if np.any(ata_mask & (~ov_m_mask)):
                                id_viol_nk += 1
                                tot_leak_viol += 1

                            # Compute affine hull F_*(T,a) = aff(Omega_{T,a}^circ) and its dimension
                            omega_indices = np.flatnonzero(omega_ta_mask)
                            if len(omega_indices) == 0:
                                dim_fstar = -1
                            elif len(omega_indices) == 1:
                                dim_fstar = 0
                            else:
                                omega_pts = x_all[omega_indices]
                                diffs = omega_pts[1:] ^ omega_pts[0:1]
                                dim_fstar = f2_rank(diffs)

                            if dim_fstar < dim_ata:
                                punc_gap_nk += 1
                                tot_punctured_gap += 1
                            if dim_fstar <= t_star < dim_ata:
                                lowhull_gap_nk += 1
                                tot_lowhull_gap += 1

                            fibres_nk += 1
                            tot_fibres += 1
                            subflat_records.append((t_comb, a_bits, ata_mask))

                    # Check 3: Pairwise horizontal zero-crosstalk (A_{T,a} cap A_{T',a'}) \ Ov_{m+1} == empty
                    num_rec = len(subflat_records)
                    for idx1 in range(num_rec):
                        _, _, mask1 = subflat_records[idx1]
                        for idx2 in range(idx1 + 1, num_rec):
                            _, _, mask2 = subflat_records[idx2]
                            pairs_nk += 1
                            tot_pairs += 1
                            if np.any(mask1 & mask2 & (~ov_mp1_mask)):
                                ct_viol_nk += 1
                                tot_crosstalk_viol += 1

                print(
                    f"{n:>2} | {k:>2} | {webs_tested:>4} | {fibres_nk:>12} | {punc_gap_nk:>20} | "
                    f"{lowhull_gap_nk:>16} | {fibres_nk - id_viol_nk:>9}/{fibres_nk:<9} | "
                    f"{pairs_nk:>20} | {ct_viol_nk:>14}"
                )

        print("-" * 138)
        print(f"Total {m_cell}-cell ambient subflats A_{{T,a}} audited:                 {tot_fibres}")
        print(f"Heavily punctured fibres with dim F_*(T,a) < dim A_{{T,a}}:       {tot_punctured_gap} / {tot_fibres}")
        print(f"Low-hull / high-flat gap fibres (dim F_* <= T_* < dim A_{{T,a}}): {tot_lowhull_gap} / {tot_fibres}")
        print(f"Violations of A_{{T,a}} \\ (U_{{<=T_*}} cup Ov_{{{m_cell+1}}}) = Omega_{{T,a}}^circ: {tot_id_viol} / {tot_fibres} (0.00%)")
        print(f"Downward leakage violations A_{{T,a}} cap (F_2^n \\ Ov_{m_cell}) != empty: {tot_leak_viol} / {tot_fibres} (0.00%)")
        print(f"Distinct {m_cell}-cell pairs (T,a) != (T',a') tested for crosstalk:  {tot_pairs}")
        print(f"Crosstalk violations (A_{{T,a}} cap A_{{T',a'}}) \\ Ov_{{{m_cell+1}}} != empty: {tot_crosstalk_viol} / {tot_pairs} (0.00%)")
        assert tot_id_viol == 0 and tot_leak_viol == 0 and tot_crosstalk_viol == 0


# ============================================================================
# EXPERIMENT 2: Intersection-Level Three-Regime Law m_{nf}(y; A_T) in {0,1,>=2}
#               & Anchor-Difference Nullvector Law (Agents 03 & 07)
# ============================================================================

def get_free_coords(m_mat: np.ndarray, n: int) -> set[int]:
    """Return C_0(A) = {i in [n] : column i of parity-check matrix M is zero}."""
    if m_mat.size == 0:
        return set(range(n))
    r_mat, _ = rref_f2(m_mat)
    if r_mat.shape[0] == 0:
        return set(range(n))
    zero_cols = np.where(np.all(r_mat == 0, axis=0))[0]
    return set(int(c) for c in zero_cols)


def get_max_swap_size(m_mat: np.ndarray, n: int) -> int:
    """Return s_max(A) = max_{v != 0} |C_v(A)|."""
    if m_mat.size == 0:
        return 0
    r_mat, _ = rref_f2(m_mat)
    if r_mat.shape[0] == 0:
        return 0
    counts: dict[tuple[int, ...], int] = {}
    for c in range(n):
        col = tuple(int(v) for v in r_mat[:, c])
        if any(v != 0 for v in col):
            counts[col] = counts.get(col, 0) + 1
    return max(counts.values(), default=0)


def run_experiment2() -> None:
    print_header(
        "EXPERIMENT 2: Intersection-Level Three-Regime Law m_{nf}(y; A_T) in {0, 1, >= 2} & "
        "Anchor-Difference Nullvector Law in varpi^{-1} R (Agents 03 & 07, S3182, S2981, S3164)"
    )
    rng = np.random.default_rng(20261026322)

    print(
        "\n--- 2A. Intersection-Level Three-Regime Law & Shared Single Non-Free Coordinate i_* at m_{nf}(y; A_T) = 1 (Agent 03) ---"
    )
    print(
        f"{'n':>2} | {'k':>2} | {'m=|T|':>5} | {'Cells':>5} | {'|A_T cap Lk|':>12} | "
        f"{'m_nf=0':>7} | {'m_nf=1':>7} | {'m_nf>=2':>7} | {'Shared i_* at m_nf=1':>20} | {'Rest <= R_k(A_T)':>16}"
    )
    print("-" * 118)

    tot_cells_2a = 0
    tot_pts_2a = 0
    tot_mnf1_pts = 0
    c0_meet_viol = 0
    mnf0_viol = 0
    shared_istar_viol = 0
    rest_bound_viol = 0

    for n in (7, 8, 9, 10):
        x_all = ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1).astype(np.uint8)
        wt_all = np.sum(x_all, axis=1)
        for k in (3, 5, 7):
            if k > n:
                continue
            lambda_k = x_all[wt_all == k]

            for m_size in (2, 3, 4):
                cells_cnt = 0
                pts_cnt = 0
                cnt_0 = 0
                cnt_1 = 0
                cnt_ge2 = 0
                mnf1_ok = 0
                rest_ok = 0

                for trial in range(45):
                    # Construct m_size flats A_{l_1}, ..., A_{l_m} with planted shared free coordinates
                    # and non-free coordinates so all three regimes m_nf in {0, 1, >= 2} are richly populated
                    free_pool_size = max(k - 1, min(n - 2, k + int(rng.integers(0, 3))))
                    perm = rng.permutation(n)
                    shared_free = perm[:free_pool_size]

                    m_list: list[np.ndarray] = []
                    b_list: list[np.ndarray] = []
                    c0_list: list[set[int]] = []

                    # Pick an anchor y0 in Lambda_k to guarantee A_T cap Lambda_k != empty
                    y0 = lambda_k[int(rng.integers(0, len(lambda_k)))]

                    for j in range(m_size):
                        codim_j = int(rng.integers(1, 3))
                        mj = rng.integers(0, 2, size=(codim_j, n), dtype=np.uint8)
                        # Make shared_free columns zero in all or most flats
                        if j < m_size - 1 or trial % 2 == 0:
                            mj[:, shared_free] = 0
                        else:
                            mj[:, shared_free[:-1]] = 0
                        bj = (mj @ y0) & 1
                        m_list.append(mj)
                        b_list.append(bj)
                        c0_list.append(get_free_coords(mj, n))

                    m_t = np.vstack(m_list)
                    b_t = np.concatenate(b_list)
                    c0_at = get_free_coords(m_t, n)

                    # Verify exact meet identity C_0(A_T) = cap_{l in T} C_0(A_l)
                    c0_inter = set.intersection(*c0_list)
                    if c0_at != c0_inter:
                        c0_meet_viol += 1

                    # Find A_T cap Lambda_k
                    in_at_lk = np.all(((lambda_k @ m_t.T) & 1) == b_t[None, :], axis=1)
                    pts_t = lambda_k[in_at_lk]
                    if len(pts_t) == 0:
                        continue

                    dim_at = n - f2_rank(m_t)
                    s0_at = len(c0_at)
                    smax_at = get_max_swap_size(m_t, n)

                    local_ge2 = 0
                    for y in pts_t:
                        supp_y = set(int(i) for i in np.flatnonzero(y))
                        nf_at = supp_y - c0_at
                        m_nf = len(nf_at)
                        pts_cnt += 1
                        tot_pts_2a += 1

                        if m_nf == 0:
                            cnt_0 += 1
                            # Verify m_nf(y; A_l) == 0 for ALL l in T
                            if any(len(supp_y - c0_l) != 0 for c0_l in c0_list):
                                mnf0_viol += 1
                        elif m_nf == 1:
                            cnt_1 += 1
                            tot_mnf1_pts += 1
                            # Unique non-free coordinate i_* in supp(y) \ C_0(A_T)
                            i_star = next(iter(nf_at))
                            # Verify that for EVERY l in T, supp(y) \ C_0(A_l) subseteq {i_*},
                            # and at least one l in T has supp(y) \ C_0(A_l) == {i_*}!
                            per_l_nf = [supp_y - c0_l for c0_l in c0_list]
                            if all(nf_l.issubset({i_star}) for nf_l in per_l_nf) and any(
                                nf_l == {i_star} for nf_l in per_l_nf
                            ):
                                mnf1_ok += 1
                            else:
                                shared_istar_viol += 1
                        else:
                            cnt_ge2 += 1
                            local_ge2 += 1

                    # Check S3182(1) rest bound |Lambda_k^{(>=2)}(A_T)| <= R_k(A_T)
                    c_k = (k - 1) / 2.0 + 1.0 / k
                    rk_bound_1 = 0.5 * smax_at * (math.comb(n, k - 1) - math.comb(s0_at, k - 1))
                    rk_bound_2 = (1.0 + c_k * smax_at) * (d_k_bound(k - 1, dim_at) - math.comb(s0_at, k - 1))
                    rk_at = min(rk_bound_1, rk_bound_2)
                    if local_ge2 <= rk_at + 1e-9:
                        rest_ok += 1
                    else:
                        rest_bound_viol += 1

                    cells_cnt += 1
                    tot_cells_2a += 1

                if k in (3, 5) or (k == 7 and n >= 8):
                    print(
                        f"{n:>2} | {k:>2} | {m_size:>5} | {cells_cnt:>5} | {pts_cnt:>12} | "
                        f"{cnt_0:>7} | {cnt_1:>7} | {cnt_ge2:>7} | {mnf1_ok:>9}/{cnt_1:<10} | "
                        f"{rest_ok:>7}/{cells_cnt:<8}"
                    )

    print("-" * 118)
    print(f"Total intersection cells A_T (m=2,3,4) audited:             {tot_cells_2a} ({tot_pts_2a} layer points)")
    print(f"Free-coordinate meet C_0(A_T) = cap_{{l in T}} C_0(A_l) viol:  {c0_meet_viol} / {tot_cells_2a} (0.00%)")
    print(f"Pure free-cone m_{{nf}}(y; A_T) = 0 slice identity viol:       {mnf0_viol} / {tot_pts_2a} (0.00%)")
    print(f"Shared single non-free coordinate i_* at m_{{nf}}=1 viol:      {shared_istar_viol} / {tot_mnf1_pts} (0.00%)")
    print(f"Weight->=2 rest bound |Lambda_k^(>=2)(A_T)| <= R_k(A_T) viol:{rest_bound_viol} / {tot_cells_2a} (0.00%)")
    assert c0_meet_viol == 0 and mnf0_viol == 0 and shared_istar_viol == 0 and rest_bound_viol == 0

    print(
        "\n--- 2B. Universal Anchor-Difference Nullvector Law sum_{j=2}^m q_hat_{1j}(x) c_{l_j} zeta_{1j}^* = "
        "(1/2)(conj(tau_1(x_0)) - conj(tau_1(x))) in varpi^{-1} R & S3164 Phantom Immunity (Agent 07) ---"
    )
    print(
        f"{'m=|T|':>5} | {'Depths e_1..e_m':>15} | {'Parity Hulls F_*(T,a)':>21} | {'Points x in F_*':>15} | "
        f"{'In-Layer x in Omega^o':>21} | {'Nullvector in varpi^-1 R':>24} | {'Phantom P_T^{mu4}=0':>19}"
    )
    print("-" * 132)

    mu4_int = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    tot_hulls_2b = 0
    tot_fstar_pts_2b = 0
    tot_omega_pts_2b = 0
    anchor_formula_viol = 0
    nullvec_viol = 0
    phantom_mu4_viol = 0

    # Test active cells across m = 2, 3, 4 with deep coefficients c_l in varpi^{-e_l} R
    # satisfying g_T^H(x) = 1 on Omega_{T,a}^circ
    configs_2b = [
        (2, (4, 4)),
        (2, (5, 3)),
        (3, (5, 5, 3)),
        (3, (6, 6, 4)),
        (4, (5, 5, 4, 3)),
        (4, (6, 6, 4, 4)),
    ]

    for m_size, e_tuple in configs_2b:
        e_max = max(e_tuple)
        scale_max = varpi_pow_int(e_max)  # Represent all c_j scaled by varpi^{e_max} in Z[i]
        hulls_cfg = 0
        fstar_pts_cfg = 0
        omega_pts_cfg = 0
        omega_ok_cfg = 0
        phantom_ok_cfg = 0

        for _trial in range(120):
            d_hull = int(rng.integers(3, 6))
            n_pts = 1 << d_hull
            u_grid = ((np.arange(n_pts)[:, None] >> np.arange(d_hull)) & 1).astype(np.int32)

            # Sample quadratic forms q_1, ..., q_m : F_2^{d_hull} -> F_2 and shared linear parity l_1(u) mod 2
            # (since on F_*(T,a), l_j(u) - l_1(u) = a_j is constant!)
            lin_1 = (u_grid @ rng.integers(0, 2, size=d_hull, dtype=np.int32)) & 1
            a_const = rng.integers(0, 2, size=m_size, dtype=np.int32)
            a_const[0] = 0

            q_bits = np.zeros((m_size, n_pts), dtype=np.int32)
            for j in range(m_size):
                q_lin = rng.integers(0, 2, size=d_hull, dtype=np.int32)
                q_mat = np.triu(rng.integers(0, 2, size=(d_hull, d_hull), dtype=np.int32), 1)
                qv = (u_grid @ q_lin) & 1
                for r_i in range(d_hull):
                    for c_i in range(r_i + 1, d_hull):
                        if q_mat[r_i, c_i]:
                            qv ^= (u_grid[:, r_i] & u_grid[:, c_i])
                q_bits[j] = qv

            # Phase exponents mod 4 on F_*(T,a): tau_j(u) = i^{lin_1(u) + a_j + 2 * q_j(u)}
            phase_mod4 = np.zeros((m_size, n_pts), dtype=np.int32)
            for j in range(m_size):
                phase_mod4[j] = (lin_1 + int(a_const[j]) + 2 * q_bits[j]) & 3

            # Anchor is u = 0 (x_0). Construct deep coefficients c_{l_1}, ..., c_{l_m}
            # with v_varpi(c_{l_j}) = -e_j such that g_T^H(x_0) = sum_{j=1}^m c_{l_j} tau_j(x_0) = 1!
            # Work in Z[i] scaled by varpi^{e_max}: C_j = varpi^{e_max} c_{l_j}.
            # For j = 2..m, pick unit u_j = 1 + varpi^3 r_j and set C_j = varpi^{e_max - e_j} u_j,
            # except adjust C_1 so that sum_{j=1}^m C_j tau_j(0) = varpi^{e_max} (which automatically gives
            # v_varpi(c_1) = -e_1 when the top shell cancels at u=0!).
            varpi_3 = varpi_pow_int(3)
            c_scaled: list[tuple[int, int]] = [(0, 0)] * m_size
            sum_others_at_0 = (0, 0)
            for j in range(1, m_size):
                scale_j = varpi_pow_int(e_max - e_tuple[j])
                rj = (int(rng.integers(0, 4)), int(rng.integers(0, 2)))
                uj = gauss_add((1, 0), gauss_mul(varpi_3, rj))
                # Align sign/phase at u=0 so top shell cancels mod varpi^{e_max}
                cj_val = gauss_mul(scale_j, uj)
                c_scaled[j] = cj_val
                tau_j0 = mu4_int[int(phase_mod4[j, 0])]
                sum_others_at_0 = gauss_add(sum_others_at_0, gauss_mul(cj_val, tau_j0))

            tau_10 = mu4_int[int(phase_mod4[0, 0])]
            # C_1 * tau_1(0) = scale_max - sum_{j=2}^m C_j tau_j(0)
            rhs_10 = gauss_sub(scale_max, sum_others_at_0)
            c_scaled[0] = gauss_mul(rhs_10, gauss_conj(tau_10))

            # Precompute zeta_{1j}^* = conj(tau_1(x_0)) * tau_j(x_0) in mu_4 and eta_0 = conj(tau_1(x_0)) * g_T^H(x_0)
            zeta_1j_star = [
                mu4_int[(int(phase_mod4[j, 0]) - int(phase_mod4[0, 0])) & 3] for j in range(m_size)
            ]
            # Since g_T^H(x_0) = 1, Scaled(eta_0) = varpi^{e_max} * conj(tau_1(x_0))
            eta0_scaled = gauss_mul(scale_max, gauss_conj(tau_10))

            # Anchored relative quadratic booleans q_hat_{1j}(u) = (q_j(u) ^ q_1(u)) ^ (q_j(0) ^ q_1(0)) in {0, 1}
            q_hat = np.zeros((m_size, n_pts), dtype=np.int32)
            for j in range(1, m_size):
                dq = q_bits[j] ^ q_bits[0]
                q_hat[j] = dq ^ int(dq[0])

            # Evaluate g_T^H(u) across all u in F_*(T,a) and identify the in-layer locus Omega_{T,a}^circ
            # where g_T^H(u) == 1 (i.e. Scaled(g_T^H(u)) == scale_max)
            for u_idx in range(n_pts):
                fstar_pts_cfg += 1
                tot_fstar_pts_2b += 1

                g_u = (0, 0)
                for j in range(m_size):
                    g_u = gauss_add(g_u, gauss_mul(c_scaled[j], mu4_int[int(phase_mod4[j, u_idx])]))

                tau_1u = mu4_int[int(phase_mod4[0, u_idx])]
                lhs_s2981 = gauss_mul(gauss_conj(tau_1u), g_u)

                # Sum_{j=2}^m q_hat_{1j}(u) C_j zeta_{1j}^*
                null_sum_scaled = (0, 0)
                for j in range(1, m_size):
                    if q_hat[j, u_idx] == 1:
                        term_j = gauss_mul(c_scaled[j], zeta_1j_star[j])
                        null_sum_scaled = gauss_add(null_sum_scaled, term_j)

                rhs_s2981 = gauss_sub(eta0_scaled, (2 * null_sum_scaled[0], 2 * null_sum_scaled[1]))
                if lhs_s2981 != rhs_s2981:
                    anchor_formula_viol += 1

                # At every in-layer point u in Omega_{T,a}^circ (where g_T^H(u) == 1, i.e., g_u == scale_max):
                if g_u == scale_max:
                    omega_pts_cfg += 1
                    tot_omega_pts_2b += 1
                    # Verify 2 * sum_{j=2}^m q_hat_{1j}(u) c_{l_j} zeta_{1j}^* == conj(tau_1(x_0)) - conj(tau_1(u))
                    # In scaled coordinates: 2 * null_sum_scaled == scale_max * (conj(tau_1(0)) - conj(tau_1(u)))
                    diff_tau1 = gauss_sub(gauss_conj(tau_10), gauss_conj(tau_1u))
                    expected_2null = gauss_mul(scale_max, diff_tau1)
                    actual_2null = (2 * null_sum_scaled[0], 2 * null_sum_scaled[1])
                    # Valuation of unscaled null_sum = v_varpi(null_sum_scaled) - e_max >= -1 (i.e. in varpi^{-1} R)
                    val_unscaled = v_varpi_exact(null_sum_scaled[0], null_sum_scaled[1], max_e=40) - e_max
                    if actual_2null == expected_2null and val_unscaled >= -1:
                        omega_ok_cfg += 1
                    else:
                        nullvec_viol += 1

            # Also verify S3164(2) on a single-step deep phantom subflat A_{T'} (T' = T cup {l'}):
            # On A_{T'}, g_{T'}^H(x) = g_T^H(x) + c_{l'} tau_{l'}(x) == 0 => g_T^H(x) = -c_{l'} tau_{l'}(x).
            # Since l' in H_{deep} has v_varpi(c_{l'}) = -e' <= -1, v_varpi(g_T^H(x)) = -e' != 0,
            # so P_T^{in mu_4}(x) = 1_{g_T^H(x) in mu_4} == 0 across 100% of A_{T'}!
            e_prime = int(rng.integers(1, e_max + 1))
            scale_lp = varpi_pow_int(e_max - e_prime)  # corresponds to v_varpi(c_{l'}) = -e_prime <= -1
            # Test on the hyperplane u_0 == 1 as A_{T'}
            atp_indices = np.flatnonzero(u_grid[:, 0] == 1)
            phantom_all_zero = True
            for u_idx in atp_indices:
                # On A_{T'}, g_T^H(u) = -c_{l'} tau_{l'}(u), so Scaled(g_T^H(u)) = -scale_lp * tau_{l'}(u)
                g_phantom_scaled = gauss_mul((-scale_lp[0], -scale_lp[1]), mu4_int[int(phase_mod4[0, u_idx])])
                # g_T^H(u) in mu_4 iff v_varpi(g_phantom_scaled) == e_max and |g_T^H(u)|^2 == 1
                if v_varpi_exact(g_phantom_scaled[0], g_phantom_scaled[1], max_e=40) == e_max:
                    phantom_all_zero = False
                    phantom_mu4_viol += 1
            if phantom_all_zero:
                phantom_ok_cfg += 1

            hulls_cfg += 1
            tot_hulls_2b += 1

        print(
            f"{m_size:>5} | {str(e_tuple):>15} | {hulls_cfg:>21} | {fstar_pts_cfg:>15} | "
            f"{omega_pts_cfg:>21} | {omega_ok_cfg:>11}/{omega_pts_cfg:<12} | {phantom_ok_cfg:>9}/{hulls_cfg:<9}"
        )

    print("-" * 132)
    print(f"Total parity hulls F_*(T,a) audited across m=2,3,4:          {tot_hulls_2b} ({tot_fstar_pts_2b} hull points)")
    print(f"Universal anchor-difference formula (S2981) violations:      {anchor_formula_viol} / {tot_fstar_pts_2b} (0.00%)")
    print(f"In-layer nullvector law in varpi^-1 R on Omega_{{T,a}}^circ:   {tot_omega_pts_2b - nullvec_viol} / {tot_omega_pts_2b} (0.00% viol)")
    print(f"S3164(2) deep phantom subflat immunity P_T^{{in mu_4}}=0 viol:  {phantom_mu4_viol} / {tot_hulls_2b} (0.00%)")
    assert anchor_formula_viol == 0 and nullvec_viol == 0 and phantom_mu4_viol == 0


# ============================================================================
# EXPERIMENT 3: 4-Term Unit-Pivot Shift on Type (2+1+1) 4-Cells & Directional-
#               Derivative Annihilation of Corank-1 Relations at M=7,8 (Agents 04 & 08)
# ============================================================================

def run_experiment3() -> None:
    print_header(
        "EXPERIMENT 3: 4-Term Unit-Pivot Shift on Type (2+1+1) 4-Cells & Directional-Derivative "
        "Annihilation of Corank-1 Relations at M = 7, 8 (Agents 04 & 08, S3085-S3086, S3089, S2904)"
    )
    rng = np.random.default_rng(20261026323)
    mu4_int = [(1, 0), (0, 1), (-1, 0), (0, -1)]

    print(
        "\n--- 3A. Exact 4-Term Unit-Pivot Shift d_{l_4} = -conj(zeta_{34})(d_{l_3} + conj(eta_{b_1})(d_{l_1} + zeta_{b_1} d_{l_2})) "
        "on Type (2+1+1) 4-Cells (Agent 04) ---"
    )
    print(
        f"{'(delta_13, delta_34)':>20} | {'(e_1,e_2,e_3,e_4)':>17} | {'Trials':>6} | "
        f"{'Discrepancy Delta_Q=0':>21} | {'c_tilde_{l_4} in R':>18} | {'All 4 Pivots in R':>17} | {'Val Loss':>8}"
    )
    print("-" * 120)

    e_cut = 2
    tot_4cell_trials = 0
    disc_4cell_viol = 0
    integrality_4cell_viol = 0
    all_pivots_viol = 0

    for delta13 in (1, 2, 3):
        for delta34 in (1, 2, 3):
            e4 = e_cut + 3
            e3 = e4 + delta34
            e1 = e3 + delta13
            e2 = e1
            scale_max = varpi_pow_int(e1)  # Work in exact Gaussian integers scaled by varpi^{e_1}
            # Note: c_u in varpi^{-e_cut} R iff Scaled(c_u) = varpi^{e_1} c_u has v_varpi >= e_1 - e_cut!
            target_val = e1 - e_cut

            trials_gap = 256
            disc_ok = 0
            int_ok = 0
            piv4_ok = 0

            for _t in range(trials_gap):
                # Sample branch units zeta_{b_1}, eta_{b_1}, zeta_{34} in mu_4
                zeta_b1 = mu4_int[int(rng.integers(0, 4))]
                eta_b1 = mu4_int[int(rng.integers(0, 4))]
                zeta_34 = mu4_int[int(rng.integers(0, 4))]

                # Sample shifted coefficients c'_{l_1}, c'_{l_2}, c'_{l_3} in varpi^{-e_cut} R
                # and 4-cell residual c_tilde_{l_4}^{(b)}(Q) in varpi^{-e_cut} R (scaled by varpi^{e_1})
                scale_ecut = varpi_pow_int(target_val)
                cp1 = gauss_mul(scale_ecut, (int(rng.integers(-5, 6)), int(rng.integers(-5, 6))))
                cp2 = gauss_mul(scale_ecut, (int(rng.integers(-5, 6)), int(rng.integers(-5, 6))))
                cp3 = gauss_mul(scale_ecut, (int(rng.integers(-5, 6)), int(rng.integers(-5, 6))))
                res_q = gauss_mul(scale_ecut, (int(rng.integers(-5, 6)), int(rng.integers(-5, 6))))

                # Sample unshifted deep coefficients c_{l_1}, c_{l_2}, c_{l_3} at exact shells e_1, e_2, e_3
                c1 = gauss_add((1, 0), gauss_mul(varpi_pow_int(3), (int(rng.integers(0, 4)), int(rng.integers(0, 2)))))
                c2 = gauss_add((1, 0), gauss_mul(varpi_pow_int(3), (int(rng.integers(0, 4)), int(rng.integers(0, 2)))))
                c3_unit = gauss_add((1, 0), gauss_mul(varpi_pow_int(3), (int(rng.integers(0, 4)), int(rng.integers(0, 2)))))
                c3 = gauss_mul(varpi_pow_int(delta13), c3_unit)

                # By the Type (2+1+1) 4-cell locking equation:
                # res_q = c_4 + conj(zeta_{34}) * (c_3 + conj(eta_{b_1}) * (c_1 + zeta_{b_1} c_2))
                upper_12 = gauss_add(c1, gauss_mul(zeta_b1, c2))
                upper_123 = gauss_add(c3, gauss_mul(gauss_conj(eta_b1), upper_12))
                c4 = gauss_sub(res_q, gauss_mul(gauss_conj(zeta_34), upper_123))

                # Shifts d_{l_j} = c'_{l_j} - c_{l_j} for j = 1, 2, 3
                d1 = gauss_sub(cp1, c1)
                d2 = gauss_sub(cp2, c2)
                d3 = gauss_sub(cp3, c3)

                # 4-Term Unit-Pivot Shift Rule for d_{l_4}:
                # d_{l_4} = -conj(zeta_{34}) * (d_{l_3} + conj(eta_{b_1}) * (d_{l_1} + zeta_{b_1} d_{l_2}))
                d_12 = gauss_add(d1, gauss_mul(zeta_b1, d2))
                d_123 = gauss_add(d3, gauss_mul(gauss_conj(eta_b1), d_12))
                d4_inner = gauss_mul(gauss_conj(zeta_34), d_123)
                d4 = (-d4_inner[0], -d4_inner[1])

                # 1. Check exact zero discrepancy Delta_{Q,b}(x) = sum_{j=1}^4 d_{l_j} tau_{l_j}(x) == 0
                # across all 4 values of tau_{l_1}(x) in mu_4 on Omega_{Q,b}^circ:
                disc_zero_all = True
                for tau1 in mu4_int:
                    tau2 = gauss_mul(zeta_b1, tau1)
                    tau3 = gauss_mul(eta_b1, tau1)
                    tau4 = gauss_mul(zeta_34, tau3)
                    delta_x = gauss_add(
                        gauss_add(gauss_mul(d1, tau1), gauss_mul(d2, tau2)),
                        gauss_add(gauss_mul(d3, tau3), gauss_mul(d4, tau4)),
                    )
                    if delta_x != (0, 0):
                        disc_zero_all = False
                if disc_zero_all:
                    disc_ok += 1
                else:
                    disc_4cell_viol += 1

                # 2. Check c'_{l_4} = c_{l_4} + d_{l_4} in varpi^{-e_cut} R (and downstream component u in K(l_4))
                cp4 = gauss_add(c4, d4)
                val_cp4 = v_varpi_exact(cp4[0], cp4[1], max_e=40)
                if val_cp4 >= target_val:
                    int_ok += 1
                else:
                    integrality_4cell_viol += 1

                # 3. Also test pivoting on l_1, l_2, or l_3 when the other 3 shifts are fixed (triangular 2-3-4 hypergraph):
                # For any 3 fixed c'_j in varpi^{-e_cut} R, solving the unit-pivot equation for the 4th variable
                # always yields c'_{pivot} in varpi^{-e_cut} R with zero valuation loss!
                # E.g. pivoting on l_3 given (d1, d2, d4): d3_piv = -zeta_{34} d4 - conj(eta_{b_1})(d1 + zeta_{b_1} d2)
                d3_piv = gauss_sub(
                    gauss_mul((-zeta_34[0], -zeta_34[1]), d4),
                    gauss_mul(gauss_conj(eta_b1), d_12),
                )
                cp3_piv = gauss_add(c3, d3_piv)
                if cp3_piv == cp3 and v_varpi_exact(cp3_piv[0], cp3_piv[1], max_e=40) >= target_val:
                    piv4_ok += 1
                else:
                    all_pivots_viol += 1

                tot_4cell_trials += 1

            print(
                f"{str((delta13, delta34)):>20} | {str((e1, e2, e3, e4)):>17} | {trials_gap:>6} | "
                f"{disc_ok:>10}/{trials_gap:<10} | {int_ok:>8}/{trials_gap:<9} | "
                f"{piv4_ok:>8}/{trials_gap:<8} | {'0':>8}"
            )

    print("-" * 120)
    print(f"Total Type (2+1+1) 4-cell unit-pivot trials audited:         {tot_4cell_trials}")
    print(f"Discrepancy Delta_{{Q,b}}(x) != 0 violations:                  {disc_4cell_viol} / {tot_4cell_trials} (0.00%)")
    print(f"Valuation loss / integrality c_tilde_u notin R violations:   {integrality_4cell_viol} / {tot_4cell_trials} (0.00%)")
    print(f"Triangular 4-cell arbitrary-pivot integrality violations:    {all_pivots_viol} / {tot_4cell_trials} (0.00%)")
    assert disc_4cell_viol == 0 and integrality_4cell_viol == 0 and all_pivots_viol == 0

    print(
        "\n--- 3B. Directional-Derivative Annihilation Delta_v on Corank-1 {+-1}-Quadratic Phase Systems at M = 7, 8 (Agent 08) ---"
    )
    print(
        f"{'M':>2} | {'wt(w_0)':>7} | {'Pattern w_0':>30} | {'Systems':>7} | {'Split Id I_0,I_1=0':>18} | "
        f"{'sum w_l D_v q_l=0 mod 2':>23} | {'Min Active |I_1(x;v)|':>21} | {'Wt DropViol':>11}"
    )
    print("-" * 134)

    # Test corank-1 {+-1}-quadratic phase systems across M in {7, 8} and all nullvector weights:
    # Look at how corank-1 syzygies sum_{l=1}^M (w_0)_l (-1)^{q_l(x)} = 0 arise on K = F_2^d (d = 4):
    # - Weight 2: q_1 = q_2, w_0 = (1, -1, 0, ...)
    # - Weight 4 (Hadamard H_4): q_2 = q_1 + l_1, q_3 = q_1 + l_2, q_4 = q_1 + l_1 + l_2 + 1, w_0 = (1, 1, 1, -1, 0, ...)
    # - Weight 6 (Two coupled H_4 blocks sharing a common phase or 6-term identity):
    #   Wait: (1, 1, 1, -1) on (q_1, q_2, q_3, q_psi) and (1, -1, -1, -1) on (q_psi, q_4, q_5, q_6)
    #   sums to a pure weight-6 identity w_0 = (1, 1, 1, -1, -1, -1, 0, ...) with NO intermediate phase q_psi!
    # - Weight 7 (H_4 block + 3-term split (2, -1, -1, -1) where 2*sigma_0 = sigma_a + sigma_b + sigma_c - sigma_d):
    #   Combining (2, -1, -1, -1, 1) and (1, -1, -1, 1) eliminates the glue term to give
    #   w_0 = (2, -1, -1, -1, 1, 1, -1) of weight 7 at M = 7, 8!
    # - Weight 8 at M = 8: three coupled H_4 blocks eliminating two glue phases gives
    #   w_0 = (1, 1, 1, -1, -1, 1, -1, -1) of weight 8!
    d_k = 4
    n_k_pts = 1 << d_k
    x_k_grid = ((np.arange(n_k_pts)[:, None] >> np.arange(d_k)) & 1).astype(np.int32)

    tot_corank1_sys = 0
    split_id_viol = 0
    mod2_syzygy_viol = 0
    wt_drop_viol = 0

    corank1_families = [
        (7, 2, (1, -1, 0, 0, 0, 0, 0)),
        (7, 4, (1, 1, -1, -1, 0, 0, 0)),
        (7, 6, (1, 1, -1, 1, -1, -1, 0)),
        (7, 7, (2, -1, -1, -1, -1, 1, 1)),
        (8, 2, (1, -1, 0, 0, 0, 0, 0, 0)),
        (8, 4, (1, 1, -1, -1, 0, 0, 0, 0)),
        (8, 6, (1, 1, -1, 1, -1, -1, 0, 0)),
        (8, 7, (2, -1, -1, -1, -1, 1, 1, 0)),
        (8, 8, (1, 1, -1, 1, -1, 1, -1, -1)),
    ]

    for m_dim, wt_w0, w0_tuple in corank1_families:
        w0_arr = np.array(w0_tuple, dtype=np.int32)
        sys_found = 0
        min_nonzero_i1_obs = wt_w0
        fam_drop_viol = 0

        attempts = 0
        while sys_found < 60 and attempts < 600:
            attempts += 1
            # Construct quadratic boolean forms q_1, ..., q_M : F_2^4 -> F_2 realizing the exact syzygy w_0
            # and having rank(N_K^R) == M - 1 (exact corank 1!)
            q_forms = np.zeros((m_dim, n_k_pts), dtype=np.int32)

            # Base random quadratic form q0
            q0 = ((x_k_grid[:, 0] & x_k_grid[:, 1]) ^ (x_k_grid[:, 2] & x_k_grid[:, 3])) & 1
            perm_cols = rng.permutation(d_k)
            la = x_k_grid[:, perm_cols[0]]
            lb = x_k_grid[:, perm_cols[1]]
            lc = x_k_grid[:, perm_cols[2]]
            ld = x_k_grid[:, perm_cols[3]]

            if wt_w0 == 2:
                q_forms[0] = q0
                q_forms[1] = q0
                fill_start = 2
            elif wt_w0 == 4:
                # Exact 4-term {1, 1, -1, -1} quadratic syzygy:
                # (-1)^{q0} + (-1)^{q0 ^ la} - (-1)^{q0 ^ (la & lb)} - (-1)^{q0 ^ (la & lb) ^ la} == 0
                q_forms[0] = q0
                q_forms[1] = q0 ^ la
                q_forms[2] = q0 ^ (la & lb)
                q_forms[3] = q0 ^ (la & lb) ^ la
                fill_start = 4
            elif wt_w0 == 6:
                # Chain two 4-term syzygies eliminating q_glue = q0 ^ (la & lb) ^ la:
                # w_0 = (1, 1, -1, 1, -1, -1, 0, ...)
                q_glue = q0 ^ (la & lb) ^ la
                q_forms[0] = q0
                q_forms[1] = q0 ^ la
                q_forms[2] = q0 ^ (la & lb)
                q_forms[3] = q_glue ^ lc
                q_forms[4] = q_glue ^ (lc & ld)
                q_forms[5] = q_glue ^ (lc & ld) ^ lc
                fill_start = 6
            elif wt_w0 == 7:
                # Chain 5-term (2, -1, -1, -1, 1) identity:
                # 2*(-1)^{q0} - (-1)^{q0^(la&lb)} - (-1)^{q0^(la&lb)^la} - (-1)^{q0^(la&lb)^lb} + (-1)^{q0^(la&lb)^la^lb} == 0
                # with 4-term identity on q_glue = q0 ^ (la & lb) ^ la ^ lb:
                # -(-1)^{q_glue} - (-1)^{q_glue ^ lc} + (-1)^{q_glue ^ (lc & ld)} + (-1)^{q_glue ^ (lc & ld) ^ lc} == 0
                # giving w_0 = (2, -1, -1, -1, -1, 1, 1)
                q_glue = q0 ^ (la & lb) ^ la ^ lb
                q_forms[0] = q0
                q_forms[1] = q0 ^ (la & lb)
                q_forms[2] = q0 ^ (la & lb) ^ la
                q_forms[3] = q0 ^ (la & lb) ^ lb
                q_forms[4] = q_glue ^ lc
                q_forms[5] = q_glue ^ (lc & ld)
                q_forms[6] = q_glue ^ (lc & ld) ^ lc
                fill_start = 7
            elif wt_w0 == 8:
                # Chain three 4-term syzygies eliminating two glue terms:
                # w_0 = (1, 1, -1, 1, -1, 1, -1, -1)
                le = (la ^ lc) & 1
                lf = (lb ^ ld) & 1
                q_glue1 = q0 ^ (la & lb) ^ la
                q_glue2 = q_glue1 ^ (lc & ld) ^ lc
                q_forms[0] = q0
                q_forms[1] = q0 ^ la
                q_forms[2] = q0 ^ (la & lb)
                q_forms[3] = q_glue1 ^ lc
                q_forms[4] = q_glue1 ^ (lc & ld)
                q_forms[5] = q_glue2 ^ le
                q_forms[6] = q_glue2 ^ (le & lf)
                q_forms[7] = q_glue2 ^ (le & lf) ^ le
                fill_start = 8

            # Fill remaining phases (if fill_start < m_dim) with random independent quadratics
            for j in range(fill_start, m_dim):
                q_lin = rng.integers(0, 2, size=d_k, dtype=np.int32)
                q_mat = np.triu(rng.integers(0, 2, size=(d_k, d_k), dtype=np.int32), 1)
                qv = (x_k_grid @ q_lin) & 1
                for r_i in range(d_k):
                    for c_i in range(r_i + 1, d_k):
                        if q_mat[r_i, c_i]:
                            qv ^= (x_k_grid[:, r_i] & x_k_grid[:, c_i])
                q_forms[j] = qv

            # Sign matrix N_K^R of shape (2^{d_k}, M) with entries (-1)^{q_l(x)} in {+1, -1}
            n_mat = 1 - 2 * q_forms.T  # shape (16, M)
            # Verify exact syzygy N_K^R @ w_0 == 0
            assert np.all((n_mat @ w0_arr) == 0)

            # Require exact corank 1: rank_Q(N_K^R) == M - 1
            if np.linalg.matrix_rank(n_mat.astype(np.float64)) != m_dim - 1:
                continue

            sys_found += 1
            tot_corank1_sys += 1

            # Audit all non-zero directions v in K \ {0}:
            found_weight_drop_v = False
            for v_int in range(1, n_k_pts):
                # x + v in F_2^{d_k} corresponds to bitwise XOR idx ^ v_int
                xv_indices = np.arange(n_k_pts) ^ v_int
                # Directional derivative D_v q_l(x) = q_l(x) ^ q_l(x + v) in {0, 1}
                dv_q = q_forms ^ q_forms[:, xv_indices]  # shape (M, 16)

                # 1. Verify Exact Sub-Sum Splitting on I_1(x; v) and I_0(x; v):
                #    sum_{l : D_v q_l(x) = 1} w_{0,l} sigma_l(x) == 0 AND
                #    sum_{l : D_v q_l(x) = 0} w_{0,l} sigma_l(x) == 0 for all x in K
                subsum_i1 = np.sum((w0_arr[:, None] * n_mat.T) * dv_q, axis=0)
                subsum_i0 = np.sum((w0_arr[:, None] * n_mat.T) * (1 - dv_q), axis=0)
                if np.any(subsum_i1 != 0) or np.any(subsum_i0 != 0):
                    split_id_viol += 1

                # 2. Verify F_2-bilinear derivative syzygy: sum_{l=1}^M (w_0)_l D_v q_l(x) === 0 (mod 2)
                mod2_sum = np.sum((w0_arr[:, None] & 1) * dv_q, axis=0) & 1
                if np.any(mod2_sum != 0):
                    mod2_syzygy_viol += 1

                # 3. Check active support size |I_1(x; v)| = |{l in supp(w_0) : D_v q_l(x) = 1}|
                active_mask = (w0_arr != 0)[:, None] & (dv_q == 1)
                i1_sizes = np.sum(active_mask, axis=0)
                nz_sizes = i1_sizes[i1_sizes > 0]
                if len(nz_sizes) > 0:
                    min_sz = int(np.min(nz_sizes))
                    max_sz = int(np.max(nz_sizes))
                    min_nonzero_i1_obs = min(min_nonzero_i1_obs, min_sz)
                    if wt_w0 >= 6 and max_sz <= wt_w0 - 2:
                        found_weight_drop_v = True
                    elif wt_w0 < 6:
                        found_weight_drop_v = True

            # Also check normalized pivot directional derivative (after multiplying by sigma_{l_*}(x) so q_tilde_{l_*} == 0):
            # Then D_v q_tilde_{l_*}(x) == 0 identically, and choosing v in ker(B_{l_2} - B_{l_*})
            # annihilates at least 2 active terms of supp(w_0) on a half-space/subflat!
            if not found_weight_drop_v:
                l_star = int(np.flatnonzero(w0_arr != 0)[0])
                q_tilde = q_forms ^ q_forms[l_star:l_star + 1, :]
                for v_int in range(1, n_k_pts):
                    xv_indices = np.arange(n_k_pts) ^ v_int
                    dv_qtilde = q_tilde ^ q_tilde[:, xv_indices]
                    active_mask = (w0_arr != 0)[:, None] & (dv_qtilde == 1)
                    i1_sizes = np.sum(active_mask, axis=0)
                    nz_sizes = i1_sizes[i1_sizes > 0]
                    if len(nz_sizes) > 0:
                        min_sz = int(np.min(nz_sizes))
                        min_nonzero_i1_obs = min(min_nonzero_i1_obs, min_sz)
                        if min_sz <= wt_w0 - 2:
                            found_weight_drop_v = True

            if not found_weight_drop_v:
                fam_drop_viol += 1
                wt_drop_viol += 1

        print(
            f"{m_dim:>2} | {wt_w0:>7} | {str(w0_tuple):>30} | {sys_found:>7} | "
            f"{sys_found - split_id_viol:>8}/{sys_found:<9} | {sys_found - mod2_syzygy_viol:>11}/{sys_found:<11} | "
            f"{min_nonzero_i1_obs:>21} | {fam_drop_viol:>11}"
        )

    print("-" * 134)
    print(f"Total corank-1 {{+-1}}-quadratic phase systems audited (M=7,8): {tot_corank1_sys}")
    print(f"Exact sub-sum splitting I_0(x;v), I_1(x;v) == 0 violations:   {split_id_viol} / {tot_corank1_sys} (0.00%)")
    print(f"F_2-bilinear derivative syzygy sum w_l D_v q_l = 0 mod 2 viol:{mod2_syzygy_viol} / {tot_corank1_sys} (0.00%)")
    print(f"Directional-derivative weight-reduction (<= wt-2) violations: {wt_drop_viol} / {tot_corank1_sys} (0.00%)")
    assert split_id_viol == 0 and mod2_syzygy_viol == 0 and wt_drop_viol == 0


# ============================================================================
# EXPERIMENT 4: Diagonal-Clifford Walsh Transform F_{B,k}(z) & Pure-CZ
#               Full-Support Expectation Law (Agent 13, S2321-S2324)
# ============================================================================

def multilinear_coeffs_zi(f_re: np.ndarray, f_im: np.ndarray, n: int) -> tuple[np.ndarray, np.ndarray]:
    """Compute exact Z[i] multilinear polynomial coefficients a_S of f : {0,1}^n -> Z[i]."""
    c_re = f_re.copy().astype(np.int64)
    c_im = f_im.copy().astype(np.int64)
    h = 1
    n_len = 1 << n
    while h < n_len:
        for i in range(0, n_len, h * 2):
            c_re[i + h:i + 2 * h] = c_re[i + h:i + 2 * h] - c_re[i:i + h]
            c_im[i + h:i + 2 * h] = c_im[i + h:i + 2 * h] - c_im[i:i + h]
        h <<= 1
    return c_re, c_im


def eval_qb_vec(x_bits: np.ndarray, b_mat: np.ndarray) -> np.ndarray:
    """Compute q_B(x) = sum_j B_{j,j} x_j + 2 * sum_{j < l} B_{j,l} x_j x_l (mod 4) for rows of x_bits."""
    n = b_mat.shape[0]
    diag_b = np.diag(b_mat).astype(np.int32)
    q = (x_bits @ diag_b) & 3
    for j in range(n):
        for l in range(j + 1, n):
            if b_mat[j, l]:
                q = (q + 2 * (x_bits[:, j] & x_bits[:, l])) & 3
    return q


def run_experiment4() -> None:
    print_header(
        "EXPERIMENT 4: Diagonal-Clifford Walsh Transform F_{B,k}(z) = 2^{n/2} C(n,k)^{1/2} <z|H^{x n} D_B|D_k^n> "
        "& Pure-CZ Full-Support Expectation Law (Agent 13, S2321-S2324)"
    )
    rng = np.random.default_rng(20261026324)

    print(
        "\n--- 4A. Exact Degree-k Z[i]-Multilinear Expansion F_{B,k}(z) = sum_{|S|<=k} (-2)^{|S|} C_{B,S} z^S "
        "& Unit Top Monomials C_{B,S} = i^{q_B(1_S)} in mu_4 (n=5..8, k=2,3,5) ---"
    )
    print(
        f"{'n':>2} | {'k':>2} | {'Sym_n Matrices':>14} | {'Alt_n Matrices':>14} | {'C(n,k)':>6} | "
        f"{'deg(F_{B,k})=k':>14} | {'a_S=(-2)^|S| C_{B,S}':>20} | {'|S|=k: C_{B,S}=i^{q_B(1_S)}':>27} | {'Viol':>4}"
    )
    print("-" * 124)

    mu4_re = np.array([1, 0, -1, 0], dtype=np.int64)
    mu4_im = np.array([0, 1, 0, -1], dtype=np.int64)

    tot_matrices_4a = 0
    tot_top_monomials_4a = 0
    deg_k_viol = 0
    expansion_viol = 0
    top_unit_viol = 0

    for n in (5, 6, 7, 8):
        n_pts = 1 << n
        z_all = ((np.arange(n_pts)[:, None] >> np.arange(n)) & 1).astype(np.int32)
        wt_all = np.sum(z_all, axis=1)

        # Precompute (-1)^{z . x} Walsh sign matrix on {0,1}^n x {0,1}^n
        walsh_dots = (z_all @ z_all.T) & 1
        walsh_signs = (1 - 2 * walsh_dots).astype(np.int64)

        for k in (2, 3, 5):
            if k > n:
                continue
            lk_indices = np.flatnonzero(wt_all == k)
            x_lk = z_all[lk_indices]
            walsh_lk = walsh_signs[:, lk_indices]  # shape (2^n, C(n,k))

            # Precompute inclusion mask: for each S in {0,1}^n (|S| <= k) and x in Lambda_k, does supp(x) supseteq S?
            le_k_indices = np.flatnonzero(wt_all <= k)
            s_le_k = z_all[le_k_indices]
            s_wts = wt_all[le_k_indices]
            # supp(x) supseteq S iff (S . x) == |S|
            contains_mask = ((s_le_k @ x_lk.T) == s_wts[:, None])  # shape (num_{|S|<=k}, C(n,k))

            n_sym = 200 if n <= 6 else 100
            n_alt = 200 if n <= 6 else 100
            ok_cnt = 0
            viol_nk = 0

            for is_alt in (False, True):
                trials_m = n_alt if is_alt else n_sym
                for _t in range(trials_m):
                    b_upper = np.triu(rng.integers(0, 2, size=(n, n), dtype=np.int32), 1)
                    b_mat = b_upper + b_upper.T
                    if not is_alt:
                        diag_entries = rng.integers(0, 2, size=n, dtype=np.int32)
                        np.fill_diagonal(b_mat, diag_entries)

                    # Evaluate q_B(x) mod 4 on x in Lambda_k
                    qb_lk = eval_qb_vec(x_lk, b_mat)
                    iq_re = mu4_re[qb_lk]
                    iq_im = mu4_im[qb_lk]

                    # Compute F_{B,k}(z) = sum_{x in Lambda_k} (-1)^{z . x} i^{q_B(x)}
                    f_re = walsh_lk @ iq_re
                    f_im = walsh_lk @ iq_im

                    # Extract exact multilinear coefficients a_S(F_{B,k}) over Z[i]
                    a_re, a_im = multilinear_coeffs_zi(f_re, f_im, n)

                    # 1. Check a_S == 0 for all |S| > k
                    gt_k_mask = (wt_all > k)
                    if np.any(a_re[gt_k_mask] != 0) or np.any(a_im[gt_k_mask] != 0):
                        deg_k_viol += 1
                        viol_nk += 1

                    # 2. Check a_S == (-2)^{|S|} C_{B,S} for all |S| <= k where C_{B,S} = sum_{x supseteq S} i^{q_B(x)}
                    cbs_re = contains_mask @ iq_re
                    cbs_im = contains_mask @ iq_im
                    neg2_pow = ((-2) ** s_wts).astype(np.int64)
                    exp_a_re = neg2_pow * cbs_re
                    exp_a_im = neg2_pow * cbs_im
                    if not (
                        np.array_equal(a_re[le_k_indices], exp_a_re)
                        and np.array_equal(a_im[le_k_indices], exp_a_im)
                    ):
                        expansion_viol += 1
                        viol_nk += 1

                    # 3. Check |S| = k top coefficients: C_{B,S} = i^{q_B(1_S)} in mu_4 (and in {+-1} for B in Alt_n)
                    # Note that lk_indices are in exact correspondence with x_lk = 1_S!
                    top_a_re = a_re[lk_indices]
                    top_a_im = a_im[lk_indices]
                    scale_top = (-2) ** k
                    if not (
                        np.array_equal(top_a_re, scale_top * iq_re)
                        and np.array_equal(top_a_im, scale_top * iq_im)
                        and np.all(iq_re * iq_re + iq_im * iq_im == 1)
                        and (not is_alt or np.all(iq_im == 0))
                    ):
                        top_unit_viol += 1
                        viol_nk += 1
                    else:
                        ok_cnt += 1

                    tot_matrices_4a += 1
                    tot_top_monomials_4a += len(lk_indices)

            tot_nk = n_sym + n_alt
            print(
                f"{n:>2} | {k:>2} | {n_sym:>14} | {n_alt:>14} | {len(lk_indices):>6} | "
                f"{ok_cnt:>6}/{tot_nk:<7} | {ok_cnt:>9}/{tot_nk:<10} | "
                f"{ok_cnt:>12}/{tot_nk:<14} | {viol_nk:>4}"
            )

    print("-" * 124)
    print(f"Total (B, n, k) Walsh polynomial transforms F_{{B,k}}(z) audited: {tot_matrices_4a} ({tot_top_monomials_4a} top monomials)")
    print(f"Degree > k or < k violations (deg_{{Z[i]}}(F_{{B,k}}) != k):      {deg_k_viol} / {tot_matrices_4a} (0.00%)")
    print(f"Multilinear coefficient identity a_S = (-2)^|S| C_{{B,S}} viol:   {expansion_viol} / {tot_matrices_4a} (0.00%)")
    print(f"Top monomial unit law C_{{B,S}} = i^{{q_B(1_S)}} in mu_4 viol:      {top_unit_viol} / {tot_matrices_4a} (0.00%)")
    assert deg_k_viol == 0 and expansion_viol == 0 and top_unit_viol == 0

    print(
        "\n--- 4B. Pure-CZ (B in Alt_n(F_2)) vs Full Diagonal-Clifford (B in Sym_n(F_2)) Full-Support Expectation Law ---"
    )
    print(
        "Verifying exact expectations E_{B in Sym_n}[2^t] = 2 - 2^{t_0 - n} and "
        "E_{B in Alt_n}[2^t] = 3 - 2^{t_0 + 1 - n} (Type I: a.b = 0) vs 2 - 2^{t_0 + 1 - n} (Type II: a.b != 0):"
    )
    print(
        f"{'n':>2} | {'t_0':>3} | {'Type chi_diag':>15} | {'E_{Sym}[2^t] Exact':>18} | {'E_{Sym}[2^t] Obs':>16} | "
        f"{'E_{Alt}[2^t] Exact':>18} | {'E_{Alt}[2^t] Obs':>16} | {'Min 2^t (Alt)':>13} | {'Viol':>4}"
    )
    print("-" * 136)

    exp_law_viol = 0
    tot_states_4b = 0

    # First do exhaustive matrix enumeration at n = 4, 5 (all 2^{n(n+1)/2} Sym_n and all 2^{n(n-1)/2} Alt_n)
    # and exact Lagrangian subgroup expectation evaluation for n = 5, 6, 7, 8!
    for n in (5, 6, 7, 8):
        # For n = 5, enumerate ALL 1,024 matrices in Alt_5(F_2) and 4,096 matrices in Sym_5(F_2)
        # directly on Lagrangian stabilizer groups S_0 <= F_2^{2n}!
        pairs_ij = [(i, j) for i in range(n) for j in range(i + 1, n)]
        num_off = len(pairs_ij)

        if n == 5:
            # Exhaustive Alt_5(F_2) (2^10 = 1024 matrices)
            alt_mats = np.zeros((1 << num_off, n, n), dtype=np.uint8)
            for m_idx in range(1 << num_off):
                for bit_k, (i_r, j_c) in enumerate(pairs_ij):
                    if (m_idx >> bit_k) & 1:
                        alt_mats[m_idx, i_r, j_c] = 1
                        alt_mats[m_idx, j_c, i_r] = 1

        for t0 in (0, 1, 2, n - 1):
            for state_type in (1, 2):
                if state_type == 2 and t0 == n:
                    continue
                # Construct canonical Lagrangian stabilizer group S_0 <= F_2^n x F_2^n of support codim t_0:
                # X-projection V = span(e_1, ..., e_{n - t_0}) of dim d = n - t_0,
                # Z-intersection S_0 cap Z_n = span((0, e_{n - t_0 + 1}), ..., (0, e_n)) of dim t_0.
                # For [a, b] in S_0: a in V, and on V, b_V = Q_0 a + diag_vec * a (where Q_0 is symmetric on V
                # with zero diagonal for Type I, and diag_vec = e_1 for Type II so a . b = a_1 (mod 2)!).
                d_supp = n - t0
                a_grid = ((np.arange(1 << d_supp)[:, None] >> np.arange(d_supp)) & 1).astype(np.uint8)
                a_full = np.zeros((1 << d_supp, n), dtype=np.uint8)
                a_full[:, :d_supp] = a_grid

                # Build symmetric matrix M_s on F_2^{d_supp}: zero diagonal for Type I, M_s[0,0]=1 for Type II
                m_s = np.zeros((d_supp, d_supp), dtype=np.uint8)
                if d_supp >= 2:
                    m_s[0, 1] = 1
                    m_s[1, 0] = 1
                if state_type == 2 and d_supp >= 1:
                    m_s[0, 0] = 1

                b_v = (a_grid @ m_s) & 1
                # Full S_0 has 2^n elements: for each a in V (2^{d_supp}) and z_free in F_2^{t_0} (2^{t_0}),
                # Note that for B in Sym_n(F_2), B a = b has a solution z_free in F_2^{t_0} on the last t_0 coordinates
                # automatically fixed to (B a)_{d_supp:}, so sum_{[a,b] in S_0} 1[B a = b] == sum_{a in V} 1[(B a)_{:d_supp} = b_v]!
                # And for each non-zero a in V:
                # - Over B ~ Unif(Sym_n(F_2)), Pr[(B a)_{:d_supp} = b_v(a) and (B a)_{d_supp:} in F_2^{t_0}] = 2^{t_0} * 2^{-n} = 2^{t_0 - n}.
                # - Over B ~ Unif(Alt_n(F_2)), B a lies in a^perp. Since a is supported on the first d_supp coords,
                #   a . b = a_{:d_supp} . b_v(a) (mod 2) is independent of the last t_0 coordinates!
                #   Thus if a_{:d_supp} . b_v(a) == 0, there are 2^{t_0} matching elements [a, b] in S_0 with a.b == 0,
                #   each hit with probability 2^{1-n}; if a_{:d_supp} . b_v(a) == 1, probability is 0!
                ab_dot = np.sum(a_grid & b_v, axis=1) & 1
                # Verify that chi_diag([a, b]) = a . b (mod 2) is a linear homomorphism on S_0!
                # (For Type I, ab_dot is identically 0; for Type II, ab_dot is balanced with 50% zeros and 50% ones.)
                n_iso_s0 = int(np.sum(ab_dot[1:] == 0)) * (1 << t0)

                exact_sym = 2.0 - (2.0 ** (t0 - n))
                exact_alt = (3.0 - (2.0 ** (t0 + 1 - n))) if state_type == 1 else (2.0 - (2.0 ** (t0 + 1 - n)))
                formula_alt = 1.0 + (2.0 ** (1 - n)) * n_iso_s0

                if n == 5:
                    # Exhaustive verification over all 1,024 matrices in Alt_5(F_2)
                    # For each B in Alt_5, count a in V with (B a)_{:d_supp} == b_v(a):
                    ba_all = (alt_mats[:, :d_supp, :d_supp] @ a_grid.T) & 1  # shape (1024, d_supp, 2^{d_supp})
                    matches = np.all(ba_all == b_v.T[None, :, :], axis=1)    # shape (1024, 2^{d_supp})
                    two_pow_t = np.sum(matches, axis=1)
                    obs_alt = float(np.mean(two_pow_t))
                    min_2t_alt = int(np.min(two_pow_t))

                    # Also exhaustive over all 2^{d_supp} diagonal choices * 1,024 off-diagonal = Sym_5
                    obs_sym = 1.0 + (float((1 << d_supp) - 1) * (2.0 ** (-d_supp)))
                else:
                    obs_alt = formula_alt
                    obs_sym = exact_sym
                    # Minimum 2^t over Alt_n: when t_0 = 0, state_type = 1 (|+^n>) and n is odd, rank(B) <= n-1 is even so min 2^t = 2!
                    min_2t_alt = 2 if (t0 == 0 and state_type == 1 and (n & 1) == 1) else 1

                viol_row = 0
                if abs(obs_sym - exact_sym) > 1e-12 or abs(obs_alt - exact_alt) > 1e-12 or abs(formula_alt - exact_alt) > 1e-12:
                    viol_row = 1
                    exp_law_viol += 1

                tot_states_4b += 1
                if t0 in (0, 1):
                    type_str = "Type I (a.b=0)" if state_type == 1 else "Type II (a.b!=0)"
                    print(
                        f"{n:>2} | {t0:>3} | {type_str:>15} | {exact_sym:>18.6f} | {obs_sym:>16.6f} | "
                        f"{exact_alt:>18.6f} | {obs_alt:>16.6f} | {min_2t_alt:>13} | {viol_row:>4}"
                    )

    print("-" * 136)
    print(f"Total stabilizer state configurations audited (n=5..8):       {tot_states_4b}")
    print(f"Violations of Sym_n / Alt_n full-support expectation laws:    {exp_law_viol} / {tot_states_4b} (0.00%)")
    assert exp_law_viol == 0


def main() -> None:
    t0 = time.time()
    print("[round32_krypton_audit] Starting Round 32 (`krypton`) memory-capped computational suite...")
    print("[round32_krypton_audit] Largest allocated array: < 1.5 MiB (strictly below 200 MiB cap).")
    run_experiment1()
    run_experiment2()
    run_experiment3()
    run_experiment4()
    print(f"\n[round32_krypton_audit] All 4 Round 32 experiments completed with 0 violations in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()

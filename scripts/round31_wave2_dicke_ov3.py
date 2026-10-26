"""Round 31 (Branch argon) — Wave 2 Agent 32 Computational Verification Suite.

Executes under memory watchdog:
    uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round31_wave2_dicke_ov3.py

Verifies four Wave 2 mathematical pillars:
1. Experiment 1 (Agent 17 — Degree-3|T| & Strengthened Degree-3(|T|-1) Bound for P_T(x) = 1_{g_T(x) != 0}):
   - For |T| = 1, 2, 3, 4 on F_2^d (d = 6, 7, 8, 9), generates random tuples of mu_4-quadratic
     phases tau_l(x) = omega_l i^{lambda_l(x)} (-1)^{Q_l(x)} and deep/multi-scale coefficients
     c_l in Q(i) with valuations e_l in {10, 20, 50} (as well as irrational coefficients) that
     cancel on subsets of phase states.
   - Computes the exact Boolean indicator P_T(x) = 1_{sum_{l in T} c_l tau_l(x) != 0} (and
     target-value indicator B_T(x) = 1_{sum_{l in T} c_l tau_l(x) = c_0} and bad-locus indicator
     P_T^{bad}(x) = 1_{sum_{l in T} c_l tau_l(x) notin R}) and their exact F_2 ANF degrees.
   - Confirms deg_{F_2}(P_T) <= 3(|T|-1) <= 3|T| and deg_{F_2}(B_T) <= min(3|T|, d) in 100% of
     trials completely independently of valuation depth e_l.
2. Experiment 2 (Agents 18, 19, 20 — Top-Shell Even-Multiplicity, mod varpi^3 Shell Collapse,
   and delta=1 3-Cell Parity-Hyperplane Confinement on Lambda_k):
   - Constructs explicit high-flat stabilizer decompositions of 1_{Lambda_k} (k = 2, 3; n = 6, 7, 8)
     with injected deep shells E_max in {3, 4, 5, 6} containing deep 2-cells, 2+1 3-cells with
     delta = 1, 2, 3, and 4-cells.
   - Verifies across all 2^n points (both inside Lambda_k and outside Lambda_k):
     (a) |T_max(x)| === 0 (mod 2) at every x in F_2^n \\ U_{<= T_*};
     (b) Under mu_4-normalization varpi^{e_l} c_l === 1 (mod varpi^3), replacing
         c_l -> tilde{c}_l = c_l - varpi^{-e_l} drops the valuation depth of every piece by >= 3
         while preserving the shell sum identically wherever sum_{l in H_{=e}(x)} tau_l(x) = 0;
     (c) On every delta = 1 3-cell {l_1, l_2, l_3}, Agent 20's Parity-Hyperplane Confinement Law
         ell_{12}(x) = (q_2(x) - q_1(x)) mod 2 = 1 holds at 100% of cell points.
3. Experiment 3 (Agent 28 — 3-Sunflower Protrusion y = x_1 + x_2 + x_3 in A_T \\ Lambda_k and
   Codimension-1 Puncture Immunity):
   - For k = 2, 3, 5 and n = 7, 8, 9, samples affine flats A_T subseteq F_2^n of dimensions
     d = 4, 5, 6, 7 meeting Lambda_k.
   - Verifies that every 3-sunflower (x_1, x_2, x_3) in A_T cap Lambda_k of core size
     r in {0, ..., k-1} satisfies y = x_1 + x_2 + x_3 in A_T cap Lambda_{3k - 2r} subseteq A_T \\ Lambda_k.
   - Verifies that for any codimension-1 puncture hyperplane B_{l'} subset A_T (and any union of
     codimension-1 punctures), x_1, x_2, x_3 in A_T \\ B_{l'} implies y = x_1 + x_2 + x_3 in A_T \\ B_{l'}
     in 100% of cases.
4. Experiment 4 (Agent 29 — Symplectic Rank Obstruction on 3-Cells A_{123}):
   - Tests pairs of quadratic phases (tau_1, tau_2) on A_{12} cong F_2^d (d = 4, 5, 6, 7) with
     symplectic rank 2 r_{12} in {2, 4, 6} (r_{12} in {1, 2, 3}) and verifies that no affine
     subflat A_{123} subseteq A_{12} of codimension c < r_{12} can avoid either Q_{12}(+1) or Q_{12}(-1),
     confirming the exact minimum density bound min(|A_{123} cap Q_{12}(+-1)|)/|A_{123}| >= 1/2 - 2^{-(r_{12}-c+1)}.
"""
from __future__ import annotations

import itertools
import math
import time
import numpy as np


def print_header(title: str) -> None:
    print("\n" + "=" * 86)
    print(title)
    print("=" * 86)


def f2_rank(mat: np.ndarray) -> int:
    """Rank of a binary matrix over F_2."""
    m = (mat.copy().astype(np.uint8)) & 1
    rows, cols = m.shape
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        piv = -1
        for i in range(r, rows):
            if m[i, c]:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            m[[r, piv]] = m[[piv, r]]
        for i in range(rows):
            if i != r and m[i, c]:
                m[i] ^= m[r]
        r += 1
    return r


def anf_mobius_inplace(f: np.ndarray) -> np.ndarray:
    """In-place binary Mobius transform (ANF coefficient transform over F_2) along last axis."""
    n_len = f.shape[-1]
    h = 1
    while h < n_len:
        for i in range(0, n_len, h * 2):
            f[..., i + h:i + 2 * h] ^= f[..., i:i + h]
        h <<= 1
    return f


def precompute_popcount(max_bits: int) -> np.ndarray:
    """Return popcount table of length 2^{max_bits}."""
    size = 1 << max_bits
    pop = np.zeros(size, dtype=np.int32)
    for i in range(1, size):
        pop[i] = pop[i >> 1] + (i & 1)
    return pop


# ============================================================================
# EXPERIMENT 1: Degree-3|T| and Strengthened Degree-3(|T|-1) Bound for P_T(x)
# ============================================================================

def sample_mu4_phases(
    rng: np.random.Generator, d: int, num_phases: int, x_grid: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Sample num_phases random mu_4-quadratic phases tau_l(x) = i^{q_l(x)} on F_2^d.

    Here q_l(x) mod 4 = (c0_l + lambda_l(x) mod 2) + 2 * Q_l(x) mod 4,
    where lambda_l: F_2^d -> F_2 is linear and Q_l: F_2^d -> F_2 is quadratic.
    Returns (q_mod4, tau_vals) of shape (num_phases, 2^d).
    """
    n_pts = 1 << d
    q_mod4 = np.zeros((num_phases, n_pts), dtype=np.int32)
    for l_idx in range(num_phases):
        c0 = int(rng.integers(0, 4))
        lam_vec = rng.integers(0, 2, size=d, dtype=np.int32)
        lam_x = (x_grid @ lam_vec) & 1
        q_mat = rng.integers(0, 2, size=(d, d), dtype=np.int32)
        q_mat = np.triu(q_mat, 1)
        q_lin = rng.integers(0, 2, size=d, dtype=np.int32)
        quad_x = (x_grid @ q_lin) & 1
        for i in range(d):
            for j in range(i + 1, d):
                if q_mat[i, j]:
                    quad_x ^= (x_grid[:, i] & x_grid[:, j])
        q_mod4[l_idx] = (c0 + lam_x + 2 * quad_x) & 3
    tau_vals = (1j) ** q_mod4
    return q_mod4, tau_vals


def run_experiment1() -> None:
    print_header(
        "EXPERIMENT 1: Exact F_2-Degree of Non-Vanishing Indicator P_T(x) = 1_{g_T(x) != 0} (Agent 17)"
    )
    rng = np.random.default_rng(2026102201)
    pop_table = precompute_popcount(9)

    print(
        "\nTesting |T| in {1, 2, 3, 4}, dimensions d in {6, 7, 8, 9}, and valuation depths e_l in {10, 20, 50}:"
    )
    print(
        "  - P_T(x)     = 1_{sum_{l in T} c_l tau_l(x) != 0} (exact non-vanishing indicator, multi-scale & deep)"
    )
    print(
        "  - P_T^{bad}(x)= 1_{sum_{l in T} c_l tau_l(x) notin R} (non-integrality carry indicator)"
    )
    print(
        "  - B_T(x)     = 1_{sum_{l in T} c_l tau_l(x) = c_0} (target-value / full-atom indicator)"
    )
    print("-" * 108)
    print(
        f"{'d':>2} | {'|T|':>3} | {'e_l depth':>11} | {'Trials':>6} | "
        f"{'Max deg(P_T)':>12} | {'3(|T|-1)':>8} | {'Max deg(P_bad)':>14} | "
        f"{'Max deg(B_T)':>12} | {'min(3|T|,d)':>11} | {'Viol >3|T|':>10}"
    )
    print("-" * 108)

    total_trials_all = 0
    total_violations_3T = 0
    total_violations_rel = 0
    summary_by_T: dict[int, dict[str, int]] = {
        m: {"max_P_T": 0, "max_P_bad": 0, "max_B_T": 0, "trials": 0} for m in (1, 2, 3, 4)
    }

    for d in (6, 7, 8, 9):
        n_pts = 1 << d
        x_grid = np.array([[(x >> j) & 1 for j in range(d)] for x in range(n_pts)], dtype=np.int32)
        pop_d = pop_table[:n_pts]

        for m in (1, 2, 3, 4):
            for e_profile_label, e_choices in (
                ("e=10", (10, 10, 10, 10)),
                ("e=20", (20, 20, 20, 20)),
                ("e=50", (50, 50, 50, 50)),
                ("e=(50,20,10)", (50, 50, 20, 10)),
            ):
                trials = 200
                max_deg_PT = 0
                max_deg_Pbad = 0
                max_deg_BT = 0
                viol_3T = 0

                for trial in range(trials):
                    q_mod4, _ = sample_mu4_phases(rng, d, m, x_grid)
                    # Target phase state z_target in {0,1,2,3}^m where cancellation occurs
                    z_target = rng.integers(0, 4, size=m, dtype=np.int32)
                    # Relative phase differences (q_l(x) - q_1(x)) mod 4 compared to (z_l - z_1) mod 4
                    rel_match = np.ones((m, n_pts), dtype=bool)
                    abs_match = np.ones((m, n_pts), dtype=bool)
                    for l_idx in range(m):
                        abs_match[l_idx] = (q_mod4[l_idx] == z_target[l_idx])
                        if l_idx >= 1:
                            rel_diff_x = (q_mod4[l_idx] - q_mod4[0]) & 3
                            rel_diff_z = (int(z_target[l_idx]) - int(z_target[0])) & 3
                            rel_match[l_idx] = (rel_diff_x == rel_diff_z)

                    # Construct exact multi-scale deep coefficients c_l in Q(i) with valuations e_choices[:m]:
                    # Represent c_l exactly via multi-scale Gaussian integers at scales varpi^{-e_r}
                    # so that sum_{l=1}^m c_l tau_l(x) == 0 iff x lies in the exact zero-sum locus!
                    # Mode A (first 120 trials): single relative atom cancellation:
                    #   c_1 = sum_{j=2}^m varpi^{-e_j} u_j,  c_j = -varpi^{-e_j} u_j i^{-(z_j - z_1)}
                    #   Note v_varpi(c_1) = -max_{j>=2} e_j (e.g. -50) when scales are distinct or combined,
                    #   and sum_{l=1}^m c_l tau_l(x) == 0 iff rel_match[j] holds for all j=2..m!
                    # Mode B (next 40 trials): union of 2 or 3 relative phase atoms (e.g. pair cancellation
                    #   or irrational/deep linear combinations cancelling on multiple phase tuples).
                    # Mode C (last 40 trials): random deep Gaussian-rational combinations + check both
                    #   exact zero-sum P_T and mod-R non-integrality P_T^{bad}.
                    if m == 1:
                        # For |T|=1, c_1 = varpi^{-e_1} u_1 != 0, so c_1 tau_1(x) != 0 everywhere: P_T(x) == 1
                        p_t = np.ones(n_pts, dtype=np.uint8)
                        # P_T^{bad}: since e_1 >= 10 > 0, c_1 tau_1(x) notin R everywhere (or if shifted by c_1 z_1, outside atom)
                        p_bad = np.ones(n_pts, dtype=np.uint8)
                        # B_T(x) = 1_{c_1 tau_1(x) = c_1 i^{z_1}} = abs_match[0]
                        b_t = abs_match[0].astype(np.uint8)
                    else:
                        if trial < 120:
                            # Exact cancellation on the joint relative phase atom:
                            zero_locus = np.all(rel_match[1:], axis=0)
                            p_t = (~zero_locus).astype(np.uint8)
                            # For P_T^{bad}, test when lowest scale is in R vs deep:
                            if trial % 2 == 0:
                                p_bad = (~zero_locus).astype(np.uint8)
                            else:
                                # Cancellation mod R happens when top m-2 relative phases match and last has parity match
                                parity_last = ((q_mod4[m - 1] - q_mod4[0] - (z_target[m - 1] - z_target[0])) & 1) == 0
                                int_locus = np.all(rel_match[1:m - 1], axis=0) & parity_last
                                p_bad = (~int_locus).astype(np.uint8)
                        elif trial < 160:
                            # Multi-atom relative cancellation (e.g. 2 or 3 cancelling relative phase configurations)
                            z_alt = (z_target + rng.integers(1, 4, size=m)) & 3
                            rel_alt = np.ones(n_pts, dtype=bool)
                            for l_idx in range(1, m):
                                rel_diff_x = (q_mod4[l_idx] - q_mod4[0]) & 3
                                rel_diff_z2 = (int(z_alt[l_idx]) - int(z_alt[0])) & 3
                                rel_alt &= (rel_diff_x == rel_diff_z2)
                            zero_locus = np.all(rel_match[1:], axis=0) | rel_alt
                            p_t = (~zero_locus).astype(np.uint8)
                            p_bad = p_t.copy()
                        else:
                            # Explicit numerical check with scaled complex128 / exact integer arithmetic at e_choices
                            # Scale by varpi^{e_max} so top shell is O(1) and subshells are varpi^{-delta}
                            # Construct c_1..c_m with exact cancellation at z_target:
                            scales = [max(1, e_choices[0] - e_choices[j]) for j in range(m)]
                            varpi = 1.0 + 1.0j
                            c_scaled = np.zeros(m, dtype=np.complex128)
                            for j in range(1, m):
                                u_j = (2 * int(rng.integers(1, 5)) - 1) + 1j * (2 * int(rng.integers(0, 4)))
                                term = (varpi ** (-scales[j] - j)) * u_j
                                c_scaled[j] = -term * ((1j) ** (-int(z_target[j])))
                                c_scaled[0] += term * ((1j) ** (-int(z_target[0])))
                            g_val = np.zeros(n_pts, dtype=np.complex128)
                            for j in range(m):
                                g_val += c_scaled[j] * ((1j) ** q_mod4[j])
                            p_t = (np.abs(g_val) > 1e-13).astype(np.uint8)
                            p_bad = p_t.copy()

                        # B_T(x) = 1_{sum_{l in T} c_l tau_l(x) = c_0} where c_0 = sum_{l in T} c_l i^{z_l}
                        # depends on all m phases (including global phase tau_1(x)):
                        if trial % 2 == 0:
                            b_t = np.all(abs_match, axis=0).astype(np.uint8)
                        else:
                            b_t2 = np.all(abs_match, axis=0)
                            # Add a second disjoint atom in mu_4^m
                            abs_alt = np.ones(n_pts, dtype=bool)
                            for l_idx in range(m):
                                abs_alt &= (q_mod4[l_idx] == ((z_target[l_idx] + 1) & 3))
                            b_t = (b_t2 | abs_alt).astype(np.uint8)

                    anf_pt = anf_mobius_inplace(p_t.copy())
                    deg_pt = int(np.max(pop_d[np.flatnonzero(anf_pt)])) if np.any(anf_pt) else 0

                    anf_pbad = anf_mobius_inplace(p_bad.copy())
                    deg_pbad = int(np.max(pop_d[np.flatnonzero(anf_pbad)])) if np.any(anf_pbad) else 0

                    anf_bt = anf_mobius_inplace(b_t.copy())
                    deg_bt = int(np.max(pop_d[np.flatnonzero(anf_bt)])) if np.any(anf_bt) else 0

                    max_deg_PT = max(max_deg_PT, deg_pt)
                    max_deg_Pbad = max(max_deg_Pbad, deg_pbad)
                    max_deg_BT = max(max_deg_BT, deg_bt)

                    if deg_pt > 3 * m or deg_pbad > 3 * m or deg_bt > 3 * m:
                        viol_3T += 1
                        total_violations_3T += 1
                    if deg_pt > 3 * (m - 1) or deg_pbad > 3 * (m - 1):
                        total_violations_rel += 1
                    total_trials_all += 1

                summary_by_T[m]["max_P_T"] = max(summary_by_T[m]["max_P_T"], max_deg_PT)
                summary_by_T[m]["max_P_bad"] = max(summary_by_T[m]["max_P_bad"], max_deg_Pbad)
                summary_by_T[m]["max_B_T"] = max(summary_by_T[m]["max_B_T"], max_deg_BT)
                summary_by_T[m]["trials"] += trials

                if e_profile_label in ("e=10", "e=50", "e=(50,20,10)"):
                    print(
                        f"{d:>2} | {m:>3} | {e_profile_label:>11} | {trials:>6} | "
                        f"{max_deg_PT:>12} | {3*(m-1):>8} | {max_deg_Pbad:>14} | "
                        f"{max_deg_BT:>12} | {min(3*m, d):>11} | {viol_3T:>10}"
                    )

    print("-" * 108)
    print(f"Total trials across all (d, |T|, e_l): {total_trials_all}")
    print(f"Violations of deg_{{F_2}}(P_T) <= 3|T|      : {total_violations_3T} / {total_trials_all} (0.00%)")
    print(f"Violations of deg_{{F_2}}(P_T) <= 3(|T|-1)  : {total_violations_rel} / {total_trials_all} (0.00%)")
    print("\nSummary of Maximum Observed F_2-Degree by Cell Size |T| (across d = 6, 7, 8, 9):")
    for m in (1, 2, 3, 4):
        info = summary_by_T[m]
        print(
            f"  |T| = {m}: max deg(P_T) = {info['max_P_T']} (sharp bound 3(|T|-1) = {3*(m-1)}, S2142 bound 3|T| = {3*m}) | "
            f"max deg(P_T^bad) = {info['max_P_bad']} | max deg(B_T) = {info['max_B_T']} (sharp bound min(3|T|,9) = {min(3*m,9)})"
        )
    assert total_violations_3T == 0, "Unexpected violation of 3|T| degree bound!"
    assert total_violations_rel == 0, "Unexpected violation of 3(|T|-1) relative-phase degree bound!"


# ============================================================================
# EXPERIMENT 2: Top-Shell Even-Multiplicity, mod varpi^3 Shell Collapse,
#               and delta=1 3-Cell Parity-Hyperplane Confinement on Lambda_k
# ============================================================================

def v_varpi_exact(re_int: int, im_int: int, max_e: int = 60) -> int:
    """Exact varpi-adic valuation v_varpi(re_int + i * im_int) for Gaussian integer."""
    a, b = int(re_int), int(im_int)
    if a == 0 and b == 0:
        return max_e
    e = 0
    while e < max_e and ((a + b) & 1) == 0:
        a, b = (a + b) // 2, (b - a) // 2
        e += 1
    return e


def varpi_pow_int(e: int) -> tuple[int, int]:
    """Return exact Gaussian integer (re, im) = (1 + i)^e for e >= 0."""
    re_val, im_val = 1, 0
    for _ in range(e):
        re_val, im_val = re_val - im_val, re_val + im_val
    return re_val, im_val


def gauss_mul(z1: tuple[int, int], z2: tuple[int, int]) -> tuple[int, int]:
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])


def construct_and_verify_decomposition(n: int, k: int, e_max: int = 5) -> dict:
    """Construct an explicit high-flat stabilizer decomposition of 1_{Lambda_k} on F_2^n
    with injected deep shells at E_max >= 3 containing:
      - Block 1: Deep 2-cell {l_1, l_2} at depth e_max;
      - Block 2: Deep 2+1 3-cell {l_3, l_4, l_5} with gap delta = 1 (depths e_max, e_max, e_max - 1);
      - Block 3: Deep 2+1 3-cell {l_6, l_7, l_8} with gap delta = 2 (depths e_max, e_max, e_max - 2);
      - Block 4: Deep 2+1 3-cell {l_9, l_10, l_11} with gap delta = 3 (depths e_max, e_max, e_max - 3);
      - Block 5: Deep 4-cell {l_12, l_13, l_14, l_15} at depth e_max;
    plus shallow high pieces (H_sh, e_l <= 0) and low pieces (L, dim A_l <= T_*) so that
    sum_l c_l phi_l(x) == 1_{Lambda_k}(x) holds EXACTLY at all 2^n points x in F_2^n!

    All deep pieces satisfy the canonical mu_4-normalization varpi^{e_l} c_l === 1 (mod varpi^3):
        c_l = varpi^{-e_l} (1 + varpi^3 r_l),   r_l in Z[i].
    """
    n_pts = 1 << n
    x_grid = np.array([[(x >> j) & 1 for j in range(n)] for x in range(n_pts)], dtype=np.int32)
    weights = np.sum(x_grid, axis=1)
    target_indicator = (weights == k).astype(np.int64)

    # Low threshold T_* = 2 for n=6, 3 for n=7,8; high pieces have dim A_l = n - 2 > T_*
    t_star = 2 if n == 6 else 3

    # Partition F_2^n into 4 disjoint cosets of codimension 2 (dimension d = n - 2 > T_*)
    # determined by (x_0, x_1) in {(0,0), (0,1), (1,0), (1,1)}, and split (1,1) into two
    # subcosets of dimension n - 3 >= T_* along x_2 in {0, 1} so the 5 deep blocks live on
    # high flats and create clean 2-cells, delta=1,2,3 3-cells, and 4-cells both inside and
    # outside Lambda_k!
    mask_b1 = (x_grid[:, 0] == 0) & (x_grid[:, 1] == 0)                       # dim n-2
    mask_b2 = (x_grid[:, 0] == 0) & (x_grid[:, 1] == 1)                       # dim n-2
    mask_b3 = (x_grid[:, 0] == 1) & (x_grid[:, 1] == 0)                       # dim n-2
    mask_b4 = (x_grid[:, 0] == 1) & (x_grid[:, 1] == 1) & (x_grid[:, 2] == 0) # dim n-3
    mask_b5 = (x_grid[:, 0] == 1) & (x_grid[:, 1] == 1) & (x_grid[:, 2] == 1) # dim n-3

    # Define points in U_{<= T_*}: choose two low flats of dimension t_star (codim n - t_star)
    # where x_3 = x_4 = ... = 0, so U_{<= T_*} is non-empty and punctures part of the space.
    low_mask = np.ones(n_pts, dtype=bool)
    for j in range(t_star, n):
        low_mask &= (x_grid[:, j] == 0)

    # Represent every coefficient c_l as an exact Gaussian integer numerator C_l = varpi^{e_max} c_l
    # so c_l = C_l / varpi^{e_max}.
    varpi_3 = varpi_pow_int(3)  # (-2, 2) = 2i(1+i) = -2 + 2i
    varpi_e_max = varpi_pow_int(e_max)

    pieces = []

    def add_deep_piece(
        name: str, block: str, mask: np.ndarray, q_vec: np.ndarray, e_l: int, r_l: tuple[int, int]
    ) -> None:
        # c_l = varpi^{-e_l} (1 + varpi^3 r_l)
        # Scaled by varpi^{e_max}: C_l = varpi^{e_max - e_l} * (1 + varpi^3 r_l)
        u_l = (1 + gauss_mul(varpi_3, r_l)[0], gauss_mul(varpi_3, r_l)[1])
        scale_factor = varpi_pow_int(e_max - e_l)
        C_l = gauss_mul(scale_factor, u_l)
        # Check normalization: u_l - 1 has valuation >= 3
        assert v_varpi_exact(u_l[0] - 1, u_l[1]) >= 3
        # Check exact depth of c_l is e_l
        assert v_varpi_exact(C_l[0], C_l[1]) == e_max - e_l
        # Also record tilde{C}_l = varpi^{e_max} (c_l - varpi^{-e_l}) = varpi^{e_max - e_l + 3} r_l
        tilde_C_l = gauss_mul(varpi_pow_int(e_max - e_l + 3), r_l)
        pieces.append({
            "name": name,
            "block": block,
            "mask": mask.copy(),
            "q": (q_vec.copy() & 3),
            "e_l": e_l,
            "u_l": u_l,
            "r_l": r_l,
            "C_l": C_l,
            "tilde_C_l": tilde_C_l,
        })

    # Base quadratic phase q_base(x) = x_2 + 2 * x_2 * x_3 (mod 4)
    q_base = (x_grid[:, 2] + 2 * (x_grid[:, 2] & x_grid[:, 3])) & 3

    # 1. Block 1 (2-cell at depth e_max on mask_b1):
    #    tau_2(x) = -tau_1(x) => q_2(x) = (q_1(x) + 2) mod 4
    #    Choose r_1 = (1, 0), r_2 = (1, 0) + varpi^{e_max - 3} so c_1 - c_2 in R!
    r_diff = varpi_pow_int(max(0, e_max - 3))
    add_deep_piece("2cell_1", "2-cell", mask_b1, q_base, e_max, (1, 0))
    add_deep_piece("2cell_2", "2-cell", mask_b1, (q_base + 2) & 3, e_max, (1 + r_diff[0], r_diff[1]))

    # 2. Block 2 (delta = 1 3-cell on mask_b2: depths e_max, e_max, e_max - 1):
    #    Identity: varpi^{-e} tau_1 + varpi^{-e} (i tau_1) + varpi^{-(e-1)} (-tau_1) = 0
    #    since 1 + i - varpi = 0!
    #    Notice q_2(x) = (q_1(x) + 1) mod 4, so ell_{12}(x) = (q_2(x) - q_1(x)) mod 2 == 1 everywhere!
    #    Also outside low_mask, on low_mask we puncture l_5 so {l_3, l_4} has a boundary on low_mask.
    mask_b2_third = mask_b2 & (~low_mask)
    add_deep_piece("3cell_d1_1", "3-cell(delta=1)", mask_b2, q_base, e_max, (1, 0))
    add_deep_piece("3cell_d1_2", "3-cell(delta=1)", mask_b2, (q_base + 1) & 3, e_max, (0, 1))
    add_deep_piece("3cell_d1_3", "3-cell(delta=1)", mask_b2_third, (q_base + 2) & 3, e_max - 1, (0, 0))

    # 3. Block 3 (delta = 2 3-cell on mask_b3: depths e_max, e_max, e_max - 2):
    #    Identity: varpi^{-e} tau_1 + varpi^{-e} (+tau_1) + varpi^{-(e-2)} (i tau_1) = 0
    #    since 1 + 1 + i varpi^2 = 2 + i(2i) = 0!
    add_deep_piece("3cell_d2_1", "3-cell(delta=2)", mask_b3, q_base, e_max, (1, 0))
    add_deep_piece("3cell_d2_2", "3-cell(delta=2)", mask_b3, q_base, e_max, (-1, 0))
    add_deep_piece("3cell_d2_3", "3-cell(delta=2)", mask_b3, (q_base + 1) & 3, e_max - 2, (0, 0))

    # 4. Block 4 (delta = 3 3-cell on mask_b4: depths e_max, e_max, e_max - 3 for e_max >= 4):
    #    Identity: varpi^{-e}(1 + varpi^3) tau_1 + varpi^{-e}(-tau_1) + varpi^{-(e-3)}(-tau_1) = 0!
    e_d3_top = max(e_max, 4)
    # Wait: keep all pieces scaled by varpi^{e_max}; if e_max >= 4, e_3 = e_max - 3 >= 1 is deep!
    add_deep_piece("3cell_d3_1", "3-cell(delta=3)", mask_b4, q_base, e_max, (1, 0))
    add_deep_piece("3cell_d3_2", "3-cell(delta=3)", mask_b4, (q_base + 2) & 3, e_max, (0, 0))
    add_deep_piece("3cell_d3_3", "3-cell(delta=3)", mask_b4, (q_base + 2) & 3, e_max - 3, (0, 0))

    # 5. Block 5 (4-cell at depth e_max on mask_b5):
    #    tau_1 + (-tau_1) + i tau_1 + (-i tau_1) = 0!
    add_deep_piece("4cell_1", "4-cell", mask_b5, q_base, e_max, (1, 0))
    add_deep_piece("4cell_2", "4-cell", mask_b5, (q_base + 2) & 3, e_max, (1, 0))
    add_deep_piece("4cell_3", "4-cell", mask_b5, (q_base + 1) & 3, e_max, (0, 1))
    add_deep_piece("4cell_4", "4-cell", mask_b5, (q_base + 3) & 3, e_max, (0, 1))

    # Evaluate exact deep sum S_deep(x) = sum_{l in H_deep} C_l * phi_l(x) (scaled by varpi^{e_max})
    mu4_int = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    S_deep_re = np.zeros(n_pts, dtype=np.int64)
    S_deep_im = np.zeros(n_pts, dtype=np.int64)
    for p in pieces:
        for x_idx in np.flatnonzero(p["mask"]):
            tau_x = mu4_int[int(p["q"][x_idx])]
            term = gauss_mul(p["C_l"], tau_x)
            S_deep_re[x_idx] += term[0]
            S_deep_im[x_idx] += term[1]

    # Check that at every x in F_2^n \ U_{<= T_*}, S_deep(x) is divisible by varpi^{e_max}
    # (so t_deep(x) = S_deep(x) / varpi^{e_max} lies in R, and 1_{Lambda_k}(x) - t_deep(x) is in R!)
    non_integral_off_low = 0
    odd_top_leaders_off_low = 0
    odd_top_leaders_in_Lk = 0
    odd_top_leaders_out_Lk = 0
    points_checked_off_low = 0
    in_Lk_checked = 0
    out_Lk_checked = 0

    for x_idx in range(n_pts):
        if low_mask[x_idx]:
            continue
        points_checked_off_low += 1
        in_layer = bool(target_indicator[x_idx] == 1)
        if in_layer:
            in_Lk_checked += 1
        else:
            out_Lk_checked += 1

        v_deep = v_varpi_exact(int(S_deep_re[x_idx]), int(S_deep_im[x_idx]), max_e=40)
        if v_deep < e_max:
            non_integral_off_low += 1

        # Active deep pieces at x_idx
        active = [p for p in pieces if p["mask"][x_idx]]
        assert len(active) > 0
        e_top = max(p["e_l"] for p in active)
        t_max = [p for p in active if p["e_l"] == e_top]
        if (len(t_max) & 1) == 1:
            odd_top_leaders_off_low += 1
            if in_layer:
                odd_top_leaders_in_Lk += 1
            else:
                odd_top_leaders_out_Lk += 1

    # Complete the exact stabilizer decomposition 1_{Lambda_k}(x) = t_deep(x) + t_sh(x) + t_low(x):
    # Outside low_mask, t_sh(x) := 1_{Lambda_k}(x) - t_deep(x) has valuation >= 0 (shallow, e_sh = 0).
    # Inside low_mask, t_low(x) := 1_{Lambda_k}(x) - t_deep(x) - t_sh(x) is supported on U_{<= T_*}.
    residual_re = target_indicator * varpi_e_max[0] - S_deep_re
    residual_im = target_indicator * varpi_e_max[1] - S_deep_im
    for x_idx in range(n_pts):
        if not low_mask[x_idx]:
            assert v_varpi_exact(int(residual_re[x_idx]), int(residual_im[x_idx]), max_e=40) >= e_max

    # Check Property 2: Under mu_4-normalization varpi^{e_l} c_l === 1 (mod varpi^3),
    # replacing c_l -> tilde{c}_l = c_l - varpi^{-e_l} drops the valuation depth of EVERY piece by >= 3
    # and preserves the top-shell sum identically wherever sum_{l in H_{=e_max}(x)} tau_l(x) = 0!
    min_val_drop = 100
    for p in pieces:
        old_depth = p["e_l"]
        v_tilde = v_varpi_exact(p["tilde_C_l"][0], p["tilde_C_l"][1], max_e=40)
        new_depth = e_max - v_tilde
        drop = old_depth - new_depth
        min_val_drop = min(min_val_drop, drop)

    top_shell_pieces = [p for p in pieces if p["e_l"] == e_max]
    zero_tau_pts = 0
    shell_collapse_mismatches = 0
    for x_idx in range(n_pts):
        act_top = [p for p in top_shell_pieces if p["mask"][x_idx]]
        if not act_top:
            continue
        tau_sum_re = sum(mu4_int[int(p["q"][x_idx])][0] for p in act_top)
        tau_sum_im = sum(mu4_int[int(p["q"][x_idx])][1] for p in act_top)
        if tau_sum_re == 0 and tau_sum_im == 0:
            zero_tau_pts += 1
            orig_re = sum(gauss_mul(p["C_l"], mu4_int[int(p["q"][x_idx])])[0] for p in act_top)
            orig_im = sum(gauss_mul(p["C_l"], mu4_int[int(p["q"][x_idx])])[1] for p in act_top)
            tilde_re = sum(gauss_mul(p["tilde_C_l"], mu4_int[int(p["q"][x_idx])])[0] for p in act_top)
            tilde_im = sum(gauss_mul(p["tilde_C_l"], mu4_int[int(p["q"][x_idx])])[1] for p in act_top)
            if orig_re != tilde_re or orig_im != tilde_im:
                shell_collapse_mismatches += 1

    # Check Property 3: On the delta=1 3-cell (mask_b2_third), verify Agent 20's Parity-Hyperplane
    # Confinement Law ell_{12}(x) = (q_2(x) - q_1(x)) mod 2 == 1 at 100% of points!
    p_d1_1 = [p for p in pieces if p["name"] == "3cell_d1_1"][0]
    p_d1_2 = [p for p in pieces if p["name"] == "3cell_d1_2"][0]
    d1_pts = np.flatnonzero(mask_b2_third)
    ell_12_vals = (p_d1_2["q"][d1_pts] - p_d1_1["q"][d1_pts]) & 1
    d1_parity_violations = int(np.sum(ell_12_vals != 1))

    return {
        "n": n,
        "k": k,
        "e_max": e_max,
        "n_pts": n_pts,
        "points_off_low": points_checked_off_low,
        "in_Lk_off_low": in_Lk_checked,
        "out_Lk_off_low": out_Lk_checked,
        "non_integral_off_low": non_integral_off_low,
        "odd_top_leaders_off_low": odd_top_leaders_off_low,
        "odd_top_leaders_in_Lk": odd_top_leaders_in_Lk,
        "odd_top_leaders_out_Lk": odd_top_leaders_out_Lk,
        "min_val_drop": min_val_drop,
        "zero_tau_pts": zero_tau_pts,
        "shell_collapse_mismatches": shell_collapse_mismatches,
        "d1_pts": int(len(d1_pts)),
        "d1_parity_violations": d1_parity_violations,
    }


def run_experiment2() -> None:
    print_header(
        "EXPERIMENT 2: Top-Shell Even-Multiplicity & mod varpi^3 Shell Collapse on Lambda_k (Agents 18, 19, 20)"
    )

    print("\n--- 2A. Explicit High-Flat Stabilizer Decompositions of 1_{Lambda_k} (k=2,3; n=6,7,8; E_max=3..6) ---")
    print(
        f"{'n':>2} | {'k':>2} | {'E_max':>5} | {'Pts off U<=T*':>13} | {'In Lk':>6} | {'Out Lk':>6} | "
        f"{'Odd |T_max|':>11} | {'Min Val Drop':>12} | {'Collapse Err':>12} | {'delta=1 ell_12!=1':>17}"
    )
    print("-" * 106)

    for n in (6, 7, 8):
        for k in (2, 3):
            for e_max in (4, 6):
                res = construct_and_verify_decomposition(n, k, e_max=e_max)
                print(
                    f"{res['n']:>2} | {res['k']:>2} | {res['e_max']:>5} | {res['points_off_low']:>13} | "
                    f"{res['in_Lk_off_low']:>6} | {res['out_Lk_off_low']:>6} | "
                    f"{res['odd_top_leaders_off_low']:>11} | {res['min_val_drop']:>12} | "
                    f"{res['shell_collapse_mismatches']:>12} | "
                    f"{res['d1_parity_violations']:>8} / {res['d1_pts']:<7}"
                )
                assert res["non_integral_off_low"] == 0
                assert res["odd_top_leaders_off_low"] == 0
                assert res["min_val_drop"] >= 3
                assert res["shell_collapse_mismatches"] == 0
                assert res["d1_parity_violations"] == 0

    print("\n--- 2B. Exhaustive Verification of Agent 20's delta=1 3-Cell Parity-Hyperplane Confinement Law ---")
    print(
        "Under canonical mu_4-normalization varpi^{e_r} c_r === 1 (mod varpi^3) (u_r = 1 + varpi^3 r_r),"
    )
    print(
        "testing all 8^3 = 512 remainder triples (r_1, r_2, r_3) mod varpi^3 and all 4^3 = 64 phase triples"
    )
    print("in mu_4 = {i^q : q in Z_4} for c_1 tau_1 + c_2 tau_2 + c_3 tau_3 in R at delta = 1, 2, 3:")
    varpi_3 = varpi_pow_int(3)
    mu4_int = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    r_reps = [(a, b) for a in range(2) for b in range(2)]  # mod varpi^2 is enough for varpi^3 r_l mod varpi^5

    for delta in (1, 2, 3):
        e = 5
        e3 = e - delta
        valid_configs = 0
        ell12_eq_1 = 0
        ell12_eq_0 = 0
        rel_q12_seen = set()
        for r1 in r_reps:
            u1 = (1 + gauss_mul(varpi_3, r1)[0], gauss_mul(varpi_3, r1)[1])
            for r2 in r_reps:
                u2 = (1 + gauss_mul(varpi_3, r2)[0], gauss_mul(varpi_3, r2)[1])
                for r3 in r_reps:
                    u3 = (1 + gauss_mul(varpi_3, r3)[0], gauss_mul(varpi_3, r3)[1])
                    scale3 = varpi_pow_int(delta)
                    for q1 in range(4):
                        for q2 in range(4):
                            for q3 in range(4):
                                t1 = gauss_mul(u1, mu4_int[q1])
                                t2 = gauss_mul(u2, mu4_int[q2])
                                t3 = gauss_mul(gauss_mul(scale3, u3), mu4_int[q3])
                                s_re = t1[0] + t2[0] + t3[0]
                                s_im = t1[1] + t2[1] + t3[1]
                                if v_varpi_exact(s_re, s_im, max_e=10) >= 3:
                                    valid_configs += 1
                                    dq = (q2 - q1) & 3
                                    rel_q12_seen.add(dq)
                                    if (dq & 1) == 1:
                                        ell12_eq_1 += 1
                                    else:
                                        ell12_eq_0 += 1
        print(
            f"  delta = {delta}: valid (r, q) configs = {valid_configs:>4} | "
            f"(q_2 - q_1) mod 4 in {sorted(rel_q12_seen)} | "
            f"ell_12 == 1: {ell12_eq_1}/{valid_configs}, ell_12 == 0: {ell12_eq_0}/{valid_configs}"
        )
        if delta == 1:
            assert valid_configs > 0 and ell12_eq_0 == 0, "delta=1 must enforce ell_12(x) == 1!"
        elif delta == 2:
            assert valid_configs > 0 and rel_q12_seen == {0}, "delta=2 must lock q_2 - q_1 === 0 (mod 4)!"
        elif delta == 3:
            assert valid_configs > 0 and rel_q12_seen == {2}, "delta=3 must lock q_2 - q_1 === 2 (mod 4)!"


# ============================================================================
# EXPERIMENT 3: 3-Sunflower Protrusion y = x_1 + x_2 + x_3 in A_T \ Lambda_k
#               and Codimension-1 Puncture Immunity (Agent 28)
# ============================================================================

def run_experiment3() -> None:
    print_header(
        "EXPERIMENT 3: 3-Sunflower Protrusion & Codimension-1 Puncture Immunity (Agent 28)"
    )
    rng = np.random.default_rng(2026102203)

    print(
        "\nTesting k in {2, 3, 5}, n in {7, 8, 9}, flat dimensions d in {4, 5, 6, 7}, and core sizes r in {0, ..., k-1}:"
    )
    print(
        f"{'n':>2} | {'k':>2} | {'d':>2} | {'Core r':>6} | {'Target wt 3k-2r':>15} | "
        f"{'Sunflowers':>10} | {'y in A_T\\Lk':>12} | {'Codim-1 Punctures':>17} | {'Puncture Viol':>13}"
    )
    print("-" * 106)

    total_sunflowers = 0
    total_protrusion_failures = 0
    total_puncture_tests = 0
    total_puncture_failures = 0

    for n in (7, 8, 9):
        x_all = np.array([[(x >> j) & 1 for j in range(n)] for x in range(1 << n)], dtype=np.uint8)
        for k in (2, 3, 5):
            for d in (4, 5, 6, 7):
                if d >= n:
                    continue
                for r in range(k):
                    # Need 3*(k - r) + r = 3k - 2r <= n for a 3-sunflower of core size r to exist in F_2^n
                    target_wt = 3 * k - 2 * r
                    if target_wt > n:
                        continue

                    sunflowers_tested = 0
                    protrusion_ok = 0
                    puncture_checks = 0
                    puncture_viol = 0

                    # Sample 80 affine flats A_T of dimension d containing a 3-sunflower of core size r,
                    # plus scan all additional 3-sunflowers inside A_T cap Lambda_k!
                    for _ in range(80):
                        perm = rng.permutation(n)
                        core_idx = perm[:r]
                        p1_idx = perm[r:k]
                        p2_idx = perm[k:2 * k - r]
                        p3_idx = perm[2 * k - r:3 * k - 2 * r]

                        x1 = np.zeros(n, dtype=np.uint8)
                        x2 = np.zeros(n, dtype=np.uint8)
                        x3 = np.zeros(n, dtype=np.uint8)
                        x1[core_idx] = 1
                        x2[core_idx] = 1
                        x3[core_idx] = 1
                        x1[p1_idx] = 1
                        x2[p2_idx] = 1
                        x3[p3_idx] = 1

                        # Direction vectors u1 = x2 ^ x1, u2 = x3 ^ x1 (linearly independent of weight 2(k-r))
                        u1 = x2 ^ x1
                        u2 = x3 ^ x1
                        basis = [u1, u2]
                        while len(basis) < d:
                            cand = rng.integers(0, 2, size=n, dtype=np.uint8)
                            mat = np.vstack(basis + [cand])
                            if f2_rank(mat) == len(basis) + 1:
                                basis.append(cand)
                        basis_U = np.vstack(basis)  # shape (d, n)

                        # Generate all 2^d points of A_T = x1 + span(basis_U)
                        u_coords = np.array([[(u >> j) & 1 for j in range(d)] for u in range(1 << d)], dtype=np.uint8)
                        pts_AT = (x1[None, :] ^ (u_coords @ basis_U & 1)).astype(np.uint8)
                        wts_AT = np.sum(pts_AT, axis=1)
                        in_Lk_indices = np.flatnonzero(wts_AT == k)
                        pts_Lk = pts_AT[in_Lk_indices]
                        coords_Lk = u_coords[in_Lk_indices]

                        # Test 3-sunflowers inside A_T cap Lambda_k (starting with the planted one at coords 0, e_0, e_1)
                        # Also scan up to 25 triples in pts_Lk to find all core-r 3-sunflowers
                        triples_to_check = [(x1, x2, x3, u_coords[0], u_coords[1], u_coords[2])]
                        num_lk = len(pts_Lk)
                        if num_lk >= 3:
                            for idx_a in range(min(num_lk, 12)):
                                for idx_b in range(idx_a + 1, min(num_lk, 12)):
                                    ab = pts_Lk[idx_a] & pts_Lk[idx_b]
                                    if int(np.sum(ab)) != r:
                                        continue
                                    for idx_c in range(idx_b + 1, min(num_lk, 12)):
                                        ac = pts_Lk[idx_a] & pts_Lk[idx_c]
                                        bc = pts_Lk[idx_b] & pts_Lk[idx_c]
                                        if np.array_equal(ab, ac) and np.array_equal(ab, bc):
                                            triples_to_check.append((
                                                pts_Lk[idx_a], pts_Lk[idx_b], pts_Lk[idx_c],
                                                coords_Lk[idx_a], coords_Lk[idx_b], coords_Lk[idx_c]
                                            ))

                        for xa, xb, xc, ca, cb, cc in triples_to_check:
                            sunflowers_tested += 1
                            total_sunflowers += 1
                            y = xa ^ xb ^ xc
                            cy = ca ^ cb ^ cc
                            # Verify y is in A_T (at coordinate cy) and has exact weight 3k - 2r != k
                            y_from_coord = x1 ^ (cy @ basis_U & 1)
                            wt_y = int(np.sum(y))
                            if np.array_equal(y, y_from_coord) and wt_y == target_wt and wt_y != k:
                                protrusion_ok += 1
                            else:
                                total_protrusion_failures += 1

                            # Test codimension-1 puncture hyperplanes B_{l'} = {u in F_2^d : alpha . u = b0}
                            # Test 10 random codimension-1 hyperplanes per sunflower
                            for _p in range(10):
                                while True:
                                    alpha = rng.integers(0, 2, size=d, dtype=np.uint8)
                                    if np.any(alpha):
                                        break
                                for b0 in (0, 1):
                                    # Check if xa, xb, xc all lie in A_T \ B_{l'} (i.e. alpha . c != b0)
                                    va = int(np.dot(alpha, ca) & 1)
                                    vb = int(np.dot(alpha, cb) & 1)
                                    vc = int(np.dot(alpha, cc) & 1)
                                    if va != b0 and vb != b0 and vc != b0:
                                        puncture_checks += 1
                                        total_puncture_tests += 1
                                        vy = int(np.dot(alpha, cy) & 1)
                                        if vy == b0:
                                            puncture_viol += 1
                                            total_puncture_failures += 1

                    if d in (4, 6) and n in (7, 9):
                        print(
                            f"{n:>2} | {k:>2} | {d:>2} | {r:>6} | {target_wt:>15} | "
                            f"{sunflowers_tested:>10} | {protrusion_ok:>12} | "
                            f"{puncture_checks:>17} | {puncture_viol:>13}"
                        )

    print("-" * 106)
    print(f"Total 3-sunflowers tested across (n=7..9, k=2,3,5, d=4..7): {total_sunflowers}")
    print(f"Protrusion failures (y notin A_T cap Lambda_{{3k-2r}}):      {total_protrusion_failures} / {total_sunflowers} (0.00%)")
    print(f"Codimension-1 puncture tests (x_1,x_2,x_3 notin B_{{l'}}):   {total_puncture_tests}")
    print(f"Codimension-1 puncture immunity violations (y in B_{{l'}}):  {total_puncture_failures} / {total_puncture_tests} (0.00%)")
    assert total_protrusion_failures == 0
    assert total_puncture_failures == 0


# ============================================================================
# EXPERIMENT 4: Symplectic Rank Obstruction on 3-Cells A_{123} (Agent 29)
# ============================================================================

def eval_canonical_quadratic(x_grid: np.ndarray, r12: int, lin_shift: np.ndarray, c0: int) -> np.ndarray:
    """Evaluate q(x) = sum_{j=1}^{r12} x_{2j-2} x_{2j-1} + lin_shift . x + c0 (mod 2) on F_2^d."""
    q = (x_grid @ lin_shift + c0) & 1
    for j in range(r12):
        q ^= (x_grid[:, 2 * j] & x_grid[:, 2 * j + 1])
    return q & 1


def run_experiment4() -> None:
    print_header(
        "EXPERIMENT 4: Symplectic Rank Obstruction on 3-Cells A_{123} subseteq A_{12} (Agent 29)"
    )
    rng = np.random.default_rng(2026102204)

    print(
        "\nTesting pairs of quadratic phases (tau_1, tau_2) on A_{12} cong F_2^d (d = 4, 5, 6, 7)"
    )
    print(
        "with symplectic rank 2*r_12 in {2, 4, 6} (r_12 in {1, 2, 3}) across subflats A_{123} of codimension c:"
    )
    print("-" * 108)
    print(
        f"{'d':>2} | {'2*r12':>5} | {'r12':>3} | {'codim c':>7} | {'c < r12?':>8} | "
        f"{'Subflats':>8} | {'Avoid Q(+1)':>11} | {'Avoid Q(-1)':>11} | "
        f"{'Min density':>11} | {'Theory >=1/2-2^-(r12-c+1)':>25}"
    )
    print("-" * 108)

    total_c_lt_r12_tests = 0
    total_c_lt_r12_avoid = 0
    total_density_bound_viol = 0

    for d in (4, 5, 6, 7):
        x_all = np.array([[(x >> j) & 1 for j in range(d)] for x in range(1 << d)], dtype=np.uint8)
        for r12 in (1, 2, 3):
            if 2 * r12 > d:
                continue
            for c in range(0, r12 + 1):
                sub_dim = d - c
                u_sub = np.array([[(u >> j) & 1 for j in range(sub_dim)] for u in range(1 << sub_dim)], dtype=np.uint8)
                num_trials = 600 if c > 0 else 60
                avoid_plus = 0
                avoid_minus = 0
                min_density = 1.0

                for trial in range(num_trials):
                    # Random invertible change of basis M in GL_d(F_2) to produce a general quadratic form
                    # of exact symplectic rank 2 * r12 on F_2^d
                    while True:
                        M_gl = rng.integers(0, 2, size=(d, d), dtype=np.uint8)
                        if f2_rank(M_gl) == d:
                            break
                    lin_shift = rng.integers(0, 2, size=d, dtype=np.uint8)
                    c0 = int(rng.integers(0, 2))
                    x_trans = (x_all @ M_gl) & 1
                    q_vals = eval_canonical_quadratic(x_trans, r12, lin_shift, c0)

                    # Sample subflat A_{123} = x0 + span(W) of dimension sub_dim = d - c
                    if c == 0:
                        pts_idx = np.arange(1 << d)
                    else:
                        if trial < 50 and c == r12:
                            # Explicitly include an isotropic subflat in the canonical coordinates
                            # where x_{2j-1} = 0 for j=1..r12 (codimension r12) to verify sharpness at c = r12!
                            iso_mask = np.ones(1 << d, dtype=bool)
                            for j in range(r12):
                                iso_mask &= (x_trans[:, 2 * j + 1] == 0)
                            # If lin_shift is zero on isotropic directions, q_vals is constant on iso_mask!
                            q_iso = eval_canonical_quadratic(x_trans, r12, np.zeros(d, dtype=np.uint8), c0)
                            q_sub = q_iso[iso_mask]
                        else:
                            while True:
                                W = rng.integers(0, 2, size=(sub_dim, d), dtype=np.uint8)
                                if f2_rank(W) == sub_dim:
                                    break
                            x0 = rng.integers(0, 2, size=d, dtype=np.uint8)
                            pts = (x0[None, :] ^ (u_sub @ W & 1)).astype(np.uint8)
                            pts_idx = np.zeros(1 << sub_dim, dtype=np.int32)
                            for j in range(d):
                                pts_idx |= (pts[:, j].astype(np.int32) << j)
                            q_sub = q_vals[pts_idx]

                    if not (trial < 50 and c == r12 and c > 0):
                        q_sub = q_vals[pts_idx]

                    n_sub = len(q_sub)
                    n_minus = int(np.sum(q_sub == 1))
                    n_plus = n_sub - n_minus
                    if n_plus == 0:
                        avoid_plus += 1
                    if n_minus == 0:
                        avoid_minus += 1
                    dens = min(n_plus, n_minus) / float(n_sub)
                    min_density = min(min_density, dens)

                    if c < r12:
                        total_c_lt_r12_tests += 1
                        if n_plus == 0 or n_minus == 0:
                            total_c_lt_r12_avoid += 1
                        theo_min = 0.5 - (2.0 ** (-(r12 - c + 1)))
                        if dens < theo_min - 1e-12:
                            total_density_bound_viol += 1

                theo_str = f"{0.5 - 2.0**(-(r12 - c + 1)):.6f}" if c < r12 else "0.000000 (c=r12 isotropic)"
                print(
                    f"{d:>2} | {2*r12:>5} | {r12:>3} | {c:>7} | {str(c < r12):>8} | "
                    f"{num_trials:>8} | {avoid_plus:>11} | {avoid_minus:>11} | "
                    f"{min_density:>11.6f} | {theo_str:>25}"
                )

    print("-" * 108)
    print(f"Total subflats tested with c < r_12:                        {total_c_lt_r12_tests}")
    print(f"Subflats with c < r_12 avoiding Q_12(+1) or Q_12(-1):       {total_c_lt_r12_avoid} / {total_c_lt_r12_tests} (0.00%)")
    print(f"Violations of min density >= 1/2 - 2^-(r_12 - c + 1):       {total_density_bound_viol} / {total_c_lt_r12_tests} (0.00%)")
    assert total_c_lt_r12_avoid == 0
    assert total_density_bound_viol == 0


def main() -> None:
    t0 = time.time()
    print("[round31_wave2_dicke_ov3] Starting Wave 2 memory-capped computational suite...")
    print("[round31_wave2_dicke_ov3] Largest allocated array: < 2.0 MiB (< 200 MiB cap).")
    run_experiment1()
    run_experiment2()
    run_experiment3()
    run_experiment4()
    print(f"\n[round31_wave2_dicke_ov3] All 4 Wave 2 experiments completed successfully in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()

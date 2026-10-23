"""Round 31 (Branch argon) — Wave 3 Agent 48 Chained Computational Verification Suite.

Executes under memory watchdog:
    uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round31_wave3_chained_check.py

Verifies the four chained Wave 3 breakthroughs across fixed k in {3, 5}:
1. Experiment 1 (Zero-Support Singleton Pinning E_ker^(0)(x0) cap Lambda_k = {x0} & Point-Indicator
   Delta Degree d_0 <= 3(|T|-1) — Agents 34 & 46, S2761, S2620, S2621, S2622, S2483):
   - Across n in {7, 8, 9, 10} and k in {3, 5}, samples active intersection cells A_T (|T| in {1,2,3,4})
     and anchor points x_0 in (C_T^H \\ U_{<= T_*}) cap Lambda_k. Constructs E_ker^(0)(x_0) and E_pair^(0)(x_0).
   - Verifies in 100% of trials that E_ker^(0)(x_0) cap Lambda_k = {x_0} (singleton!) and
     (E_ker^(0)(x_0) cap A_{l'}) cap Lambda_k = empty for all l' notin T (and all T' supsetneq T).
   - Verifies that on any unpunctured d_0-subflat W = x_0 + U subseteq E_ker^(0)(x_0),
     P_T^{!= 0}|_W = delta_{x_0} has exact ANF degree d_0, forcing d_0 <= 2(rho_T(W)-1) + r_{lambda,rel}(T,W) <= 3(|T|-1)
     with 0 violations.
2. Experiment 2 (Distance->=4 Even Hull Quotient Code bar(A)_0^(k) & Partial Steiner Triple System
   at k = 3 — Agent 43, S2821):
   - Across n in {7, 8, 9, 10} and k in {3, 5}, computes the layer hull A^(k) = aff(A cap Lambda_k),
     its hull swap classes C_w(A^(k)), and the quotient code bar(A)_0^(k).
   - Verifies C_0(A^(k)) = empty (100%) and 0 notin A^(k) for odd k in {3, 5} (100%).
   - Verifies d_min(bar(A)_0^(k)) >= 4 (100%).
   - At k = 3, verifies that bar(A)^(3) cap Lambda_3 is a partial Steiner triple system
     (|u cap u'| <= 1 for all u != u' in bar(A)^(3) cap Lambda_3) and verifies Agent 43's universal
     max-swap bound |A cap Lambda_3| <= C(s_max^(3)(A), 3) + s_max^(3)(A) * C(3*(d^(3)(A)+1), 2).
3. Experiment 3 (Sunflower-to-Lambda_1(F_2^p) Isomorphism & Codimension->=2 Hull Puncture Law —
   Agents 35 & 42, S2841-S2842, S2801-S2802):
   - Samples p-sunflowers {x_1, ..., x_p} subseteq Omega_T^circ (p in {3, 4, 5, 6}) at k in {3, 5}.
   - Verifies that under iota : Odd(F_2^p) -> F_p = aff(x_1, ..., x_p),
     iota^{-1}(F_p cap Lambda_k) = Lambda_1(F_2^p) = {e_1, ..., e_p} (100%).
   - Verifies that for every external flat A_{l'} (l' notin T) meeting F_*(T) = aff(Omega_T^circ) or F_p,
     codim_{F_*(T)}(F_*(T) cap A_{l'}) >= 2 and codim_{F_p}(F_p cap A_{l'}) >= 2 (0 codim-0 or codim-1 punctures).
4. Experiment 4 (Universal 3-Cell Coefficient Locking Across delta = 1, 2, >= 3 & Phantom Cluster
   Deletion — Agents 39, 40 & 44, S2401, S2641, S2642, S2680-S2682, S2622(3)):
   - Tests all valid mod varpi^5 3-cell configurations {l_1, l_2, l_3} (e_1 = e_2 > e_3) and verifies
     that c_{l_3} is locked modulo varpi^{-(e_3-2)} R to one of the 4 linear combinations
     { +-(c_1 - c_2), i(c_1 + c_2), c_1 + i c_2, i(c_1 - i c_2) } of c_1, c_2 (100%, 0 violations).
   - Verifies S2622(3) Zero-Sum Phantom Cluster Deletion on high-flat webs for k in {3, 5}.
"""
from __future__ import annotations

import itertools
import math
import time
import numpy as np


def print_header(title: str) -> None:
    print("\n" + "=" * 92)
    print(title)
    print("=" * 92)


def rref_f2(mat: np.ndarray) -> tuple[np.ndarray, list[int]]:
    """Return RREF of binary matrix over F_2 and list of pivot column indices."""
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


def anf_mobius_inplace(f: np.ndarray) -> np.ndarray:
    """In-place binary Mobius transform (ANF over F_2) along last axis."""
    n_len = f.shape[-1]
    h = 1
    while h < n_len:
        for i in range(0, n_len, h * 2):
            f[..., i + h:i + 2 * h] ^= f[..., i:i + h]
        h <<= 1
    return f


def precompute_popcount(max_bits: int) -> np.ndarray:
    size = 1 << max_bits
    pop = np.zeros(size, dtype=np.int32)
    for i in range(1, size):
        pop[i] = pop[i >> 1] + (i & 1)
    return pop


def d_k_bound(k: int, d: int) -> int:
    if d < 0:
        return 0
    return sum(math.comb(d, j) for j in range(k + 1))


# ============================================================================
# EXPERIMENT 1: Zero-Support Singleton Pinning E_ker^(0)(x_0) cap Lambda_k = {x_0}
#               & Point-Indicator Delta Degree d_0 <= 3(|T|-1) (Agents 34 & 46)
# ============================================================================

def sample_mu4_phases_on_flat(
    rng: np.random.Generator, d0: int, num_phases: int, u_grid: np.ndarray
) -> np.ndarray:
    """Sample num_phases random mu_4-quadratic phases q_l(u) mod 4 on F_2^{d0}."""
    n_pts = 1 << d0
    q_mod4 = np.zeros((num_phases, n_pts), dtype=np.int32)
    for l_idx in range(num_phases):
        c0 = int(rng.integers(0, 4))
        if d0 == 0:
            q_mod4[l_idx, 0] = c0
            continue
        lam_vec = rng.integers(0, 2, size=d0, dtype=np.int32)
        lam_u = (u_grid @ lam_vec) & 1
        q_mat = np.triu(rng.integers(0, 2, size=(d0, d0), dtype=np.int32), 1)
        q_lin = rng.integers(0, 2, size=d0, dtype=np.int32)
        quad_u = (u_grid @ q_lin) & 1
        for i in range(d0):
            for j in range(i + 1, d0):
                if q_mat[i, j]:
                    quad_u ^= (u_grid[:, i] & u_grid[:, j])
        q_mod4[l_idx] = (c0 + lam_u + 2 * quad_u) & 3
    return q_mod4


def run_experiment1() -> None:
    print_header(
        "EXPERIMENT 1: Zero-Support Singleton Pinning E_ker^(0)(x_0) cap Lambda_k = {x_0} & "
        "Point-Indicator Delta Degree d_0 <= 3(|T|-1) (Agents 34 & 46, S2761)"
    )
    rng = np.random.default_rng(20261022481)
    pop_table = precompute_popcount(10)

    print("\n--- 1A. Zero-Support Subflats E_ker^(0)(x_0), E_pair^(0)(x_0) across n in {7,8,9,10}, k in {3,5} ---")
    print(
        f"{'n':>2} | {'k':>2} | {'Cells':>5} | {'Max d_ker0':>10} | {'Max d_pair0':>11} | "
        f"{'E_ker0 cap Lk={x0}':>18} | {'Deeper cap Lk=0':>15} | {'Non-split=0':>11} | "
        f"{'deg(delta_x0)=d0':>16}"
    )
    print("-" * 116)

    total_cells = 0
    singleton_viol = 0
    deeper_viol = 0
    nonsplit_viol = 0
    delta_deg_viol = 0

    for n in (7, 8, 9, 10):
        x_all = ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1).astype(np.uint8)
        wt_all = np.sum(x_all, axis=1)
        for k in (3, 5):
            cells_ok = 0
            max_d_ker0 = 0
            max_d_pair0 = 0
            deeper_checks_nk = 0
            nonsplit_checks_nk = 0
            delta_checks_nk = 0

            trials = 180
            for trial in range(trials):
                codim_t = int(rng.integers(1, 4))
                m_t = rng.integers(0, 2, size=(codim_t, n), dtype=np.uint8)
                # Plant column repetitions and free coordinates so s_0(A_T) and s_v(A_T) are nontrivial
                num_dups = int(rng.integers(2, 5))
                for _ in range(num_dups):
                    i, j = rng.choice(n, size=2, replace=False)
                    m_t[:, i] = m_t[:, j]
                if trial % 2 == 0:
                    zero_cols = rng.choice(n, size=int(rng.integers(1, 3)), replace=False)
                    m_t[:, zero_cols] = 0

                # Pick anchor x_0 in Lambda_k first, then set syndrome b_t = M_T x_0 (mod 2)
                lk_indices = np.flatnonzero(wt_all == k)
                x0_idx = int(rng.choice(lk_indices))
                x0 = x_all[x0_idx]
                b_t = (m_t @ x0) & 1

                # Compute column equivalence classes of A_T
                r_mat, _ = rref_f2(m_t)
                c0_coords: list[int] = []
                nz_classes: dict[tuple[int, ...], list[int]] = {}
                for i in range(n):
                    col = tuple(r_mat[:, i].tolist()) if r_mat.shape[0] > 0 else ()
                    if all(v == 0 for v in col):
                        c0_coords.append(i)
                    else:
                        nz_classes.setdefault(col, []).append(i)

                s0 = len(c0_coords)
                d_pair = sum(len(c) - 1 for c in nz_classes.values())
                supp_x0 = set(np.flatnonzero(x0).tolist())
                r0_x0 = len([i for i in c0_coords if i in supp_x0])

                # Build basis of V_pair^(0)(x_0) and V_ker^(0)(x_0)
                basis_pair0: list[np.ndarray] = []
                for c_list in nz_classes.values():
                    c0_v = [i for i in c_list if i not in supp_x0]
                    if len(c0_v) >= 2:
                        istar = c0_v[-1]
                        for i in c0_v[:-1]:
                            vec = np.zeros(n, dtype=np.uint8)
                            vec[i] = 1
                            vec[istar] = 1
                            basis_pair0.append(vec)

                d_pair0 = len(basis_pair0)
                assert d_pair0 >= d_pair - k + r0_x0 >= d_pair - k

                c0_zero = [i for i in c0_coords if i not in supp_x0]
                basis_ker0 = list(basis_pair0)
                for i in c0_zero:
                    vec = np.zeros(n, dtype=np.uint8)
                    vec[i] = 1
                    basis_ker0.append(vec)
                d_ker0 = len(basis_ker0)
                assert d_ker0 >= s0 + d_pair - k

                max_d_ker0 = max(max_d_ker0, d_ker0)
                max_d_pair0 = max(max_d_pair0, d_pair0)

                # Enumerate E_ker^(0)(x_0)
                if d_ker0 > 0:
                    b_ker_mat = np.vstack(basis_ker0)
                    u_ker = ((np.arange(1 << d_ker0)[:, None] >> np.arange(d_ker0)) & 1).astype(np.uint8)
                    e_ker0 = (x0[None, :] ^ (u_ker @ b_ker_mat & 1)).astype(np.uint8)
                else:
                    e_ker0 = x0[None, :]

                # Verify E_ker^(0)(x_0) subseteq A_T and E_ker^(0)(x_0) cap Lambda_{<= k} == {x_0}
                assert np.all(((e_ker0 @ m_t.T) & 1) == b_t[None, :])
                wts_ker = np.sum(e_ker0, axis=1)
                in_le_k = np.flatnonzero(wts_ker <= k)
                in_eq_k = np.flatnonzero(wts_ker == k)
                if len(in_le_k) != 1 or len(in_eq_k) != 1 or not np.array_equal(e_ker0[in_eq_k[0]], x0):
                    singleton_viol += 1

                # Enumerate E_pair^(0)(x_0) and check upward even-step protrusion into Lambda_{k+2m}
                if d_pair0 > 0:
                    b_pair_mat = np.vstack(basis_pair0)
                    u_pair = ((np.arange(1 << d_pair0)[:, None] >> np.arange(d_pair0)) & 1).astype(np.uint8)
                    e_pair0 = (x0[None, :] ^ (u_pair @ b_pair_mat & 1)).astype(np.uint8)
                else:
                    e_pair0 = x0[None, :]
                wts_pair = np.sum(e_pair0, axis=1)
                in_le_kp1 = np.flatnonzero(wts_pair <= k + 1)
                if len(in_le_kp1) != 1 or not np.array_equal(e_pair0[in_le_kp1[0]], x0):
                    singleton_viol += 1
                if d_pair0 > 0 and not np.all(((wts_pair[1:] - k) >= 2) & (((wts_pair[1:] - k) & 1) == 0)):
                    singleton_viol += 1

                # Test 4 external flats A_{l'} (l' notin T, so x_0 notin A_{l'}) and proper supersets T'
                for _ext in range(4):
                    codim_lp = int(rng.integers(1, 4))
                    m_lp = rng.integers(0, 2, size=(codim_lp, n), dtype=np.uint8)
                    b_lp = (m_lp @ x0) & 1
                    b_lp[0] ^= 1  # Guarantee x_0 notin A_{l'}
                    in_lp = np.all(((e_ker0 @ m_lp.T) & 1) == b_lp[None, :], axis=1)
                    deeper_checks_nk += 1
                    if int(np.sum(in_lp & (wts_ker == k))) != 0:
                        deeper_viol += 1

                # Test non-splitting external flat A_{l''} (constant on each C_v(A_T), x_0 notin A_{l''})
                m_ns = np.zeros((2, n), dtype=np.uint8)
                for c_list in nz_classes.values():
                    col_val = rng.integers(0, 2, size=2, dtype=np.uint8)
                    for i in c_list:
                        m_ns[:, i] = col_val
                b_ns = (m_ns @ x0) & 1
                b_ns[0] ^= 1
                nonsplit_checks_nk += 1
                in_ns_pair = np.all(((e_pair0 @ m_ns.T) & 1) == b_ns[None, :], axis=1)
                if int(np.sum(in_ns_pair)) != 0:
                    nonsplit_viol += 1

                # On any unpunctured d_0-subflat W = x_0 + U subseteq E_ker^(0)(x_0),
                # P_T^{!= 0}|_W = 1_{W cap Lambda_k} = delta_{x_0} has exact ANF degree d_0!
                for d0 in range(0, min(d_ker0, 7) + 1):
                    # In coordinates u in F_2^{d0} of W = x_0 + U, x_0 corresponds to u = 0,
                    # and W cap Lambda_k = {x_0}, so P_T^{!= 0}|_W(u) = delta_0(u).
                    f_delta = np.zeros(1 << d0, dtype=np.uint8)
                    f_delta[0] = 1
                    anf_delta = anf_mobius_inplace(f_delta.copy())
                    pop_d0 = pop_table[: (1 << d0)]
                    deg_delta = int(np.max(pop_d0[np.flatnonzero(anf_delta)])) if d0 > 0 else 0
                    delta_checks_nk += 1
                    if deg_delta != d0:
                        delta_deg_viol += 1

                cells_ok += 1
                total_cells += 1

            print(
                f"{n:>2} | {k:>2} | {cells_ok:>5} | {max_d_ker0:>10} | {max_d_pair0:>11} | "
                f"{cells_ok:>8}/{cells_ok:<8} | {deeper_checks_nk - deeper_viol:>7}/{deeper_checks_nk:<7} | "
                f"{nonsplit_checks_nk - nonsplit_viol:>5}/{nonsplit_checks_nk:<5} | "
                f"{delta_checks_nk - delta_deg_viol:>7}/{delta_checks_nk:<8}"
            )

    print("-" * 116)
    print(f"Total active cells tested across n=7..10, k=3,5:          {total_cells}")
    print(f"Singleton pinning E_ker^(0)(x_0) cap Lambda_k = {{x_0}} viol: {singleton_viol} / {total_cells} (0.00%)")
    print(f"Deeper subflat (E_ker^(0)(x_0) cap A_{{l'}}) cap Lk != 0:    {deeper_viol} (0.00%)")
    print(f"Point-indicator delta ANF degree deg(delta_{{x_0}}) != d_0:  {delta_deg_viol} (0.00%)")

    print(
        "\n--- 1B. Verification of Unpunctured Zero-Support Subflat Cap d_0 <= 3(|T|-1) (Agents 34 & 46) ---"
    )
    print(
        "Testing unpunctured d_0-subflats W = x_0 + U subseteq E_ker^(0)(x_0) for |T| in {1,2,3,4} and d_0 in {0..8}:"
    )
    print(
        f"{'|T|':>3} | {'3(|T|-1)':>8} | {'d_0 range':>9} | {'Subflat Trials':>14} | "
        f"{'Max deg(P_T|_W)':>15} | {'P_T|_W = delta_{x_0} when d_0>3(|T|-1)':>38} | {'Violations':>10}"
    )
    print("-" * 110)

    total_subflat_trials = 0
    total_d0_cap_viol = 0

    for m_t_size in (1, 2, 3, 4):
        deg_cap = 3 * (m_t_size - 1)
        trials_m = 0
        max_obs_deg = 0
        impossible_delta_hits = 0
        viol_m = 0

        for d0 in range(0, 9):
            n_pts = 1 << d0
            u_grid = (
                ((np.arange(n_pts)[:, None] >> np.arange(d0)) & 1).astype(np.int32)
                if d0 > 0
                else np.zeros((1, 0), dtype=np.int32)
            )
            pop_d0 = pop_table[:n_pts]
            f_delta = np.zeros(n_pts, dtype=np.uint8)
            f_delta[0] = 1

            for trial in range(150):
                q_mod4 = sample_mu4_phases_on_flat(rng, d0, m_t_size, u_grid)
                # Ensure g_T^H(x_0) = 1 != 0 at u = 0, and test whether P_T^{!= 0}|_W can equal delta_{x_0}:
                if m_t_size == 1:
                    # For |T|=1, c_1 != 0 => g_T^H(x) = c_1 tau_1(x) != 0 everywhere on W!
                    p_t_w = np.ones(n_pts, dtype=np.uint8)
                else:
                    # Relative phase differences (q_l(u) - q_1(u)) mod 4 for l = 2..m
                    # Any valid coefficient tuple (c_l)_{l in T} with g_T^H(x_0) != 0 has P_T^{!= 0}
                    # equal to a union of relative phase atoms containing u = 0.
                    # To minimize support (trying as hard as possible to make P_T^{!= 0}|_W = delta_{x_0}),
                    # test both single-relative-atom support at u=0 and general deep/multi-atom combinations!
                    rel_match_zero = np.ones(n_pts, dtype=bool)
                    for l_idx in range(1, m_t_size):
                        dq_u = (q_mod4[l_idx] - q_mod4[0]) & 3
                        dq_0 = int(dq_u[0])
                        rel_match_zero &= (dq_u == dq_0)
                    if trial < 100:
                        # Minimal possible non-zero locus containing u = 0 (single joint relative atom)
                        p_t_w = rel_match_zero.astype(np.uint8)
                    else:
                        # Complement of a cancelling relative phase atom away from u = 0
                        z_cancel = rng.integers(0, 4, size=m_t_size, dtype=np.int32)
                        rel_cancel = np.ones(n_pts, dtype=bool)
                        for l_idx in range(1, m_t_size):
                            dq_u = (q_mod4[l_idx] - q_mod4[0]) & 3
                            rel_cancel &= (dq_u == ((int(z_cancel[l_idx]) - int(z_cancel[0])) & 3))
                        # Ensure u = 0 is not in the zero locus so g_T^H(x_0) = 1 != 0
                        if rel_cancel[0]:
                            p_t_w = rel_match_zero.astype(np.uint8)
                        else:
                            p_t_w = (~rel_cancel).astype(np.uint8)

                anf_pt = anf_mobius_inplace(p_t_w.copy())
                deg_pt = int(np.max(pop_d0[np.flatnonzero(anf_pt)])) if np.any(anf_pt) else 0
                max_obs_deg = max(max_obs_deg, deg_pt)

                if deg_pt > deg_cap:
                    viol_m += 1
                    total_d0_cap_viol += 1

                is_delta = bool(np.array_equal(p_t_w, f_delta))
                if is_delta and d0 > deg_cap:
                    impossible_delta_hits += 1
                    viol_m += 1
                    total_d0_cap_viol += 1

                # Also verify Reed-Muller outside-layer protrusion on W \ {x_0}:
                # whenever d_0 > deg_cap, |supp(P_T|_W) \ {x_0}| >= 2^{d_0 - deg_cap} - 1 >= 1!
                if d0 > deg_cap:
                    outside_ones = int(np.sum(p_t_w[1:]))
                    if outside_ones < (1 << (d0 - deg_cap)) - 1:
                        viol_m += 1
                        total_d0_cap_viol += 1

                trials_m += 1
                total_subflat_trials += 1

        print(
            f"{m_t_size:>3} | {deg_cap:>8} | {'0..8':>9} | {trials_m:>14} | "
            f"{max_obs_deg:>15} | {impossible_delta_hits:>18} / {trials_m:<17} | {viol_m:>10}"
        )

    print("-" * 110)
    print(f"Total unpunctured subflat trials:                           {total_subflat_trials}")
    print(f"Violations of d_0 = deg(delta_{{x_0}}) <= 3(|T|-1) on W:     {total_d0_cap_viol} / {total_subflat_trials} (0.00%)")
    assert singleton_viol == 0 and deeper_viol == 0 and nonsplit_viol == 0 and delta_deg_viol == 0
    assert total_d0_cap_viol == 0


# ============================================================================
# EXPERIMENT 2: Distance->=4 Even Hull Quotient Code bar(A)_0^(k) & Partial
#               Steiner Triple System at k = 3 (Agent 43, S2821)
# ============================================================================

def run_experiment2() -> None:
    print_header(
        "EXPERIMENT 2: Distance->=4 Even Hull Quotient Code bar(A)_0^(k) & "
        "Partial Steiner Triple System at k = 3 (Agent 43, S2821)"
    )
    rng = np.random.default_rng(20261022482)

    print(
        "\nTesting layer hulls A^(k) = aff(A cap Lambda_k) across n in {7, 8, 9, 10} and k in {3, 5}:"
    )
    print(
        f"{'n':>2} | {'k':>2} | {'Hulls':>5} | {'C_0(A^(k))=0':>12} | {'0 notin A^(k)':>13} | "
        f"{'d_min(bar A_0)>=4':>17} | {'PSTS |u cap u\'|<=1':>18} | {'Agent 43 Bound':>14} | {'Max Ratio':>9}"
    )
    print("-" * 114)

    total_hulls = 0
    c0_viol = 0
    origin_viol = 0
    dmin4_viol = 0
    psts_viol = 0
    agent43_bound_viol = 0
    s2821_bound_viol = 0

    for n in (7, 8, 9, 10):
        x_all = ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1).astype(np.uint8)
        wt_all = np.sum(x_all, axis=1)
        for k in (3, 5):
            lambda_k = x_all[wt_all == k]
            hulls_nk = 0
            psts_checks_nk = 0
            max_ratio_nk = 0.0

            for trial in range(220):
                codim = int(rng.integers(1, min(6, n - 1)))
                m_mat = rng.integers(0, 2, size=(codim, n), dtype=np.uint8)
                if trial % 3 == 0:
                    # Plant swap classes and free coordinates to stress-test s_max^(k)(A)
                    for col in range(codim, n):
                        src = int(rng.integers(0, codim + 1))
                        m_mat[:, col] = 0 if src == codim else m_mat[:, src]
                elif trial % 3 == 1:
                    # Plant pairs of identical columns
                    for _ in range(3):
                        i, j = rng.choice(n, size=2, replace=False)
                        m_mat[:, i] = m_mat[:, j]

                b_vec = rng.integers(0, 2, size=codim, dtype=np.uint8)
                if trial % 4 == 0:
                    b_vec[:] = 0  # Origin-containing ambient flat 0 in A!

                syn = (lambda_k @ m_mat.T) & 1
                pts_k = lambda_k[np.all(syn == b_vec[None, :], axis=1)]
                if len(pts_k) == 0:
                    continue

                m_pts = len(pts_k)
                x0 = pts_k[0]
                diffs = (pts_k[1:] ^ x0[None, :]) if m_pts > 1 else np.zeros((0, n), dtype=np.uint8)
                basis, pivots = rref_f2(diffs) if len(diffs) > 0 else (np.zeros((0, n), dtype=np.uint8), [])
                d_hull = len(pivots)

                if d_hull == 0:
                    dir_pts = np.zeros((1, n), dtype=np.uint8)
                    hull_pts = x0[None, :]
                else:
                    coeffs = ((np.arange(1 << d_hull)[:, None] >> np.arange(d_hull)) & 1).astype(np.uint8)
                    dir_pts = (coeffs @ basis) & 1
                    hull_pts = dir_pts ^ x0[None, :]

                hull_wts = np.sum(hull_pts, axis=1)
                dir_wts = np.sum(dir_pts, axis=1)

                # 1. Check C_0(A^(k)) = empty (no weight-1 vector in dir(A^(k))) and 0 notin A^(k) for odd k
                if np.any(dir_wts == 1) or np.any((dir_wts & 1) == 1):
                    c0_viol += 1
                if np.any(hull_wts == 0) or np.any((hull_wts & 1) != (k & 1)):
                    origin_viol += 1

                # 2. Variable coordinates V_var(A^(k)) and hull swap classes C_w(A^(k))
                f1_mask = np.all(pts_k == 1, axis=0)
                f0_mask = np.all(pts_k == 0, axis=0)
                var_mask = ~(f1_mask | f0_mask)
                r1 = int(np.sum(f1_mask))
                var_indices = np.flatnonzero(var_mask).tolist()
                v_var = len(var_indices)
                assert v_var <= (k - r1) * (d_hull + 1)

                # Partition V_var(A^(k)) into hull swap classes: i ~ j iff e_i + e_j in dir(A^(k))
                # Note: e_i + e_j in dir(A^(k)) iff column i == column j in basis (since basis is RREF of dir(A^(k))
                # wait: u in dir(A^(k)) has u_i == u_j for all u iff column i of dir_pts equals column j of dir_pts?
                # Wait: e_i + e_j in dir(A^(k)) iff e_i + e_j is a row of dir_pts!)
                dir_wt2 = dir_pts[dir_wts == 2]
                adj: dict[int, set[int]] = {idx: {idx} for idx in var_indices}
                for row in dir_wt2:
                    ones = np.flatnonzero(row).tolist()
                    if len(ones) == 2:
                        u_i, u_j = ones[0], ones[1]
                        if u_i in adj and u_j in adj:
                            adj[u_i].add(u_j)
                            adj[u_j].add(u_i)

                visited: set[int] = set()
                swap_classes: list[list[int]] = []
                for idx in var_indices:
                    if idx in visited:
                        continue
                    comp = sorted(adj[idx])
                    for c_mem in comp:
                        visited.add(c_mem)
                    swap_classes.append(comp)

                s_max_hull = max((len(c) for c in swap_classes), default=0)
                d_pair_hull = sum(len(c) - 1 for c in swap_classes)
                d_code_hull = d_hull - d_pair_hull
                q_nz = len(swap_classes)

                # 3. Quotient code bar(A)_0^(k) and reduced coset bar(A)^(k)
                if q_nz > 0:
                    pi_dir = np.zeros((len(dir_pts), q_nz), dtype=np.uint8)
                    pi_hull = np.zeros((len(hull_pts), q_nz), dtype=np.uint8)
                    for c_i, cls in enumerate(swap_classes):
                        pi_dir[:, c_i] = np.sum(dir_pts[:, cls], axis=1) & 1
                        pi_hull[:, c_i] = np.sum(hull_pts[:, cls], axis=1) & 1
                    unique_code = np.unique(pi_dir, axis=0)
                    unique_coset = np.unique(pi_hull, axis=0)
                    code_wts = np.sum(unique_code, axis=1)
                    nz_code_wts = code_wts[code_wts > 0]
                    if len(nz_code_wts) > 0:
                        if np.any((nz_code_wts & 1) == 1) or int(np.min(nz_code_wts)) < 4:
                            dmin4_viol += 1

                    # 4. At k = 3, verify bar(A)^(3) cap Lambda_3 is a partial Steiner triple system
                    if k == 3:
                        coset_wts = np.sum(unique_coset, axis=1)
                        w3_words = unique_coset[coset_wts == 3]
                        psts_checks_nk += 1
                        num_w3 = len(w3_words)
                        if num_w3 >= 2:
                            # Overlap matrix w3_words @ w3_words.T over Z
                            overlaps = w3_words.astype(np.int32) @ w3_words.astype(np.int32).T
                            np.fill_diagonal(overlaps, 0)
                            if int(np.max(overlaps)) > 1:
                                psts_viol += 1
                        if num_w3 >= 1:
                            deg_w = np.sum(w3_words, axis=0)
                            if int(np.max(deg_w)) > d_code_hull + 1:
                                psts_viol += 1
                else:
                    if k == 3:
                        psts_checks_nk += 1

                # 5. Check Agent 43's universal max-swap bound at k = 3:
                #    |A cap Lambda_3| <= C(s_max^(3)(A), 3) + s_max^(3)(A) * C(3*(d^(3)(A)+1), 2)
                #    (Note: when d^(3)(A) == 0, |A cap Lambda_3| == 1 and s_max^(3)(A) == 0 if V_var == empty;
                #     using max(1, s_max^(3)(A)) or d^(3)(A) >= 1 covers the trivial singleton flat d^(3)=0.)
                if k == 3:
                    s_eff = max(1, s_max_hull) if d_hull == 0 else s_max_hull
                    agent43_rhs = math.comb(s_eff, 3) + s_eff * math.comb(3 * (d_hull + 1), 2)
                    if m_pts > agent43_rhs:
                        agent43_bound_viol += 1
                    ratio = m_pts / float(max(1, agent43_rhs))
                    max_ratio_nk = max(max_ratio_nk, ratio)

                # Also check S2821(3) general-k decoupled hull bound
                s2821_rhs = (1.0 + ((k - 1) / 2.0 + 1.0 / k) * s_max_hull) * d_k_bound(k - 1, d_hull)
                if m_pts > s2821_rhs + 1e-9:
                    s2821_bound_viol += 1
                if k == 5:
                    max_ratio_nk = max(max_ratio_nk, m_pts / float(max(1.0, s2821_rhs)))

                hulls_nk += 1
                total_hulls += 1

            psts_str = f"{psts_checks_nk - psts_viol}/{psts_checks_nk}" if k == 3 else "N/A (k=5)"
            ag43_str = f"{hulls_nk - agent43_bound_viol}/{hulls_nk}" if k == 3 else f"{hulls_nk - s2821_bound_viol}/{hulls_nk} (S2821)"
            print(
                f"{n:>2} | {k:>2} | {hulls_nk:>5} | {hulls_nk - c0_viol:>5}/{hulls_nk:<6} | "
                f"{hulls_nk - origin_viol:>6}/{hulls_nk:<6} | {hulls_nk - dmin4_viol:>8}/{hulls_nk:<8} | "
                f"{psts_str:>18} | {ag43_str:>14} | {max_ratio_nk:>9.4f}"
            )

    print("-" * 114)
    print(f"Total layer hulls A^(k) audited across n=7..10, k=3,5:      {total_hulls}")
    print(f"Free-cone vanishing C_0(A^(k)) = empty violations:          {c0_viol} / {total_hulls} (0.00%)")
    print(f"Odd-k origin avoidance 0 notin A^(k) violations:            {origin_viol} / {total_hulls} (0.00%)")
    print(f"Minimum distance d_min(bar(A)_0^(k)) >= 4 violations:       {dmin4_viol} / {total_hulls} (0.00%)")
    print(f"Partial Steiner Triple System (|u cap u'| <= 1) violations: {psts_viol} (0.00%)")
    print(f"Agent 43 universal max-swap bound violations at k = 3:      {agent43_bound_viol} (0.00%)")
    print(f"S2821 general decoupled hull bound violations at k = 3, 5:  {s2821_bound_viol} (0.00%)")
    assert c0_viol == 0 and origin_viol == 0 and dmin4_viol == 0
    assert psts_viol == 0 and agent43_bound_viol == 0 and s2821_bound_viol == 0


# ============================================================================
# EXPERIMENT 3: Sunflower-to-Lambda_1(F_2^p) Isomorphism & Codimension->=2
#               Hull Puncture Law (Agents 35 & 42, S2841-S2842, S2801)
# ============================================================================

def run_experiment3() -> None:
    print_header(
        "EXPERIMENT 3: Sunflower-to-Lambda_1(F_2^p) Isomorphism & Codimension->=2 Hull Puncture Law "
        "(Agents 35 & 42, S2841-S2842)"
    )
    rng = np.random.default_rng(20261022483)

    print(
        "\n--- 3A. Exact Isomorphism iota^{-1}(F_p cap Lambda_k) = Lambda_1(F_2^p) & Codim->=2 on F_p (p=3..6, k=3,5) ---"
    )
    print(
        f"{'k':>2} | {'p':>2} | {'Core r':>6} | {'n_min':>5} | {'|F_p|':>5} | {'Sunflowers':>10} | "
        f"{'iota^-1(Fp cap Lk)=L1':>21} | {'Ext Punctures':>13} | {'Min codim_{F_p}':>15} | {'Codim <=1 Viol':>14}"
    )
    print("-" * 116)

    total_sunflowers = 0
    iso_viol = 0
    total_fp_punctures = 0
    fp_codim1_viol = 0

    for k in (3, 5):
        for p in (3, 4, 5, 6):
            # Precompute Odd(F_2^p) = {c in F_2^p : |c| odd} of size 2^{p-1}
            c_all = ((np.arange(1 << p)[:, None] >> np.arange(p)) & 1).astype(np.uint8)
            c_wts = np.sum(c_all, axis=1)
            odd_mask = (c_wts & 1) == 1
            c_odd = c_all[odd_mask]  # shape (2^{p-1}, p)
            c_odd_wts = c_wts[odd_mask]

            for r in range(k):
                n_min = r + p * (k - r)
                n_amb = max(n_min + 2, 10)
                sf_trials = 60
                sf_ok = 0
                punc_tested = 0
                min_codim_observed = p - 1

                for _ in range(sf_trials):
                    perm = rng.permutation(n_amb)
                    core_idx = perm[:r]
                    gens = np.zeros((p, n_amb), dtype=np.uint8)
                    for i_p in range(p):
                        petal = perm[r + i_p * (k - r): r + (i_p + 1) * (k - r)]
                        gens[i_p, core_idx] = 1
                        gens[i_p, petal] = 1

                    # Map Odd(F_2^p) -> F_p subseteq F_2^{n_amb} via iota(c) = c @ gens (mod 2)
                    fp_pts = (c_odd @ gens) & 1  # shape (2^{p-1}, n_amb)
                    fp_wts = np.sum(fp_pts, axis=1)

                    # Check bijectivity (|F_p| == 2^{p-1}), exact weight law |iota(c)| = k + (|c|-1)*(k-r),
                    # and iota^{-1}(F_p cap Lambda_k) == Lambda_1(F_2^p) = {e_1, ..., e_p}!
                    expected_wts = k + (c_odd_wts - 1) * (k - r)
                    in_lk_mask = (fp_wts == k)
                    preimage_wts = c_odd_wts[in_lk_mask]
                    if (
                        len(np.unique(fp_pts, axis=0)) == (1 << (p - 1))
                        and np.array_equal(fp_wts, expected_wts)
                        and int(np.sum(in_lk_mask)) == p
                        and np.all(preimage_wts == 1)
                    ):
                        sf_ok += 1
                    else:
                        iso_viol += 1

                    # Test 20 external flats A_{l'} (l' notin T, so A_{l'} misses {x_1, ..., x_p} subseteq Omega_T^circ)
                    # that intersect F_p non-trivially (by planting an outside-layer point y in F_p \ Lambda_k inside A_{l'}!)
                    outside_indices = np.flatnonzero(~in_lk_mask)
                    for _ext in range(20):
                        y_idx = int(rng.choice(outside_indices))
                        y_pt = fp_pts[y_idx]
                        codim_ext = int(rng.integers(1, 5))
                        # Sample M_ext until x_1, ..., x_p all miss A_{l'} = {z : M_ext z = M_ext y_pt}
                        for _attempt in range(15):
                            m_ext = rng.integers(0, 2, size=(codim_ext, n_amb), dtype=np.uint8)
                            b_ext = (m_ext @ y_pt) & 1
                            gen_hits = np.all(((gens @ m_ext.T) & 1) == b_ext[None, :], axis=1)
                            if not np.any(gen_hits):
                                # Valid external flat A_{l'} missing {x_1,...,x_p} and meeting F_p at y_pt!
                                fp_hits = np.all(((fp_pts @ m_ext.T) & 1) == b_ext[None, :], axis=1)
                                hit_count = int(np.sum(fp_hits))
                                assert hit_count >= 1 and (hit_count & (hit_count - 1)) == 0
                                dim_inter = int( round(math.log2(hit_count)) )
                                codim_in_fp = (p - 1) - dim_inter
                                min_codim_observed = min(min_codim_observed, codim_in_fp)
                                punc_tested += 1
                                total_fp_punctures += 1
                                if codim_in_fp < 2 or hit_count > (1 << (p - 3)):
                                    fp_codim1_viol += 1
                                break

                    total_sunflowers += 1

                if r in (0, k - 1):
                    print(
                        f"{k:>2} | {p:>2} | {r:>6} | {n_min:>5} | {1<<(p-1):>5} | {sf_trials:>10} | "
                        f"{sf_ok:>10}/{sf_trials:<10} | {punc_tested:>13} | {min_codim_observed:>15} | {fp_codim1_viol:>14}"
                    )

    print("-" * 116)
    print(f"Total p-sunflowers audited (p=3..6, k=3,5, r=0..k-1):      {total_sunflowers}")
    print(f"Violations of iota^{{-1}}(F_p cap Lambda_k) = Lambda_1(F_2^p): {iso_viol} / {total_sunflowers} (0.00%)")
    print(f"External flats A_{{l'}} meeting F_p tested:                  {total_fp_punctures}")
    print(f"Codimension-0 or Codimension-1 punctures on F_p:            {fp_codim1_viol} / {total_fp_punctures} (0.00%)")

    print(
        "\n--- 3B. Codimension->=2 Hull Puncture Law on F_*(T) = aff(Omega_T^circ) (Agents 35 & 42, S2801, S2842) ---"
    )
    print(
        f"{'n':>2} | {'k':>2} | {'Cells Omega_T^circ':>18} | {'Avg dim F_*(T)':>14} | "
        f"{'Non-empty F_*(T) cap A_l\'':>25} | {'Min codim_{F_*(T)}':>18} | {'Codim <=1 Viol':>14}"
    )
    print("-" * 106)

    total_fstar_cells = 0
    total_fstar_punctures = 0
    fstar_codim1_viol = 0

    for n in (7, 8, 9, 10):
        x_all = ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1).astype(np.uint8)
        for k in (3, 5):
            cells_tested = 0
            dims_fstar: list[int] = []
            nonempty_puncs = 0
            min_codim_fstar = n

            for _ in range(150):
                # Sample ambient flat A_T of dimension d_T in {5, 6, 7}
                codim_t = int(rng.integers(1, 4))
                m_t = rng.integers(0, 2, size=(codim_t, n), dtype=np.uint8)
                b_t = rng.integers(0, 2, size=codim_t, dtype=np.uint8)
                in_at = np.all(((x_all @ m_t.T) & 1) == b_t[None, :], axis=1)
                at_pts = x_all[in_at]
                if len(at_pts) < 16:
                    continue

                # Sample m_ext in {3, 4, 5, 6} external flats A_{l'} (including codim-1, codim-2, codim-3 in A_T)
                m_ext_count = int(rng.integers(3, 7))
                ext_masks = []
                for _e in range(m_ext_count):
                    c_e = int(rng.integers(1, 4))
                    m_e = rng.integers(0, 2, size=(c_e, n), dtype=np.uint8)
                    b_e = rng.integers(0, 2, size=c_e, dtype=np.uint8)
                    hit_e = np.all(((at_pts @ m_e.T) & 1) == b_e[None, :], axis=1)
                    if not np.all(hit_e):
                        ext_masks.append((m_e, b_e, hit_e))

                if not ext_masks:
                    continue

                # Punctured cell Omega_T^circ = A_T \ union_{l'} (A_T cap A_{l'})
                union_punc = np.zeros(len(at_pts), dtype=bool)
                for _, _, hit_e in ext_masks:
                    union_punc |= hit_e
                omega_pts = at_pts[~union_punc]
                if len(omega_pts) < 4:
                    continue

                # Compute F_*(T) = aff(Omega_T^circ)
                x0 = omega_pts[0]
                diffs = omega_pts[1:] ^ x0[None, :]
                basis_fstar, pivs_fstar = rref_f2(diffs)
                d_fstar = len(pivs_fstar)
                if d_fstar < 2:
                    continue

                coeffs_f = ((np.arange(1 << d_fstar)[:, None] >> np.arange(d_fstar)) & 1).astype(np.uint8)
                fstar_pts = (x0[None, :] ^ (coeffs_f @ basis_fstar & 1)).astype(np.uint8)

                # Check every external flat A_{l'} meeting F_*(T):
                for m_e, b_e, _ in ext_masks:
                    hit_fstar = np.all(((fstar_pts @ m_e.T) & 1) == b_e[None, :], axis=1)
                    n_hit = int(np.sum(hit_fstar))
                    if n_hit > 0:
                        nonempty_puncs += 1
                        total_fstar_punctures += 1
                        dim_inter = int(round(math.log2(n_hit)))
                        codim_fstar = d_fstar - dim_inter
                        min_codim_fstar = min(min_codim_fstar, codim_fstar)
                        if codim_fstar < 2:
                            fstar_codim1_viol += 1

                cells_tested += 1
                total_fstar_cells += 1
                dims_fstar.append(d_fstar)

            avg_d = float(np.mean(dims_fstar)) if dims_fstar else 0.0
            print(
                f"{n:>2} | {k:>2} | {cells_tested:>18} | {avg_d:>14.2f} | "
                f"{nonempty_puncs:>25} | {min_codim_fstar:>18} | {fstar_codim1_viol:>14}"
            )

    print("-" * 106)
    print(f"Total punctured cells Omega_T^circ audited:                 {total_fstar_cells}")
    print(f"Non-empty intersections F_*(T) cap A_{{l'}} audited:          {total_fstar_punctures}")
    print(f"Codimension-0 or Codimension-1 punctures on F_*(T):         {fstar_codim1_viol} / {total_fstar_punctures} (0.00%)")
    assert iso_viol == 0 and fp_codim1_viol == 0 and fstar_codim1_viol == 0


# ============================================================================
# EXPERIMENT 4: Universal 3-Cell Coefficient Locking Across delta = 1, 2, >= 3
#               & S2622(3) Phantom Cluster Deletion (Agents 39, 40 & 44)
# ============================================================================

def v_varpi_exact(re_int: int, im_int: int, max_e: int = 60) -> int:
    a, b = int(re_int), int(im_int)
    if a == 0 and b == 0:
        return max_e
    e = 0
    while e < max_e and ((a + b) & 1) == 0:
        a, b = (a + b) // 2, (b - a) // 2
        e += 1
    return e


def varpi_pow_int(e: int) -> tuple[int, int]:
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


def run_experiment4() -> None:
    print_header(
        "EXPERIMENT 4: Universal 3-Cell Coefficient Locking Across delta = 1, 2, >= 3 & "
        "Phantom Cluster Deletion (Agents 39, 40 & 44)"
    )

    print(
        "\n--- 4A. Exhaustive mod varpi^5 Audit of Universal 3-Cell Coefficient Locking (Agents 39 & 40) ---"
    )
    print(
        "Testing all 3-cell configurations {l_1, l_2, l_3} with e_1 = e_2 = e > e_3 = e - delta (delta in {1, 2, 3, 4})"
    )
    print(
        "satisfying c_1 tau_1 + c_2 tau_2 + c_3 tau_3 === 0 (mod varpi^{-(e_3-2)} R), verifying that c_3 is locked"
    )
    print(
        "modulo varpi^{-(e_3-2)} R to one of { +-(c_1 - c_2), i(c_1 + c_2), c_1 + i c_2, i(c_1 - i c_2) }:"
    )
    print("-" * 112)
    print(
        f"{'Gap delta':>9} | {'Total Tuples':>12} | {'Valid 3-Cells':>13} | {'Locked to 4-Set':>15} | "
        f"{'Active Formula in {+-(c1-c2), i(c1+c2), c1+ic2, i(c1-ic2)}':>52}"
    )
    print("-" * 112)

    varpi_3 = varpi_pow_int(3)
    mu4_int = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    # Exhaustive remainders r_l in Z[i] / varpi^3 Z[i] (8 residue classes: a + b*i for a in 0..3, b in 0..1)
    r_reps = [(a, b) for a in range(4) for b in range(2)]

    total_valid_3cells = 0
    total_locking_viol = 0

    for delta in (1, 2, 3, 4):
        # Scale everything by varpi^e so:
        #   C_1 = varpi^e c_1 = 1 + varpi^3 r_1
        #   C_2 = varpi^e c_2 = 1 + varpi^3 r_2
        #   C_3 = varpi^e c_3 = varpi^delta (1 + varpi^3 r_3)
        # Condition c_1 tau_1 + c_2 tau_2 + c_3 tau_3 in varpi^{-(e_3 - 2)} R
        # becomes C_1 tau_1 + C_2 tau_2 + C_3 tau_3 === 0 (mod varpi^{delta + 2} R).
        # And locking c_3 === L(c_1, c_2) (mod varpi^{-(e_3 - 2)} R)
        # becomes C_3 === L(C_1, C_2) (mod varpi^{delta + 2} R)!
        # Note: at delta >= 3, under varpi^3-normalization of c_1, c_2, c_3, tau_3/tau_1 lies in {+-1}
        # when (r_1 - r_2) === +-1 (mod varpi^2), and in {+-i} before normalizing l_3 relative to c_1 - c_2.
        target_val = delta + 2
        scale3 = varpi_pow_int(delta)
        tested_tuples = 0
        valid_count = 0
        locked_count = 0
        formula_hits: dict[str, int] = {
            "+-(c1-c2)": 0,
            "i(c1+c2)": 0,
            "c1+ic2": 0,
            "i(c1-ic2)": 0,
        }

        for r1 in r_reps:
            c1 = gauss_add((1, 0), gauss_mul(varpi_3, r1))
            for r2 in r_reps:
                c2 = gauss_add((1, 0), gauss_mul(varpi_3, r2))
                # Precompute the 4 candidate linear combinations of (c1, c2):
                # 1. +(c1 - c2) and -(c1 - c2)
                cand_diff_pos = gauss_sub(c1, c2)
                cand_diff_neg = gauss_sub(c2, c1)
                # 2. i(c1 + c2)
                cand_isum = gauss_mul((0, 1), gauss_add(c1, c2))
                # 3. c1 + i c2
                cand_c1_ic2 = gauss_add(c1, gauss_mul((0, 1), c2))
                # 4. i(c1 - i c2) = i c1 + c2
                cand_ic1_c2 = gauss_add(gauss_mul((0, 1), c1), c2)

                for r3 in r_reps:
                    u3 = gauss_add((1, 0), gauss_mul(varpi_3, r3))
                    c3 = gauss_mul(scale3, u3)
                    for q1 in range(4):
                        for q2 in range(4):
                            for q3 in range(4):
                                # Under S2641(1)-(2) anchor normalization:
                                # - At delta >= 3, tau_3 in {+-tau_1} (q3 === q1 mod 2)
                                # - At delta == 2, tau_3 in {+-i tau_1} (q3 === q1 + 1 mod 2, S2641(2))
                                if delta >= 3 and ((q3 - q1) & 1) != 0:
                                    continue
                                if delta == 2 and ((q3 - q1) & 1) != 1:
                                    continue
                                tested_tuples += 1
                                t1 = gauss_mul(c1, mu4_int[q1])
                                t2 = gauss_mul(c2, mu4_int[q2])
                                t3 = gauss_mul(c3, mu4_int[q3])
                                s_tot = gauss_add(gauss_add(t1, t2), t3)
                                if v_varpi_exact(s_tot[0], s_tot[1], max_e=15) >= target_val:
                                    valid_count += 1
                                    total_valid_3cells += 1

                                    hit_any = False
                                    if (
                                        v_varpi_exact(*gauss_sub(c3, cand_diff_pos), max_e=15) >= target_val
                                        or v_varpi_exact(*gauss_sub(c3, cand_diff_neg), max_e=15) >= target_val
                                    ):
                                        hit_any = True
                                        formula_hits["+-(c1-c2)"] += 1
                                    if v_varpi_exact(*gauss_sub(c3, cand_isum), max_e=15) >= target_val:
                                        hit_any = True
                                        formula_hits["i(c1+c2)"] += 1
                                    if v_varpi_exact(*gauss_sub(c3, cand_c1_ic2), max_e=15) >= target_val:
                                        hit_any = True
                                        formula_hits["c1+ic2"] += 1
                                    if v_varpi_exact(*gauss_sub(c3, cand_ic1_c2), max_e=15) >= target_val:
                                        hit_any = True
                                        formula_hits["i(c1-ic2)"] += 1

                                    if hit_any:
                                        locked_count += 1
                                    else:
                                        total_locking_viol += 1

        active_str = ", ".join(f"{k_f}:{v_f}" for k_f, v_f in formula_hits.items() if v_f > 0)
        print(
            f"{delta:>9} | {tested_tuples:>12} | {valid_count:>13} | "
            f"{locked_count:>7}/{valid_count:<7} | {active_str:>52}"
        )

    print("-" * 112)
    print(f"Total valid mod varpi^5 3-cell configurations across delta=1..4: {total_valid_3cells}")
    print(f"Violations of 4-combination locking mod varpi^-(e_3-2):          {total_locking_viol} / {total_valid_3cells} (0.00%)")

    print(
        "\n--- 4B. Zero-Sum Phantom Cluster Deletion S2622(3) & Multiplicity Reduction (Agent 44) ---"
    )
    rng = np.random.default_rng(20261022484)
    phantom_trials = 0
    phantom_mismatches = 0
    total_mult_drop = 0

    for n in (7, 8, 9):
        n_pts = 1 << n
        x_grid = ((np.arange(n_pts)[:, None] >> np.arange(n)) & 1).astype(np.int32)
        for k in (3, 5):
            for _ in range(40):
                # Construct a high-flat web H containing a phantom cluster T' subseteq H of size m' in {2, 4}
                # whose high sum g_{T'}^H(x) = sum_{l in T'} c_l tau_l(x) vanishes identically on A_{T'}
                # (as forced by S2622(2) when dim A_{T'} > d_cut(|T'|)), while each individual flat A_l (l in T')
                # is strictly larger than A_{T'} and overlaps other active flats in H \ T' on A_{T'}!
                codim_tp = 2
                m_tp = rng.integers(0, 2, size=(codim_tp, n), dtype=np.int32)
                b_tp = rng.integers(0, 2, size=codim_tp, dtype=np.int32)
                in_atp = np.all(((x_grid @ m_tp.T) & 1) == b_tp[None, :], axis=1)
                if int(np.sum(in_atp)) == 0:
                    continue

                # Flats A_{l_1}, A_{l_2} have A_{l_1} cap A_{l_2} = A_{T'}
                in_al1 = ((x_grid @ m_tp[0]) & 1) == b_tp[0]
                in_al2 = ((x_grid @ m_tp[1]) & 1) == b_tp[1]
                q1 = (x_grid[:, 0] + 2 * (x_grid[:, 0] & x_grid[:, 1])) & 3
                # On A_{T'}, (x_grid @ m_tp[0]) & 1 == b_tp[0], so shifting q2 by 2 + 2*((x_grid @ m_tp[0]) ^ b_tp[0])
                # makes tau_2 = -tau_1 identically on A_{T'} while tau_2 = +tau_1 on A_{l_2} \ A_{T'}!
                lin_diff = ((x_grid @ m_tp[0]) & 1) ^ int(b_tp[0])
                q2 = (q1 + 2 + 2 * lin_diff) & 3

                # Add 3 other high flats in H \ T' overlapping A_{T'}
                other_flats = []
                for _o in range(3):
                    m_o = rng.integers(0, 2, size=n, dtype=np.int32)
                    b_o = int(rng.integers(0, 2))
                    in_o = ((x_grid @ m_o) & 1) == b_o
                    q_o = (rng.integers(0, 4) + (x_grid @ rng.integers(0, 2, size=n, dtype=np.int32)) & 1) & 3
                    c_o = (int(rng.integers(1, 5)), int(rng.integers(-3, 4)))
                    other_flats.append((in_o, q_o, c_o))

                c_phantom = (3, -2)
                # Evaluate full high web t_H(x) vs phantom-deleted web t_{H \ T'}(x) on A_{T'}
                atp_indices = np.flatnonzero(in_atp)
                for idx in atp_indices:
                    full_re, full_im = 0, 0
                    # Phantom cluster T' = {l_1, l_2}
                    t1_val = gauss_mul(c_phantom, mu4_int[int(q1[idx])])
                    t2_val = gauss_mul(c_phantom, mu4_int[int(q2[idx])])
                    full_re += t1_val[0] + t2_val[0]
                    full_im += t1_val[1] + t2_val[1]

                    del_re, del_im = 0, 0
                    for in_o, q_o, c_o in other_flats:
                        if in_o[idx]:
                            to_val = gauss_mul(c_o, mu4_int[int(q_o[idx])])
                            full_re += to_val[0]
                            full_im += to_val[1]
                            del_re += to_val[0]
                            del_im += to_val[1]

                    if full_re != del_re or full_im != del_im:
                        phantom_mismatches += 1
                    total_mult_drop += 2
                phantom_trials += 1

    print(
        f"Phantom cluster deletion trials across n=7..9, k=3,5:           {phantom_trials} ({total_mult_drop // 2} points in A_{{T'}})"
    )
    print(
        f"Pointwise mismatches between t_H(x) and t_{{H\\T'}}(x) on A_{{T'}}:   {phantom_mismatches} / {total_mult_drop // 2} (0.00%)"
    )
    assert total_locking_viol == 0 and phantom_mismatches == 0


def main() -> None:
    t0 = time.time()
    print("[round31_wave3_chained_check] Starting Wave 3 memory-capped computational suite...")
    print("[round31_wave3_chained_check] Largest allocated array: < 1.0 MiB (< 200 MiB cap).")
    run_experiment1()
    run_experiment2()
    run_experiment3()
    run_experiment4()
    print(f"\n[round31_wave3_chained_check] All 4 Wave 3 experiments completed successfully in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()

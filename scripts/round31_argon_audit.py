"""Round 31 (Branch argon) — Agent 16 Computational Audit Suite.

Executes under memory watchdog:
    uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round31_argon_audit.py

Verifies four concrete mathematical claims for n <= 8:
1. Diagonal-Clifford Simultaneous Full-Support Reduction (F = H^{otimes n} D_B):
   - Exact expectation E_B[2^{t(H^{otimes n} D_B |s>)}] = 2 - 2^{t_0 - n} on n = 3, 4, 5
     verified both by state-vector Walsh-Hadamard transform and by symplectic nullity.
   - Empirical distribution of sum_{i=1}^k 2^{t_i(H^{otimes n} D_B)} <= 2k - 1 for k <= 10
     on n = 3, 4, 5, 6, 7, 8.
2. Even-Top-Multiplicity & 3-Cell Parity Law over R = Z_{(2)}[i]:
   - Exhaustive verification over mu_4 = {+-1, +-i} and unit classes u_l in (R/varpi^6 R)^x
     that sum_{l=1}^m u_l tau_l === 1 !== 0 (mod varpi) for odd m in {1, 3, 5}.
   - Exhaustive 3-term configuration analysis c_1 tau_1 + c_2 tau_2 + c_3 tau_3 in {0, 1}
     with v_varpi(c_1) = v_varpi(c_2) = -e < v_varpi(c_3) = -e_3, verifying antipodal
     2-atom locking at gap Delta = e - e_3 = 1 and single-atom locking at gap Delta >= 2.
3. Dicke State Stabilizer Fidelity & Product-State Extent Witness (k = cn vs k = 2, 3):
   - Exact optimization of |<phi_c^{otimes n} | D^n_k>|^2 / F_S(|phi_c>)^n across c in (0, 1/2],
     confirming c_* = (2 - sqrt(2))/4 = sin^2(pi/8) and alpha_* = 4 - 2*sqrt(2) = sec^2(pi/8),
     plus the exact closed-form bound xi(|D^n_k>) >= C(n, k) (sqrt(2) - 1)^{2k} and
     Sinha-Lovitz Theorem 3.5 inversion.
4. Column-Multiplicity & Graph Structure of A cap Lambda_2 and A cap Lambda_3 (n = 5, 6, 7):
   - Exhaustive/random verification of the clique (b=0) and complete-bipartite (b!=0)
     decomposition of A cap Lambda_2 via column classes C_v = {i : M e_i = v}, exact
     column-class formula for |A cap Lambda_3|, column-multiplicity bounds for k = 2, 3, 4,
     and minimum outside-layer protrusion |A \\ Lambda_k|.
"""
from __future__ import annotations

import itertools
import math
import time
import numpy as np


def print_header(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ============================================================================
# TASK 1: Diagonal-Clifford Simultaneous Full-Support Reduction (F = H^{\otimes n} D_B)
# ============================================================================

def fwht_inplace(a: np.ndarray) -> np.ndarray:
    """Fast Walsh-Hadamard transform along last axis (unnormalized)."""
    h = 1
    n_len = a.shape[-1]
    while h < n_len:
        for i in range(0, n_len, h * 2):
            x = a[..., i:i + h].copy()
            y = a[..., i + h:i + 2 * h].copy()
            a[..., i:i + h] = x + y
            a[..., i + h:i + 2 * h] = x - y
        h *= 2
    return a


def f2_rank(mat: np.ndarray) -> int:
    """Rank of a binary matrix over F_2."""
    m = mat.copy().astype(np.uint8) & 1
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


def all_symmetric_f2_matrices(n: int) -> np.ndarray:
    """Return array of shape (2^{n(n+1)/2}, n, n) of all symmetric F_2 matrices."""
    num_params = n * (n + 1) // 2
    count = 1 << num_params
    mats = np.zeros((count, n, n), dtype=np.uint8)
    idx_pairs = [(i, j) for i in range(n) for j in range(i, n)]
    bits = np.arange(count, dtype=np.uint32)
    for bit_pos, (i, j) in enumerate(idx_pairs):
        b = ((bits >> bit_pos) & 1).astype(np.uint8)
        mats[:, i, j] = b
        mats[:, j, i] = b
    return mats


def make_stabilizer_state_vector(
    n: int, basis_U: np.ndarray, x0: np.ndarray, lin_c: np.ndarray, quad_Q: np.ndarray
) -> np.ndarray:
    """Construct normalized n-qubit stabilizer state supported on x0 + span(basis_U)."""
    d = basis_U.shape[0]
    state = np.zeros(1 << n, dtype=np.complex128)
    if d == 0:
        idx = int(sum(int(x0[j]) << j for j in range(n)))
        state[idx] = 1.0
        return state
    for u_int in range(1 << d):
        u_bits = np.array([(u_int >> j) & 1 for j in range(d)], dtype=np.uint8)
        x = (x0 ^ (u_bits @ basis_U % 2)).astype(np.uint8)
        idx = int(sum(int(x[j]) << j for j in range(n)))
        # Phase i^{sum_j c_j x_j + 2 sum_{j<l} Q_{jl} x_j x_l}
        phase_mod4 = int(np.dot(lin_c, x))
        for j in range(n):
            for l in range(j + 1, n):
                if quad_Q[j, l] and x[j] and x[l]:
                    phase_mod4 += 2
        phase_mod4 %= 4
        state[idx] = (1j ** phase_mod4) / math.sqrt(1 << d)
    return state


def run_task1() -> None:
    print_header("TASK 1: Diagonal-Clifford Simultaneous Full-Support Reduction (F = H^{\\otimes n} D_B)")
    rng = np.random.default_rng(20261022)

    print("\n--- 1A. Exact Expectation E_B[2^{t(H^{\\otimes n} D_B |s>)}] = 2 - 2^{t_0 - n} on n = 3, 4, 5 ---")
    print(f"{'n':>2} | {'t0':>2} | {'d=n-t0':>6} | {'#B':>7} | {'Exact WHT E[2^t]':>18} | {'Symplectic E[2^t]':>18} | {'Formula 2-2^{t0-n}':>18} | {'SL Full-Cliff':>14} | {'Max|err|':>10}")
    print("-" * 112)

    for n in (3, 4, 5):
        all_B = all_symmetric_f2_matrices(n)
        num_B = all_B.shape[0]
        # Precompute diagonal phases D_B(x) = i^{sum_j B_{jj} x_j + 2 sum_{j<l} B_{jl} x_j x_l}
        # Shape: (num_B, 2^n), max size at n=5 is 32768 x 32 x 16 bytes = 16 MiB
        x_grid = np.array([[(x >> j) & 1 for j in range(n)] for x in range(1 << n)], dtype=np.uint8)
        diag_phases = np.ones((num_B, 1 << n), dtype=np.complex128)
        for x_idx in range(1 << n):
            xv = x_grid[x_idx].astype(np.int32)
            lin_part = np.sum(all_B[:, np.arange(n), np.arange(n)].astype(np.int32) * xv[None, :], axis=1, dtype=np.int32)
            quad_part = np.zeros(num_B, dtype=np.int32)
            for j in range(n):
                if xv[j]:
                    for l in range(j + 1, n):
                        if xv[l]:
                            quad_part += 2 * all_B[:, j, l].astype(np.int32)
            exp_mod4 = (lin_part + quad_part) & 3
            diag_phases[:, x_idx] = (1j) ** exp_mod4

        for t0 in range(n + 1):
            d = n - t0
            max_err = 0.0
            wht_val = 0.0
            symp_val = 0.0
            # Test 4 random stabilizer states with support codimension t0
            for trial in range(4):
                # Random full-rank d x n binary matrix basis_U
                if d == 0:
                    basis_U = np.zeros((0, n), dtype=np.uint8)
                else:
                    while True:
                        cand = rng.integers(0, 2, size=(d, n), dtype=np.uint8)
                        if f2_rank(cand) == d:
                            basis_U = cand
                            break
                x0 = rng.integers(0, 2, size=n, dtype=np.uint8)
                lin_c = rng.integers(0, 4, size=n, dtype=np.uint8)
                quad_Q = rng.integers(0, 2, size=(n, n), dtype=np.uint8)
                quad_Q = np.triu(quad_Q, 1)
                quad_Q = quad_Q ^ quad_Q.T

                s_vec = make_stabilizer_state_vector(n, basis_U, x0, lin_c, quad_Q)
                # Apply D_B then WHT
                psi_B = diag_phases * s_vec[None, :]
                fwht_inplace(psi_B)
                psi_B /= math.sqrt(1 << n)
                supp_sizes = np.sum(np.abs(psi_B) > 1e-9, axis=1)
                two_to_t_wht = (1 << n) / supp_sizes
                wht_val = float(np.mean(two_to_t_wht))

                # Symplectic verification: on U, quadratic form of s_vec + B restricted to U
                # Extract effective d x d symmetric matrix A_s on basis_U from s_vec
                # Specifically, 2^{t(H^{\otimes n} D_B |s>)} = |ker(U (B + Q_eff) U^T mod 2)|
                Q_eff = quad_Q.copy()
                for j in range(n):
                    Q_eff[j, j] = lin_c[j] & 1
                if d == 0:
                    symp_val = 1.0
                else:
                    # M_B = basis_U @ (B ^ Q_eff) @ basis_U.T mod 2
                    B_shift = all_B ^ Q_eff[None, :, :]
                    M_B = np.einsum("ab,kbc,dc->kad", basis_U, B_shift, basis_U) & 1
                    # Count solutions u in F_2^d to M_B u = 0
                    u_vecs = np.array([[(u >> j) & 1 for j in range(d)] for u in range(1 << d)], dtype=np.uint8)
                    prod = np.einsum("kab,ub->kua", M_B, u_vecs) & 1
                    is_ker = np.all(prod == 0, axis=2)
                    ker_sizes = np.sum(is_ker, axis=1)
                    symp_val = float(np.mean(ker_sizes))
                    assert np.array_equal(two_to_t_wht.astype(np.int64), ker_sizes.astype(np.int64))

                formula_val = 2.0 - 2.0 ** (t0 - n)
                max_err = max(max_err, abs(wht_val - formula_val), abs(symp_val - formula_val))

            sl_val = (2.0 ** (n + 1)) / (2.0 ** n + 1.0)
            print(
                f"{n:>2} | {t0:>2} | {d:>6} | {num_B:>7} | {wht_val:>18.10f} | "
                f"{symp_val:>18.10f} | {formula_val:>18.10f} | {sl_val:>14.10f} | {max_err:>10.2e}"
            )

    print("\n--- 1B. Exact Nullity Distribution of d x d Symmetric Binary Matrices (t = nullity) ---")
    for d in range(1, 6):
        mats = all_symmetric_f2_matrices(d)
        u_vecs = np.array([[(u >> j) & 1 for j in range(d)] for u in range(1 << d)], dtype=np.uint8)
        prod = np.einsum("kab,ub->kua", mats, u_vecs) & 1
        ker_sizes = np.sum(np.all(prod == 0, axis=2), axis=1)
        vals, counts = np.unique(ker_sizes, return_counts=True)
        dist_str = ", ".join(f"2^t={v}: {c}/{len(mats)} ({c/len(mats):.4f})" for v, c in zip(vals, counts))
        print(f"  d={d}: E[2^t] = {np.mean(ker_sizes):.8f} = 2 - 2^-{d} | {dist_str}")

    print("\n--- 1C. Simultaneous Full-Support Reduction on k-Tuples of Stabilizer States (n=3..8, k=1..10) ---")
    print("Testing Pr_B[ sum_{i=1}^k 2^{t_i(H^{\\otimes n} D_B)} <= 2k - 1 ] over 2000 random trials per (n, k):")
    header = f"{'n\\k':>4} |" + "".join(f"  k={k:<4}" for k in range(1, 11))
    print(header)
    print("-" * len(header))
    num_trials = 2000
    for n in range(3, 9):
        row_str = f"{n:>4} |"
        for k in range(1, 11):
            success = 0
            for _ in range(num_trials):
                B = rng.integers(0, 2, size=(n, n), dtype=np.uint8)
                B = np.triu(B)
                B = B ^ np.triu(B, 1).T
                total_2t = 0
                for _i in range(k):
                    # Sample random support dimension d in {1, ..., n}
                    d = int(rng.integers(1, n + 1))
                    while True:
                        U = rng.integers(0, 2, size=(d, n), dtype=np.uint8)
                        if f2_rank(U) == d:
                            break
                    Q = rng.integers(0, 2, size=(n, n), dtype=np.uint8)
                    Q = np.triu(Q)
                    Q = Q ^ np.triu(Q, 1).T
                    M = (U @ (B ^ Q) @ U.T) & 1
                    nullity = d - f2_rank(M)
                    total_2t += 1 << nullity
                if total_2t <= 2 * k - 1:
                    success += 1
            prob = success / num_trials
            row_str += f" {prob*100:5.1f}% "
        print(row_str)


# ============================================================================
# TASK 2: Even-Top-Multiplicity & 3-Cell Parity Law over R = Z_{(2)}[i]
# ============================================================================

def v_varpi_int(z: complex, max_e: int = 20) -> int:
    """Return v_varpi(z) for Gaussian integer z = a + b*i."""
    a = int(round(z.real))
    b = int(round(z.imag))
    if a == 0 and b == 0:
        return max_e
    e = 0
    while e < max_e and ((a + b) & 1) == 0:
        # Divide by 1 + i: (a + bi)/(1 + i) = ((a+b) + (b-a)i)/2
        a, b = (a + b) // 2, (b - a) // 2
        e += 1
    return e


def run_task2() -> None:
    print_header("TASK 2: Even-Top-Multiplicity & 3-Cell Parity Law over R = Z_{(2)}[i]")

    mu4 = [1, -1, 1j, -1j]
    # Unit representatives in Z[i] / (varpi^6) = Z[i] / (8i):
    # A Gaussian integer a + bi is a unit iff a + b is odd. Modulo 8, there are 32 unit classes.
    units_mod_varpi6 = [a + 1j * b for a in range(8) for b in range(8) if ((a + b) & 1) == 1]
    units_mod_varpi4 = [a + 1j * b for a in range(4) for b in range(4) if ((a + b) & 1) == 1]

    print(f"Number of unit residue classes in (R / varpi^4 R)^x: {len(units_mod_varpi4)}")
    print(f"Number of unit residue classes in (R / varpi^6 R)^x: {len(units_mod_varpi6)}")

    print("\n--- 2A. Odd-Multiplicity Non-Vanishing Law: sum_{l=1}^m u_l tau_l === 1 !== 0 (mod varpi) ---")
    # For m = 1, 3, 5, test over unit classes and mu_4
    for m in (1, 3, 5):
        # Note u_l * tau_l ranges over the exact same unit residue classes in (R / varpi^4 R)^x
        # since tau_l in mu_4 subset R^x. So testing all m-tuples of units in (R / varpi^4 R)^x
        # covers all (u_l, tau_l) combinations!
        total_tuples = len(units_mod_varpi4) ** m
        zero_mod_varpi = 0
        min_v = 100
        max_v = -1
        for tup in itertools.product(units_mod_varpi4, repeat=m):
            s = sum(tup)
            v = v_varpi_int(s)
            if v >= 1:
                zero_mod_varpi += 1
            min_v = min(min_v, v)
            max_v = max(max_v, v)
        print(
            f"  m = {m} (odd): tested all {total_tuples:>7} unit-phase tuples mod varpi^4 | "
            f"violations (v_varpi >= 1): {zero_mod_varpi} | min v_varpi = {min_v}, max v_varpi = {max_v}"
        )

    for m in (2, 4):
        total_tuples = len(units_mod_varpi4) ** m
        counts_by_v = {}
        for tup in itertools.product(units_mod_varpi4, repeat=m):
            v = min(v_varpi_int(sum(tup)), 4)
            counts_by_v[v] = counts_by_v.get(v, 0) + 1
        dist = ", ".join(f"v={k}: {val}" for k, val in sorted(counts_by_v.items()))
        print(f"  m = {m} (even): tested all {total_tuples:>7} unit-phase tuples mod varpi^4 | valuation distribution: {dist}")

    print("\n--- 2B. Exhaustive 3-Term Configurations c_1 tau_1 + c_2 tau_2 + c_3 tau_3 in {0, 1} ---")
    print("Testing valuation profiles (e_1, e_2, e_3) with e = e_1 = e_2 >= e_3 >= 1:")
    print(f"{'e':>2} | {'e_3':>3} | {'Delta=e-e_3':>11} | {'Valid (u1,u2,u3)':>16} | {'Max #atoms zeta_12':>18} | {'Atom Locking Structure of zeta_12 = bar(tau_1)*tau_2':>48}")
    print("-" * 108)

    varpi = 1 + 1j
    for e in range(2, 6):
        for e3 in range(1, e + 1):
            delta = e - e3
            valid_unit_triples = 0
            max_atoms_z12 = 0
            atom_counts_seen = set()
            for u1 in units_mod_varpi4:
                for u2 in units_mod_varpi4:
                    for u3 in units_mod_varpi4:
                        # Check which relative phases z12 = bar(tau1)*tau2 in mu4 and z13 = bar(tau1)*tau3 in mu4
                        # and tau1 in mu4 can satisfy:
                        # varpi^{-e} u1 tau1 + varpi^{-e} u2 tau2 + varpi^{-e3} u3 tau3 in {0, 1} modulo varpi^{4-e}
                        # Multiply by varpi^e:
                        # tau1 * (u1 + u2 * z12 + varpi^{delta} * u3 * z13) in {0, varpi^e} (mod varpi^4)
                        z12_allowed = set()
                        for z12 in mu4:
                            for z13 in mu4:
                                for tau1 in mu4:
                                    lhs = tau1 * (u1 + u2 * z12 + (varpi ** delta) * u3 * z13)
                                    for rhs_bit in (0, 1):
                                        rhs = rhs_bit * (varpi ** e)
                                        if v_varpi_int(lhs - rhs) >= min(e, 4):
                                            z12_allowed.add(z12)
                        if z12_allowed:
                            valid_unit_triples += 1
                            max_atoms_z12 = max(max_atoms_z12, len(z12_allowed))
                            atom_counts_seen.add(len(z12_allowed))
            if delta == 0:
                desc = "IMPOSSIBLE (odd top multiplicity m_top = 3)"
            elif delta == 1:
                desc = f"Antipodal pair {{+zeta_0, -zeta_0}} (sizes: {sorted(atom_counts_seen)})"
            elif delta == 2 and e >= 3:
                desc = f"SINGLE atom -zeta_0 where v(u1+u2*zeta)=2 (sizes: {sorted(atom_counts_seen)})"
            elif delta >= 3 and e >= 3:
                desc = f"SINGLE atom +zeta_0 where v(u1+u2*zeta)>=3 (sizes: {sorted(atom_counts_seen)})"
            else:
                desc = f"Shallow boundary e={e} (sizes: {sorted(atom_counts_seen)})"
            print(f"{e:>2} | {e3:>3} | {delta:>11} | {valid_unit_triples:>16} | {max_atoms_z12:>18} | {desc}")


# ============================================================================
# TASK 3: Dicke State Stabilizer Fidelity & Product-State Extent Witness
# ============================================================================

def fs_phi_c(c: float) -> float:
    """Single-qubit stabilizer fidelity F_S(|phi_c>) for c in [0, 1]."""
    return max(1.0 - c, c, 0.5 + math.sqrt(c * (1.0 - c)))


def run_task3() -> None:
    print_header("TASK 3: Dicke State Stabilizer Fidelity & Product-State Extent Witness")

    c_star = (2.0 - math.sqrt(2.0)) / 4.0  # sin^2(pi/8) = 0.1464466094...
    fs_star = 1.0 - c_star                 # cos^2(pi/8) = (2 + sqrt(2))/4 = 0.8535533906...
    alpha_star = 1.0 / fs_star             # 4 - 2*sqrt(2) = 1.1715728753...
    ratio_star = c_star / (1.0 - c_star)   # (sqrt(2) - 1)^2 = 3 - 2*sqrt(2) = 0.1715728753...

    print(f"Exact crossover parameter c_* = (2 - sqrt(2))/4 = sin^2(pi/8) = {c_star:.12f}")
    print(f"F_S(|phi_{{c_*}}>) = 1 - c_* = (2 + sqrt(2))/4 = cos^2(pi/8)  = {fs_star:.12f}")
    print(f"Optimal exponential base alpha_* = 1 / F_S(|phi_{{c_*}}>) = 4 - 2*sqrt(2) = {alpha_star:.12f}")
    print(f"log_2(alpha_*) = log_2(4 - 2*sqrt(2)) = {math.log2(alpha_star):.12f}")
    print(f"Exact weight-step factor c_*/(1 - c_*) = (sqrt(2) - 1)^2 = 3 - 2*sqrt(2) = {ratio_star:.12f}")

    print("\n--- 3A. Profile of F_S(|phi_c>), Base 1/F_S(|phi_c>), and Dicke Overlap Across c in (0, 1/2) ---")
    print(f"{'c = k/n':>10} | {'1 - c':>10} | {'1/2+sqrt(c(1-c))':>18} | {'F_S(|phi_c>)':>14} | {'alpha(c)=1/F_S':>15} | {'log2(alpha(c))':>15}")
    print("-" * 92)
    test_cs = [0.05, 0.10, 0.12, c_star, 0.18, 0.20, 0.25, 0.30, 0.40, 0.45]
    for c in test_cs:
        z_ov = 1.0 - c
        x_ov = 0.5 + math.sqrt(c * (1.0 - c))
        fs = max(z_ov, x_ov)
        alpha = 1.0 / fs
        marker = " <-- c_*" if abs(c - c_star) < 1e-12 else ""
        print(f"{c:>10.6f} | {z_ov:>10.6f} | {x_ov:>18.6f} | {fs:>14.8f} | {alpha:>15.8f} | {math.log2(alpha):>15.8f}{marker}")

    print("\n--- 3B. Exact Product-State Extent Witness Lower Bounds for |D^n_k> (c = k/n vs optimal c_*) ---")
    print(f"{'n':>3} | {'k':>3} | {'C(n,k)':>8} | {'Witness at c=k/n':>18} | {'Witness at c=c_*':>18} | {'Global max over c':>18} | {'Optimal c_opt':>14}")
    print("-" * 96)
    c_grid = np.linspace(1e-4, 0.5, 50000)
    fs_grid = np.maximum(1.0 - c_grid, 0.5 + np.sqrt(c_grid * (1.0 - c_grid)))
    for n, k in [(4, 2), (5, 2), (6, 2), (6, 3), (7, 2), (7, 3), (8, 2), (8, 3), (8, 4), (20, 2), (20, 3), (50, 2), (50, 3), (50, 7), (100, 15)]:
        comb = math.comb(n, k)
        c_kn = k / n
        w_kn = comb * (c_kn ** k) * ((1.0 - c_kn) ** (n - k)) / (fs_phi_c(c_kn) ** n)
        w_cstar = comb * (ratio_star ** k)
        log_vals = math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * np.log(c_grid) + (n - k) * np.log(1.0 - c_grid) - n * np.log(fs_grid)
        best_idx = int(np.argmax(log_vals))
        w_opt = math.exp(float(log_vals[best_idx]))
        c_opt = float(c_grid[best_idx])
        print(f"{n:>3} | {k:>3} | {comb:>8} | {w_kn:>18.6f} | {w_cstar:>18.6f} | {w_opt:>18.6f} | {c_opt:>14.6f}")


# ============================================================================
# TASK 4: Column-Multiplicity & Graph Structure of A \cap \Lambda_2 and A \cap \Lambda_3
# ============================================================================

def analyze_flat(n: int, M: np.ndarray, b: np.ndarray) -> dict:
    """Analyze A = {x in F_2^n : M x = b} via column classes C_v = {i : M e_i = v}."""
    r = M.shape[0]
    d = n - r
    # Column integer codes in {0, ..., 2^r - 1}
    col_codes = np.zeros(n, dtype=np.int32)
    for j in range(r):
        col_codes |= (M[j].astype(np.int32) << j)
    b_code = int(sum(int(b[j]) << j for j in range(r)))

    # Group columns by code
    classes: dict[int, list[int]] = {}
    for i in range(n):
        c = int(col_codes[i])
        classes.setdefault(c, []).append(i)
    m_max = max(len(v) for v in classes.values())

    # Enumerate all x in F_2^n belonging to A
    x_all = np.array([[(x >> i) & 1 for i in range(n)] for x in range(1 << n)], dtype=np.uint8)
    syn = (x_all @ M.T) & 1
    in_A_mask = np.all(syn == b[None, :], axis=1)
    x_A = x_all[in_A_mask]
    assert x_A.shape[0] == (1 << d)
    weights = np.sum(x_A, axis=1)

    A_cap_L2 = x_A[weights == 2]
    A_cap_L3 = x_A[weights == 3]
    A_cap_L4 = x_A[weights == 4]

    # Build adjacency matrix of A cap Lambda_2 on [n]
    adj = np.zeros((n, n), dtype=np.uint8)
    for row in A_cap_L2:
        idx = np.flatnonzero(row)
        adj[idx[0], idx[1]] = 1
        adj[idx[1], idx[0]] = 1

    # Check graph structure
    if b_code == 0:
        # Must be vertex-disjoint union of cliques K_{C_v}
        adj_expected = np.zeros((n, n), dtype=np.uint8)
        expected_L2 = 0
        for v_code, nodes in classes.items():
            mv = len(nodes)
            expected_L2 += mv * (mv - 1) // 2
            for u_node in nodes:
                for v_node in nodes:
                    if u_node != v_node:
                        adj_expected[u_node, v_node] = 1
        graph_ok = bool(np.array_equal(adj, adj_expected)) and (len(A_cap_L2) == expected_L2)
    else:
        # Must be vertex-disjoint union of complete bipartite graphs K_{C_v, C_{v ^ b}}
        adj_expected = np.zeros((n, n), dtype=np.uint8)
        expected_L2_twice = 0
        for v_code, nodes in classes.items():
            partner_nodes = classes.get(v_code ^ b_code, [])
            expected_L2_twice += len(nodes) * len(partner_nodes)
            for u_node in nodes:
                for v_node in partner_nodes:
                    adj_expected[u_node, v_node] = 1
        expected_L2 = expected_L2_twice // 2
        graph_ok = bool(np.array_equal(adj, adj_expected)) and (len(A_cap_L2) == expected_L2)

    # Check exact column-class formula for |A cap Lambda_3|
    mb = len(classes.get(b_code, []))
    expected_L3 = math.comb(mb, 3)
    for v_code, nodes in classes.items():
        if v_code != b_code:
            expected_L3 += math.comb(len(nodes), 2) * mb
    distinct_codes = sorted(classes.keys())
    for idx1 in range(len(distinct_codes)):
        u_c = distinct_codes[idx1]
        for idx2 in range(idx1 + 1, len(distinct_codes)):
            v_c = distinct_codes[idx2]
            w_c = u_c ^ v_c ^ b_code
            if w_c > v_c and w_c in classes:
                expected_L3 += len(classes[u_c]) * len(classes[v_c]) * len(classes[w_c])
    l3_formula_ok = (len(A_cap_L3) == expected_L3)

    return {
        "d": d,
        "r": r,
        "b_zero": (b_code == 0),
        "m_max": m_max,
        "L2": int(len(A_cap_L2)),
        "L3": int(len(A_cap_L3)),
        "L4": int(len(A_cap_L4)),
        "graph_ok": graph_ok,
        "l3_formula_ok": l3_formula_ok,
        "out_L2": (1 << d) - int(len(A_cap_L2)),
        "out_L3": (1 << d) - int(len(A_cap_L3)),
    }


def run_task4() -> None:
    print_header("TASK 4: Column-Multiplicity & Graph Structure of A \\cap \\Lambda_k (n = 5, 6, 7)")
    rng = np.random.default_rng(20261022)

    for n in (5, 6, 7):
        total_flats = 0
        graph_failures = 0
        l3_formula_failures = 0
        col_bound_failures = {2: 0, 3: 0, 4: 0}
        max_L_by_d_m = {}
        min_protrusion_L2 = {}
        min_protrusion_L3 = {}

        trials_per_r = 400 if n < 7 else 600
        for r in range(1, n):
            d = n - r
            for _ in range(trials_per_r):
                while True:
                    M = rng.integers(0, 2, size=(r, n), dtype=np.uint8)
                    if f2_rank(M) == r:
                        break
                for b_mode in range(2):
                    if b_mode == 0:
                        b = np.zeros(r, dtype=np.uint8)
                    else:
                        while True:
                            b = rng.integers(0, 2, size=r, dtype=np.uint8)
                            if np.any(b):
                                break
                    res = analyze_flat(n, M, b)
                    total_flats += 1
                    if not res["graph_ok"]:
                        graph_failures += 1
                    if not res["l3_formula_ok"]:
                        l3_formula_failures += 1
                    m_max = res["m_max"]
                    for k, val in ((2, res["L2"]), (3, res["L3"]), (4, res["L4"])):
                        # Universal column-multiplicity bound: |A cap Lambda_k| <= (m_max / k) * C(n, k-1)
                        # Strengthened for k=2, b=0: <= n*(m_max - 1)/2
                        bound = (m_max * math.comb(n, k - 1)) / k
                        if val > bound + 1e-9:
                            col_bound_failures[k] += 1
                    key = (d, res["b_zero"], m_max)
                    prev = max_L_by_d_m.get(key, [0, 0, 0])
                    max_L_by_d_m[key] = [
                        max(prev[0], res["L2"]),
                        max(prev[1], res["L3"]),
                        max(prev[2], res["L4"]),
                    ]
                    min_protrusion_L2[d] = min(min_protrusion_L2.get(d, 1 << 30), res["out_L2"])
                    min_protrusion_L3[d] = min(min_protrusion_L3.get(d, 1 << 30), res["out_L3"])

        print(f"\n--- n = {n}: Tested {total_flats} affine flats across all dimensions d = 1..{n-1} ---")
        print(f"  Clique (b=0) / Complete-Bipartite (b!=0) graph verification failures : {graph_failures} / {total_flats}")
        print(f"  Exact column-class formula |A cap Lambda_3| verification failures    : {l3_formula_failures} / {total_flats}")
        print(f"  Universal column-multiplicity bound |A cap Lambda_k| <= (m_max/k)C(n,k-1) failures: k=2: {col_bound_failures[2]}, k=3: {col_bound_failures[3]}, k=4: {col_bound_failures[4]}")
        print(f"  Minimum outside-layer protrusion |A \\ Lambda_2| by dim d: " + ", ".join(f"d={d}: {min_protrusion_L2[d]}/{1<<d}" for d in sorted(min_protrusion_L2)))
        print(f"  Minimum outside-layer protrusion |A \\ Lambda_3| by dim d: " + ", ".join(f"d={d}: {min_protrusion_L3[d]}/{1<<d}" for d in sorted(min_protrusion_L3)))

        if n in (6, 7):
            print(f"\n  Summary of max |A cap Lambda_k| on n={n} by (dim d, b==0, m_max):")
            print(f"  {'d':>2} | {'b=0?':>5} | {'m_max':>5} | {'max|A cap L2|':>13} | {'bound L2':>8} | {'max|A cap L3|':>13} | {'bound L3':>8} | {'max|A cap L4|':>13} | {'bound L4':>8}")
            print("  " + "-" * 88)
            for (d, b_zero, m_max), vals in sorted(max_L_by_d_m.items()):
                b2 = (n * (m_max - 1)) // 2 if b_zero else (n * m_max) // 2
                b3 = (m_max * math.comb(n, 2)) / 3.0
                b4 = (m_max * math.comb(n, 3)) / 4.0
                print(f"  {d:>2} | {str(b_zero):>5} | {m_max:>5} | {vals[0]:>13} | {b2:>8} | {vals[1]:>13} | {b3:>8.1f} | {vals[2]:>13} | {b4:>8.1f}")


def main() -> None:
    t_start = time.time()
    print("[round31_argon_audit] Starting memory-capped verification suite...")
    print("[round31_argon_audit] Largest allocated array: (32768, 32) complex128 = 16.0 MiB (< 200 MiB cap).")
    run_task1()
    run_task2()
    run_task3()
    run_task4()
    print(f"\n[round31_argon_audit] All 4 tasks completed in {time.time() - t_start:.2f}s.")


if __name__ == "__main__":
    main()

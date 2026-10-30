#!/usr/bin/env python3
"""
Round 32 (krypton) — Agent 05 Verification Suite:
Symplectic Quadric-Atom Exclusion on 4-Cells and m-Cells,
Locked-Atom Leapfrog Extinction, and Cross-Shell 2-3-4 Forest Identities (S3340-S3359).

Memory budget: < 5 MiB (exact Gaussian integer & small F_2^d arithmetic).
"""

import numpy as np


def v_varpi(z: complex) -> int:
    """Compute exact varpi-adic valuation v_{1+i}(z) for Gaussian integer z = a + b*i."""
    a, b = int(round(z.real)), int(round(z.imag))
    if a == 0 and b == 0:
        return 999
    v = 0
    while (a + b) % 2 == 0:
        # Divide by (1+i): (a + bi)/(1+i) = ((a+b) + (b-a)i)/2
        a, b = (a + b) // 2, (b - a) // 2
        v += 1
    return v


def mu4_decompose(zeta: complex):
    """Return (ell, beta) in {0,1}^2 such that zeta = (1j)**ell * (-1)**beta."""
    for ell in (0, 1):
        for beta in (0, 1):
            if abs(zeta - (1j**ell) * ((-1) ** beta)) < 1e-9:
                return ell, beta
    raise ValueError(f"Not in mu_4: {zeta}")


def verify_test_1_4cell_quadric_atom_confinement():
    """Verify S3340 & S3341: Exact mod-varpi^3 quadric-atom confinement on Type (2+1+1) and Type (2+2) 4-cells."""
    print("[Test 1] Verifying S3340 & S3341 (Type 2+1+1 and Type 2+2 4-cell quadric-atom confinement)...")
    mu4 = [1 + 0j, -1 + 0j, 0 + 1j, 0 - 1j]
    varpi = 1 + 1j

    # 1A. Type (2+1+1): e_1 = e_2 > e_3 > e_4, gaps delta_13 >= 1, delta_34 >= 1
    for d13 in (1, 2, 3, 4):
        for d34 in (1, 2, 3):
            valid_tuples = []
            for w12 in mu4:
                for w13 in mu4:
                    for w14 in mu4:
                        s = 1 + w12 + (varpi**d13) * w13 + (varpi ** (d13 + d34)) * w14
                        # Check mod varpi^3 (for d13 >= 2) and mod varpi^(d13+2) for d13 = 1
                        target_val = 3
                        if v_varpi(s) >= target_val:
                            valid_tuples.append((w12, w13, w14))
            assert len(valid_tuples) > 0
            for w12, w13, w14 in valid_tuples:
                ell12, beta12 = mu4_decompose(w12)
                ell13, _ = mu4_decompose(w13)
                if d13 == 1:
                    expected_b = 1 if d34 == 1 else 0
                    assert ell12 == 1, f"Failed ell12=1 at d13=1, d34={d34}"
                    assert (beta12 ^ ell13) == expected_b, f"Failed beta12^ell13 at d13=1, d34={d34}"
                elif d13 == 2:
                    assert ell12 == 0 and beta12 == 0, f"Failed Q12(+1) at d13=2, d34={d34}"
                else:
                    assert ell12 == 0 and beta12 == 1, f"Failed Q12(-1) at d13={d13}, d34={d34}"

    # 1B. Type (2+2): e_1 = e_2 > e_3 = e_4, gap delta >= 1
    for delta in (1, 2, 3, 4):
        valid_tuples = []
        for w12 in mu4:
            for w13 in mu4:
                for w14 in mu4:
                    s = 1 + w12 + (varpi**delta) * (w13 + w14)
                    if v_varpi(s) >= 3:
                        valid_tuples.append((w12, w13, w14))
        assert len(valid_tuples) > 0
        for w12, w13, w14 in valid_tuples:
            ell12, beta12 = mu4_decompose(w12)
            ell34, _ = mu4_decompose(w14 * np.conj(w13))
            if delta == 1:
                assert ell12 == 0, "Failed ell12=0 at Type (2+2) delta=1"
                assert (beta12 ^ ell34) == 1, "Failed beta12 ^ ell34 == 1 at Type (2+2) delta=1"
            else:
                assert ell12 == 0 and beta12 == 1, f"Failed Q12(-1) at Type (2+2) delta={delta}"

    print("  -> PASS: All Type (2+1+1) and Type (2+2) 4-cell quadric-atom confinements verified.")


def verify_test_2_general_m_cell_formula():
    """Verify S3342: General m-cell leader-pair quadric-atom confinement for m = 3, 4, 5."""
    print("[Test 2] Verifying S3342 (General m-cell master quadric-atom equation for m=3,4,5)...")
    mu4 = [1 + 0j, -1 + 0j, 0 + 1j, 0 - 1j]
    varpi = 1 + 1j

    # Test profiles (d_3, ..., d_m) with m_1 in {0, 1, 2}
    profiles = [
        (1,), (2,), (3,),                        # m = 3
        (1, 2), (1, 3), (2, 3), (3, 4),          # m = 4 Type (2+1+1)
        (1, 1), (2, 2), (3, 3),                  # m = 4 Type (2+2)
        (1, 2, 2), (1, 2, 3), (1, 1, 2), (2, 2, 3), (2, 3, 4), (1, 1, 3)  # m = 5
    ]
    for prof in profiles:
        m1 = sum(1 for d in prof if d == 1)
        m2 = sum(1 for d in prof if d == 2)
        assert m1 in (0, 1, 2)
        # Iterate over all mu_4^(m-1)
        m = len(prof) + 2
        from itertools import product
        for omegas in product(mu4, repeat=m - 1):
            w12 = omegas[0]
            rest = omegas[1:]
            s = 1 + w12 + sum((varpi**d) * w for d, w in zip(prof, rest))
            if v_varpi(s) >= 3:
                ell12, beta12 = mu4_decompose(w12)
                assert ell12 == (m1 % 2), f"Failed ell12 for profile {prof}"
                lin_shift = 0
                for d, w in zip(prof, rest):
                    if d == 1:
                        ell_j, _ = mu4_decompose(w)
                        lin_shift ^= ell_j
                expected_rhs = (1 ^ (m1 % 2) ^ (m2 % 2))
                assert (beta12 ^ lin_shift) == expected_rhs, (
                    f"Failed master quadric lock for profile {prof}: got {beta12 ^ lin_shift}, expected {expected_rhs}"
                )
    print("  -> PASS: General m-cell master quadric-atom equation holds across all tested profiles.")


def verify_test_3_symplectic_rank_drop_and_ov5_forcing():
    """Verify S3340-S3343: Symplectic rank drop and forbidden level set size on 4-cell subflats A_1234 <= A_12."""
    print("[Test 3] Verifying S3340-S3343 (Symplectic rank drop and >= 1/4 forbidden mass on A_1234)...")
    d12 = 6
    pts = np.array([[int(b) for b in format(x, f"0{d12}b")] for x in range(1 << d12)], dtype=np.int8)

    for r12 in (1, 2, 3):
        # Standard symplectic form of rank 2*r12: beta12(x) = sum_{j=0}^{r12-1} x_{2j} x_{2j+1}
        beta12 = np.zeros(1 << d12, dtype=np.int8)
        for j in range(r12):
            beta12 ^= (pts[:, 2 * j] & pts[:, 2 * j + 1])

        rng = np.random.default_rng(3205 + r12)
        for c in range(r12):
            # Test 50 random affine subflats A_1234 of codimension c in A_12 and random linear shifts ell'
            for _ in range(50):
                # Generate full-rank c x d12 constraint matrix
                while True:
                    M = rng.integers(0, 2, size=(c, d12), dtype=np.int8)
                    if c == 0 or np.linalg.matrix_rank(M % 2) == c:
                        break
                rhs = rng.integers(0, 2, size=c, dtype=np.int8)
                if c == 0:
                    mask = np.ones(1 << d12, dtype=bool)
                else:
                    mask = np.all((pts @ M.T) % 2 == rhs, axis=1)
                sub_pts = pts[mask]
                sub_beta = beta12[mask]
                assert len(sub_pts) == (1 << (d12 - c))

                # Random affine-linear shift ell' (representing ell_13 or ell_34)
                lin_vec = rng.integers(0, 2, size=d12, dtype=np.int8)
                lin_const = int(rng.integers(0, 2))
                ell_prime = ((sub_pts @ lin_vec) + lin_const) % 2

                shifted_q = sub_beta ^ ell_prime
                n0 = int(np.sum(shifted_q == 0))
                n1 = int(np.sum(shifted_q == 1))
                theo_min = 0.5 * (1.0 - 2.0 ** (-(r12 - c))) * len(sub_pts)
                assert min(n0, n1) >= theo_min - 1e-9, f"Rank drop bound failed: {min(n0,n1)} < {theo_min}"
                assert min(n0, n1) >= 0.25 * len(sub_pts) - 1e-9

    print("  -> PASS: Symplectic rank drop and forbidden 4-cell atom density >= 1/2(1 - 2^{-(r12-c)}) verified.")


def verify_test_4_leapfrog_and_234_forest_identities():
    """Verify S3345-S3348: Exact Z[i] phase-cancellation identities for 2-3-4 forest collapse and Leapfrog Law."""
    print("[Test 4] Verifying S3346-S3348 (Exact Z[i] 2-3-4 forest identities and Leapfrog Law)...")
    mu4 = [1 + 0j, -1 + 0j, 0 + 1j, 0 - 1j]
    varpi = 1 + 1j

    # 4A. Verify Type (2+2) delta=1 Branch 2 exact identity: tau_1 + tau_2 + varpi*(tau_3 + tau_4) == 0 in Z[i]
    # On Branch 2: tau_2 = +tau_1, tau_4 = s*i*tau_3 (s in {+1, -1}), and (1+s*i)*tau_3 = i*varpi*tau_1
    for tau1 in mu4:
        tau2 = tau1
        for s in (1, -1):
            # 1 + s*i = varpi * i^((s-1)/2). We need varpi*(tau_3 + tau_4) = -2*tau_1 = i*varpi^2*tau_1
            # so (1 + s*i)*tau_3 = i*varpi*tau_1 => i^((s-1)/2)*tau_3 = i*tau_1 => tau_3 = i^((3-s)/2)*tau_1
            eta13 = (1j) ** ((3 - s) // 2)
            tau3 = eta13 * tau1
            tau4 = (s * 1j) * tau3
            assert any(abs(tau3 - u) < 1e-9 for u in mu4)
            assert any(abs(tau4 - u) < 1e-9 for u in mu4)
            net_sum = (tau1 + tau2) + varpi * (tau3 + tau4)
            assert abs(net_sum) == 0, f"Type (2+2) delta=1 Branch 2 identity failed: {net_sum}"

    # 4B. Verify Type (2+1+1) exact identity: tau_1 + tau_2 + varpi^d13 * tau_3 + varpi^(d13+d34) * tau_4 == 0 in Z[i]
    for d13 in (1, 2):
        for d34 in (1, 2):
            count_solutions = 0
            for tau1 in mu4:
                for tau2 in mu4:
                    for tau3 in mu4:
                        for tau4 in mu4:
                            net = tau1 + tau2 + (varpi**d13) * tau3 + (varpi ** (d13 + d34)) * tau4
                            if abs(net) == 0:
                                count_solutions += 1
            assert count_solutions > 0, f"No exact Z[i] solutions for Type (2+1+1) d13={d13}, d34={d34}"
            # Also check that for d34 >= 3, tau1 + tau2 + varpi^d13 * tau3 MUST be 0 if valuation >= d13 + 3
            for tau1 in mu4:
                for tau2 in mu4:
                    for tau3 in mu4:
                        partial = tau1 + tau2 + (varpi**d13) * tau3
                        if v_varpi(partial) >= d13 + 3:
                            assert abs(partial) == 0, "Non-zero partial sum with gap >= 3!"

    # 4C. Verify 5-cell (2+1+1+1) exact identity for d13, d34, d45 in {1, 2}
    for d13 in (1, 2):
        for d34 in (1, 2):
            for d45 in (1, 2):
                sols = 0
                for tau2 in mu4:
                    for tau3 in mu4:
                        for tau4 in mu4:
                            for tau5 in mu4:
                                net = (
                                    1
                                    + tau2
                                    + (varpi**d13) * tau3
                                    + (varpi ** (d13 + d34)) * tau4
                                    + (varpi ** (d13 + d34 + d45)) * tau5
                                )
                                if abs(net) == 0:
                                    sols += 1
                assert sols > 0, f"No exact Z[i] solutions for 5-cell ({d13},{d34},{d45})"

    print("  -> PASS: All exact Z[i] 2-3-4-5 cross-shell forest phase identities and gap>=3 extinctions verified.")


if __name__ == "__main__":
    print("=== Round 32 Agent 05 Verification Suite ===")
    verify_test_1_4cell_quadric_atom_confinement()
    verify_test_2_general_m_cell_formula()
    verify_test_3_symplectic_rank_drop_and_ov5_forcing()
    verify_test_4_leapfrog_and_234_forest_identities()
    print("=== ALL 4 VERIFICATION SUITES PASSED SUCCESSFULLY ===")

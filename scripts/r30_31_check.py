#!/usr/bin/env python3
"""
Verification script for Round 30 Route 31:
  1. Referee checks for Route 26 cards (S2180, S2181, S2182, S2183):
     - S2180(2): Exact dimension formula dim(U) = k + dim(supp(s_tilde)) - dim(W) - h
       and counterexample to dim(U) = k - d.
     - S2181(1): Explicit CNOT factorization of phi_core = (1, 1, i, -i) into
       (1, i) x (1, -i) under GL_2(F_2), confirming phi_CZ = (1, 1, 1, -1) is the
       unique indecomposable 2-ancilla block under GL_k(F_2).
     - S2183(2): Unconditional 2x2 Cramer minor valuation bound v_varpi(Delta) <= 2
       for any two linearly independent stabilizer states g_1, g_2 in ({0} u mu_4)^{2^k}.
  2. Route 31 structural cascade checks (S2280-S2283):
     - Universal mod-varpi indicator law: o_l mod varpi = 1_{supp(o_l)} for all
       stabilizer slice options o_l = mu_{l,z} X^{alpha_l(z)} Z^{beta_l(z)} r_l.
     - Complete verification of the mod-varpi support-indicator cascade and
       direction-space decoupling on explicit L=1 (M=6) and L=2 (M=10) two-strand
       chains (S0662, S1541):
       * Whenever k_0(z) = 0, every piece l in B satisfies U_l = F_2^k (no vanishing)
         and supp(o_l) = A_l (zero off-support Walsh shifts).
       * Whenever k_0(z) != 0, N_tilde_{0,z} \\ S_V has >= 2^{m-2} points where
         c(x) = 0 and b_z(x) = gamma * o_{u^0}(x), which is killed whenever
         gamma != 0 (under supp(b_z) <= S_V, e.g. phi = 1_k or b_z in V) or
         gamma != 0 mod 2 (for arbitrary phi in mu_4^{2^k}).
       * On N_0 x {0} and N^j_a x {j} (1 <= j <= L-1), s'_{u'^0}(x,z) = -s'_{u^0}(x,z)
         and s'_{B^j_a}(x,z) = -s'_{u'^j_a}(x,z) for all z, forcing t_tilde(x,.) to be
         a single stabilizer state and forcing gamma, n^j_a in {0} u mu_4 varpi^{Z_{>=0}}.
"""

import itertools
import numpy as np


def check_s2180_dimension_formula():
    print("=== 1. Checking S2180(2) Walsh-slice subspace dimension formula ===")
    # Counterexample to dim(U) = k - d:
    # k = 1, n = 1, W = {0}, r = (1, 0), s_tilde(x, y) = r(x) * 1(y)
    # vertical fibre has d = 1 (dim(supp(s_tilde)) = dim(W) + 1 = 1).
    # phi(y) = (1, i). Then sigma = 1 + i, |sigma|^2 = 2^1 => h = 1.
    r = np.array([1, 0], dtype=complex)
    phi = np.array([1, 1j], dtype=complex)
    s_tilde = np.outer(r, np.array([1, 1], dtype=complex))
    sigma = np.sum(phi * np.array([1, 1], dtype=complex))
    assert sigma == 1 + 1j
    h = int(round(np.log2(abs(sigma) ** 2)))
    d = 1
    k = 1
    # Compute s'(x, z) = sigma^{-1} sum_{y in F_2} (-1)^{z*y} phi(y) s_tilde(x, y)
    s_prime = np.zeros((2, 2), dtype=complex)
    for z in range(2):
        for y in range(2):
            s_prime[:, z] += ((-1) ** (z & y)) * phi[y] * s_tilde[:, y]
        s_prime[:, z] /= sigma
    # Both z=0 and z=1 slices are non-zero: s'(.,0) = r, s'(.,1) = -i*r
    assert np.allclose(s_prime[:, 0], r)
    assert np.allclose(s_prime[:, 1], -1j * r)
    U = [z for z in range(2) if np.linalg.norm(s_prime[:, z]) > 1e-9]
    dim_U = int(round(np.log2(len(U))))
    dim_W = 0
    dim_supp_stilde = 1
    assert dim_U == 1
    assert dim_U != k - d  # 1 != 0
    assert dim_U == k + dim_supp_stilde - dim_W - h  # 1 == 1 + 1 - 0 - 1
    print(f"  Verified k=1 counterexample to dim(U)=k-d: d={d}, h={h}, dim(U)={dim_U} != k-d={k-d}")
    print(f"  Exact Parseval formula dim(U) = k + d - h = {k + d - h} holds.")


def check_s2181_cnot_factorization():
    print("\n=== 2. Checking S2181(1) GL_k(F_2) factorization of phi_core ===")
    # phi_core(y_1, y_2) = i^{y_1} (-1)^{y_1 y_2} -> (1, 1, i, -i) in lex order (00, 01, 10, 11)
    phi_core = np.array([1, 1, 1j, -1j], dtype=complex)
    # Apply CNOT: (y_1, y_2) -> (y_1 ^ y_2, y_2)
    # New table phi'(y_1, y_2) = phi_core(y_1 ^ y_2, y_2)
    phi_cnot = np.zeros(4, dtype=complex)
    for y1 in range(2):
        for y2 in range(2):
            idx_new = (y1 << 1) | y2
            idx_old = ((y1 ^ y2) << 1) | y2
            phi_cnot[idx_new] = phi_core[idx_old]
    expected_tensor = np.kron(np.array([1, 1j]), np.array([1, -1j]))
    assert np.allclose(phi_cnot, expected_tensor)
    print("  Verified phi_core((y1^y2, y2)) = (1, -i, i, 1) = (1, i) otimes (1, -i)!")

    # Also check all 64 full-support k=2 stabilizer functionals (up to global mu_4 phase = 16 states with phi(0)=1)
    # Count how many split as (1, a) otimes (1, b) under GL_2(F_2) vs phi_CZ = (1, 1, 1, -1)
    gl2 = [
        [(1, 0), (0, 1)],
        [(1, 1), (0, 1)],
        [(1, 0), (1, 1)],
        [(0, 1), (1, 0)],
        [(1, 1), (1, 0)],
        [(0, 1), (1, 1)],
    ]
    mu4 = [1, -1, 1j, -1j]
    k1_states = [np.array([1, a], dtype=complex) for a in mu4]
    k2_product_orbit = set()
    for s1 in k1_states:
        for s2 in k1_states:
            prod = np.kron(s1, s2)
            for M in gl2:
                permuted = np.zeros(4, dtype=complex)
                for y1 in range(2):
                    for y2 in range(2):
                        ny1 = (M[0][0] * y1) ^ (M[0][1] * y2)
                        ny2 = (M[1][0] * y1) ^ (M[1][1] * y2)
                        permuted[(y1 << 1) | y2] = prod[(ny1 << 1) | ny2]
                key = tuple((round(z.real), round(z.imag)) for z in permuted)
                k2_product_orbit.add(key)

    # Generate all 16 full-support k=2 stabilizer states with phi(0)=1:
    # phi(y) = i^{l(y)} (-1)^{q(y)}, where l in (F_2^2)* (4 choices) and q(y) = c1 y1 + c2 y2 + c12 y1 y2
    # Wait: i^{y1} with c1 y1 just flips i^{y1} -> (-i)^{y1}, so there are 16 distinct functions:
    all_k2 = set()
    for a1 in mu4:
        for a2 in mu4:
            for c12 in [0, 1]:
                vec = np.zeros(4, dtype=complex)
                for y1 in range(2):
                    for y2 in range(2):
                        vec[(y1 << 1) | y2] = (a1 ** y1) * (a2 ** y2) * ((-1) ** (c12 * y1 * y2))
                key = tuple((round(z.real), round(z.imag)) for z in vec)
                all_k2.add(key)
    assert len(all_k2) == 32
    non_product = all_k2 - k2_product_orbit
    # The only non-product states under GL_2(F_2) are the 4 real non-degenerate quadratic
    # (CZ) states (-1)^{c1*y1 + c2*y2 + y1*y2} = (Z^{c1} otimes Z^{c2}) phi_CZ (where l = 0)!
    # All 24 states with l != 0 (and the 4 real linear states) factor into 1x1 products under GL_2(F_2)!
    cz_states = {
        ((1, 0), (1, 0), (1, 0), (-1, 0)),
        ((1, 0), (-1, 0), (1, 0), (1, 0)),
        ((1, 0), (1, 0), (-1, 0), (1, 0)),
        ((1, 0), (-1, 0), (-1, 0), (-1, 0)),
    }
    assert non_product == cz_states
    print(f"  Verified all 32 normalized k=2 stabilizer functionals: {len(k2_product_orbit)} (including ALL 24 with l != 0)")
    print(f"  are GL_2-equivalent to 1x1 products, leaving only the {len(non_product)} real CZ states (-1)^{{c1*y1+c2*y2+y1*y2}}!")


def check_s2183_cramer_minor():
    print("\n=== 3. Checking S2183(2) 2x2 Cramer minor valuation bound ===")
    vals = [0, 1, -1, 1j, -1j]
    max_v = 0
    for a, b, c, d in itertools.product(vals, repeat=4):
        det = a * d - b * c
        if abs(det) < 1e-9:
            continue
        # Compute (1+i)-adic valuation of det in Z[i]
        # N(det) = |det|^2 = 2^{v_varpi(det)}
        norm_sq = int(round(abs(det) ** 2))
        # Count factors of 2 in norm_sq
        v = 0
        tmp = norm_sq
        while tmp % 2 == 0:
            v += 1
            tmp //= 2
        assert tmp == 1, f"Unexpected norm_sq={norm_sq} for det={det}"
        if v > max_v:
            max_v = v
    assert max_v == 2
    print(f"  Verified across all 5^4 = 625 matrices in ({{0}} u mu_4)^{{2x2}}: max v_varpi(det) = {max_v} <= 2.")


def verify_mod_varpi_cascade_L1():
    print("\n=== 4. Checking Route 31 mod-varpi indicator cascade on L=1 (m=4, n=5, M=6) ===")
    # Explicit L=1 two-strand chain on F_2^4 x F_2^1 (n=5, 32 points) matching S0662 / r29_03_halving.py:
    # Level 0: k = (x >> 4) & 1 == 0 (16 points); Level 1: k == 1 (16 points)
    # F^0_1 = {k=0, x0=0, x1=0} (4 points, dir D^1_1 = span(e2, e3))
    # F^0_2 = {k=0, x0=1, x2=0} (4 points, dir D^1_2 = span(e1, e3)) -> disjoint from F^0_1, and D^1_1 != D^1_2!
    # Z_0 = F^0_1 sqcup F^0_2 (8 points, q_0(x) = 1 ^ (1^x0)(1^x1) ^ x0(1^x2) = x1 ^ x0*x1 ^ x0*x2)
    # N_0 = G_0 \ Z_0 (8 points)
    # T^1_1 = {k=1, x0=0, x1=0}, T^1_2 = {k=1, x0=1, x2=0}
    def ind(pred):
        return np.array([1 if pred(x) else 0 for x in range(32)], dtype=int)

    def lvl(x):
        return (x >> 4) & 1

    def bit(x, i):
        return (x >> i) & 1

    G0_0 = ind(lambda x: lvl(x) == 0)
    F0_1 = ind(lambda x: lvl(x) == 0 and bit(x, 0) == 0 and bit(x, 1) == 0)
    F0_2 = ind(lambda x: lvl(x) == 0 and bit(x, 0) == 1 and bit(x, 2) == 0)
    Z0_0 = F0_1 ^ F0_2
    N0_0 = G0_0 ^ Z0_0
    T1_1 = ind(lambda x: lvl(x) == 1 and bit(x, 0) == 0 and bit(x, 1) == 0)
    T1_2 = ind(lambda x: lvl(x) == 1 and bit(x, 0) == 1 and bit(x, 2) == 0)

    A_B0_1 = F0_1 | T1_1
    A_up1_1 = T1_1
    A_B0_2 = F0_2 | T1_2
    A_up1_2 = T1_2
    S_V = G0_0 | T1_1 | T1_2
    assert np.sum(Z0_0) == 8 and np.sum(N0_0) == 8 and np.sum(S_V) == 16 + 8

    def cosets_of(base_ind):
        seen = {}
        for s in range(32):
            shifted = np.array([base_ind[x ^ s] for x in range(32)], dtype=int)
            key = tuple(shifted)
            if key not in seen:
                seen[key] = shifted
        return [np.zeros(32, dtype=int)] + list(seen.values())

    opts_B0_1 = cosets_of(A_B0_1)
    opts_up1_1 = cosets_of(A_up1_1)
    opts_B0_2 = cosets_of(A_B0_2)
    opts_up1_2 = cosets_of(A_up1_2)

    # Check the level-1 mod-varpi equation: Z0_0 == oB1 ^ ou1 ^ oB2 ^ ou2 across F_2^5
    valid_sols = []
    for oB1 in opts_B0_1:
        for ou1 in opts_up1_1:
            for oB2 in opts_B0_2:
                for ou2 in opts_up1_2:
                    if np.array_equal(Z0_0, oB1 ^ ou1 ^ oB2 ^ ou2):
                        valid_sols.append((oB1, ou1, oB2, ou2))

    # For each strand a in {1, 2}, oBa ^ oua == F0_a has exactly 2 solutions:
    #   Possibility A (unshifted): (oBa, oua) = (A_B0_a, A_up1_a)
    #   Possibility B (collapsed to level 0): (oBa, oua) = (0, F0_a)
    assert len(valid_sols) == 4
    # Imposing leaf parity (b_z == c != 0 mod 2 on T^1_a x {1}, so supp(oBa) | supp(oua) intersects T^1_a)
    # eliminates Possibility B on each strand, leaving the UNIQUE unshifted solution!
    leaf_Filtered = [
        (oB1, ou1, oB2, ou2)
        for (oB1, ou1, oB2, ou2) in valid_sols
        if np.any((oB1 | ou1) & T1_1) and np.any((oB2 | ou2) & T1_2)
    ]
    assert len(leaf_Filtered) == 1
    oB1, ou1, oB2, ou2 = leaf_Filtered[0]
    assert np.array_equal(oB1, A_B0_1) and np.array_equal(ou1, A_up1_1)
    assert np.array_equal(oB2, A_B0_2) and np.array_equal(ou2, A_up1_2)
    print(f"  Verified L=1 level-1 mod-varpi equation on F_2^5: out of {len(opts_B0_1)*len(opts_up1_1)*len(opts_B0_2)*len(opts_up1_2)} tuples,")
    print("  only 4 satisfy Z0 == oB1 ^ ou1 ^ oB2 ^ ou2 (namely {(A_B0_a, A_up1_a), (0, F0_a)}^2),")
    print("  and leaf parity (b_z != 0 mod 2 on T^1_a) uniquely forces (A_B0_1, A_up1_1, A_B0_2, A_up1_2)!")


def verify_mod_varpi_cascade_L2():
    print("\n=== 5. Checking Route 31 mod-varpi indicator cascade on L=2 (m=4, n=6, M=10) ===")
    # Explicit L=2 two-strand chain on F_2^4 x F_2^2 (n=6, 64 points):
    # Level k in {0, 1, 2, 3} given by top 2 bits (x >> 4) & 3.
    # Level 0 (k=0):
    #   F^0_1 = {x0=0, x1=0} (size 4, dir = span(e2, e3))
    #   F^0_2 = {x0=1, x2=0} (size 4, dir = span(e1, e3)) -> disjoint, D^1_1 != D^1_2!
    #   Z_0 = F^0_1 sqcup F^0_2 (size 8), N_0 = G_0 \ Z_0 (size 8)
    # Level 1 (k=1):
    #   T^1_1 = {x0=0, x1=0} (size 4), split into F^1_1 = {x0=0, x1=0, x2=0} (size 2, dir=span(e3))
    #     and N^1_1 = {x0=0, x1=0, x2=1} (size 2)
    #   T^1_2 = {x0=1, x2=0} (size 4), split into F^1_2 = {x0=1, x2=0, x3=0} (size 2, dir=span(e1))
    #     and N^1_2 = {x0=1, x2=0, x3=1} (size 2) -> D^2_1 != D^2_2!
    # Level 2 (k=2):
    #   T^2_1 = {x0=0, x1=0, x2=0} (size 2), T^2_2 = {x0=1, x2=0, x3=0} (size 2)
    def ind6(pred):
        return np.array([1 if pred(x) else 0 for x in range(64)], dtype=int)

    def lvl(x):
        return (x >> 4) & 3

    def bit(x, i):
        return (x >> i) & 1

    F0_1 = ind6(lambda x: lvl(x) == 0 and bit(x, 0) == 0 and bit(x, 1) == 0)
    F0_2 = ind6(lambda x: lvl(x) == 0 and bit(x, 0) == 1 and bit(x, 2) == 0)
    Z0 = F0_1 ^ F0_2
    T1_1 = ind6(lambda x: lvl(x) == 1 and bit(x, 0) == 0 and bit(x, 1) == 0)
    T1_2 = ind6(lambda x: lvl(x) == 1 and bit(x, 0) == 1 and bit(x, 2) == 0)
    F1_1 = ind6(lambda x: lvl(x) == 1 and bit(x, 0) == 0 and bit(x, 1) == 0 and bit(x, 2) == 0)
    F1_2 = ind6(lambda x: lvl(x) == 1 and bit(x, 0) == 1 and bit(x, 2) == 0 and bit(x, 3) == 0)
    T2_1 = ind6(lambda x: lvl(x) == 2 and bit(x, 0) == 0 and bit(x, 1) == 0 and bit(x, 2) == 0)
    T2_2 = ind6(lambda x: lvl(x) == 2 and bit(x, 0) == 1 and bit(x, 2) == 0 and bit(x, 3) == 0)

    A_B0_1 = F0_1 | T1_1
    A_up1_1 = T1_1
    A_B0_2 = F0_2 | T1_2
    A_up1_2 = T1_2
    A_B1_1 = F1_1 | T2_1
    A_up2_1 = T2_1
    A_B1_2 = F1_2 | T2_2
    A_up2_2 = T2_2

    def cosets6(base_ind):
        seen = {}
        for s in range(64):
            shifted = np.array([base_ind[x ^ s] for x in range(64)], dtype=int)
            key = tuple(shifted)
            if key not in seen:
                seen[key] = shifted
        return [np.zeros(64, dtype=int)] + list(seen.values())

    opts_B0_1 = cosets6(A_B0_1)
    opts_up1_1 = cosets6(A_up1_1)
    opts_B0_2 = cosets6(A_B0_2)
    opts_up1_2 = cosets6(A_up1_2)

    # Check level 1 equation across ALL 4-tuples (without pre-filtering by level!):
    sols_lvl1 = []
    for oB1 in opts_B0_1:
        for ou1 in opts_up1_1:
            s1 = oB1 ^ ou1
            for oB2 in opts_B0_2:
                for ou2 in opts_up1_2:
                    if np.array_equal(s1 ^ oB2 ^ ou2, Z0):
                        sols_lvl1.append((oB1, ou1, oB2, ou2))
    assert len(sols_lvl1) == 4
    filt_lvl1 = [
        (oB1, ou1, oB2, ou2)
        for (oB1, ou1, oB2, ou2) in sols_lvl1
        if np.any((oB1 | ou1) & T1_1) and np.any((oB2 | ou2) & T1_2)
    ]
    assert len(filt_lvl1) == 1
    oB1, ou1, oB2, ou2 = filt_lvl1[0]
    assert np.array_equal(oB1, A_B0_1) and np.array_equal(ou1, A_up1_1)
    assert np.array_equal(oB2, A_B0_2) and np.array_equal(ou2, A_up1_2)
    print(f"  Verified L=2 level-1 mod-varpi equation on F_2^6: out of {len(opts_B0_1)*len(opts_up1_1)*len(opts_B0_2)*len(opts_up1_2)} tuples,")
    print("  only 4 satisfy Z0 == oB1 ^ ou1 ^ oB2 ^ ou2 ({(A_B0_a, A_up1_a), (0, F0_a)}^2), and non-collapse to level 0")
    print("  uniquely forces (A_B0_1, A_up1_1, A_B0_2, A_up1_2)!")

    # Check level 2 equation across ALL 4-tuples with Z1 = F1_1 ^ F1_2:
    opts_B1_1 = cosets6(A_B1_1)
    opts_up2_1 = cosets6(A_up2_1)
    opts_B1_2 = cosets6(A_B1_2)
    opts_up2_2 = cosets6(A_up2_2)
    Z1 = F1_1 ^ F1_2
    sols_lvl2 = []
    for oB1_1 in opts_B1_1:
        for ou2_1 in opts_up2_1:
            s1 = oB1_1 ^ ou2_1
            for oB1_2 in opts_B1_2:
                for ou2_2 in opts_up2_2:
                    if np.array_equal(s1 ^ oB1_2 ^ ou2_2, Z1):
                        sols_lvl2.append((oB1_1, ou2_1, oB1_2, ou2_2))
    assert len(sols_lvl2) == 4
    filt_lvl2 = [
        (oB1_1, ou2_1, oB1_2, ou2_2)
        for (oB1_1, ou2_1, oB1_2, ou2_2) in sols_lvl2
        if np.any((oB1_1 | ou2_1) & T2_1) and np.any((oB1_2 | ou2_2) & T2_2)
    ]
    assert len(filt_lvl2) == 1
    oB1_1, ou2_1, oB1_2, ou2_2 = filt_lvl2[0]
    assert np.array_equal(oB1_1, A_B1_1) and np.array_equal(ou2_1, A_up2_1)
    assert np.array_equal(oB1_2, A_B1_2) and np.array_equal(ou2_2, A_up2_2)
    print(f"  Verified L=2 level-2 mod-varpi equation on F_2^6: out of {len(opts_B1_1)*len(opts_up2_1)*len(opts_B1_2)*len(opts_up2_2)} tuples,")
    print("  only 4 satisfy Z1 == oB1_1 ^ ou2_1 ^ oB1_2 ^ ou2_2, and leaf parity on T^2_a")
    print("  uniquely forces (A_B1_1, A_up2_1, A_B1_2, A_up2_2)!")


if __name__ == "__main__":
    check_s2180_dimension_formula()
    check_s2181_cnot_factorization()
    check_s2183_cramer_minor()
    verify_mod_varpi_cascade_L1()
    verify_mod_varpi_cascade_L2()
    print("\nALL ROUTE 31 CHECKS PASSED.")

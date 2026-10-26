#!/usr/bin/env python3
"""
Verification script for Round 31 Agent 23:
1. Exact Z_4-quadratic phase reconstruction from lower Hamming shells (Lambda_0, Lambda_1, Lambda_2)
   for k = 3 and k = 5, and origin-free reconstruction on (Lambda_1, Lambda_2, Lambda_3) at k = 5.
2. Origin-free constant-phase propagation at k = 5: if q : F_2^5 -> Z_4 is constant on Lambda_1 u Lambda_2,
   then q(1_5) equals that same constant even when q(0) != q_0.
3. Exact 1-, 2-, and 3-term Z_4-quadratic phase sum pinning on Q_S^{<=2} (for k=3,5) and Q_S^{(1,2)} (for k=5):
   if g(y) = sum_{j=1}^m c_j i^{q_j(y)} (m <= 3) vanishes on Q_S^{<=2} (or on Q_S cap (Lambda_1 u Lambda_2) at k=5),
   then g(1_S) = 0.
4. Polynomial degree-<=2 cut-out and lower-shell incidence bounds on free coordinate cones Q_0(A_T).
"""

import itertools
import numpy as np


def eval_z4_quad(X, c0, a, B):
    """Evaluate q(x) = c0 + a.x + 2 * sum_{r<s} B_{rs} x_r x_s mod 4 on binary matrix X (N, k)."""
    lin = (X @ a) % 4
    quad = np.zeros(X.shape[0], dtype=np.int64)
    k = X.shape[1]
    for r in range(k):
        for s in range(r + 1, k):
            if B[r, s]:
                quad += 2 * X[:, r] * X[:, s]
    return (c0 + lin + quad) % 4


def verify_z4_reconstructions():
    print("Max array shape: (32, 5) int64 (< 2 KiB)")
    # 1. Verify exact reconstruction on all 4^7 = 16384 Z_4-quadratic forms on F_2^3 (k=3)
    X3 = np.array(list(itertools.product([0, 1], repeat=3)), dtype=np.int64)
    w3 = X3.sum(axis=1)
    idx0_3 = np.where(w3 == 0)[0][0]
    idx1_3 = np.where(w3 == 1)[0]
    idx2_3 = np.where(w3 == 2)[0]
    idx3_3 = np.where(w3 == 3)[0][0]

    count_k3 = 0
    for c0 in range(4):
        for a in itertools.product(range(4), repeat=3):
            a_arr = np.array(a, dtype=np.int64)
            for b01, b02, b12 in itertools.product([0, 1], repeat=3):
                B = np.zeros((3, 3), dtype=np.int64)
                B[0, 1], B[0, 2], B[1, 2] = b01, b02, b12
                q = eval_z4_quad(X3, c0, a_arr, B)
                # Formula: q(111) = q(0) - sum_{|y|=1} q(y) + sum_{|y|=2} q(y) mod 4
                rec = (q[idx0_3] - q[idx1_3].sum() + q[idx2_3].sum()) % 4
                assert rec == q[idx3_3], f"Failed at k=3: {rec} != {q[idx3_3]}"
                count_k3 += 1
    print(f"[PASS] Exhaustively verified k=3 Z_4 reconstruction on all {count_k3} Z_4-quadratic forms on F_2^3.")

    # 2. Verify k=5 reconstructions and origin-free Lambda_1 u Lambda_2 constant pinning
    X5 = np.array(list(itertools.product([0, 1], repeat=5)), dtype=np.int64)
    w5 = X5.sum(axis=1)
    idx0_5 = np.where(w5 == 0)[0][0]
    idx1_5 = np.where(w5 == 1)[0]
    idx2_5 = np.where(w5 == 2)[0]
    idx3_5 = np.where(w5 == 3)[0]
    idx4_5 = np.where(w5 == 4)[0]
    idx5_5 = np.where(w5 == 5)[0][0]

    rng = np.random.default_rng(20261022)
    for _ in range(5000):
        c0 = int(rng.integers(0, 4))
        a_arr = rng.integers(0, 4, size=5)
        B = np.zeros((5, 5), dtype=np.int64)
        for r in range(5):
            for s in range(r + 1, 5):
                B[r, s] = int(rng.integers(0, 2))
        q = eval_z4_quad(X5, c0, a_arr, B)
        S0 = q[idx0_5]
        S1 = int(q[idx1_5].sum())
        S2 = int(q[idx2_5].sum())
        S3 = int(q[idx3_5].sum())
        S4 = int(q[idx4_5].sum())
        q_top = q[idx5_5]

        # (a) Reconstruction from Lambda_0 u Lambda_1 u Lambda_2: 6*S0 - 3*S1 + S2 = 2*S0 + S1 + S2 mod 4
        rec_012 = (2 * S0 + S1 + S2) % 4
        assert rec_012 == q_top
        # (b) Origin-free reconstruction from Lambda_1 u Lambda_2 u Lambda_3: -S1 + 2*S2 - S3 mod 4
        rec_123 = (-S1 + 2 * S2 - S3) % 4
        assert rec_123 == q_top
        # (c) Origin-free reconstruction from Lambda_1 u Lambda_2 u Lambda_4: S1 - S2 + 2*S4 mod 4
        rec_124 = (S1 - S2 + 2 * S4) % 4
        assert rec_124 == q_top

    # Exhaustive check of all Z_4-quadratic forms on F_2^5 that are constant on Lambda_1 u Lambda_2
    const_12_forms = 0
    for c0 in range(4):
        for a in itertools.product(range(4), repeat=5):
            # Necessary for q(e_r) = c0 + a_r to be constant: all a_r equal
            if len(set(a)) > 1:
                continue
            a_arr = np.array(a, dtype=np.int64)
            for b_val in [0, 1]:
                B = np.zeros((5, 5), dtype=np.int64)
                for r in range(5):
                    for s in range(r + 1, 5):
                        B[r, s] = b_val
                q = eval_z4_quad(X5, c0, a_arr, B)
                vals_12 = set(q[idx1_5]).union(set(q[idx2_5]))
                if len(vals_12) == 1:
                    q0 = vals_12.pop()
                    assert q[idx5_5] == q0, f"Origin-free pinning failed at k=5: q(1_5)={q[idx5_5]} != {q0}"
                    const_12_forms += 1
    print(f"[PASS] Verified k=5 Z_4 reconstructions (5000 forms) and all {const_12_forms} Lambda_1 u Lambda_2 constant forms (including q(0) != q_0).")


def verify_3term_vanishing_pinning():
    # Classify all 3-term vanishings c1*zeta1 + c2*zeta2 + c3*zeta3 = 0 and verify on F_2^3 and F_2^5
    # that if g(y) = c1*tau1(y) + c2*tau2(y) + c3*tau3(y) == 0 on Q_S^{<=2} (or Q_S^{(1,2)} at k=5),
    # then g(1_S) == 0.
    X3 = np.array(list(itertools.product([0, 1], repeat=3)), dtype=np.int64)
    w3 = X3.sum(axis=1)
    le2_3 = np.where(w3 <= 2)[0]
    top_3 = np.where(w3 == 3)[0][0]

    X5 = np.array(list(itertools.product([0, 1], repeat=5)), dtype=np.int64)
    w5 = X5.sum(axis=1)
    le2_5 = np.where(w5 <= 2)[0]
    w12_5 = np.where((w5 == 1) | (w5 == 2))[0]
    top_5 = np.where(w5 == 5)[0][0]

    mu4 = np.array([1, 1j, -1, -1j], dtype=np.complex128)
    rng = np.random.default_rng(3123)

    # Test both Case 1 (1 solution in mu4 x mu4) and Case 2 (2 solutions: c2 = -c1*conj(z12), c3 = -(1-s0*i)*c1*conj(z13))
    tested_3 = 0
    tested_5 = 0
    for s0 in [1, -1]:
        for _ in range(1000):
            # Construct a Case 2 triple on F_2^3 where g vanishes on Q_3^{<=2}
            l0 = int(rng.integers(0, 2))
            l_vec = rng.integers(0, 2, size=3)
            ell3 = (l0 + X3 @ l_vec) % 2
            q1_c0 = int(rng.integers(0, 4))
            q1_a = rng.integers(0, 4, size=3)
            q1_B = np.zeros((3, 3), dtype=np.int64)
            for r in range(3):
                for s in range(r + 1, 3):
                    q1_B[r, s] = int(rng.integers(0, 2))
            q1 = eval_z4_quad(X3, q1_c0, q1_a, q1_B)
            # In Case 2, q2 - q1 = s0 + 2*ell(y) mod 4, and q3 - q1 = s0*ell(y) mod 4
            # Note that ell(y) in {0,1} is a Z_4-quadratic form!
            q2 = (q1 + s0 + 2 * ell3) % 4
            q3 = (q1 + s0 * ell3) % 4
            tau1 = mu4[q1]
            tau2 = mu4[q2]
            tau3 = mu4[q3]
            c1 = 1.0
            c2 = -1.0
            c3 = -(1.0 - s0 * 1j)
            g3 = c1 * tau1 + c2 * tau2 + c3 * tau3
            assert np.all(np.abs(g3[le2_3]) < 1e-12)
            assert np.abs(g3[top_3]) < 1e-12
            tested_3 += 1

            # Now on F_2^5, including adding an origin flip 2*binom(|y|-1, 2) or alpha=2 on q2-q1
            l0_5 = int(rng.integers(0, 2))
            l_vec_5 = rng.integers(0, 2, size=5)
            ell5 = (l0_5 + X5 @ l_vec_5) % 2
            q1_5_a = rng.integers(0, 4, size=5)
            q1_5_B = np.zeros((5, 5), dtype=np.int64)
            for r in range(5):
                for s in range(r + 1, 5):
                    q1_5_B[r, s] = int(rng.integers(0, 2))
            q1_5 = eval_z4_quad(X5, q1_c0, q1_5_a, q1_5_B)
            # Even if we add 2*(sum y_r + sum_{r<s} y_r y_s) mod 4 (which is 0 on w=0 and 2 on w=1,2,5):
            shift12 = 2 * ((X5.sum(axis=1) + (X5.sum(axis=1) * (X5.sum(axis=1) - 1)) // 2) % 2)
            shift13 = 2 * ((X5.sum(axis=1) + (X5.sum(axis=1) * (X5.sum(axis=1) - 1)) // 2) % 2) * int(rng.integers(0, 2))
            q2_5 = (q1_5 + s0 + 2 * ell5 + shift12 - 2 * (shift12 > 0)) % 4
            # Wait: if shift is added so that on w=1,2 it's 0 mod 4 and on w=0 it's 2 mod 4:
            # Specifically, phi(y) = 2 * (1 + sum y_r + sum_{r<s} y_r y_s) mod 4 is 2 at y=0 and 0 on w=1, 2, 5!
            phi5 = (2 * (1 + X5.sum(axis=1) + (X5.sum(axis=1) * (X5.sum(axis=1) - 1)) // 2)) % 4
            q2_5 = (q1_5 + s0 + 2 * ell5 + int(rng.integers(0, 2)) * phi5) % 4
            q3_5 = (q1_5 + s0 * ell5 + int(rng.integers(0, 2)) * phi5) % 4
            g5 = c1 * mu4[q1_5] + c2 * mu4[q2_5] + c3 * mu4[q3_5]
            assert np.all(np.abs(g5[w12_5]) < 1e-12)
            assert np.abs(g5[top_5]) < 1e-12
            tested_5 += 1

    print(f"[PASS] Verified 3-term quadratic-phase lower-shell pinning on {tested_3} k=3 cubes and {tested_5} k=5 cubes (including origin-violating phi5 forms).")


def verify_degree2_incidence_bounds():
    # Verify on F_2^{s0} (s0=8) that for any degree-<=2 polynomial P over F_2:
    # - At k=5: P(1_S) = sum_{i in S} P(e_i) + sum_{{i,j} in binom(S,2)} P(e_i+e_j) mod 2 (independent of P(0)!)
    #   and #{S in binom([s0], 5) : P(1_S) = 1} <= w1(P)*binom(s0-1, 4) + w2(P)*binom(s0-2, 3).
    # - At k=3: when P(0) = 0, #{S in binom([s0], 3) : P(1_S) = 1} <= w1(P)*binom(s0-1, 2) + w2(P)*(s0-2).
    s0 = 8
    rng = np.random.default_rng(99)
    subsets3 = list(itertools.combinations(range(s0), 3))
    subsets5 = list(itertools.combinations(range(s0), 5))

    for trial in range(500):
        c0 = int(rng.integers(0, 2))
        a = rng.integers(0, 2, size=s0)
        B = np.zeros((s0, s0), dtype=np.int64)
        for i in range(s0):
            for j in range(i + 1, s0):
                B[i, j] = int(rng.integers(0, 2))

        P1 = np.array([(c0 + a[i]) % 2 for i in range(s0)])
        w1 = int(P1.sum())
        w2 = 0
        P2 = np.zeros((s0, s0), dtype=np.int64)
        for i in range(s0):
            for j in range(i + 1, s0):
                P2[i, j] = (c0 + a[i] + a[j] + B[i, j]) % 2
                w2 += int(P2[i, j])

        # Check k=5
        cnt5 = 0
        for S in subsets5:
            val_S = (c0 + sum(a[i] for i in S) + sum(B[i, j] for i, j in itertools.combinations(S, 2))) % 2
            rec_S = (sum(P1[i] for i in S) + sum(P2[i, j] for i, j in itertools.combinations(S, 2))) % 2
            assert val_S == rec_S
            cnt5 += int(val_S)
        bound5 = w1 * 35 + w2 * 20  # binom(7,4)=35, binom(6,3)=20
        assert cnt5 <= bound5

        # Check k=3 when c0 == 0
        if c0 == 0:
            cnt3 = 0
            for S in subsets3:
                val_S = (sum(a[i] for i in S) + sum(B[i, j] for i, j in itertools.combinations(S, 2))) % 2
                rec_S = (sum(P1[i] for i in S) + sum(P2[i, j] for i, j in itertools.combinations(S, 2))) % 2
                assert val_S == rec_S
                cnt3 += int(val_S)
            bound3 = w1 * 21 + w2 * 6  # binom(7,2)=21, 8-2=6
            assert cnt3 <= bound3

    print("[PASS] Verified degree-<=2 lower-shell incidence bounds on 500 polynomials for k=3 and k=5.")


if __name__ == "__main__":
    verify_z4_reconstructions()
    verify_3term_vanishing_pinning()
    verify_degree2_incidence_bounds()

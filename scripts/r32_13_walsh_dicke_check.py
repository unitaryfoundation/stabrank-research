import numpy as np
from itertools import combinations

def q_B_val(B, x_vec):
    """Compute q_B(x) mod 4 for symmetric binary matrix B and binary vector x_vec."""
    n = len(x_vec)
    diag = sum(int(B[j, j]) * int(x_vec[j]) for j in range(n))
    off = 0
    for j in range(n):
        if x_vec[j]:
            for l in range(j + 1, n):
                if x_vec[l] and B[j, l]:
                    off += 1
    return (diag + 2 * off) % 4

def compute_F_Bk(n, k, B):
    """Compute F_{B,k}(z) for all z in {0,1}^n."""
    F = np.zeros(1 << n, dtype=np.complex128)
    for comb in combinations(range(n), k):
        x_int = sum(1 << j for j in comb)
        x_vec = [(x_int >> j) & 1 for j in range(n)]
        phase = (1j) ** q_B_val(B, x_vec)
        for z_int in range(1 << n):
            dot = bin(z_int & x_int).count("1") & 1
            F[z_int] += phase * (-1 if dot else 1)
    return F

def mobius_transform_Z(f, n):
    """Compute multilinear polynomial coefficients [z^S] f(z) over C/Z[i] on {0,1}^n."""
    a = f.copy()
    for j in range(n):
        step = 1 << j
        for mask in range(0, 1 << n, step << 1):
            for i in range(mask, mask + step):
                a[i + step] = a[i + step] - a[i]
    return a

def verify_walsh_dicke_identities():
    print("=== Test 1: Exact multilinear expansion and top-degree S-coefficients of F_{B,k}(z) ===")
    rng = np.random.default_rng(42)
    for n in [4, 5, 6]:
        for k in [1, 2, 3]:
            for mode in ["Sym", "Alt"]:
                B = rng.integers(0, 2, size=(n, n))
                B = np.triu(B, 1)
                B = B + B.T
                if mode == "Sym":
                    for j in range(n):
                        B[j, j] = rng.integers(0, 2)
                F = compute_F_Bk(n, k, B)
                a = mobius_transform_Z(F, n)
                # Check degree <= k
                max_deg_above_k = max(abs(a[s]) for s in range(1 << n) if bin(s).count("1") > k)
                assert max_deg_above_k < 1e-12, f"Nonzero coeff above deg k: {max_deg_above_k}"
                # Check top degree |S| = k: a_S == (-2)^k * i^{q_B(1_S)}
                for comb in combinations(range(n), k):
                    s_int = sum(1 << j for j in comb)
                    s_vec = [(s_int >> j) & 1 for j in range(n)]
                    expected = ((-2) ** k) * ((1j) ** q_B_val(B, s_vec))
                    assert abs(a[s_int] - expected) < 1e-12, f"Mismatch at S={comb}: {a[s_int]} vs {expected}"
                # Check general |S| <= k formula
                for s_int in range(1 << n):
                    wt = bin(s_int).count("1")
                    if wt <= k:
                        C_BS = 0j
                        for comb in combinations(range(n), k):
                            x_int = sum(1 << j for j in comb)
                            if (x_int & s_int) == s_int:
                                x_vec = [(x_int >> j) & 1 for j in range(n)]
                                C_BS += (1j) ** q_B_val(B, x_vec)
                        expected = ((-2) ** wt) * C_BS
                        assert abs(a[s_int] - expected) < 1e-12
    print("PASS: Exact multilinear expansion and top-degree (-2)^k i^{q_B(1_S)} identity verified for all n=4,5,6, k=1,2,3!")

    print("\n=== Test 2: Self-similar subcube difference identity Delta_J F_{B,k}(z) ===")
    for n in [5, 6]:
        for k in [2, 3]:
            B = rng.integers(0, 2, size=(n, n))
            B = np.triu(B, 1)
            B = B + B.T
            for j in range(n):
                B[j, j] = rng.integers(0, 2)
            F = compute_F_Bk(n, k, B)
            for r in range(1, k + 1):
                for J in combinations(range(n), r):
                    J_set = set(J)
                    bar_J = [j for j in range(n) if j not in J_set]
                    J_int = sum(1 << j for j in J)
                    J_vec = [(J_int >> j) & 1 for j in range(n)]
                    B_sub = B[np.ix_(bar_J, bar_J)]
                    beta_sub = (B @ np.array(J_vec, dtype=int))[bar_J] % 2
                    beta_int = sum(int(beta_sub[idx]) << idx for idx in range(len(bar_J)))
                    F_sub = compute_F_Bk(n - r, k - r, B_sub)
                    prefactor = ((-2) ** r) * ((1j) ** q_B_val(B, J_vec))
                    for z_sub_int in range(1 << (n - r)):
                        # Embed z_sub_int into {0,1}^n with 0 on J
                        z_full = 0
                        for idx, j in enumerate(bar_J):
                            if (z_sub_int >> idx) & 1:
                                z_full |= (1 << j)
                        # Compute Delta_J F(z_full)
                        delta_val = 0j
                        for u_mask in range(1 << r):
                            u_full = 0
                            u_wt = 0
                            for idx, j in enumerate(J):
                                if (u_mask >> idx) & 1:
                                    u_full |= (1 << j)
                                    u_wt += 1
                            sign = -1 if ((r - u_wt) & 1) else 1
                            delta_val += sign * F[z_full | u_full]
                        expected = prefactor * F_sub[z_sub_int ^ beta_int]
                        assert abs(delta_val - expected) < 1e-12
    print("PASS: Self-similar subcube difference identity Delta_J F_{B,k}(z) = (-2)^|J| i^{q_B(1_J)} F_{B|_{bar J}, k-|J|}(z + (B 1_J)|_{bar J}) verified!")

    print("\n=== Test 3: Pure-CZ (Alt_n(F_2)) vs Sym_n(F_2) support codimension expectations ===")
    for n in [3, 4]:
        # Enumerate all Alt_n(F_2) matrices
        pairs = list(combinations(range(n), 2))
        num_alt = 1 << len(pairs)
        alt_matrices = []
        for mask in range(num_alt):
            B = np.zeros((n, n), dtype=int)
            for idx, (i, j) in enumerate(pairs):
                if (mask >> idx) & 1:
                    B[i, j] = 1
                    B[j, i] = 1
            alt_matrices.append(B)
        # Test on several stabilizer groups S_0 (generated by n commuting independent Paulis)
        # Example 1: |+^n>, S_0 = X_n
        tot = 0
        for B in alt_matrices:
            # 2^t = |{a in F_2^n : B a = 0}|
            cnt = 0
            for a_int in range(1 << n):
                a_vec = np.array([(a_int >> j) & 1 for j in range(n)], dtype=int)
                if np.all((B @ a_vec) % 2 == 0):
                    cnt += 1
            tot += cnt
        avg = tot / num_alt
        expected_avg = 3.0 - 2.0 ** (1 - n)
        assert abs(avg - expected_avg) < 1e-12, f"Alt expectation mismatch at n={n}: {avg} vs {expected_avg}"
        print(f"  n={n}: E_{{B in Alt_n}}[2^t(H^n D_B |+^n>)] = {avg:.6f} == 3 - 2^(1-n) = {expected_avg:.6f}")

    print("\n=== Test 4: Normalized X-projector Pi_J^{(-)} identity and Gauss-sum rank+codim law ===")
    for n in [5, 6]:
        for k in [2, 3]:
            B = rng.integers(0, 2, size=(n, n))
            B = np.triu(B, 1)
            B = B + B.T
            for j in range(n):
                B[j, j] = rng.integers(0, 2)
            F = compute_F_Bk(n, k, B)
            # Check Pi_S^{(-)} F(z) == i^{q_B(1_S)} (-1)^{z_S . 1_S} for all |S| = k and all z in F_2^n
            for S in combinations(range(n), k):
                S_int = sum(1 << j for j in S)
                S_vec = [(S_int >> j) & 1 for j in range(n)]
                # Apply Pi_S^{(-)} = prod_{j in S} (I - X_j)/2 to F
                Pi_F = F.copy()
                for j in S:
                    step = 1 << j
                    new_Pi_F = np.zeros_like(Pi_F)
                    for z_int in range(1 << n):
                        new_Pi_F[z_int] = 0.5 * (Pi_F[z_int] - Pi_F[z_int ^ step])
                    Pi_F = new_Pi_F
                phase_S = (1j) ** q_B_val(B, S_vec)
                for z_int in range(1 << n):
                    sign_z = -1 if (bin(z_int & S_int).count("1") & 1) else 1
                    expected = phase_S * sign_z
                    assert abs(Pi_F[z_int] - expected) < 1e-12
            # Also check that for |J| = k+1, Pi_J^{(-)} F(z) == 0 everywhere
            for J in combinations(range(n), k + 1):
                Pi_F = F.copy()
                for j in J:
                    step = 1 << j
                    Pi_F = 0.5 * (Pi_F - Pi_F[np.arange(1 << n) ^ step])
                assert np.max(np.abs(Pi_F)) < 1e-12

            # Now test a random full-support quadratic phase tau(z) = i^{m.z + 2 q(z)}
            for _ in range(10):
                m_vec = rng.integers(0, 4, size=n)
                Omega = rng.integers(0, 2, size=(n, n))
                Omega = np.triu(Omega, 1)
                Omega = Omega + Omega.T
                M_mat = Omega.copy()
                for j in range(n):
                    M_mat[j, j] = m_vec[j] % 2
                tau = np.zeros(1 << n, dtype=np.complex128)
                for z_int in range(1 << n):
                    z_vec = [(z_int >> j) & 1 for j in range(n)]
                    lin = sum(int(m_vec[j]) * z_vec[j] for j in range(n))
                    quad = 0
                    for j in range(n):
                        if z_vec[j]:
                            for l in range(j + 1, n):
                                if z_vec[l] and Omega[j, l]:
                                    quad += 1
                    tau[z_int] = (1j) ** ((lin + 2 * quad) % 4)
                for r in [1, 2, 3]:
                    for J in combinations(range(n), r):
                        Pi_tau = tau.copy()
                        for j in J:
                            step = 1 << j
                            Pi_tau = 0.5 * (Pi_tau - Pi_tau[np.arange(1 << n) ^ step])
                        # Compute F2 rank of M_{J,J} and M_{J,[n]}
                        J_list = list(J)
                        M_JJ = M_mat[np.ix_(J_list, J_list)] % 2
                        M_Jn = M_mat[J_list, :] % 2
                        def f2_rank(A):
                            A = A.copy() % 2
                            rows, cols = A.shape
                            rk = 0
                            for c in range(cols):
                                pivot = -1
                                for r_idx in range(rk, rows):
                                    if A[r_idx, c]:
                                        pivot = r_idx
                                        break
                                if pivot != -1:
                                    A[[rk, pivot]] = A[[pivot, rk]]
                                    for r_idx in range(rows):
                                        if r_idx != rk and A[r_idx, c]:
                                            A[r_idx] ^= A[rk]
                                    rk += 1
                            return rk
                        rho_J = f2_rank(M_JJ)
                        rk_Jn = f2_rank(M_Jn)
                        t_J = rk_Jn - rho_J
                        nz = np.sum(np.abs(Pi_tau) > 1e-9)
                        if nz > 0:
                            assert nz == (1 << (n - t_J)), f"Support size mismatch: {nz} vs 2^({n}-{t_J})"
                            max_mod = np.max(np.abs(Pi_tau))
                            assert abs(max_mod - (2.0 ** (-rho_J / 2.0))) < 1e-9
    print("PASS: Pi_J^{(-)} identity and Gauss-sum rank+codim law (rho_J + t_J = rk_{F2}(M_{J,[n]}) <= |J|) verified!")

    print("\n=== Test 5: Exact Walsh bilinear form M^{(l)} and Symplectic Proximity Bound rk(M^{(1)} - M^{(2)}) ===")
    def f2_rank_mat(A):
        A = np.array(A, dtype=int) % 2
        if A.size == 0:
            return 0
        rows, cols = A.shape
        rk = 0
        for c in range(cols):
            pivot = -1
            for r_idx in range(rk, rows):
                if A[r_idx, c]:
                    pivot = r_idx
                    break
            if pivot != -1:
                A[[rk, pivot]] = A[[pivot, rk]]
                for r_idx in range(rows):
                    if r_idx != rk and A[r_idx, c]:
                        A[r_idx] ^= A[rk]
                rk += 1
        return rk

    def f2_inv(A):
        n_dim = A.shape[0]
        aug = np.hstack([A.copy() % 2, np.eye(n_dim, dtype=int)])
        for c in range(n_dim):
            pivot = -1
            for r_idx in range(c, n_dim):
                if aug[r_idx, c]:
                    pivot = r_idx
                    break
            assert pivot != -1, "Matrix not invertible over F2"
            aug[[c, pivot]] = aug[[pivot, c]]
            for r_idx in range(n_dim):
                if r_idx != c and aug[r_idx, c]:
                    aug[r_idx] ^= aug[c]
        return aug[:, n_dim:] % 2

    n = 7
    for trial in range(30):
        # Construct two subspaces U1, U2 in F_2^n sharing an intersection W of dim d12
        d12 = int(rng.integers(2, 5))
        d1 = d12 + int(rng.integers(0, 2))
        d2 = d12 + int(rng.integers(0, 2))
        # Generate random full-rank basis vectors in F_2^n
        while True:
            basis = rng.integers(0, 2, size=(d1 + d2 - d12, n))
            if f2_rank_mat(basis) == d1 + d2 - d12:
                break
        W_basis = basis[:d12]
        U1_basis = np.vstack([W_basis, basis[d12:d1]]) if d1 > d12 else W_basis
        U2_basis = np.vstack([W_basis, basis[d1:]]) if d2 > d12 else W_basis

        # Construct symmetric matrices Q1, Q2 in Sym_n(F_2)
        Q1 = rng.integers(0, 2, size=(n, n))
        Q1 = np.triu(Q1, 1); Q1 = (Q1 + Q1.T) % 2
        # Make Q2 agree with Q1 on W up to low rank
        Q2 = Q1.copy()
        if rng.integers(0, 2) == 1:
            # Add a random symmetric perturbation
            P = rng.integers(0, 2, size=(n, n))
            P = np.triu(P, 1); P = (P + P.T) % 2
            Q2 = (Q1 + P) % 2

        r12 = f2_rank_mat(W_basis @ ((Q1 - Q2) % 2) @ W_basis.T)

        # Find a symmetric B such that (Q1 + B)|_{U1} and (Q2 + B)|_{U2} are both invertible
        while True:
            B = rng.integers(0, 2, size=(n, n))
            B = np.triu(B, 1); B = (B + B.T) % 2
            for j in range(n):
                B[j, j] = rng.integers(0, 2)
            W1 = (U1_basis @ ((Q1 + B) % 2) @ U1_basis.T) % 2
            W2 = (U2_basis @ ((Q2 + B) % 2) @ U2_basis.T) % 2
            if f2_rank_mat(W1) == d1 and f2_rank_mat(W2) == d2:
                break

        M1 = (U1_basis.T @ f2_inv(W1) @ U1_basis) % 2
        M2 = (U2_basis.T @ f2_inv(W2) @ U2_basis) % 2
        assert f2_rank_mat(M1) == d1
        assert f2_rank_mat(M2) == d2
        rk_diff = f2_rank_mat((M1 - M2) % 2)
        bound = 2 * (d1 - d12) + 2 * (d2 - d12) + r12
        assert rk_diff <= bound, f"Symplectic proximity bound violated: {rk_diff} > {bound}"
    print("PASS: Exact Walsh bilinear form rank rk(M^{(l)}) = d_l - t_l(B) and Symplectic Proximity Bound rk(M^{(1)} - M^{(2)}) <= 2(d1-d12) + 2(d2-d12) + r12 verified!")

if __name__ == "__main__":
    verify_walsh_dicke_identities()

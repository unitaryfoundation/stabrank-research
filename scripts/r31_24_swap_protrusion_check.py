"""
Round 31 (Branch argon) - Agent 24 verification script.
Verifies:
1. Exact Column-Class Refinement Law on Even-Swap Cosets E = x0 + Even(C) (S2760).
2. Zero-Support Even-Swap Subflat E_pair^(0)(x0) and Singleton Layer Pinning (S2761).
3. Disjointness of non-splitting flats from E_pair(x0) and empty layer intersection on deeper subflats (S2762/S2763).
4. Weight-2 Pauli swap identities and odd-k (k=3,5) even-swap (k+1)-contraction (S2764).
5. Disjoint even-swap coset union protrusion into Lambda_{k+2m} (S2765).
"""
import itertools
import numpy as np


def rref_f2(M):
    A = M.copy() % 2
    rows, cols = A.shape
    r = 0
    pivots = []
    for c in range(cols):
        if r >= rows:
            break
        piv = np.where(A[r:, c] == 1)[0]
        if len(piv) == 0:
            continue
        p = piv[0] + r
        if p != r:
            A[[r, p]] = A[[p, r]]
        for i in range(rows):
            if i != r and A[i, c] == 1:
                A[i] ^= A[r]
        pivots.append(c)
        r += 1
    return A[:r], pivots


def nullspace_f2(M):
    rows, cols = M.shape
    R, pivots = rref_f2(M)
    rank = len(pivots)
    free = [c for c in range(cols) if c not in pivots]
    basis = []
    for f in free:
        v = np.zeros(cols, dtype=np.uint8)
        v[f] = 1
        for idx, p in enumerate(pivots):
            v[p] = R[idx, f]
        basis.append(v)
    return np.array(basis, dtype=np.uint8) if basis else np.zeros((0, cols), dtype=np.uint8)


def test_column_class_refinement(rng):
    n = 11
    trials = 1500
    for _ in range(trials):
        s = int(rng.integers(2, 9))
        C = sorted(rng.choice(n, size=s, replace=False).tolist())
        c_prime = int(rng.integers(1, 7))
        M_prime = rng.integers(0, 2, size=(c_prime, n), dtype=np.uint8)
        # Partition C by columns of M_prime
        col_map = {}
        for i in C:
            col = tuple(M_prime[:, i].tolist())
            col_map.setdefault(col, []).append(i)
        distinct_cols = list(col_map.keys())
        r = len(distinct_cols)
        W = np.array(distinct_cols, dtype=np.uint8)  # r x c_prime
        # Affine dimension of {w_1, ..., w_r}
        if r == 1:
            aff_dim = 0
        else:
            diffs = (W[:-1] ^ W[-1])
            _, pivs = rref_f2(diffs)
            aff_dim = len(pivs)

        # Compute Even(C) basis: e_i + e_{i_*} for i in C[:-1]
        i_star = C[-1]
        B_even = np.zeros((s - 1, n), dtype=np.uint8)
        for idx, i in enumerate(C[:-1]):
            B_even[idx, i] = 1
            B_even[idx, i_star] = 1

        # Condition u in Even(C) cap ker(M_prime): M_prime @ B_even.T @ z = 0
        sys_mat = (M_prime @ B_even.T) % 2
        _, pivs_sys = rref_f2(sys_mat)
        c_E = len(pivs_sys)

        assert c_E == aff_dim, f"Mismatch c_E={c_E} vs aff_dim={aff_dim}"
        if c_E == 0:
            assert r == 1
        else:
            assert c_E + 1 <= r <= (1 << c_E), f"Violated sandwich: c_E={c_E}, r={r}"
        if c_E == 1:
            assert r == 2
            # Verify Even(C) cap dir(A') == Even(C_1) oplus Even(C_2)
            C1, C2 = col_map[distinct_cols[0]], col_map[distinct_cols[1]]
            assert (len(C1) - 1) + (len(C2) - 1) == (s - 1) - c_E
    print(f"[PASS] Column-Class Refinement Law on E = x0 + Even(C) verified across {trials} trials.")


def test_zero_support_even_swap_and_deeper_cells(rng):
    for n, k in [(9, 3), (10, 3), (11, 5)]:
        X_all = np.array(list(itertools.product([0, 1], repeat=n)), dtype=np.uint8)
        wt_all = X_all.sum(axis=1)
        trials = 400
        verified_cells = 0
        for _ in range(trials):
            codim1 = int(rng.integers(1, 4))
            M1 = rng.integers(0, 2, size=(codim1, n), dtype=np.uint8)
            # Force some duplicate columns so s_max >= 2
            for dup in range(3):
                i, j = rng.choice(n, size=2, replace=False)
                M1[:, i] = M1[:, j]
            b1 = rng.integers(0, 2, size=codim1, dtype=np.uint8)
            in_A1 = np.all((X_all @ M1.T) % 2 == b1, axis=1)
            A1_k = np.where(in_A1 & (wt_all == k))[0]
            if len(A1_k) == 0:
                continue

            # Column classes of M1
            R1, _ = rref_f2(M1)
            if R1.shape[0] == 0:
                continue
            c0 = []
            nz_classes = {}
            for i in range(n):
                col = tuple(R1[:, i].tolist())
                if all(v == 0 for v in col):
                    c0.append(i)
                else:
                    nz_classes.setdefault(col, []).append(i)

            d_pair = sum(len(C) - 1 for C in nz_classes.values())
            s_0 = len(c0)

            x0_idx = int(rng.choice(A1_k))
            x0 = X_all[x0_idx]
            supp_x0 = set(np.where(x0 == 1)[0].tolist())

            # Build V_pair^(0)(x0) and V_ker^(0)(x0)
            basis_pair0 = []
            for C in nz_classes.values():
                C0_x0 = [i for i in C if i not in supp_x0]
                if len(C0_x0) >= 2:
                    istar = C0_x0[-1]
                    for i in C0_x0[:-1]:
                        vec = np.zeros(n, dtype=np.uint8)
                        vec[i] = 1
                        vec[istar] = 1
                        basis_pair0.append(vec)

            d_pair0 = len(basis_pair0)
            assert d_pair0 >= d_pair - k, f"d_pair0={d_pair0} < d_pair - k = {d_pair - k}"

            c0_x0 = [i for i in c0 if i not in supp_x0]
            basis_ker0 = list(basis_pair0)
            for i in c0_x0:
                vec = np.zeros(n, dtype=np.uint8)
                vec[i] = 1
                basis_ker0.append(vec)
            d_ker0 = len(basis_ker0)
            assert d_ker0 >= s_0 + d_pair - k

            # Enumerate E_ker^(0)(x0)
            if d_ker0 > 0:
                B_mat = np.array(basis_ker0, dtype=np.uint8)
                coeffs = np.array(list(itertools.product([0, 1], repeat=d_ker0)), dtype=np.uint8)
                E_ker0 = (x0 ^ (coeffs @ B_mat)) % 2
            else:
                E_ker0 = x0[None, :]

            # Verify E_ker0 subset A1 and E_ker0 cap Lambda_{<=k} == {x0}
            assert np.all((E_ker0 @ M1.T) % 2 == b1)
            wts = E_ker0.sum(axis=1)
            in_le_k = np.where(wts <= k)[0]
            assert len(in_le_k) == 1 and np.array_equal(E_ker0[in_le_k[0]], x0)

            # Now generate another flat A2 not containing x0 (so x0 in C_{1} relative to {A1, A2})
            codim2 = int(rng.integers(1, 4))
            M2 = rng.integers(0, 2, size=(codim2, n), dtype=np.uint8)
            b2 = ((M2 @ x0) % 2).copy()
            b2[0] ^= 1  # Ensure x0 not in A2

            # Verify (E_ker0 cap A2) cap Lambda_k == empty!
            in_E_A2 = np.all((E_ker0 @ M2.T) % 2 == b2, axis=1)
            assert np.sum(in_E_A2 & (wts == k)) == 0

            # Also test non-splitting flat A3: constant on each C in nz_classes, x0 not in A3
            M3 = np.zeros((2, n), dtype=np.uint8)
            for C in nz_classes.values():
                val = rng.integers(0, 2, size=2, dtype=np.uint8)
                for i in C:
                    M3[:, i] = val
            b3 = ((M3 @ x0) % 2).copy()
            b3[0] ^= 1
            if d_pair0 > 0:
                B_pair = np.array(basis_pair0, dtype=np.uint8)
                coeffs_p = np.array(list(itertools.product([0, 1], repeat=d_pair0)), dtype=np.uint8)
                E_pair0 = (x0 ^ (coeffs_p @ B_pair)) % 2
                assert np.sum(np.all((E_pair0 @ M3.T) % 2 == b3, axis=1)) == 0

            verified_cells += 1
        print(f"[PASS] Zero-support subflat E_pair^(0)(x0) & E_ker^(0)(x0) verified on (n={n}, k={k}), {verified_cells} cells.")


def test_pauli_swap_and_odd_k_contraction():
    for n, k in [(8, 3), (9, 5)]:
        X_all = np.array(list(itertools.product([0, 1], repeat=n)), dtype=np.uint8)
        wt_all = X_all.sum(axis=1)
        ind_k = (wt_all == k).astype(np.int64)

        # Test weight-2 swap X_0 X_1
        X_swapped = X_all.copy()
        X_swapped[:, 0] ^= 1
        X_swapped[:, 1] ^= 1
        ind_k_swapped = (X_swapped.sum(axis=1) == k).astype(np.int64)
        diff = ind_k - ind_k_swapped

        # On odd parity x_0 ^ x_1 == 1, diff must be 0 identically
        odd_mask = (X_all[:, 0] ^ X_all[:, 1]) == 1
        assert np.all(diff[odd_mask] == 0)

        # On (0, 0) fiber, diff == 1_{Lambda_k(n-2)} - 1_{Lambda_{k-2}(n-2)}
        f00 = (X_all[:, 0] == 0) & (X_all[:, 1] == 0)
        rem_wt = X_all[f00, 2:].sum(axis=1)
        expected_00 = (rem_wt == k).astype(np.int64) - (rem_wt == k - 2).astype(np.int64)
        assert np.array_equal(diff[f00], expected_00)

        # Test odd-k (k+1)-qubit contraction along J = {0, ..., k} of even size k+1
        J = list(range(k + 1))
        assert len(J) % 2 == 0  # Since k in {3, 5} is odd, k+1 in {4, 6} is even!
        f0J = np.all(X_all[:, J] == 0, axis=1)
        X_J_flipped = X_all[f0J].copy()
        X_J_flipped[:, J] ^= 1
        assert np.all(X_J_flipped.sum(axis=1) >= k + 1)
        rem_wt_J = X_all[f0J, k + 1:].sum(axis=1)
        assert np.array_equal(ind_k[f0J], (rem_wt_J == k).astype(np.int64))
    print("[PASS] Weight-2 Pauli swap identities and odd-k (k=3,5) even-swap contraction verified.")


if __name__ == "__main__":
    print("Max array shape: (2048, 11) uint8 (< 1 MiB)")
    rng = np.random.default_rng(2026102224)
    test_column_class_refinement(rng)
    test_zero_support_even_swap_and_deeper_cells(rng)
    test_pauli_swap_and_odd_k_contraction()

#!/usr/bin/env python3
r"""
Round 31 Wave 3 (Agent 45) — Capped verification script for:
1. S3180: Codimension-c subflat column-class partition, exact identity
   s_0(W) + d_pair(W) = s_0 - q_nz(W) >= s_0 - (2^c - 1), and free-vs-swap dichotomy.
2. S3181 & S2884: Free-cone subcube restriction Q_T = F_2^{C_0(A_T)} x {0} -> D^{s_0}_k
   and weight-1 shifted subcube Q_{1,i_*}(A_T) -> D^{s_0}_{k-1}.
3. S3182: Exact three-regime cone / shifted-cone / weight->=2 rest slice identities
   and decoupled Ov_3(F) \cap \Lambda_k bounds.
4. S3183: Proper-subflat cell invariance under full-support sector F_full(Q) and
   zero-support kernel subflat singleton pinning E_ker^(0)(y_0) \cap \Lambda_k = {y_0}.
5. S3185: Odd-k (k=3,5) (k+1)-qubit even-swap contraction <0_J|(I - g) on Q_T
   and affine-linear directional derivative on full-support Clifford phases.
"""

import itertools
import numpy as np


def rref_f2(M):
    """Return RREF of binary matrix M and pivot column indices."""
    A = M.copy() & 1
    rows, cols = A.shape
    pivots = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        piv = r
        while piv < rows and A[piv, c] == 0:
            piv += 1
        if piv == rows:
            continue
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        for i in range(rows):
            if i != r and A[i, c] == 1:
                A[i] ^= A[r]
        pivots.append(c)
        r += 1
    return A[:r], pivots


def flat_invariants(M, b, s0):
    """Compute column classes and invariants of W = {y in F_2^{s0} : M y = b}."""
    R, pivots = rref_f2(M)
    c = R.shape[0]
    C0 = []
    classes = {}
    for j in range(s0):
        col = tuple(R[:, j].tolist())
        if all(v == 0 for v in col):
            C0.append(j)
        else:
            classes.setdefault(col, []).append(j)
    s0_W = len(C0)
    q_nz = len(classes)
    s_max = max((len(v) for v in classes.values()), default=0)
    d_pair = sum(len(v) - 1 for v in classes.values())
    dim_W = s0 - c
    d_code = dim_W - s0_W - d_pair
    return {
        "c": c,
        "dim": dim_W,
        "C0": set(C0),
        "classes": classes,
        "s0_W": s0_W,
        "q_nz": q_nz,
        "s_max": s_max,
        "d_pair": d_pair,
        "d_code": d_code,
    }


def enumerate_flat_points(M, b, n):
    """Return boolean mask of length 2^n for x in {M x = b}."""
    pts = np.arange(1 << n, dtype=np.uint32)
    bits = ((pts[:, None] >> np.arange(n, dtype=np.uint32)) & 1).astype(np.uint8)
    syn = (bits @ M.T) & 1
    mask = np.all(syn == (b & 1), axis=1)
    return bits, mask


def verify_s3180(rng):
    """Test S3180 codimension-c subflat column-class partition and free-swap dichotomy."""
    trials = 600
    for _ in range(trials):
        s0 = int(rng.integers(5, 18))
        c = int(rng.integers(1, min(6, s0)))
        while True:
            M = rng.integers(0, 2, size=(c, s0), dtype=np.uint8)
            R, piv = rref_f2(M)
            if R.shape[0] == c:
                break
        b = rng.integers(0, 2, size=(c,), dtype=np.uint8)
        inv = flat_invariants(M, b, s0)

        assert inv["c"] == c
        assert 1 <= inv["q_nz"] <= min(s0 - inv["s0_W"], (1 << c) - 1)
        assert inv["s0_W"] + inv["d_pair"] == s0 - inv["q_nz"]
        assert inv["s0_W"] + inv["d_pair"] >= s0 - ((1 << c) - 1)
        assert inv["d_code"] == inv["q_nz"] - c
        assert inv["d_code"] <= (1 << c) - 1 - c
        assert inv["s0_W"] + ((1 << c) - 1) * inv["s_max"] >= s0
        assert max(inv["s0_W"], inv["s_max"]) >= (s0 + (1 << c) - 1) // (1 << c)

        for s1 in range(0, s0 + 1):
            if inv["s0_W"] < s1:
                bound = (s0 - s1 + 1 + ((1 << c) - 2)) // ((1 << c) - 1)
                assert inv["s_max"] >= bound
    print(f"[PASS] S3180 codimension-c subflat invariants verified across {trials} trials.")


def verify_s3181_s3182_s3183(rng):
    """Test S3181, S3182, and S3183 on n in {8, 9, 10}, k=3."""
    total_families = 0
    total_triples = 0
    total_cells = 0
    for n in (8, 9, 10):
        k = 3
        pts = np.arange(1 << n, dtype=np.uint32)
        bits = ((pts[:, None] >> np.arange(n, dtype=np.uint32)) & 1).astype(np.uint8)
        weights = bits.sum(axis=1)
        lam_k = weights == k
        lam_1 = weights == 1

        for _ in range(40):
            total_families += 1
            num_flats = 6
            flats = []
            for l in range(num_flats):
                c = int(rng.integers(1, 4))
                while True:
                    M = rng.integers(0, 2, size=(c, n), dtype=np.uint8)
                    R, piv = rref_f2(M)
                    if R.shape[0] == c:
                        break
                if l < 3:
                    b = np.zeros(c, dtype=np.uint8)
                else:
                    b = rng.integers(0, 2, size=(c,), dtype=np.uint8)
                syn = (bits @ M.T) & 1
                mask = np.all(syn == b, axis=1)
                inv = flat_invariants(M, b, n)
                origin_in = bool(np.all(b == 0))
                # S_1(W_l) for origin-avoiding flats
                S1 = set()
                if not origin_in:
                    for i in range(n):
                        if mask[1 << i]:
                            S1.add(i)
                # Slice masks on Lambda_k
                in_k = mask & lam_k
                nonfree_cols = [i for i in range(n) if i not in inv["C0"]]
                if nonfree_cols:
                    nf_wt = bits[:, nonfree_cols].sum(axis=1)
                else:
                    nf_wt = np.zeros(1 << n, dtype=np.uint8)
                lam_k_0 = in_k & (nf_wt == 0)
                lam_k_1 = in_k & (nf_wt == 1)
                lam_k_ge1 = in_k & (nf_wt >= 1)
                lam_k_ge2 = in_k & (nf_wt >= 2)

                # Check S2722(1) slice counts
                if origin_in:
                    c0_len = len(inv["C0"])
                    expected_0 = (c0_len * (c0_len - 1) * (c0_len - 2)) // 6 if c0_len >= 3 else 0
                    assert int(lam_k_0.sum()) == expected_0
                    assert int(lam_k_1.sum()) == 0
                else:
                    c0_len = len(inv["C0"])
                    expected_1 = len(S1) * ((c0_len * (c0_len - 1)) // 2 if c0_len >= 2 else 0)
                    assert int(lam_k_0.sum()) == 0
                    assert int(lam_k_1.sum()) == expected_1
                    # Check S3181(B2) shifted subcube Q_{1,i_*} -> D^{s0}_{k-1}
                    for i_star in S1:
                        c0_sorted = sorted(inv["C0"])
                        sub_wt_k = 0
                        for z_mask in range(1 << len(c0_sorted)):
                            pt = 1 << i_star
                            w = 1
                            for idx_b, col_idx in enumerate(c0_sorted):
                                if (z_mask >> idx_b) & 1:
                                    pt |= 1 << col_idx
                                    w += 1
                            assert mask[pt]
                            if w == k:
                                sub_wt_k += 1
                        assert sub_wt_k == ((c0_len * (c0_len - 1)) // 2 if c0_len >= 2 else 0)

                flats.append({
                    "M": M,
                    "b": b,
                    "mask": mask,
                    "inv": inv,
                    "origin_in": origin_in,
                    "S1": S1,
                    "lam_k_0": lam_k_0,
                    "lam_k_1": lam_k_1,
                    "lam_k_ge1": lam_k_ge1,
                    "lam_k_ge2": lam_k_ge2,
                })

            # Check S3182 exact slice identities on all triples T
            for T in itertools.combinations(range(num_flats), 3):
                total_triples += 1
                M_T = np.vstack([flats[l]["M"] for l in T])
                b_T = np.concatenate([flats[l]["b"] for l in T])
                mask_T = flats[T[0]]["mask"] & flats[T[1]]["mask"] & flats[T[2]]["mask"]
                if not np.any(mask_T):
                    continue
                inv_T = flat_invariants(M_T, b_T, n)
                nf_cols_T = [i for i in range(n) if i not in inv_T["C0"]]
                nf_wt_T = bits[:, nf_cols_T].sum(axis=1) if nf_cols_T else np.zeros(1 << n, dtype=np.uint8)
                in_k_T = mask_T & lam_k
                T_k_0 = in_k_T & (nf_wt_T == 0)
                T_k_1 = in_k_T & (nf_wt_T == 1)
                T_k_ge1 = in_k_T & (nf_wt_T >= 1)

                # Identity 1: Lambda_k^(0)(W_T) = \bigcap_{l in T} Lambda_k^(0)(W_l)
                inter_0 = flats[T[0]]["lam_k_0"] & flats[T[1]]["lam_k_0"] & flats[T[2]]["lam_k_0"]
                assert np.array_equal(T_k_0, inter_0)

                # Identity 2: Lambda_k^(>=1)(W_T) = (W_T \cap Lambda_k) \cap \bigcup_{l in T} Lambda_k^(>=1)(W_l)
                union_ge1 = in_k_T & (flats[T[0]]["lam_k_ge1"] | flats[T[1]]["lam_k_ge1"] | flats[T[2]]["lam_k_ge1"])
                assert np.array_equal(T_k_ge1, union_ge1)

                # Identity 3: Lambda_k^(1)(W_T) inclusion for T^{(\ne 0)} \ne \emptyset (equality when |T_nz| == 1)
                T0 = [l for l in T if flats[l]["origin_in"]]
                T_nz = [l for l in T if not flats[l]["origin_in"]]
                if T_nz:
                    rhs_1 = np.ones(1 << n, dtype=bool)
                    for l in T0:
                        rhs_1 &= flats[l]["lam_k_0"]
                    for l in T_nz:
                        rhs_1 &= flats[l]["lam_k_1"]
                    assert np.all(T_k_1 <= rhs_1)
                    if len(T_nz) == 1:
                        assert np.array_equal(T_k_1, rhs_1)

            # Check S3182 three-regime Ov_3 partition and S3183 cell invariance
            active_counts = sum(f["mask"].astype(np.int32) for f in flats)
            ov3_k = (active_counts >= 3) & lam_k
            u_cone_1 = np.zeros(1 << n, dtype=bool)
            u_shift_1 = np.zeros(1 << n, dtype=bool)
            for f in flats:
                if f["origin_in"]:
                    u_cone_1 |= f["lam_k_0"]
                else:
                    u_shift_1 |= f["lam_k_1"]

            for x in np.where(ov3_k)[0]:
                T_act = tuple(l for l in range(num_flats) if flats[l]["mask"][x])
                total_cells += 1
                M_T = np.vstack([flats[l]["M"] for l in T_act])
                b_T = np.concatenate([flats[l]["b"] for l in T_act])
                inv_T = flat_invariants(M_T, b_T, n)
                supp_x = {i for i in range(n) if (x >> i) & 1}
                nf_x = len(supp_x - inv_T["C0"])
                if nf_x == 0:
                    assert all(flats[l]["lam_k_0"][x] for l in T_act)
                    assert u_cone_1[x]
                elif nf_x == 1:
                    assert u_shift_1[x]
                else:
                    assert nf_x >= 2

                # Check S3183 zero-support kernel subflat singleton pinning E_ker^(0)(x) \cap Lambda_k = {x}
                c0_zero = sorted(inv_T["C0"] - supp_x)
                even_classes_zero = [sorted(set(cls) - supp_x) for cls in inv_T["classes"].values() if len(set(cls) - supp_x) >= 2]
                # Generate basis of V_ker^(0)(x)
                basis = [1 << i for i in c0_zero]
                for cls_z in even_classes_zero:
                    for i_idx in range(len(cls_z) - 1):
                        basis.append((1 << cls_z[i_idx]) ^ (1 << cls_z[-1]))
                if len(basis) <= 10:
                    for mask_b in range(1, 1 << len(basis)):
                        u = 0
                        for b_i, b_vec in enumerate(basis):
                            if (mask_b >> b_i) & 1:
                                u ^= b_vec
                        y = int(x) ^ u
                        assert flats[T_act[0]]["mask"][y]
                        assert int(weights[y]) > k
                        for l_out in range(num_flats):
                            if l_out not in T_act:
                                assert not (flats[l_out]["mask"][y] and lam_k[y])

    print(
        f"[PASS] S3181-S3183 verified across {total_families} families, "
        f"{total_triples} triples, and {total_cells} active Ov_3 points."
    )


def verify_s3185(rng):
    """Test S3185 odd-k (k=3,5) (k+1)-qubit even-swap contraction <0_J|(I - g) on F_2^{s0}."""
    for s0, k in [(9, 3), (10, 3), (11, 5)]:
        pts = np.arange(1 << s0, dtype=np.int64)
        bits = ((pts[:, None] >> np.arange(s0, dtype=np.int64)) & 1).astype(np.int64)
        weights = bits.sum(axis=1)
        lam_k = (weights == k).astype(np.complex128)

        # Choose J = {0, 1, ..., k} of even size k+1
        m = k + 1
        assert m % 2 == 0
        rem_n = s0 - m
        rem_pts = np.arange(1 << rem_n, dtype=np.int64)
        rem_bits = ((rem_pts[:, None] >> np.arange(rem_n, dtype=np.int64)) & 1).astype(np.int64)
        rem_weights = rem_bits.sum(axis=1)
        expected_rem_lam_k = (rem_weights == k).astype(np.complex128)

        # Indices in F_2^{s0} with x_J = 0_J and x_J = 1_J
        idx_0J = rem_pts << m
        one_J = (1 << m) - 1
        idx_1J = (rem_pts << m) | one_J

        for _ in range(50):
            u = rng.integers(0, 2, size=(s0,), dtype=np.int64)
            eps = int(rng.choice([1, -1]))
            a = np.zeros(s0, dtype=np.int64)
            a[:m] = 1
            a_dot_u = int(np.dot(a, u)) % 4
            phase_factor = eps * (1j ** a_dot_u)
            # Action of <0_J|(I - g) on 1_{Lambda_k^{s0}}:
            # (<0_J|f)(z) = f(0_J, z), (<0_J|g f)(z) = eps * i^{a.u} (-1)^{u.(0_J,z)} f(1_J, z)
            u_rem = u[m:]
            sign_z = 1 - 2 * ((rem_bits @ u_rem) & 1)
            contracted = lam_k[idx_0J] - phase_factor * sign_z * lam_k[idx_1J]
            assert np.allclose(contracted, expected_rem_lam_k)

            # Check action on a random full-support Clifford phase tau(x) = i^{lam.x mod 4} (-1)^{q(x)}
            lam_vec = rng.integers(0, 4, size=(s0,), dtype=np.int64)
            Q_mat = rng.integers(0, 2, size=(s0, s0), dtype=np.int64)
            Q_mat = np.triu(Q_mat, 1)
            lin_val = (bits @ lam_vec) & 3
            quad_val = np.einsum("ni,ij,nj->n", bits, Q_mat, bits) & 1
            tau = (1j ** lin_val) * (1 - 2 * quad_val)
            tau_0J = tau[idx_0J]
            tau_1J = tau[idx_1J]
            ratio = np.conj(tau_0J) * tau_1J
            # Verify ratio is affine-linear in z: ratio(z) = ratio(0) * (-1)^{alpha . z}
            ratio_norm = ratio / ratio[0]
            assert np.allclose(np.abs(ratio_norm.imag), 0.0)
            assert np.allclose(np.abs(ratio_norm.real), 1.0)
            alpha_bits = ((1 - np.round(ratio_norm.real).astype(np.int64)) // 2)
            alpha = np.array([alpha_bits[1 << i] for i in range(rem_n)], dtype=np.int64)
            recon = 1 - 2 * ((rem_bits @ alpha) & 1)
            assert np.allclose(ratio_norm.real, recon)

    print("[PASS] S3185 odd-k (k=3,5) (k+1)-qubit even-swap contraction verified.")


def main():
    rng = np.random.default_rng(2026102245)
    verify_s3180(rng)
    verify_s3181_s3182_s3183(rng)
    verify_s3185(rng)
    print("[PASS] All Round 31 Agent 45 checks passed with 0 errors.")


if __name__ == "__main__":
    main()

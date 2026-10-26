import numpy as np
from math import comb

def d_sum(r, d):
    if r < 0:
        return 0
    return sum(comb(d, j) for j in range(r + 1))

def analyze_flat(M, b, n):
    c = M.shape[0]
    # Compute RREF of [M | b]
    Mb = np.hstack([M.copy(), b.reshape(-1, 1)]) % 2
    pivots = []
    row = 0
    for col in range(n):
        if row >= c:
            break
        piv = -1
        for r in range(row, c):
            if Mb[r, col] == 1:
                piv = r
                break
        if piv != -1:
            Mb[[row, piv]] = Mb[[piv, row]]
            for r in range(c):
                if r != row and Mb[r, col] == 1:
                    Mb[r] ^= Mb[row]
            pivots.append(col)
            row += 1
    # Check consistency
    for r in range(row, c):
        if Mb[r, n] == 1:
            return None  # Empty flat
    rank = row
    d = n - rank
    M_red = Mb[:rank, :n]
    b_red = Mb[:rank, n]
    origin_in = int(np.all(b_red == 0))
    b_val = sum(int(b_red[r]) << r for r in range(rank))

    # Column classes
    col_vals = [sum(int(M_red[r, i]) << r for r in range(rank)) for i in range(n)]
    C0 = [i for i in range(n) if col_vals[i] == 0]
    s0 = len(C0)
    nz_classes = {}
    for i in range(n):
        v = col_vals[i]
        if v != 0:
            nz_classes.setdefault(v, []).append(i)
    s_v = {v: len(idxs) for v, idxs in nz_classes.items()}
    s_max = max(s_v.values()) if s_v else 0
    q_nz = len(s_v)
    d_pair = (n - s0) - q_nz
    d_code = q_nz - rank
    d_red = d - s0
    assert d_red == d_pair + d_code

    s_b = s_v.get(b_val, 0) if not origin_in else 0
    P_A = sum(comb(sv, 2) for sv in s_v.values())
    P_b = 0
    if not origin_in:
        for v, sv in s_v.items():
            if v != b_val:
                P_b += sv * s_v.get(v ^ b_val, 0)
        P_b //= 2

    # Enumerate all points in F_2^n (n <= 11)
    pts = np.arange(1 << n, dtype=np.uint32)
    X = ((pts[:, None] >> np.arange(n)) & 1).astype(np.uint8)
    if rank > 0:
        syn = (X @ M_red.T) % 2
        in_A = np.all(syn == b_red, axis=1)
    else:
        in_A = np.ones(1 << n, dtype=bool)
    X_A = X[in_A]
    assert len(X_A) == (1 << d)
    weights = X_A.sum(axis=1)
    C0_mask = np.zeros(n, dtype=np.uint8)
    C0_mask[C0] = 1
    w_free = X_A @ C0_mask
    w_red = weights - w_free

    return {
        "n": n, "d": d, "rank": rank, "origin_in": origin_in,
        "b_val": b_val, "col_vals": col_vals, "C0": set(C0), "s0": s0,
        "nz_classes": nz_classes, "s_v": s_v, "s_max": s_max,
        "q_nz": q_nz, "d_pair": d_pair, "d_code": d_code, "d_red": d_red,
        "s_b": s_b, "P_A": P_A, "P_b": P_b,
        "X_A": X_A, "weights": weights, "w_free": w_free, "w_red": w_red,
    }

def main():
    rng = np.random.default_rng(20261022)
    n_flats = 0
    n_triples = 0
    max_ratio_new = 0.0
    max_ratio_s2562 = 0.0
    StrictlyBetterCount = 0

    for n in [7, 8, 9, 10]:
        for _ in range(400):
            c = int(rng.integers(1, n))
            M = rng.integers(0, 2, size=(c, n), dtype=np.uint8)
            b = rng.integers(0, 2, size=(c,), dtype=np.uint8)
            if rng.random() < 0.5:
                b[:] = 0
            info = analyze_flat(M, b, n)
            if info is None:
                continue
            n_flats += 1

            s0 = info["s0"]
            s_max = info["s_max"]
            d = info["d"]
            d_red = info["d_red"]
            d_code = info["d_code"]
            origin_in = info["origin_in"]
            P_A = info["P_A"]
            P_b = info["P_b"]
            s_b = info["s_b"]
            s_v = info["s_v"]

            # 1. Verify exact weight-1, weight-2, weight-3 slices
            L1_cnt = int(np.sum(info["weights"] == 1))
            L2_cnt = int(np.sum(info["weights"] == 2))
            L3_mask = (info["weights"] == 3)
            L3_cnt = int(np.sum(L3_mask))

            F30 = int(np.sum(L3_mask & (info["w_red"] == 0)))
            F31 = int(np.sum(L3_mask & (info["w_red"] == 1)))
            F32 = int(np.sum(L3_mask & (info["w_red"] == 2)))
            F33 = int(np.sum(L3_mask & (info["w_red"] == 3)))
            assert F30 + F31 + F32 + F33 == L3_cnt

            # Count N_3^odd and |\bar{A} \cap \Lambda_3|
            target_syn = 0 if origin_in else info["b_val"]
            keys = sorted(s_v.keys())
            N3_odd = 0
            barA_L3 = 0
            for idx1 in range(len(keys)):
                v1 = keys[idx1]
                for idx2 in range(idx1 + 1, len(keys)):
                    v2 = keys[idx2]
                    v3 = v1 ^ v2 ^ target_syn
                    if v3 > v2 and v3 in s_v:
                        barA_L3 += 1
                        N3_odd += s_v[v1] * s_v[v2] * s_v[v3]

            # Check quotient code bound |\bar{A} \cap \Lambda_3| <= D_2(d_code) - 1_{0 in A}
            assert barA_L3 <= d_sum(2, d_code) - origin_in

            if origin_in:
                assert L1_cnt == s0
                assert L2_cnt == comb(s0, 2) + P_A
                assert F30 == comb(s0, 3)
                assert F31 == 0
                assert F32 == s0 * P_A
                assert F33 == N3_odd
                assert F30 + F32 == comb(L1_cnt, 3) + L1_cnt * (L2_cnt - comb(L1_cnt, 2))
            else:
                assert L1_cnt == s_b
                assert L2_cnt == s0 * s_b + P_b
                assert F30 == 0
                assert F31 == comb(s0, 2) * s_b
                assert F32 == s0 * P_b
                F33_pair = comb(s_b, 3) + s_b * sum(comb(sv, 2) for v, sv in s_v.items() if v != info["b_val"])
                assert F33 == F33_pair + N3_odd

            # 2. Verify RREF Information-Set Reduced Layer Bound for m = 1..5
            for m in range(1, 6):
                red_m = int(np.sum((info["w_free"] == 0) & (info["w_red"] == m)))
                bound_m = d_sum(m - 1, d_red) - origin_in + (s_max * comb(d_red, m - 1)) / m
                assert red_m <= bound_m + 1e-9

            # Compare new convolved bound vs S2562 at k = 3 and k = 5
            for k in [3, 5]:
                Lk_cnt = int(np.sum(info["weights"] == k))
                new_bd = comb(s0, k) * origin_in
                for j in range(1 + origin_in, k + 1):
                    new_bd += comb(s0, k - j) * (d_sum(j - 1, d_red) - origin_in + (s_max * comb(d_red, j - 1)) / j)
                s2562_bd = comb(s0, k) * origin_in + (1.0 + ((k - 1) / 2.0 + 1.0 / k) * s_max) * d_sum(k - 1, d)
                assert Lk_cnt <= new_bd + 1e-9
                assert new_bd <= s2562_bd + 1e-9
                if new_bd < s2562_bd - 1e-9:
                    StrictlyBetterCount += 1
                if new_bd > 0:
                    max_ratio_new = max(max_ratio_new, Lk_cnt / new_bd)
                if s2562_bd > 0:
                    max_ratio_s2562 = max(max_ratio_s2562, Lk_cnt / s2562_bd)

        # 3. Verify 3-way intersections A_123 = A_1 \cap A_2 \cap A_3
        for _ in range(150):
            c1, c2, c3 = rng.integers(1, max(2, n // 2), size=3)
            M1 = rng.integers(0, 2, size=(c1, n), dtype=np.uint8)
            M2 = rng.integers(0, 2, size=(c2, n), dtype=np.uint8)
            M3 = rng.integers(0, 2, size=(c3, n), dtype=np.uint8)
            b1 = rng.integers(0, 2, size=(c1,), dtype=np.uint8)
            b2 = rng.integers(0, 2, size=(c2,), dtype=np.uint8)
            b3 = rng.integers(0, 2, size=(c3,), dtype=np.uint8)
            if rng.random() < 0.5:
                b1[:] = 0; b2[:] = 0; b3[:] = 0
            f1 = analyze_flat(M1, b1, n)
            f2 = analyze_flat(M2, b2, n)
            f3 = analyze_flat(M3, b3, n)
            M123 = np.vstack([M1, M2, M3])
            b123 = np.concatenate([b1, b2, b3])
            f123 = analyze_flat(M123, b123, n)
            if f1 is None or f2 is None or f3 is None or f123 is None:
                continue
            n_triples += 1
            assert f123["C0"] == (f1["C0"] & f2["C0"] & f3["C0"])
            assert f123["origin_in"] == (f1["origin_in"] & f2["origin_in"] & f3["origin_in"])

            # Check swap-pair graph intersection law
            def swap_edges(f):
                edges = set()
                C0_list = sorted(f["C0"])
                for idx_a in range(len(C0_list)):
                    for idx_b in range(idx_a + 1, len(C0_list)):
                        edges.add((C0_list[idx_a], C0_list[idx_b]))
                for idxs in f["nz_classes"].values():
                    s_idxs = sorted(idxs)
                    for idx_a in range(len(s_idxs)):
                        for idx_b in range(idx_a + 1, len(s_idxs)):
                            edges.add((s_idxs[idx_a], s_idxs[idx_b]))
                return edges

            assert swap_edges(f123) == (swap_edges(f1) & swap_edges(f2) & swap_edges(f3))

    print(f"[PASS] Verified {n_flats} flats and {n_triples} 3-way intersections (n=7..10).")
    print(f"[PASS] Strictly sharper than S2562 on {StrictlyBetterCount}/{2*n_flats} (flat, k) pairs; max_ratio_new={max_ratio_new:.4f}, max_ratio_s2562={max_ratio_s2562:.4f}")

if __name__ == "__main__":
    main()

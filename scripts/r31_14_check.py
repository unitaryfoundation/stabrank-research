"""
Round 31, Agent 14: Exact verification of Column-Multiplicity Layer Bounds,
Decoupled Free-Subcube / Swap-Class Split, Centralized Krawtchouk Identity,
Parseval Dual-Bias Second Moment, and Intersection Flat Meet Laws.
Memory budget: < 10 MiB (n <= 12).
"""
import math
import numpy as np


def comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)


def D_k(d: int, k: int) -> int:
    if d < 0:
        return 0
    return sum(comb(d, j) for j in range(k + 1))


def gf2_rref(M: np.ndarray):
    A = M.copy() % 2
    m, n = A.shape
    pivots = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        piv = -1
        for i in range(r, m):
            if A[i, c] == 1:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        for i in range(m):
            if i != r and A[i, c] == 1:
                A[i] ^= A[r]
        pivots.append(c)
        r += 1
    return A[:r], pivots


def analyze_flat(M: np.ndarray, b: np.ndarray, n: int):
    # Reduce (M | b) to check consistency and compute rank
    Mb = np.hstack([M % 2, b.reshape(-1, 1) % 2])
    R, pivs = gf2_rref(Mb)
    if len(pivs) > 0 and pivs[-1] == n:
        return None  # empty flat
    c = len(pivs)
    d = n - c
    M_red = R[:, :n]
    b_red = R[:, n]
    origin_in_A = int(np.all(b_red == 0))

    # Column classes of M_red
    C0 = []
    classes = {}
    for i in range(n):
        col = tuple(M_red[:, i].tolist())
        if all(v == 0 for v in col):
            C0.append(i)
        else:
            classes.setdefault(col, []).append(i)
    s0 = len(C0)
    q_nz = len(classes)
    s_vals = [len(idx) for idx in classes.values()]
    s_max = max(s_vals) if s_vals else 0
    d_pair = sum(sv - 1 for sv in s_vals)
    d_code = q_nz - c
    P_A = sum(comb(sv, 2) for sv in s_vals)
    b_tuple = tuple(b_red.tolist())
    s_b = len(classes.get(b_tuple, [])) if not origin_in_A else 0

    return {
        "c": c,
        "d": d,
        "M_red": M_red,
        "b_red": b_red,
        "origin_in_A": origin_in_A,
        "C0": set(C0),
        "classes": classes,
        "s0": s0,
        "q_nz": q_nz,
        "s_vals": s_vals,
        "s_max": s_max,
        "d_pair": d_pair,
        "d_code": d_code,
        "P_A": P_A,
        "s_b": s_b,
    }


def krawtchouk_exact(n: int, k: int, w: int) -> int:
    return sum(((-1) ** j) * comb(w, j) * comb(n - w, k - j) for j in range(k + 1))


def krawtchouk_centralized(n: int, k: int, w: int) -> int:
    m = min(w, n - w)
    delta = abs(n - 2 * w)
    sgn = 1 if (n - 2 * w) >= 0 else -1
    total = sum(((-1) ** p) * comb(m, p) * comb(delta, k - 2 * p) for p in range(k // 2 + 1))
    return (sgn ** k) * total


def main():
    rng = np.random.default_rng(3114)
    print("Max array shape: (4096, 12) uint8 (< 1 MiB)")

    # 1. Verify centralized Krawtchouk identity for all 1 <= n <= 20, 0 <= k, w <= n
    kraw_checks = 0
    for n in range(1, 21):
        for k in range(n + 1):
            for w in range(n + 1):
                v1 = krawtchouk_exact(n, k, w)
                v2 = krawtchouk_centralized(n, k, w)
                assert v1 == v2, f"Krawtchouk mismatch at n={n}, k={k}, w={w}: {v1} vs {v2}"
                bound = sum(comb(n // 2, p) * comb(abs(n - 2 * w), k - 2 * p) for p in range(k // 2 + 1))
                assert abs(v1) <= bound
                kraw_checks += 1
    print(f"[PASS] Centralized Krawtchouk identity & bound verified on {kraw_checks} triples (n<=20).")

    # 2. Verify flat decomposition, (j,p,r) bound, decoupled split bound, and Parseval moment on random flats
    trials = 0
    max_ratio_split = 0.0
    max_ratio_jpr = 0.0
    max_ratio_dist3 = 0.0
    inter_checks = 0

    for n in range(6, 12):
        # Precompute hypercube points and weights
        pts = ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1).astype(np.uint8)
        wts = pts.sum(axis=1)

        for _ in range(400):
            c_raw = int(rng.integers(1, n))
            mode = int(rng.integers(0, 4))
            if mode == 0:
                # Unstructured random parity checks
                M = rng.integers(0, 2, size=(c_raw, n), dtype=np.uint8)
            elif mode == 1:
                # Many free coordinates + small palette
                M = np.zeros((c_raw, n), dtype=np.uint8)
                n_free = int(rng.integers(1, n - 1))
                pal_size = int(rng.integers(1, min(8, 1 << c_raw)))
                pal = rng.integers(0, 2, size=(pal_size, c_raw), dtype=np.uint8)
                for i in range(n_free, n):
                    M[:, i] = pal[rng.integers(0, pal_size)]
            elif mode == 2:
                # Giant swap classes (no free coords)
                pal_size = int(rng.integers(1, max(2, n // 2)))
                pal = rng.integers(0, 2, size=(pal_size, c_raw), dtype=np.uint8)
                for p_idx in range(pal_size):
                    if np.all(pal[p_idx] == 0):
                        pal[p_idx, 0] = 1
                M = np.zeros((c_raw, n), dtype=np.uint8)
                for i in range(n):
                    M[:, i] = pal[rng.integers(0, pal_size)]
            else:
                # Distinct non-zero columns (s_max = 1)
                M = rng.integers(0, 2, size=(c_raw, n), dtype=np.uint8)

            b = rng.integers(0, 2, size=(c_raw,), dtype=np.uint8)
            if rng.random() < 0.5:
                b[:] = 0

            info = analyze_flat(M, b, n)
            if info is None:
                continue
            trials += 1

            # Check 3-part dimension conservation law: d = s0 + d_pair + d_code
            d = info["d"]
            s0 = info["s0"]
            s_max = info["s_max"]
            d_pair = info["d_pair"]
            d_code = info["d_code"]
            P_A = info["P_A"]
            origin_in_A = info["origin_in_A"]
            assert d == s0 + d_pair + d_code, f"Dim law failed: {d} != {s0}+{d_pair}+{d_code}"
            assert P_A <= ((n - s0) * max(0, s_max - 1)) // 2
            assert P_A <= (s_max * d_pair) // 2

            # Evaluate flat points
            c = info["c"]
            if c == 0:
                in_A = np.ones(1 << n, dtype=bool)
            else:
                in_A = np.all((pts @ info["M_red"].T) % 2 == info["b_red"], axis=1)
            assert int(in_A.sum()) == (1 << d)

            # Check Parseval dual second moment E_{h in A_0^perp}[(n - 2|h|)^2] = s0^2 + sum_{v!=0} s_v^2
            if c == 0:
                dual_words = np.zeros((1, n), dtype=np.uint8)
            else:
                z = ((np.arange(1 << c)[:, None] >> np.arange(c)) & 1).astype(np.uint8)
                dual_words = (z @ info["M_red"]) % 2
            dual_wts = dual_words.sum(axis=1)
            lhs_moment2 = np.mean((n - 2 * dual_wts) ** 2)
            rhs_moment2 = s0 ** 2 + sum(sv ** 2 for sv in info["s_vals"])
            assert abs(lhs_moment2 - rhs_moment2) < 1e-9
            assert rhs_moment2 == s0 ** 2 + (n - s0) + 2 * P_A

            # Check layer bounds for 2 <= k <= min(5, n)
            for k in range(2, min(6, n + 1)):
                actual = int(np.sum(in_A & (wts == k)))

                # (a) Decoupled Free-Subcube / Swap-Class Split Bound
                split_bound = comb(s0, k) * origin_in_A + (1.0 + ((k - 1) / 2.0 + 1.0 / k) * s_max) * D_k(d, k - 1)
                assert actual <= split_bound + 1e-9, f"Split bound failed: {actual} > {split_bound}"
                if split_bound > 0:
                    max_ratio_split = max(max_ratio_split, actual / split_bound)

                # (b) Linear-code distance-3 collapse when 0 in A and s_max <= 1
                if origin_in_A and s_max <= 1:
                    dist3_bound = comb(s0, k) + (4.0 / 3.0) * sum(
                        comb(s0, j) * D_k(d - s0, k - 1 - j) for j in range(0, k - 2)
                    )
                    assert actual <= dist3_bound + 1e-9, f"Dist3 bound failed: {actual} > {dist3_bound}"
                    if dist3_bound > 0:
                        max_ratio_dist3 = max(max_ratio_dist3, actual / dist3_bound)

                # (c) Exact (j, p, r) Column-Multiplicity Layer Bound
                jpr_bound = 0.0
                for j in range(k + 1):
                    for p in range((k - j) // 2 + 1):
                        r = k - j - 2 * p
                        even_term = min(comb(P_A, p), D_k(d_pair, 2 * p))
                        if r == 0:
                            odd_term = float(origin_in_A)
                        elif r == 1:
                            odd_term = float(info["s_b"] * (1 - origin_in_A))
                        elif r == 2 and origin_in_A:
                            odd_term = 0.0
                        else:
                            odd_1 = (s_max / r) * comb(n - s0, r - 1)
                            odd_2 = (s_max ** r) * (D_k(d_code, r - 1) + comb(d_code, r - 1) / r)
                            odd_term = min(odd_1, odd_2)
                        jpr_bound += comb(s0, j) * even_term * odd_term
                assert actual <= jpr_bound + 1e-9, f"JPR bound failed: {actual} > {jpr_bound}"
                if jpr_bound > 0:
                    max_ratio_jpr = max(max_ratio_jpr, actual / jpr_bound)

                # (d) Exact Krawtchouk identity at k=2 when 0 in A
                if k == 2 and origin_in_A:
                    assert actual == comb(s0, 2) + P_A

        # 3. Check Intersection Flat Meet Laws on pairs of flats
        for _ in range(100):
            M1 = rng.integers(0, 2, size=(2, n), dtype=np.uint8)
            b1 = rng.integers(0, 2, size=(2,), dtype=np.uint8)
            M2 = rng.integers(0, 2, size=(2, n), dtype=np.uint8)
            b2 = rng.integers(0, 2, size=(2,), dtype=np.uint8)
            f1 = analyze_flat(M1, b1, n)
            f2 = analyze_flat(M2, b2, n)
            f12 = analyze_flat(np.vstack([M1, M2]), np.concatenate([b1, b2]), n)
            if f1 is None or f2 is None or f12 is None:
                continue
            inter_checks += 1
            assert f12["C0"] == (f1["C0"] & f2["C0"])
            assert f12["origin_in_A"] == (f1["origin_in_A"] and f2["origin_in_A"])

    print(
        f"[PASS] {trials} flats & {inter_checks} intersections verified: "
        f"max_ratio_split={max_ratio_split:.4f}, max_ratio_jpr={max_ratio_jpr:.4f}, max_ratio_dist3={max_ratio_dist3:.4f}"
    )


if __name__ == "__main__":
    main()

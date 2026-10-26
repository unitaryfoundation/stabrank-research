"""
Round 31 Wave 3 — Agent 35 Verification Script:
Codimension->=2 Layer-Cell Hull Kraft Law, Universal Anchor Difference Formula,
Disjoint-Puncture Dyadic Denominator & Greedy Binary Gap, and Fixed-k Thresholds.
"""

import math
from itertools import combinations, product
import numpy as np


def D_k(d: int, k: int) -> int:
    if d < 0:
        return 0
    return sum(math.comb(d, j) for j in range(min(d, k) + 1))


def d0_star(D: int, k: int) -> int:
    for d0 in range(1, 200):
        if (1 << max(0, d0 - D)) > D_k(d0, k) and d0 >= D:
            return d0
    raise RuntimeError("d0_star not found")


def affine_hull_f2(points: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return (x0, basis_rows) of aff_{F_2}(points)."""
    assert len(points) >= 1
    x0 = points[0].copy()
    diffs = (points[1:] ^ x0).astype(np.uint8)
    basis = []
    for v in diffs:
        w = v.copy()
        for b in basis:
            lead = int(np.argmax(b))
            if w[lead]:
                w ^= b
        if np.any(w):
            basis.append(w)
            basis.sort(key=lambda r: int(np.argmax(r)))
    if not basis:
        return x0, np.zeros((0, points.shape[1]), dtype=np.uint8)
    return x0, np.array(basis, dtype=np.uint8)


def test_thresholds():
    print("=== Test 1: Exact Constant Thresholds d_0^*(D, k) for k in {3, 5, 7} ===")
    table = {}
    for k in (3, 5, 7):
        row = {}
        for D in (0, 2, 3, 4, 5, 6, 8, 9, 12):
            d0 = d0_star(D, k)
            assert (1 << (d0 - D)) > D_k(d0, k)
            if d0 > D:
                assert (1 << (d0 - 1 - D)) <= D_k(d0 - 1, k)
            row[D] = d0
        table[k] = row
        print(f"  k = {k}: {row}")
    return table


def test_codim2_puncture_law():
    print("\n=== Test 2: Universal Codimension->=2 Puncture Law on Layer-Cell Hulls F_*(T) ===")
    rng = np.random.default_rng(3135)
    trials = 0
    nonempty_intersections = 0
    for n, k in [(8, 3), (9, 3), (10, 5)]:
        # Generate all weight-k vectors in F_2^n
        lam_k = []
        for comb in combinations(range(n), k):
            v = np.zeros(n, dtype=np.uint8)
            v[list(comb)] = 1
            lam_k.append(v)
        lam_k = np.array(lam_k, dtype=np.uint8)

        for _ in range(150):
            # Random ambient flat A_T containing some weight-k points
            c_T = int(rng.integers(1, 3))
            M_T = rng.integers(0, 2, size=(c_T, n), dtype=np.uint8)
            b_T = rng.integers(0, 2, size=c_T, dtype=np.uint8)
            in_AT = np.all((lam_k @ M_T.T) % 2 == b_T, axis=1)
            pts_AT = lam_k[in_AT]
            if len(pts_AT) < 4:
                continue

            # Generate external flats A_{l'} (codim 1, 2, 3 in F_2^n)
            num_ext = 8
            ext_flats = []
            for _ in range(num_ext):
                c_ext = int(rng.integers(1, 4))
                M_e = rng.integers(0, 2, size=(c_ext, n), dtype=np.uint8)
                b_e = rng.integers(0, 2, size=c_ext, dtype=np.uint8)
                ext_flats.append((M_e, b_e))

            # Punctured in-layer cell Omega_T^circ
            mask_omega = np.ones(len(pts_AT), dtype=bool)
            for M_e, b_e in ext_flats:
                in_e = np.all((pts_AT @ M_e.T) % 2 == b_e, axis=1)
                mask_omega &= ~in_e
            omega = pts_AT[mask_omega]
            if len(omega) == 0:
                continue

            x0, basis = affine_hull_f2(omega)
            d_star = len(basis)
            if d_star == 0:
                continue
            trials += 1

            # Enumerate all 2^{d_star} points of F_*(T)
            coeffs = np.array(list(product([0, 1], repeat=d_star)), dtype=np.uint8)
            F_star = x0 ^ ((coeffs @ basis) % 2)
            assert len(F_star) == (1 << d_star)

            # Check every external flat A_{l'} on F_*(T)
            for M_e, b_e in ext_flats:
                inter = F_star[np.all((F_star @ M_e.T) % 2 == b_e, axis=1)]
                if len(inter) > 0:
                    nonempty_intersections += 1
                    # Must be a power of 2 <= 2^{d_star - 2}
                    assert (len(inter) & (len(inter) - 1)) == 0
                    codim = d_star - int( round(math.log2(len(inter))) )
                    assert codim >= 2, f"Found codim {codim} < 2!"
    print(f"  Verified {trials} random layer-cell hulls and {nonempty_intersections} non-empty punctures: 100% had codim >= 2!")


def v_varpi(z: complex) -> int:
    """Exact varpi-adic valuation for Gaussian dyadic rationals z * 2^K in Z[i]."""
    if abs(z) < 1e-12:
        return 999
    # Scale by 2^20 to get Gaussian integer
    scale = 1 << 20
    zr = int(round(z.real * scale))
    zi = int(round(z.imag * scale))
    assert abs(zr / scale - z.real) < 1e-9 and abs(zi / scale - z.imag) < 1e-9
    norm = zr * zr + zi * zi
    # v_2(norm) = v_varpi(z * 2^20) = v_varpi(z) + 40
    v = 0
    while norm % 2 == 0:
        norm //= 2
        v += 1
    return v - 40


def test_anchor_difference_formula():
    print("\n=== Test 3: Universal In-Layer Anchor Difference Formula on Deep 2-Cells & 3-Cells ===")
    varpi = 1 + 1j
    mu4 = [1, -1, 1j, -1j]
    # Gaussian odd units u = a + b*i with a+b odd
    odd_units = [1, -1, 1j, -1j, 1 + 2j, 1 - 2j, -1 + 2j, -1 - 2j, 2 + 1j, 2 - 1j, 3, -3]

    # 3A: Deep 2-cells with e1 = e2 >= 3
    checked_2 = 0
    for e1 in range(3, 8):
        for u1 in odd_units:
            for eta0 in mu4:
                for z12 in mu4:
                    c1 = u1 * (varpi ** (-e1))
                    # From anchor equation c1 + c2 * z12 = eta0
                    c2 = (eta0 - c1) / z12
                    if v_varpi(c2) != -e1:
                        continue
                    for q12 in (0, 1):
                        val = eta0 - 2 * q12 * c2 * z12
                        val_direct = c1 + ((-1) ** q12) * c2 * z12
                        assert abs(val - val_direct) < 1e-12
                        assert abs(val) > 1e-9, f"Vanished at e1={e1}, q12={q12}!"
                        checked_2 += 1
    print(f"  Deep 2-cells (e1 >= 3): {checked_2} configurations checked, 100% have g_T != 0 everywhere on F_*(T)!")

    # 3B: Deep 3-cells with e1 = e2 > e3 >= 1
    checked_3_all_nonzero = 0
    checked_3_special = 0
    for e1 in range(2, 7):
        for e3 in range(1, e1):
            for u2 in odd_units[:6]:
                for u3 in odd_units[:6]:
                    for eta0 in mu4:
                        for z12 in mu4[:2]:
                            for z13 in mu4[:2]:
                                c2 = u2 * (varpi ** (-e1))
                                c3 = u3 * (varpi ** (-e3))
                                c1 = eta0 - c2 * z12 - c3 * z13
                                if v_varpi(c1) != -e1:
                                    continue
                                vals = {}
                                for q12, q13 in product((0, 1), repeat=2):
                                    v_formula = eta0 - 2 * q12 * c2 * z12 - 2 * q13 * c3 * z13
                                    v_direct = c1 + ((-1) ** q12) * c2 * z12 + ((-1) ** q13) * c3 * z13
                                    assert abs(v_formula - v_direct) < 1e-12
                                    vals[(q12, q13)] = v_formula
                                zeros = [k_ for k_, v_ in vals.items() if abs(v_) < 1e-9]
                                if e1 != 2 and e3 != 2:
                                    assert len(zeros) == 0, f"Unexpected zero at e1={e1}, e3={e3}: {zeros}"
                                    checked_3_all_nonzero += 1
                                else:
                                    assert len(zeros) <= 1, f"More than 1 zero at e1={e1}, e3={e3}: {zeros}"
                                    assert (0, 0) not in zeros
                                    if e3 != 2:
                                        assert (0, 1) not in zeros
                                    if e1 != 2:
                                        assert (1, 0) not in zeros and (1, 1) not in zeros
                                    checked_3_special += 1
    print(
        f"  Deep 3-cells (e1 > e3 >= 1): {checked_3_all_nonzero} non-2 configurations had 0 zeros (P_T != 0 identically 1); "
        f"{checked_3_special} special (e1=2 or e3=2) configurations had <= 1 zero atom (>= 3/4 non-zero atoms)!"
    )


def test_greedy_binary_gap_and_dyadic_law():
    print("\n=== Test 4: Greedy Binary Gap Theorem and Dyadic Denominator Law for Disjoint Subflats ===")
    # Exhaustively check Greedy Binary Gap for q = 1..7 and c_j in 2..8
    for q in range(1, 8):
        max_sum = 0.0
        arg_max = None
        for cs in product(range(2, 9), repeat=q):
            if list(cs) != sorted(cs):
                continue
            s = sum(2.0 ** (-c) for c in cs)
            if s < 1.0 - 1e-12:
                c_max = max(cs)
                # Dyadic denominator law: s <= 1 - 2^{-c_max}
                assert s <= 1.0 - (2.0 ** (-c_max)) + 1e-12
                if s > max_sum + 1e-12:
                    max_sum = s
                    arg_max = cs
        expected = q / 4.0 if q <= 3 else 1.0 - 2.0 ** (-(q - 1))
        assert abs(max_sum - expected) < 1e-12, f"Mismatch at q={q}: got {max_sum}, expected {expected}"
        if q >= 3:
            expected_tuple = tuple([2, 2, 2] + list(range(3, q)))
            assert arg_max == expected_tuple, f"Argmax mismatch at q={q}: {arg_max} vs {expected_tuple}"
        print(f"  q = {q}: max Kraft sum < 1 with c_j >= 2 is {max_sum:.6f} = 1 - {1-max_sum:.6f}, attained at {arg_max}")


if __name__ == "__main__":
    test_thresholds()
    test_codim2_puncture_law()
    test_anchor_difference_formula()
    test_greedy_binary_gap_and_dyadic_law()
    print("\nALL AGENT 35 CHECKS PASSED SUCCESSFULLY.")

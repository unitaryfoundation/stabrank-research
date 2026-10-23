"""
Round 31 — Agent 04 computational verification script:
Low-degree Dicke layers k=2 and k=3, quotient-syndrome classification of A cap Lambda_k,
layer-hull compression, 3-edge affine-plane protrusion, and hull-dimension depth-energy laws.
"""

from __future__ import annotations
import itertools
import math
import random
from collections import Counter, defaultdict


def popcount(x: int) -> int:
    return x.bit_count()


def rref_f2(rows: list[int], n: int) -> tuple[list[int], list[int]]:
    """Return RREF basis (as bitmasks) and pivot bit indices."""
    basis = []
    pivots = []
    mat = [r for r in rows if r != 0]
    for col in range(n):
        bit = 1 << col
        piv = None
        for idx in range(len(basis), len(mat)):
            if mat[idx] & bit:
                piv = idx
                break
        if piv is None:
            continue
        mat[len(basis)], mat[piv] = mat[piv], mat[len(basis)]
        p_row = mat[len(basis)]
        for idx in range(len(mat)):
            if idx != len(basis) and (mat[idx] & bit):
                mat[idx] ^= p_row
        basis.append(p_row)
        pivots.append(col)
    return basis, pivots


def span_f2(basis: list[int]) -> set[int]:
    res = {0}
    for b in basis:
        res |= {x ^ b for x in list(res)}
    return res


def reduce_mod_U(x: int, basis: list[int], pivots: list[int]) -> int:
    """Canonical coset representative of x + U modulo RREF basis of U."""
    for b, p in zip(basis, pivots):
        if (x >> p) & 1:
            x ^= b
    return x


def analyze_flat(n: int, x0: int, raw_generators: list[int]) -> dict:
    """Exact analysis of an affine flat A = x0 + U in F_2^n."""
    basis, pivots = rref_f2(raw_generators, n)
    d = len(basis)
    U = span_f2(basis)
    beta = reduce_mod_U(x0, basis, pivots)
    A = {beta ^ u for u in U}

    # Quotient map pi_A(i) = canonical representative of e_i + U
    fibers: dict[int, list[int]] = defaultdict(list)
    pi_map: list[int] = []
    for i in range(n):
        rep = reduce_mod_U(1 << i, basis, pivots)
        fibers[rep].append(i)
        pi_map.append(rep)

    C0 = fibers.get(0, [])
    sigma_A = max((len(v) for k, v in fibers.items() if k != 0), default=0)
    d_swap = len(C0) + sum(len(v) - 1 for k, v in fibers.items() if k != 0 and len(v) >= 1)
    d_code = d - d_swap

    # Layer intersections
    A_lam1 = [x for x in A if popcount(x) == 1]
    A_lam2 = [x for x in A if popcount(x) == 2]
    A_lam3 = [x for x in A if popcount(x) == 3]

    # Swap subspace U_swap when 0 in A
    swap_gens = [1 << i for i in C0]
    for k, v in fibers.items():
        if k != 0 and len(v) >= 2:
            i0 = v[0]
            for j in v[1:]:
                swap_gens.append((1 << i0) ^ (1 << j))
    swap_basis, _ = rref_f2(swap_gens, n)
    U_swap = span_f2(swap_basis)

    # Layer-hull A^(2) = aff(A cap Lambda_2)
    if A_lam2:
        y0 = A_lam2[0]
        hull2_gens = [y ^ y0 for y in A_lam2[1:]]
        hull2_basis, hull2_pivots = rref_f2(hull2_gens, n)
        d2 = len(hull2_basis)
        zero_in_hull2 = (reduce_mod_U(y0, hull2_basis, hull2_pivots) == 0)
        active2_mask = 0
        for y in A_lam2:
            active2_mask |= y
        v2 = popcount(active2_mask)
    else:
        d2 = -1
        zero_in_hull2 = False
        v2 = 0

    return {
        "n": n,
        "d": d,
        "beta": beta,
        "zero_in_A": (beta == 0),
        "fibers": dict(fibers),
        "C0": C0,
        "sigma_A": sigma_A,
        "d_swap": d_swap,
        "d_code": d_code,
        "A": A,
        "U": U,
        "U_swap": U_swap,
        "A_lam1": A_lam1,
        "A_lam2": A_lam2,
        "A_lam3": A_lam3,
        "d2": d2,
        "zero_in_hull2": zero_in_hull2,
        "v2": v2,
    }


def verify_k2_k3_classification(num_trials: int = 1500) -> None:
    rng = random.Random(3104)
    n_values = [6, 7, 8, 9, 10]
    zero_count = 0
    nonzero_count = 0

    for trial in range(num_trials):
        n = rng.choice(n_values)
        d_target = rng.randint(0, n - 1)
        # Mix of purely random flats and swap-structured flats
        if trial % 3 == 0:
            # Construct U with non-trivial swap fibers
            gens = []
            coords = list(range(n))
            rng.shuffle(coords)
            idx = 0
            while idx + 1 < n and len(gens) < d_target:
                sz = rng.randint(2, min(4, n - idx))
                cluster = coords[idx : idx + sz]
                for c in cluster[1:]:
                    if len(gens) < d_target:
                        gens.append((1 << cluster[0]) ^ (1 << c))
                idx += sz
            while len(gens) < d_target:
                gens.append(rng.randrange(1, 1 << n))
        else:
            gens = [rng.randrange(1, 1 << n) for _ in range(d_target)]

        if trial % 2 == 0:
            x0 = 0
        else:
            # Often pick x0 so that A intersects Lambda_2
            if trial % 4 == 1:
                i, j = rng.sample(range(n), 2)
                x0 = (1 << i) ^ (1 << j)
            else:
                x0 = rng.randrange(0, 1 << n)

        info = analyze_flat(n, x0, gens)
        d = info["d"]
        fibers = info["fibers"]
        beta = info["beta"]
        d_swap = info["d_swap"]
        d_code = info["d_code"]
        sigma_A = info["sigma_A"]
        A_lam1 = info["A_lam1"]
        A_lam2 = info["A_lam2"]
        A_lam3 = info["A_lam3"]
        d2 = info["d2"]
        v2 = info["v2"]

        assert len(info["U_swap"]) == (1 << d_swap), "d_swap dimension mismatch"
        assert d_code >= 0, "d_code must be >= 0"

        # 1. Verify exact k=1 formula: |A cap Lambda_1| = |C_{beta_A}|
        C_beta = fibers.get(beta, [])
        assert len(A_lam1) == len(C_beta), f"k=1 mismatch: {len(A_lam1)} vs {len(C_beta)}"

        # 2. Verify exact k=2 formula and bounds
        if info["zero_in_A"]:
            zero_count += 1
            expected_lam2 = sum(math.comb(len(v), 2) for v in fibers.values())
            assert len(A_lam2) == expected_lam2, f"0 in A k=2 formula mismatch: {len(A_lam2)} vs {expected_lam2}"
            assert len(A_lam2) <= math.comb(d_swap + 1, 2)
            assert len(A_lam2) <= math.comb(d + 1, 2)
            if d2 >= 0:
                cliques_ge2 = [len(v) for v in fibers.values() if len(v) >= 2]
                if any(s >= 3 for s in cliques_ge2):
                    assert info["zero_in_hull2"]
                    assert d2 == sum(s - 1 for s in cliques_ge2)
                    assert len(A_lam2) <= math.comb(d2 + 1, 2)
                    assert v2 == sum(cliques_ge2) <= 2 * d2
                else:
                    # Matching of m = len(cliques_ge2) disjoint edges
                    assert not info["zero_in_hull2"]
                    assert d2 == len(cliques_ge2) - 1
                    assert len(A_lam2) == d2 + 1
                    assert v2 == 2 * len(cliques_ge2) == 2 * d2 + 2
            # Verify 100% of A cap (Lambda_0 cup Lambda_1 cup Lambda_2) lies in U_swap
            for x in info["A"]:
                if popcount(x) <= 2:
                    assert x in info["U_swap"], "Weight <= 2 vector inU \\ U_swap!"
        else:
            nonzero_count += 1
            # Disjoint union of bicliques K_{|C_alpha|, |C_{alpha ^ beta}|}
            seen_pairs = set()
            bicliques = []
            for alpha, v_alpha in fibers.items():
                partner = alpha ^ beta
                pair_key = (min(alpha, partner), max(alpha, partner))
                if pair_key in seen_pairs:
                    continue
                seen_pairs.add(pair_key)
                v_partner = fibers.get(partner, [])
                if len(v_alpha) >= 1 and len(v_partner) >= 1:
                    bicliques.append((len(v_alpha), len(v_partner)))
            expected_lam2 = sum(x * y for x, y in bicliques)
            assert len(A_lam2) == expected_lam2, f"0 notin A k=2 formula mismatch: {len(A_lam2)} vs {expected_lam2}"
            sum_xy_minus_1 = sum(x + y - 1 for x, y in bicliques)
            assert sum_xy_minus_1 <= d + 1, f"Biclique rank bound failed: {sum_xy_minus_1} > {d + 1}"
            assert len(A_lam2) <= ((d + 2) ** 2) // 4
            assert len(A_lam2) <= max(len( info["C0"]), sigma_A) * (d + 1)
            if d2 >= 0:
                assert not info["zero_in_hull2"]
                assert d2 == sum_xy_minus_1 - 1, f"d2 mismatch: {d2} vs {sum_xy_minus_1 - 1}"
                assert len(A_lam2) <= ((d2 + 2) ** 2) // 4
                assert v2 == sum(x + y for x, y in bicliques) <= 2 * d2 + 2

        # 3. Verify exact k=3 formula
        # Type (3): triples inside C_beta
        t3 = math.comb(len(C_beta), 3)
        # Type (2,1): 1 from C_beta and 2 from C_alpha (alpha != beta)
        t21 = len(C_beta) * sum(math.comb(len(v), 2) for alpha, v in fibers.items() if alpha != beta)
        # Type (1,1,1): distinct alpha1, alpha2, alpha3 with alpha1 ^ alpha2 ^ alpha3 == beta
        keys = sorted(fibers.keys())
        t111 = 0
        for idx1 in range(len(keys)):
            a1 = keys[idx1]
            for idx2 in range(idx1 + 1, len(keys)):
                a2 = keys[idx2]
                a3 = a1 ^ a2 ^ beta
                if a3 > a2 and a3 in fibers:
                    t111 += len(fibers[a1]) * len(fibers[a2]) * len(fibers[a3])
        expected_lam3 = t3 + t21 + t111
        assert len(A_lam3) == expected_lam3, f"k=3 formula mismatch: {len(A_lam3)} vs {expected_lam3}"

    print(f"[PASS] Verified k=1,2,3 classification & bounds on {num_trials} flats ({zero_count} with 0 in A, {nonzero_count} with 0 notin A).")


def verify_three_edge_protrusion(n: int = 8) -> None:
    """Verify the 3-edge affine-plane protrusion law on all 3-edge subsets of Lambda_2 in F_2^n."""
    lam2 = [(1 << i) ^ (1 << j) for i in range(n) for j in range(i + 1, n)]
    lam2_set = set(lam2)
    counts_by_weight = Counter()
    p4_count = 0
    non_p4_outside_count = 0

    for x1, x2, x3 in itertools.combinations(lam2, 3):
        y = x1 ^ x2 ^ x3
        w = popcount(y)
        counts_by_weight[w] += 1
        # Check graph isomorphism type of {x1, x2, x3}
        verts = [i for i in range(n) if ((x1 | x2 | x3) >> i) & 1]
        degs = sorted(
            sum(1 for e in (x1, x2, x3) if (e >> v) & 1)
            for v in verts
        )
        is_p4 = (len(verts) == 4 and degs == [1, 1, 2, 2])
        if is_p4:
            assert w == 2 and y in lam2_set
            p4_count += 1
        else:
            assert w in (0, 4, 6) and y not in lam2_set
            non_p4_outside_count += 1

    total = math.comb(len(lam2), 3)
    print(f"[PASS] Verified 3-edge affine-plane protrusion on all {total} triples in Lambda_2(F_2^{n}):")
    print(f"       P_4 triples (y in Lambda_2): {p4_count}; non-P_4 triples (y in Lambda_0,4,6): {non_p4_outside_count}")
    print(f"       Weight distribution of x1+x2+x3: {dict(sorted(counts_by_weight.items()))}")


def verify_s1142_hull_dimension_compression(n: int = 16) -> None:
    """
    Verify on the S1142 glued two-strand chain family that while ambient dimension d_l
    and depth delta_l can be arbitrarily large, the layer-hull dimension d_l^(2) is <= 2,
    so D_2(min(d_l^(2), a + 2 + delta_l)) = D_2(d_l^(2)) <= 3.
    """
    # Construct an S1142 glued piece of dimension d = 6 in F_2^16:
    # Two-strand core of dimension 2 (4 edges in Lambda_2) plus 4 heavy chain increments of weight >= 4
    e01 = (1 << 0) ^ (1 << 1)
    g1 = (1 << 1) ^ (1 << 2)
    g2 = (1 << 2) ^ (1 << 3)
    heavy_gens = [
        (1 << 4) ^ (1 << 5) ^ (1 << 6) ^ (1 << 7),
        (1 << 6) ^ (1 << 7) ^ (1 << 8) ^ (1 << 9),
        (1 << 8) ^ (1 << 9) ^ (1 << 10) ^ (1 << 11),
        (1 << 10) ^ (1 << 11) ^ (1 << 12) ^ (1 << 13),
    ]
    info = analyze_flat(n, e01, [g1, g2] + heavy_gens)
    assert info["d"] == 6
    assert len(info["A_lam2"]) == 3 or len(info["A_lam2"]) <= 4
    assert info["d2"] <= 2
    assert info["v2"] <= 4
    print(
        f"[PASS] S1142 glued chain piece check: ambient dim d={info['d']}, "
        f"|A cap Lambda_2|={len(info['A_lam2'])}, layer-hull dim d^(2)={info['d2']}, "
        f"active vertices |V_2(A)|={info['v2']}."
    )


if __name__ == "__main__":
    verify_k2_k3_classification()
    verify_three_edge_protrusion()
    verify_s1142_hull_dimension_compression()

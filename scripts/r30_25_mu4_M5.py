#!/usr/bin/env python3
"""Round 30 route 25: exact dual enumeration for mu_4 single-flat M = 5 at depth e = 5, 6.
By placing a deepest coordinate at l = 1 (z_1 = 1) and normalising 0 in P (sum z_l = 0 mod varpi^e),
z mod varpi^e is determined by (z_2, z_3, z_4) in (R/varpi^e R)^3 (32^3 = 32768 for e = 5; 64^3 = 262144 for e = 6).
Run: uv run --with numpy python scripts/r30_25_mu4_M5.py
"""
import itertools
import numpy as np

UNIT = np.array([1 + 0j, 1j, -1 + 0j, -1j])
ALL_P = np.array(list(itertools.product(range(4), repeat=4)), dtype=np.int64)  # 256 x 4
ROW_MAT = UNIT[ALL_P]  # 256 x 4, entries i^{p_2}..i^{p_5}
MOD2_P = (ALL_P % 2)  # 256 x 4 in {0,1}
MOD2_INT = MOD2_P[:, 0] * 8 + MOD2_P[:, 1] * 4 + MOD2_P[:, 2] * 2 + MOD2_P[:, 3]

# All linear subspaces of F_2^4 (as bitmasks of 0..15)
SUBSPACES_F24 = []
for k in range(5):
    for basis in itertools.combinations(range(1, 16), k):
        span = {0}
        for b in basis:
            span = span | {s ^ b for s in span}
        if len(span) == (1 << k):
            mask = sum(1 << s for s in span)
            if mask not in SUBSPACES_F24:
                SUBSPACES_F24.append(mask)
SUBSPACES_SET = set(SUBSPACES_F24)


def reps_mod_varpi_e(e):
    """Return complex array of the 2^e representatives of R / varpi^e R."""
    # basis 1, varpi, varpi^2, ..., varpi^{e-1} with coefficients in {0,1}
    vp = 1 + 1j
    powers = np.array([vp ** k for k in range(e)], dtype=np.complex128)
    bits = np.array(list(itertools.product([0, 1], repeat=e)), dtype=np.float64)
    return bits @ powers


def div_varpi_e(arr, e):
    """Boolean array: True where Gaussian integer array arr is divisible by varpi^e."""
    a = np.rint(arr.real).astype(np.int64)
    b = np.rint(arr.imag).astype(np.int64)
    m = e // 2
    mask = ((a & ((1 << m) - 1)) == 0) & ((b & ((1 << m) - 1)) == 0)
    if e % 2 == 1:
        mask &= (((a >> m) + (b >> m)) & 1) == 0
    return mask


def scan_depth(e):
    reps = reps_mod_varpi_e(e)
    N = len(reps)
    print(f"=== Scanning mu_4 M=5 at depth e={e} ({N}^3 = {N**3} triples) ===")
    full_rank_Pz = set()
    for i2 in range(N):
        z2 = reps[i2]
        # vectorize over i3, i4
        z3 = reps[:, None]
        z4 = reps[None, :]
        z5 = -(1.0 + z2 + z3 + z4)
        # evaluate 1 + i^{p2} z2 + i^{p3} z3 + i^{p4} z4 + i^{p5} z5 for all 256 patterns p
        # shape: (N, N, 256)
        val = (1.0
               + z2 * ROW_MAT[None, None, :, 0]
               + z3[:, :, None] * ROW_MAT[None, None, :, 1]
               + z4[:, :, None] * ROW_MAT[None, None, :, 2]
               + z5[:, :, None] * ROW_MAT[None, None, :, 3])
        ok = div_varpi_e(val, e)  # (N, N, 256)
        counts = ok.sum(axis=-1)
        idx3, idx4 = np.where(counts >= 5)
        for a, b in zip(idx3, idx4):
            p_idx = tuple(np.where(ok[a, b])[0])
            if p_idx not in full_rank_Pz:
                # check rank >= 5
                mat = np.column_stack([np.ones(len(p_idx)), ROW_MAT[list(p_idx)]])
                if np.linalg.matrix_rank(mat, tol=1e-5) == 5:
                    full_rank_Pz.add(p_idx)
    print(f"Distinct maximal rank-5 pattern sets P_z at e={e}: {len(full_rank_Pz)}")
    print("Sizes of maximal P_z:", sorted({len(P) for P in full_rank_Pz}))
    return full_rank_Pz


def analyze_Pz_set(full_rank_Pz, e):
    # For each P_z, find all linear subspaces W <= (P_z mod 2) such that P_z|_W := {p in P_z : p mod 2 in W} has rank 5
    valid_pairs = []
    sub_To_elems = {}
    for mask in SUBSPACES_F24:
        sub_To_elems[mask] = {s for s in range(16) if (mask >> s) & 1}
    restricted_sets = set()
    for p_idx in full_rank_Pz:
        m2_set = set(MOD2_INT[list(p_idx)])
        m2_mask = sum(1 << s for s in m2_set)
        for w_mask in SUBSPACES_F24:
            if (w_mask & m2_mask) == w_mask:
                w_elems = sub_To_elems[w_mask]
                sub_p = tuple(i for i in p_idx if MOD2_INT[i] in w_elems)
                if len(sub_p) >= 5 and sub_p not in restricted_sets:
                    mat = np.column_stack([np.ones(len(sub_p)), ROW_MAT[list(sub_p)]])
                    if np.linalg.matrix_rank(mat, tol=1e-5) == 5:
                        restricted_sets.add(sub_p)
                        valid_pairs.append((w_mask, sub_p))
    print(f"At e={e}: {len(restricted_sets)} distinct rank-5 P_z|_W with P_z|_W mod 2 = W (linear subspace)")
    by_dims = {}
    for w_mask, sub_p in valid_pairs:
        dim_w = int(round(np.log2(bin(w_mask).count("1"))))
        fibres = [sum(1 for i in sub_p if MOD2_INT[i] == s) for s in sub_To_elems[w_mask]]
        key = (dim_w, len(sub_p), tuple(sorted(fibres)))
        by_dims[key] = by_dims.get(key, 0) + 1
    for k in sorted(by_dims):
        print(f"  dim(W)={k[0]}, |P_z|_W|={k[1]}, fibre sizes={k[2]}: {by_dims[k]} sets")
    return valid_pairs


if __name__ == "__main__":
    for e in (7, 6, 5):
        pz = scan_depth(e)
        if pz:
            analyze_Pz_set(pz, e)


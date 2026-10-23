#!/usr/bin/env python3
"""Round 30 route 25: Universal Sub-Ray Lattice L_univ(P) test for mu_4 M = 5 at e = 6 and e = 5.
For any pattern set P subseteq Z_4^4 with P mod 2 = W (a linear subspace of F_2^4):
every vector g(p) = s_bar(p mod 2) * i^{alpha . p} (where s_bar is a stabilizer state on W
and alpha in Z_4^4) that lies in col_span(N_P) pulls back to a stabilizer state in Sigma(V)
for EVERY Clifford realisation of P on ANY flat A!
Run: uv run --with numpy python scripts/r30_25_univ_M5.py
"""
import itertools
import numpy as np
from r30_25_mu4_M5 import ALL_P, ROW_MAT, MOD2_P, MOD2_INT, scan_depth, analyze_Pz_set
from r26_04_amax import I4, smith_exponents


def get_universal_rays_exps(sub_p):
    """Given a tuple of pattern indices sub_p (with 0 in sub_p and rank(N_P) = 5),
    find all universal rays g(p) in col_span(N_P) that are lifted from W = P mod 2:
    specifically, any g in col_span(N_P) with values in {0} u mu_4 whose support is a union of
    mod-2 fibres F_a (for a in an affine flat F_W of W) and on each fibre F_a equals
    zeta_a * i^{alpha . p} for some alpha in {0, 2}^4 (or general Z_4^4).
    Even simpler: enumerate ALL normalized pivot patterns in col_span(N_P) with values in {0} u mu_4
    (at most (5^5-1)/4 = 781 patterns!) and keep those of the form s_bar(p mod 2) * i^{alpha . p}!
    """
    K = len(sub_p)
    P_arr = ALL_P[list(sub_p)]  # K x 4
    M2_arr = MOD2_P[list(sub_p)]  # K x 4 in {0,1}
    # Build K x 5 integer exponent matrix (col 0 is 0, cols 1..4 are P_arr)
    exp_mat = np.column_stack([np.zeros(K, dtype=np.int64), P_arr])  # K x 5
    # Find 5 independent pivot rows
    cmat = np.column_stack([np.ones(K), ROW_MAT[list(sub_p)]])
    piv = [0]
    for r in range(1, K):
        if np.linalg.matrix_rank(cmat[piv + [r]], tol=1e-5) > len(piv):
            piv.append(r)
            if len(piv) == 5:
                break
    assert len(piv) == 5
    C_full = cmat
    C_piv_inv = np.linalg.inv(cmat[piv])
    T = C_full @ C_piv_inv  # K x 5: any g in col_span satisfies g = T @ g_piv

    # Precompute all valid g(p) = s_bar(p mod 2) * i^{alpha . p} on sub_p?
    # Better: for each candidate g in {0} u mu_4^K in col_span(N_P), test if it is universal!
    # Wait: when is g(p) guaranteed to be a stabilizer state on A for EVERY realisation u: A -> P?
    # Sufficient condition (Universal Ray Criterion):
    # There exists alpha in Z_4^4 such that g'(p) := g(p) * i^{-alpha . p} depends ONLY on (p mod 2),
    # AND on W = P mod 2, g' is a stabilizer state on the affine flat W!
    w_pts = sorted({tuple(row) for row in M2_arr})
    w_idx = {pt: i for i, pt in enumerate(w_pts)}
    p_to_w = [w_idx[tuple(row)] for row in M2_arr]
    NW = len(w_pts)
    W_arr = np.array(w_pts, dtype=np.int64)

    def is_stab_on_W(vals_W):
        # vals_W: list of length NW with entries in {-1, 0, 1, 2, 3} (-1 for 0, k for i^k)
        supp = [i for i, v in enumerate(vals_W) if v >= 0]
        ns = len(supp)
        if not supp or (ns & (ns - 1)) != 0:
            return False
        # check flat in W: closed under x ^ y ^ z
        supp_pts = [tuple(W_arr[i]) for i in supp]
        supp_set = set(supp_pts)
        for x, y, z in itertools.combinations(supp_pts, 3):
            if tuple(a ^ b ^ c for a, b, c in zip(x, y, z)) not in supp_set:
                return False
        if ns <= 2:
            return True
        # Check mod-2 part is affine on every 2-flat {x, y, z, x^y^z} in supp
        for i1, i2, i3 in itertools.combinations(range(ns), 3):
            x4 = tuple(a ^ b ^ c for a, b, c in zip(supp_pts[i1], supp_pts[i2], supp_pts[i3]))
            i4 = supp_pts.index(x4)
            if (vals_W[supp[i1]] + vals_W[supp[i2]] + vals_W[supp[i3]] + vals_W[supp[i4]]) % 2 != 0:
                return False
        if ns == 4:
            return True
        # For ns == 8 (3-flat): choose origin x0 = supp_pts[0] and 3 basis directions d1, d2, d3
        x0 = supp_pts[0]
        d1 = tuple(a ^ b for a, b in zip(supp_pts[1], x0))
        d2 = next(tuple(a ^ b for a, b in zip(p, x0)) for p in supp_pts[2:] if p != supp_pts[1])
        span12 = {x0, tuple(a ^ b for a, b in zip(x0, d1)), tuple(a ^ b for a, b in zip(x0, d2)),
                  tuple(a ^ b ^ c for a, b, c in zip(x0, d1, d2))}
        p3 = next(p for p in supp_pts if p not in span12)
        d3 = tuple(a ^ b for a, b in zip(p3, x0))
        alt_sum = 0
        for b1, b2, b3 in itertools.product([0, 1], repeat=3):
            pt = tuple(x0[j] ^ (b1 * d1[j]) ^ (b2 * d2[j]) ^ (b3 * d3[j]) for j in range(4))
            idx = supp[supp_pts.index(pt)]
            sign = -1 if ((b1 + b2 + b3) % 2 == 1) else 1
            alt_sum += sign * vals_W[idx]
        return alt_sum % 4 == 0


    all_alphas = np.array(list(itertools.product([0, 2], repeat=4)), dtype=np.int64)  # 16 real twists (-1)^{S . q}
    # Note: we can use any alpha in Z_4^4, since i^{alpha . u(x)} is always a Clifford phase on A!
    all_alphas_z4 = np.array(list(itertools.product(range(4), repeat=4)), dtype=np.int64)  # 256 twists

    univ_cols = []
    # Always include the 5 basis columns
    for j in range(5):
        univ_cols.append([I4[exp_mat[r, j] % 4] for r in range(K)])

    # Enumerate all (5^5 - 1)/4 = 781 projectively distinct pivot vectors in ({0} u mu_4)^5
    vals5 = [0, 1, 1j, -1, -1j]
    for gp in itertools.product(range(5), repeat=5):
        first_nz = next((x for x in gp if x != 0), 0)
        if first_nz != 1:
            continue
        v_piv = np.array([vals5[x] for x in gp], dtype=np.complex128)
        g = T @ v_piv
        # check if all entries of g are in {0, 1, i, -1, -i}
        re = np.rint(g.real).astype(np.int64)
        im = np.rint(g.imag).astype(np.int64)
        if not np.allclose(g, re + 1j * im, atol=1e-5):
            continue
        if not np.all((re * re + im * im) <= 1):
            continue
        # Convert to {-1, 0, 1, 2, 3}
        g_code = []
        for x, y in zip(re, im):
            if x == 0 and y == 0:
                g_code.append(-1)
            elif x == 1 and y == 0:
                g_code.append(0)
            elif x == 0 and y == 1:
                g_code.append(1)
            elif x == -1 and y == 0:
                g_code.append(2)
            elif x == 0 and y == -1:
                g_code.append(3)
        g_code = np.array(g_code, dtype=np.int64)
        # Test if for some alpha in Z_4^4, g_code - alpha . P_arr is constant on mod-2 fibres and stab on W
        supp_mask = (g_code >= 0)
        # Support must be a union of mod-2 fibres
        fibre_supp = [None] * NW
        ok_supp = True
        for r, w_i in enumerate(p_to_w):
            if fibre_supp[w_i] is None:
                fibre_supp[w_i] = supp_mask[r]
            elif fibre_supp[w_i] != supp_mask[r]:
                ok_supp = False
                break
        if not ok_supp:
            continue
        # Try to find alpha in Z_4^4 making (g_code - P_arr @ alpha) mod 4 constant on each active fibre
        shift = (g_code[:, None] - (P_arr @ all_alphas_z4.T)) % 4  # K x 256
        for a_idx in range(256):
            vals_W = [-1] * NW
            const_ok = True
            for r, w_i in enumerate(p_to_w):
                if not supp_mask[r]:
                    continue
                v = int(shift[r, a_idx])
                if vals_W[w_i] == -1:
                    vals_W[w_i] = v
                elif vals_W[w_i] != v:
                    const_ok = False
                    break
            if const_ok and is_stab_on_W(vals_W):
                col = [(0, 0) if c == -1 else I4[c] for c in g_code]
                univ_cols.append(col)
                break
    return smith_exponents(univ_cols)


if __name__ == "__main__":
    for e in (6, 5):
        pz = scan_depth(e)
        pairs = analyze_Pz_set(pz, e)
        # Deduplicate sub_p up to column permutation to speed up exact universal-ray check
        perms = [ list(p) for p in itertools.permutations(range(4)) ]
        reps = []
        seen = set()
        for w_mask, sub_p in pairs:
            if sub_p in seen:
                continue
            reps.append((w_mask, sub_p))
            pts = ALL_P[list(sub_p)]
            for pm in perms:
                p_perm = pts[:, pm]
                idx_perm = tuple(sorted(int(r[0]*64 + r[1]*16 + r[2]*4 + r[3]) for r in p_perm))
                seen.add(idx_perm)
        print(f"At e={e}: {len(reps)} S_4-orbit representatives of maximal P_z|_W")
        hist = {}
        survivors = []
        for w_mask, sub_p in reps:
            exps = get_universal_rays_exps(sub_p)
            mx = max(exps) if exps else 0
            hist[mx] = hist.get(mx, 0) + 1
            if mx >= 5:
                survivors.append((w_mask, sub_p, exps))
        print(f"Maximal P_z|_W universal-ray exponent histogram at e={e}: {sorted(hist.items())}")
        if survivors:
            print(f"Survivors with eps_univ >= 5 at e={e}: {len(survivors)}")
            for w_mask, sub_p, exps in survivors[:5]:
                print("  survivor:", len(sub_p), exps, [tuple(ALL_P[i]) for i in sub_p])

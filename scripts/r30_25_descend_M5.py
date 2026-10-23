#!/usr/bin/env python3
"""Round 30 route 25: Top-down BFS descent from maximal P_z|_W sets at e = 6 and e = 5.
Finds ALL subsets P subseteq P_z|_W with 0 in P, rank(N_P) = 5, and P mod 2 = W,
and computes their universal-ray exponent eps_univ(P)!
Run: uv run --with numpy python scripts/r30_25_descend_M5.py
"""
import itertools
import numpy as np
from r30_25_mu4_M5 import ALL_P, ROW_MAT, MOD2_INT, scan_depth, analyze_Pz_set
from r30_25_univ_M5 import get_universal_rays_exps


def descend_all(e):
    pz = scan_depth(e)
    pairs = analyze_Pz_set(pz, e)
    perms = [list(p) for p in itertools.permutations(range(4))]
    reps = []
    seen_max = set()
    for w_mask, sub_p in pairs:
        if sub_p in seen_max:
            continue
        reps.append((w_mask, sub_p))
        pts = ALL_P[list(sub_p)]
        for pm in perms:
            p_perm = pts[:, pm]
            idx_perm = tuple(sorted(int(r[0] * 64 + r[1] * 16 + r[2] * 4 + r[3]) for r in p_perm))
            seen_max.add(idx_perm)

    # Top-down BFS: remove points from sub_p while keeping 0 in P, P mod 2 == W, and rank(N_P) == 5
    all_valid_P = {}  # sub_p -> w_mask
    queue = []
    for w_mask, sub_p in reps:
        if sub_p not in all_valid_P:
            all_valid_P[sub_p] = w_mask
            queue.append((w_mask, sub_p))

    while queue:
        w_mask, P = queue.pop()
        if len(P) <= 5:
            continue
        # Count fibre sizes so we only remove points from fibres of size >= 2
        fibre_counts = {}
        for i in P:
            m2 = int(MOD2_INT[i])
            fibre_counts[m2] = fibre_counts.get(m2, 0) + 1
        for i in P:
            if i == 0:
                continue
            if fibre_counts[int(MOD2_INT[i])] <= 1:
                continue
            Q = tuple(x for x in P if x != i)
            if Q in all_valid_P:
                continue
            mat = np.column_stack([np.ones(len(Q)), ROW_MAT[list(Q)]])
            if np.linalg.matrix_rank(mat, tol=1e-5) == 5:
                all_valid_P[Q] = w_mask
                queue.append((w_mask, Q))

    print(f"At e={e}: total rank-5 subsets P (from S_4-rep seeds) with P mod 2 = W: {len(all_valid_P)}")
    # Deduplicate all_valid_P under S_4
    canon_P = []
    seen_sub = set()
    for P, w_mask in all_valid_P.items():
        if P in seen_sub:
            continue
        canon_P.append((w_mask, P))
        pts = ALL_P[list(P)]
        for pm in perms:
            p_perm = pts[:, pm]
            idx_perm = tuple(sorted(int(r[0] * 64 + r[1] * 16 + r[2] * 4 + r[3]) for r in p_perm))
            seen_sub.add(idx_perm)
    print(f"At e={e}: {len(canon_P)} S_4-canonical rank-5 subsets P with P mod 2 = W")
    hist = {}
    deep_P = []
    for w_mask, P in canon_P:
        exps = get_universal_rays_exps(P)
        mx = max(exps) if exps else 0
        hist[mx] = hist.get(mx, 0) + 1
        if mx >= 5:
            deep_P.append((w_mask, P, exps))
    print(f"At e={e}: universal-ray exponent histogram over ALL subsets P: {sorted(hist.items())}")
    if deep_P:
        print(f"At e={e}: {len(deep_P)} subsets have eps_univ(P) >= 5:")
        for w_mask, P, exps in deep_P[:10]:
            w_elems = [s for s in range(16) if (w_mask >> s) & 1]
            fibres = tuple(sorted(sum(1 for i in P if MOD2_INT[i] == s) for s in w_elems))
            print(f"  |P|={len(P)}, dimW={int(round(np.log2(len(w_elems))))}, fibres={fibres}, exps={exps}, pts={[tuple(ALL_P[i]) for i in P]}")
    return deep_P


if __name__ == "__main__":
    descend_all(6)
    descend_all(5)

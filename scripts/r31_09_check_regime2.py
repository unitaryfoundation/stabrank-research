#!/usr/bin/env python3
"""Round 31 Agent 09: Exact analysis of S(w_0; a, q) = sum_{l=1}^6 (w_0)_l i^{a_l} (-1)^{q_l}
across the 5 realisable nullspace profiles for mu_4 single-flat M = 6.
Run via: uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_09_check_regime2.py
"""
import itertools
import numpy as np
from r31_09_mu4_M6_nullspaces import PTS32, ROWS32, int_nullvector_5x6


def v_varpi(z):
    """Exact varpi-valuation of Gaussian integer z = a + b*i."""
    a = int(round(z.real))
    b = int(round(z.imag))
    if a == 0 and b == 0:
        return 999
    n2 = a * a + b * b
    v = 0
    while n2 % 2 == 0:
        n2 //= 2
        v += 1
    return v


def main():
    nullvecs = {}
    for comb in itertools.combinations(range(1, 32), 4):
        mat5 = ROWS32[[0] + list(comb)]
        w = int_nullvector_5x6(mat5)
        if w is not None and w not in nullvecs:
            w_arr = np.array(w, dtype=np.int64)
            orth = np.where((ROWS32 @ w_arr) == 0)[0]
            nullvecs[w] = tuple(int(i) for i in orth)

    orbit_reps = {}
    for w, orth in nullvecs.items():
        profile = tuple(sorted(abs(x) for x in w))
        key = (profile, len(orth))
        if key not in orbit_reps:
            orbit_reps[key] = (w, orth)

    # All 32 mod-2 vectors a = (0, a2, a3, a4, a5, a6) in {0,1}^6
    ALL_A = [np.array([0] + list(a), dtype=np.int64) for a in itertools.product([0, 1], repeat=5)]
    I_POW = np.array([1 + 0j, 1j, -1 + 0j, -1j])

    for (profile, qlen), (w, orth) in sorted(orbit_reps.items()):
        if qlen == 5:
            continue  # already proved unrealisable by Dickson density >= 1/4
        w_arr = np.array(w, dtype=np.float64)
        print(f"\n=== Profile {profile}, |Q_w|={qlen}, w={w} ===")
        # For each a in {0} x F_2^5, compute the set of values of S(w; a, q) for q in {0,1}^5 (rows of ROWS32)
        high_val_a = []
        for a_idx, a_vec in enumerate(ALL_A):
            phase_a = I_POW[a_vec]  # length 6
            # S_vals for all 32 q's:
            S_vals = ROWS32 @ (w_arr * phase_a)
            vals_v = [v_varpi(z) for z in S_vals]
            nz_v = [v for v in vals_v if v < 999]
            min_nz = min(nz_v) if nz_v else 999
            max_nz = max(nz_v) if nz_v else 0
            if max_nz >= 3:
                # Count how many q in {0..31} give v=0,1,2 vs v>=3 vs 0 (v=999)
                hist = {}
                for v in vals_v:
                    hist[v] = hist.get(v, 0) + 1
                high_val_a.append((tuple(int(x) for x in a_vec), hist, S_vals, vals_v))
        print(f"  Out of 32 mod-2 fibres a, {len(high_val_a)} have AT LEAST ONE q with 3 <= v_varpi(S(a,q)) < inf:")
        for a_tup, hist, S_vals, vals_v in high_val_a:
            # Find the subset of q in {0..31} where v_varpi(S(a,q)) >= 3 (including S(a,q)==0)
            bad_q = [i for i, v in enumerate(vals_v) if v >= 3]
            rk_bad = np.linalg.matrix_rank(ROWS32[bad_q].astype(float)) if bad_q else 0
            # Also check rank of combined [ROWS32[list(orth)], D_a * ROWS32[bad_q]] over C!
            mat_0 = ROWS32[list(orth)].astype(np.complex128)
            phase_a = I_POW[list(a_tup)]
            mat_a = ROWS32[bad_q].astype(np.complex128) * phase_a[None, :]
            comb_rk = np.linalg.matrix_rank(np.vstack([mat_0, mat_a]), tol=1e-5)
            print(f"    a={a_tup}: val_hist={sorted(hist.items())}, |q: v>=3 or S=0|={len(bad_q)}, "
                  f"rk_R(bad_q)={rk_bad}, rk_C(Q_w u bad_q_a)={comb_rk}")


if __name__ == "__main__":
    main()

"""Test 8: cluster decomposition sanity.
Two clusters of 3 phases each around centers Q*_1, Q*_2:
  Q_i = Q*_l + delta_i with rho(delta_i) <= 2 (within), across-pair rho >= 6.
Check:
  (a) f = sum_l e(Q*_l) g_l with g_l = sum_{i in cluster l} c_i e(delta_i), exact;
  (b) sparsity of ghat_l <= sum_i 2^{rho(Q_i - Q*_l)};
  (c) |<e(Q*_1)g_1, e(Q*_2)g_2>| <= ||ghat_1||_1 ||ghat_2||_1 2^{-R/2},
      with R = rho(Q*_1 - Q*_2); also compared against R = min across-pair rho.
"""
import sys, time
import numpy as np

sys.path.insert(0, "/private/tmp/claude-501/-Users-farrokhlabib-Documents-stabrank-research/4974396d-8b0d-4b16-a166-1a42cd7eaa02/scratchpad")
from step2_lib import (all_z, rand_Q, kvals, fvals, B_of, gf2_rank, fwht,
                       canonical_add, canonical_sub, Q)

SEED = 20260731
N_TRIALS = 200
n = 12


def rand_lowrank_delta(rng, n, rank2=True):
    """delta with B(delta) = u u^T (+ v v^T): rho <= 2 (rho<=1 if rank2 False)."""
    u = rng.integers(0, 2, n)
    B = np.outer(u, u) % 2
    if rank2:
        v = rng.integers(0, 2, n)
        B = (B + np.outer(v, v)) % 2
    m = np.triu(B, 1)
    d = np.diag(B).copy()
    l = rng.integers(0, 2, n)
    return Q(n, rng.random(), m, l, d)


def main():
    rng = np.random.default_rng(SEED + 6)
    Z = all_z(n)
    Npts = 1 << n
    fails = []
    worst_sparsity_slack = np.inf   # bound - measured nnz
    worst_cross_ratio_star = 0.0    # cross / (||g1||_1||g2||_1 2^{-rho*/2})
    worst_cross_ratio_min = 0.0     # same with R = min across rho
    min_across = np.inf
    max_within = 0
    max_decomp_err = 0.0
    for t in range(N_TRIALS):
        q1s = rand_Q(rng, n)
        # separation Delta with high rank so across rho >= 6 guaranteed
        while True:
            qd = rand_Q(rng, n)
            rstar = gf2_rank(B_of(qd))
            if rstar >= 10:
                break
        q2s = canonical_add(q1s, qd)
        centers = [q1s, q2s]
        deltas = [[rand_lowrank_delta(rng, n, rank2=(i > 0)) for i in range(3)]
                  for _ in range(2)]
        deltas[0][0] = Q(n, 0.0, np.zeros((n, n)), np.zeros(n), np.zeros(n))
        qs = [[canonical_add(centers[L], deltas[L][i]) for i in range(3)]
              for L in range(2)]
        # separations
        rho_within = [gf2_rank(B_of(deltas[L][i])) for L in range(2) for i in range(3)]
        max_within = max(max_within, max(rho_within))
        across = []
        for i in range(3):
            for j in range(3):
                kdiff = (kvals(qs[0][i], Z) - kvals(qs[1][j], Z)) % 4
                Bd = (B_of(qs[0][i]) + B_of(qs[1][j])) % 2
                across.append(gf2_rank(Bd))
        Rmin = min(across)
        min_across = min(min_across, Rmin)
        if max(rho_within) > 2 or Rmin < 6:
            fails.append((t, "construction", max(rho_within), Rmin))
            continue
        rho_star = gf2_rank(B_of(canonical_sub(q1s, q2s)))
        assert rho_star == rstar
        # coefficients and decomposition
        c = rng.standard_normal((2, 3)) + 1j * rng.standard_normal((2, 3))
        f_direct = sum(c[L][i] * fvals(qs[L][i], Z)
                       for L in range(2) for i in range(3))
        gs, g1hat = [], []
        for L in range(2):
            g = sum(c[L][i] * fvals(deltas[L][i], Z) for i in range(3))
            gs.append(g)
        f_dec = sum(fvals(centers[L], Z) * gs[L] for L in range(2))
        err = np.abs(f_direct - f_dec).max()
        max_decomp_err = max(max_decomp_err, err)
        if err > 1e-9:
            fails.append((t, "decomposition", err))
        # sparsity of ghat_l
        for L in range(2):
            gh = fwht(gs[L]) / Npts
            nnz = int((np.abs(gh) > 1e-9).sum())
            bnd = sum(1 << gf2_rank(B_of(deltas[L][i])) for i in range(3))
            worst_sparsity_slack = min(worst_sparsity_slack, bnd - nnz)
            if nnz > bnd:
                fails.append((t, "sparsity", L, nnz, bnd))
            g1hat.append(np.abs(gh).sum())
        # cross-cluster inner product
        cross = abs((fvals(centers[0], Z) * gs[0]
                     * (fvals(centers[1], Z) * gs[1]).conj()).mean())
        bnd_star = g1hat[0] * g1hat[1] * 2.0 ** (-rho_star / 2)
        bnd_min = g1hat[0] * g1hat[1] * 2.0 ** (-Rmin / 2)
        worst_cross_ratio_star = max(worst_cross_ratio_star, cross / bnd_star)
        worst_cross_ratio_min = max(worst_cross_ratio_min, cross / bnd_min)
        if cross > bnd_star + 1e-12:
            fails.append((t, "cross-star", cross, bnd_star, rho_star))
    print("=" * 70)
    print(f"TEST 8: CLUSTER DECOMPOSITION  n={n}, {N_TRIALS} trials,")
    print("  2 clusters x 3 phases, within rho<=2, across rho>=6 by construction")
    print(f"  max within-cluster rho: {max_within} (<=2)")
    print(f"  min across-cluster rho: {min_across} (>=6)")
    print(f"  (a) max |f - sum_l e(Q*_l) g_l| over all z, all trials: {max_decomp_err:.3e}")
    print(f"  (b) min slack (sum_i 2^rho_i - nnz(ghat_l)): {worst_sparsity_slack}")
    print(f"  (c) max cross/(||ghat_1||_1||ghat_2||_1 2^(-rho(Q*1-Q*2)/2)): "
          f"{worst_cross_ratio_star:.4f} (<=1 required)")
    print(f"      max cross/(... 2^(-Rmin_across/2)): {worst_cross_ratio_min:.4f} "
          f"(informational: bound with R=min across-pair rho)")
    for fl in fails:
        print("COUNTEREXAMPLE:", fl)
    print("TEST8:", "FAIL" if fails else "PASS")


if __name__ == "__main__":
    t0 = time.time()
    main()
    print(f"done in {time.time()-t0:.1f}s")

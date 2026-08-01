"""Tests 5-6: approximate Parseval / rigidity for R-separated systems, uncertainty."""
import sys, time
import numpy as np

sys.path.insert(0, "/private/tmp/claude-501/-Users-farrokhlabib-Documents-stabrank-research/4974396d-8b0d-4b16-a166-1a42cd7eaa02/scratchpad")
from step2_lib import all_z, rand_Q, fvals, B_of, gf2_rank

SEED = 20260731


def build_system(rng, n, R, N, max_tries=20000):
    """Greedy R-separated system: pairwise rho(Q_i - Q_j) = rank(B_i + B_j) >= R."""
    qs, Bs = [], []
    tries = 0
    while len(qs) < N and tries < max_tries:
        tries += 1
        q = rand_Q(rng, n)
        B = B_of(q)
        if all(gf2_rank((B + B2) % 2) >= R for B2 in Bs):
            qs.append(q)
            Bs.append(B)
    if len(qs) < N:
        raise RuntimeError("could not build system")
    seps = [gf2_rank((Bs[i] + Bs[j]) % 2)
            for i in range(N) for j in range(i + 1, N)]
    return qs, min(seps), tries


def run(params, n_systems=25, n_cvecs=10):
    rng = np.random.default_rng(SEED + 4)
    print("=" * 70)
    print("TEST 5: APPROXIMATE PARSEVAL / RIGIDITY   and   TEST 6: UNCERTAINTY")
    t5_fail, t6_fail = [], []
    for (n, R, N) in params:
        Z = all_z(n)
        Npts = 1 << n
        eps = (N - 1) * 2.0 ** (-R / 2)
        max_parseval_ratio = 0.0     # |‖f‖²-‖c‖²| / (eps ‖c‖²), should be <=1
        max_eig_dev = 0.0            # max |lambda-1|
        min_eig = np.inf
        min_rank = N
        min_supp = 1.0
        max_unc_ratio = 0.0          # lower_bound / observed support fraction
        min_unc_slack = np.inf       # supp - lower_bound
        max_offdiag = 0.0
        for s in range(n_systems):
            qs, sep, tries = build_system(rng, n, R, N)
            F = np.stack([fvals(q, Z) for q in qs])          # N x 2^n
            G = (F @ F.conj().T) / Npts                       # Gram of unit vectors
            offd = np.abs(G - np.eye(N)).max()
            max_offdiag = max(max_offdiag, offd)
            ev = np.linalg.eigvalsh(G)
            max_eig_dev = max(max_eig_dev, np.abs(ev - 1).max())
            min_eig = min(min_eig, ev.min())
            rank = int((np.linalg.svd(F / np.sqrt(Npts), compute_uv=False)
                        > 1e-8).sum())
            min_rank = min(min_rank, rank)
            if np.abs(ev - 1).max() > eps + 1e-12:
                t5_fail.append((n, R, N, s, "eig", np.abs(ev - 1).max(), eps))
            for _ in range(n_cvecs):
                c = rng.standard_normal(N) + 1j * rng.standard_normal(N)
                f = c @ F
                c2 = (np.abs(c) ** 2).sum()
                nf2 = (np.abs(f) ** 2).mean()
                ratio = abs(nf2 - c2) / (eps * c2)
                max_parseval_ratio = max(max_parseval_ratio, ratio)
                if abs(nf2 - c2) > eps * c2 + 1e-9:
                    t5_fail.append((n, R, N, s, "parseval", nf2, c2, eps))
                # TEST 6
                supp = float((np.abs(f) > 1e-9).mean())
                lower = c2 / (2 * (np.abs(c).sum()) ** 2)
                min_supp = min(min_supp, supp)
                max_unc_ratio = max(max_unc_ratio, lower / supp)
                min_unc_slack = min(min_unc_slack, supp - lower)
                if supp < lower - 1e-12:
                    t6_fail.append((n, R, N, s, supp, lower))
            # extra adversarial c for test 6: equal moduli, phases matched to
            # cancel at z=0 as much as possible (c_i = -conj(F[i,0]) direction)
            for cc in (np.ones(N, dtype=complex),
                       F[:, 0].conj() * np.exp(1j * np.pi * np.arange(N) * 0)):
                f = cc @ F
                c2 = (np.abs(cc) ** 2).sum()
                supp = float((np.abs(f) > 1e-9).mean())
                lower = c2 / (2 * (np.abs(cc).sum()) ** 2)
                min_supp = min(min_supp, supp)
                max_unc_ratio = max(max_unc_ratio, lower / supp)
                if supp < lower - 1e-12:
                    t6_fail.append((n, R, N, s, supp, lower, "struct"))
        print(f"\n(n,R,N)=({n},{R},{N}): {n_systems} systems, "
              f"{n_cvecs} random c + 2 structured c each; eps=(N-1)2^(-R/2)={eps:.4f}")
        print(f"  min pairwise separation achieved: >= {R} (verified)")
        print(f"  max |G_ij| off-diag: {max_offdiag:.4f}  (per-pair bound 2^(-R/2)={2**(-R/2):.4f})")
        print(f"  T5 max |lambda-1|: {max_eig_dev:.4f}  vs eps {eps:.4f}"
              f"  -> ratio {max_eig_dev/eps:.3f}")
        print(f"  T5 min eigenvalue of Gram: {min_eig:.4f}; min numerical rank: {min_rank} (want {N})")
        print(f"  T5 max |‖f‖²-‖c‖²|/(eps‖c‖²): {max_parseval_ratio:.3f} (<=1 required)")
        print(f"  T6 min support fraction observed: {min_supp:.4f}")
        print(f"  T6 max (lower bound)/(support): {max_unc_ratio:.4f} (<=1 required); "
              f"min slack {min_unc_slack:.4f}")
    for f in t5_fail:
        print("T5 COUNTEREXAMPLE:", f)
    for f in t6_fail:
        print("T6 COUNTEREXAMPLE:", f)
    print("TEST5:", "FAIL" if t5_fail else "PASS")
    print("TEST6:", "FAIL" if t6_fail else "PASS")


if __name__ == "__main__":
    t0 = time.time()
    run([(10, 6, 5), (12, 8, 8)])
    print(f"done in {time.time()-t0:.1f}s")

#!/usr/bin/env python3
"""Round 29 route 36: product one-ancilla lifts in two-strand chain spans (S0662/S0663).

A product lift of c in V is t~ = |0> a + |1> b with a, b 0/1 vectors of V whose coefficient
vectors alpha, gamma (piece basis) are compatible: for every piece l either one of
alpha_l, gamma_l is 0, or gamma_l / alpha_l = rho_l in mu_4 with rho_l != -1/phi1; then
t~ = sum_l (lifted product pieces) has <= M terms and contracts under phi = (1, phi1) to
c = a + phi1 b, with coefficients alpha + phi1 gamma (Lemma 2.3).  It is lossless iff chi(c) = M,
which needs every coefficient of c nonzero and is excluded whenever the block bound UB(c)
(route 16's blockwise upper bound on chi, r29_16_zo) is < M.
Reports: number of 0/1 vectors, compatible pairs, pairs with all coefficients nonzero, the depth
e^min(V,c) (exact Smith forms), and the pairs with UB(c) >= M (undecided candidates).
Usage: python scripts/r29_36_pairs.py m L seed [trials]
"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import atoms_of, I4, smith_exponents
from r29_02_rays import sigma_amax_rays
import r29_03_halving as h03
from r29_16_zo import zero_one_hits, blocks_of, block_candidates, block_rank

MU4 = [1, 1j, -1, -1j]


def run(m, L, seed):
    rng = random.Random(seed)
    inst = None
    while inst is None:
        inst = h03.build(m, L, rng, False)
    st = inst["states"]
    M = len(st)
    res = sigma_amax_rays(st, return_sigma=True, flat_limit=200000)
    atom = res["atom"]
    _, sig = atoms_of(st)
    ua = [a for a in range(len(sig)) if any(e >= 0 for e in sig[a])]
    P = np.array([[0 if sig[a][l] < 0 else complex(*I4[sig[a][l]]) for l in range(M)] for a in ua])
    U, S, _ = np.linalg.svd(P)
    Q = U[:, int((S > 1e-9).sum()):].conj().T
    hits = zero_one_hits(Q, len(ua))
    X = np.array([[(h >> j) & 1 for j in range(len(ua))] for h in hits], dtype=complex)
    C = np.linalg.lstsq(P, X.T, rcond=None)[0].T              # coefficient vectors
    assert np.abs(C @ P.T - X).max() < 1e-8
    base = sum(res["exps"])
    bk, _ = blocks_of(st, m)
    blist = bk[0]
    bc = [block_candidates(b, atom) for b in blist]
    pos = {a: j for j, a in enumerate(ua)}
    print("m=%d L=%d seed=%d M=%d a_max=%d atoms=%d 0/1 vectors=%d" %
          (m, L, seed, M, max(res["exps"]), len(ua), len(hits)), flush=True)
    stats = {"compatible": 0, "full": 0}
    cands = []
    nz = np.abs(C) > 1e-9
    for i, j in itertools.combinations(range(len(hits)), 2):
        both = nz[i] & nz[j]
        rho = C[j][both] / C[i][both]
        if not np.all(np.abs(np.abs(rho) - 1) < 1e-9):
            continue
        if not all(min(abs(r - u) for u in MU4) < 1e-9 for r in rho):
            continue
        for phi1 in MU4:
            if np.any(np.abs(rho + 1 / phi1) < 1e-9):
                continue
            stats["compatible"] += 1
            beta = C[i] + phi1 * C[j]
            if np.any(np.abs(beta) < 1e-9):
                continue
            stats["full"] += 1
            cvec = X[i] + phi1 * X[j]
            col = [(0, 0)] * len(sig)
            for a in ua:
                z = cvec[pos[a]]
                col[a] = (int(round(z.real)), int(round(z.imag)))
            e = base - sum(smith_exponents(res["sigma"] + [col]))
            ub = 0
            for ib, b in enumerate(blist):
                cells, cnd = bc[ib]
                ub += block_rank([cvec[pos[c]] for c in cells], cnd, len(cells) + 1)
            key = (e, ub)
            stats[key] = stats.get(key, 0) + 1
            if ub >= M:
                cands.append((e, ub, i, j, phi1))
    print("compatible (pair, phi1):", stats["compatible"], " all coefficients nonzero:", stats["full"],
          " UB >= M:", len(cands), flush=True)
    print("  (depth, UB): count  ", {k: v for k, v in sorted(stats.items(), key=str) if isinstance(k, tuple)},
          flush=True)
    for e, ub, i, j, phi1 in sorted(cands, reverse=True)[:10]:
        print("  candidate depth=%d UB=%d a=%d b=%d phi1=%s" % (e, ub, i, j, phi1), flush=True)


if __name__ == "__main__":
    m, L, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for t in range(int(sys.argv[4]) if len(sys.argv) > 4 else 1):
        run(m, L, seed + t)

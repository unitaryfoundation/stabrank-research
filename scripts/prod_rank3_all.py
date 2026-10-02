"""Enumerate ALL rank-3 decompositions of g_{k1} tensor g_{k2} (small n), and
report the set of stabilizer states that occur in one.

Exhaustive: s1 runs over every stabilizer state whose support meets supp(psi) in
at least ceil(|supp psi|/3) points (in any 3-term decomposition some term does,
and the whole triple is recorded), and for each s1 the canonical-ray hash of the
projections onto span(psi,s1)^perp enumerates every candidate pair (s2,s3).

usage: prod_rank3_all.py k1 k2 out.npz
"""
import sys
import time

import numpy as np

import prod_common as pc
import dtop_common as dc


def main():
    k1, k2, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    n = k1 + k2
    psi = pc.target(k1, k2)
    S = np.nonzero(np.abs(psi) > 1e-12)[0]
    minshare = -(-len(S) // 3)
    V = pc.load_all(n)
    N = V.shape[0]
    cover = (np.abs(V[:, S]) > 1e-12).sum(axis=1)
    cand = np.nonzero(cover >= minshare)[0]
    print(f"n={n}, {N} rays, |supp|={len(S)}, {len(cand)} s1-candidates", flush=True)
    t0 = time.time()
    trips = set()
    for c, j in enumerate(cand):
        Y = dc.orthonormal_rows(np.stack([psi, V[j]]))
        W = dc.project_out(V, Y)
        h = dc.ray_hash(W)
        for grp in pc.collide_groups(h):
            for a in range(len(grp)):
                for b in range(a + 1, len(grp)):
                    if pc.verify(psi, V[[j, grp[a], grp[b]]]):
                        trips.add(tuple(sorted((int(j), int(grp[a]), int(grp[b])))))
        if c % 2000 == 0:
            print(f"  {c}/{len(cand)} trips={len(trips)} [{time.time()-t0:.0f}s]", flush=True)
    used = sorted(set(x for t in trips for x in t))
    print(f"total rank-3 decompositions: {len(trips)}; distinct states used: {len(used)}")
    np.savez(out, trips=np.array(sorted(trips)), used=np.array(used))


if __name__ == "__main__":
    main()

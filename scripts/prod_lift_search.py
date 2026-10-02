"""Exhaustive rank-3 search for g_{k1} tensor g_{k2} inside the lifted candidate
set produced by prod_lift.py (every term of a rank-3 decomposition must lie in
that set, see the header of prod_lift.py).

usage: prod_lift_search.py k1 k2 cand.npz
"""
import sys
import time

import numpy as np

import prod_common as pc
import dtop_common as dc


def main():
    k1, k2, npz = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    psi = pc.target(k1, k2)
    d = np.load(npz)
    V, ids = d["V"], d["ids"]
    N = V.shape[0]
    print(f"{N} candidate terms", flush=True)
    S = np.nonzero(np.abs(psi) > 1e-12)[0]
    cover = (np.abs(V[:, S]) > 1e-12).sum(axis=1)
    minshare = -(-len(S) // 3)
    cand = np.nonzero(cover >= minshare)[0]
    print(f"{len(cand)} of them can be the largest term (>= {minshare} of {len(S)})", flush=True)
    found = []
    t0 = time.time()
    for c, j in enumerate(cand):
        Y = dc.orthonormal_rows(np.stack([psi, V[j]]))
        if Y.shape[0] < 2:
            continue
        W = dc.project_out(V, Y)
        h = dc.ray_hash(W)
        for grp in pc.collide_groups(h):
            for a in range(len(grp)):
                for b in range(a + 1, len(grp)):
                    if pc.verify(psi, V[[j, grp[a], grp[b]]]):
                        found.append((int(ids[j]), int(ids[grp[a]]), int(ids[grp[b]])))
        if found:
            print("FOUND", found[0], flush=True)
            break
        if c % 500 == 0:
            print(f"  {c}/{len(cand)} [{time.time()-t0:.0f}s]", flush=True)
    print("rank-3 decompositions:", len(found), flush=True)


if __name__ == "__main__":
    main()

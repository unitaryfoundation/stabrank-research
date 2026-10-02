"""Exhaustive rank-<=3 test for psi = g_{k1} tensor g_{k2}.

Lemma used: psi in span(s1,s2,s3) implies span(s2,s3) meets Y = span(psi,s1)
nontrivially, i.e. P_{Y^perp} s2 is proportional to P_{Y^perp} s3.  So for each
candidate s1 one streaming pass with the canonical ray hash of dtop_common
enumerates all candidate pairs (s2,s3); each candidate is then verified by an
exact least-squares check.  Running s1 over ALL stabilizer states makes the test
exhaustive.

Optional pruning (still exhaustive): in a 3-term decomposition some term's
support meets supp(psi) in at least ceil(|supp psi| / 3) points, and we may take
that term to be s1.

usage: prod_rank3.py k1 k2 [minshare]
"""
import sys
import time

import numpy as np

import prod_common as pc
import dtop_common as dc


def main():
    k1, k2 = int(sys.argv[1]), int(sys.argv[2])
    n = k1 + k2
    psi = pc.target(k1, k2)
    S = np.nonzero(np.abs(psi) > 1e-12)[0]
    minshare = int(sys.argv[3]) if len(sys.argv) > 3 else -(-len(S) // 3)
    print(f"n={n} qubits, |supp psi|={len(S)}, s1 must cover >= {minshare} support points")
    V = pc.load_all(n)
    N = V.shape[0]
    print(f"{N} stabilizer rays", flush=True)

    # rank 1 / rank 2
    r1 = pc.exact_rank_le(psi, V, 1)
    print("rank<=1 hits:", len(r1), flush=True)
    r2 = pc.exact_rank_le(psi, V, 2)
    print("rank<=2 hits:", len(r2), flush=True)
    if r2:
        print("  example", r2[0])
        return

    cover = (np.abs(V[:, S]) > 1e-12).sum(axis=1)
    cand = np.nonzero(cover >= minshare)[0]
    print(f"{len(cand)} candidates for s1", flush=True)
    t0 = time.time()
    found = []
    for c, j in enumerate(cand):
        Y = dc.orthonormal_rows(np.stack([psi, V[j]]))
        W = dc.project_out(V, Y)
        h = dc.ray_hash(W)
        for grp in pc.collide_groups(h):
            for a in range(len(grp)):
                for b in range(a + 1, len(grp)):
                    T = V[[j, grp[a], grp[b]]]
                    if pc.verify(psi, T):
                        found.append((int(j), int(grp[a]), int(grp[b])))
        if found:
            print("FOUND rank 3:", found[0], flush=True)
            break
        if c % 200 == 0:
            print(f"  {c}/{len(cand)}  [{time.time()-t0:.0f}s]", flush=True)
    print("rank<=3 decompositions found:", len(found), flush=True)
    if found:
        print(found[0])


if __name__ == "__main__":
    main()

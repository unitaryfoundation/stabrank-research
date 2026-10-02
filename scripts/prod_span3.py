"""Search for a 3-dimensional space P containing g_k that carries 6 stabilizer
states whose squares span Sym^2 P (dim 6).  By C3' this gives
chi(g_k tensor g_k) <= 6, i.e. chi(W_{k+1} tensor W_{k+1}) <= 6.

Since chi(g_k) = 3 for k = 4,5, any such P is the span of a rank-3 decomposition
of g_k, so we enumerate those (same exhaustive scan as prod_rank3_all.py) and
count stabilizer rays in each span.

usage: prod_span3.py k
"""
import sys
import time

import numpy as np

import prod_common as pc
import dtop_common as dc


def main():
    k = int(sys.argv[1])
    psi = pc.g_vec(k)
    psi = psi / np.linalg.norm(psi)
    V = pc.load_all(k)
    N = V.shape[0]
    S = np.nonzero(np.abs(psi) > 1e-12)[0]
    minshare = -(-len(S) // 3)
    cover = (np.abs(V[:, S]) > 1e-12).sum(axis=1)
    cand = np.nonzero(cover >= minshare)[0]
    print(f"k={k}: {N} rays, |supp|={len(S)}, {len(cand)} s1-candidates", flush=True)
    seen = set()
    best = 0
    t0 = time.time()
    for c, j in enumerate(cand):
        Y = dc.orthonormal_rows(np.stack([psi, V[j]]))
        if Y.shape[0] < 2:
            continue
        h = dc.ray_hash(dc.project_out(V, Y))
        for grp in pc.collide_groups(h):
            for a in range(len(grp)):
                for b in range(a + 1, len(grp)):
                    T = V[[j, grp[a], grp[b]]]
                    if not pc.verify(psi, T):
                        continue
                    B = dc.orthonormal_rows(T)
                    if B.shape[0] < 3:
                        continue
                    key = tuple(np.round(np.abs(B.conj() @ B.T).ravel(), 6))
                    R = dc.project_out(V, B)
                    inP = np.nonzero(np.linalg.norm(R, axis=1) < 1e-9)[0]
                    if True:
                        sq = np.array([np.kron(V[t], V[t]) for t in inP])
                        rk = dc.rank(sq)
                        tgt = np.kron(psi, psi)
                        inspan = pc.verify(tgt, sq)
                        if len(inP) > best:
                            best = len(inP)
                        elif not inspan:
                            continue
                        print(f"  span of {(int(j), int(grp[a]), int(grp[b]))}: "
                              f"{len(inP)} rays, squares rank {rk}, psi^2 in their span: {inspan}",
                              flush=True)
                        if inspan:
                            print(f"SUCCESS: chi(g_{k} x g_{k}) <= {rk}", flush=True)
                            return
        if c % 2000 == 0:
            print(f"  {c}/{len(cand)} best={best} [{time.time()-t0:.0f}s]", flush=True)
    print("max stabilizer rays in a 3-dim space through g_k:", best)


if __name__ == "__main__":
    main()

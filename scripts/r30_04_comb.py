"""r30_04_comb.py -- route 04: vectorised (exact) version of r30_04_mixed.combine for k = 2.
At each point p the column (c, b_1, b_2, b_3)(p) must be one of the <= 6 columns W(beta) with
Phi beta = c(p); M_z[i, p, j] says that tuple i of slice z matches column j at p in coordinate z.
Pairs (i1, i2) are pruned first, then i3; surviving triples get the exact stabilizer test.
"""
import numpy as np
import r30_04_lib as Lb
from r30_04_mixed import bvec


def match_tables(S, X, Dn, opts, cl, sols, cols):
    NP = S["NP"]
    colsp = [sorted(cols[cl[p]]) for p in range(NP)]
    J = max(len(c) for c in colsp)
    Mz = {}
    for z in (1, 2, 3):
        Bz = [bvec(X, Dn, opts, s) for s in sols[z]]
        T = np.zeros((len(Bz), NP, J), dtype=bool)
        for i, b in enumerate(Bz):
            for p in range(NP):
                for j, col in enumerate(colsp[p]):
                    T[i, p, j] = (col[z] == b[p])
        Mz[z] = T
    return Mz


def combine_fast(S, opts, X, Dn, cl, sols, cols, cap=5):
    Mz = match_tables(S, X, Dn, opts, cl, sols, cols)
    found = []
    for i1 in range(Mz[1].shape[0]):
        A = Mz[1][i1][None, :, :] & Mz[2]                        # (n2, NP, J)
        good2 = np.nonzero(A.any(axis=2).all(axis=1))[0]
        for i2 in good2:
            ok3 = (A[i2][None, :, :] & Mz[3]).any(axis=2).all(axis=1)
            for i3 in np.nonzero(ok3)[0]:
                trip = (sols[1][i1], sols[2][i2], sols[3][i3])
                if all(Lb.is_stab(np.concatenate([S["R"][l]] + [opts[l][0][t[l]] for t in trip]),
                                  np.concatenate([S["I"][l]] + [opts[l][1][t[l]] for t in trip]))
                       for l in range(S["M"])):
                    found.append(trip)
                    if len(found) >= cap:
                        return found
    return found

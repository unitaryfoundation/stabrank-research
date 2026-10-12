"""r30_19_gc.py -- route 19: order of G_c = {mu X^a Z^b : mu (-1)^{b.x} c(x+a) = c(x) mod 2 Z[i]} for every
deep vector of V cap {0..4}^atoms (S1682 Description claims |G_c| = 64).  Usage: python scripts/r30_19_gc.py trial"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r30_19_lib as G
import r29_50_dp as dp

C = G.chain(int(sys.argv[1]))
cr, ci, sa = dp.enumerate_V(C["atoms"], C["L"], C["w"], [(v, 0) for v in range(5)])
e = dp.depths(cr, ci, C["rows"], C["Ninv"], C["den"])
NP = C["NP"]
xs = np.arange(NP)
sg = np.array([[[1 - 2 * G.par(b & x) for x in range(NP)] for b in range(NP)] for a in range(NP)])
hist = {}
for v in np.nonzero(e >= 3)[0]:
    pr, pi = G.point_vec(C, cr[v], ci[v])
    n = 0
    for a in range(NP):
        sr, si = sg[a] * pr[xs ^ a][None, :], sg[a] * pi[xs ^ a][None, :]
        for mr, mi in G.MU:
            gr, gi = mr * sr - mi * si, mr * si + mi * sr
            n += int((((gr - pr) % 2 == 0) & ((gi - pi) % 2 == 0)).all(axis=1).sum())
    hist[n] = hist.get(n, 0) + 1
print("trial %s: |G_c| histogram over %d deep vectors: %s" % (sys.argv[1], int((e >= 3).sum()), hist))

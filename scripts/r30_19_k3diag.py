"""r30_19_k3diag.py -- route 19: sizes for the k = 3 search of one vector (no stabilizer tests):
|T|, |S_z|, plane-column-valid ordered pairs and triples.  Usage: python scripts/r30_19_k3diag.py trial c"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r30_19_lib as G
import r30_19_mitm as T_

t0 = time.time()
C = G.chain(int(sys.argv[1]))
cv = [int(v) for v in sys.argv[2].split(",")]
O = [G.options(C, l) for l in range(C["M"])]
cr = np.array(cv); ci = np.zeros_like(cr)
Xr, Xi = G.scaled_coords(C, cr, ci)
pr, pi = G.point_vec(C, cr, ci)
Pr = T_.prods(O, Xr, Xi)
T = np.array(T_.parity_set(Pr, C["den"], pr, pi), dtype=np.int64).reshape(-1, C["M"])
br, bi = T_.bvals(Pr, C["den"], T)
NP = C["NP"]
lim = np.minimum(pr, 8 - pr)
ok = (bi == 0).all(1) & (np.abs(br) <= lim[None, :]).all(1)
S = np.nonzero(ok)[0]
b8, ar = br[S] + 8, np.arange(NP)
c2 = T_.columns([0] * 4, 2, 2)
tab3 = np.zeros((NP, 17, 17, 17), dtype=bool)
for p in range(NP):
    for col in c2[(int(pr[p]), 0)]:
        tab3[p, col[1][0] + 8, col[2][0] + 8, col[3][0] + 8] = True
tab2 = tab3.any(axis=3)
npair = ntrip = 0
for i in range(len(S)):
    okj = tab2[ar[None, :], b8[i][None, :], b8].all(axis=1)
    npair += int(okj.sum())
    for j in np.nonzero(okj)[0]:
        ntrip += int(tab3[ar, b8[i], b8[j]][ar[None, :], b8].all(axis=1).sum())
print("c=%s |T|=%d |S|=%d column-valid ordered pairs %d triples %d (%.0fs)" % (cv, len(T), len(S), npair, ntrip, time.time() - t0))
t1 = time.time()
for q in range(300):
    i, j, k = S[q % len(S)], S[(7 * q) % len(S)], S[(13 * q) % len(S)]
    for l in range(C["M"]):
        G.is_stab(np.concatenate([C["R"][l]] + [O[l][0][T[s, l]] for s in (i, j, k)]),
                  np.concatenate([np.zeros(NP, np.int64)] + [O[l][1][T[s, l]] for s in (i, j, k)]))
print("is_stab on 4-slice states: %.2f ms per call" % ((time.time() - t1) / 1800 * 1000))

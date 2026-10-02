import sys, numpy as np
sys.path.insert(0, '/Users/farrokhlabib/Documents/github/analytic_rank/attacks/round17-cat9/C')
from export import load
import edgedict as E
S, meta, orbs, tgt, QS, cls = load('C5'); oid = {x: i for i, o in enumerate(orbs) for x in o}
refo = np.array([oid[E.act(E.REF, o[0])] for o in orbs])
def d5inv(j):
    v = S[j]; w = v[refo]; nz = np.flatnonzero(np.abs(v) > 1e-9); lam = w[nz[0]] / v[nz[0]]
    return np.allclose(w, lam * v), np.round(lam, 6)
decs = {'+X': [[2, 148, 926, 1022, 1373, 1405], [2, 404, 926, 1181, 1309, 1310]], '-X': [[3, 143, 958, 990, 1341, 1437], [3, 399, 1053, 1054, 1182, 1437]],
        '+Y': [[150, 156, 409, 411, 1438, 1918], [153, 155, 406, 412, 1438, 1918]], '-Y': [[151, 157, 407, 413, 1565, 1853]],
        'QPG': [[143, 148, 404, 399, 1565, 1853, 4, 1438, 1918]]}
for q, L in decs.items():
    for dec in L: print(q, dec, [d5inv(j) for j in dec])

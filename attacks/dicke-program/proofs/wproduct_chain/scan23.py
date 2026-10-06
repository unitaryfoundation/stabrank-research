import sys, time, numpy as np, itertools
sys.path.insert(0, '.')
from stabchain import *
D3 = Dict(3)
g2, g3 = g_vec(2), g_vec(3)
tp = tensor(g2, g3)   # qubits 1,2 = g2 ; 3,4,5 = g3
# six 1-qubit stabilizer bras as (coefficient on |0>, coefficient on |1>), Gaussian integers
bras = {'0': ((1,0),(0,0)), '1': ((0,0),(1,0)), '+': ((1,0),(1,0)), '-': ((1,0),(-1,0)),
        '+i': ((1,0),(0,-1)), '-i': ((1,0),(0,1))}
def contract(v, q, bra):
    n = int(np.log2(v.shape[0])); out = []
    for x in range(2**n):
        if (x >> (q-1)) & 1: continue
        x1 = x | (1 << (q-1))
        c0, c1 = bra
        re = c0[0]*v[x][0]-c0[1]*v[x][1] + c1[0]*v[x1][0]-c1[1]*v[x1][1]
        im = c0[0]*v[x][1]+c0[1]*v[x][0] + c1[0]*v[x1][1]+c1[1]*v[x1][0]
        out.append((re, im))
    return np.array(out, dtype=np.int64)
t0 = time.time()
for (qa, qb) in [(5, 2), (5, 4)]:
    for na, ba in bras.items():
        for nb, bb in bras.items():
            v = contract(tp, qa, ba)       # 4 qubits, qubits renumbered: qubit qa removed
            qb2 = qb if qb < qa else qb - 1
            w = contract(v, qb2, bb)
            if not ((w[:,0]!=0)|(w[:,1]!=0)).any():
                print(qa, na, qb, nb, "zero"); continue
            r = None
            for k in (1,2,3):
                if enumerate_decs(D3, w, k):
                    r = k; break
            print(f"contract q{qa} with <{na}|, q{qb} with <{nb}|: rank {'>=4' if r is None else r}   [{time.time()-t0:.0f}s]", flush=True)

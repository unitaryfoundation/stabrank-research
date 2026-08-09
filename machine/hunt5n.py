# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Upper-bound hunt: smallest k with an exact k-term decomposition of
F_5 = omega_8^{|z|} over the true dictionary (2^5 * 2^5 * 2^10 =
1,048,576 terms). Any k <= 9 improves the record rate 6^{1/4}=2^0.6462,
since frank_3(F_{5m}) <= k^m by tensoring.
Usage: hunt5n.py <k> <seed>"""
import sys, numpy as np
from itertools import product
k = int(sys.argv[1]); seed = int(sys.argv[2])
n = 5
P = list(product([0,1],repeat=n))                 # 32 points
E = [(a,b) for a in range(n) for b in range(a+1,n)]   # 10 edges
NT = (1<<n)*(1<<n)*(1<<len(E))
Z = np.array(P, dtype=np.int8)                    # 32 x 5
def terms_chunk(lo, hi):
    """dictionary vectors for term ids [lo,hi) as a (hi-lo) x 32 array"""
    ids = np.arange(lo, hi)
    d = ids & 31; l = (ids>>5) & 31; c = (ids>>10) & 1023
    de = np.zeros((len(ids), 32), dtype=np.int64)
    ex = np.zeros((len(ids), 32), dtype=np.int64)
    for v in range(n):
        de += (((d>>v)&1)[:,None]) * Z[:,v][None,:]
        ex += (((l>>v)&1)[:,None]) * Z[:,v][None,:]
    for e,(a,b) in enumerate(E):
        ex += (((c>>e)&1)[:,None]) * (Z[:,a]*Z[:,b])[None,:]
    return (1j)**(de & 3) * (-1.0)**(ex & 1)
b = np.exp(1j*np.pi*Z.sum(axis=1)/4)
rng = np.random.default_rng(seed)
CH = 1<<16

def best_addition(r):
    """term id maximising |<t,r>|/|t| over the whole dictionary"""
    bi, bv = -1, -1.0
    for lo in range(0, NT, CH):
        T = terms_chunk(lo, min(lo+CH, NT))
        ip = np.abs(T.conj() @ r) / np.sqrt(32.0)
        j = int(np.argmax(ip))
        if ip[j] > bv: bv, bi = float(ip[j]), lo + j
    return bi, bv

def resid(S):
    A = np.stack([terms_chunk(t, t+1)[0] for t in S], axis=1)   # 32 x |S|
    c, *_ = np.linalg.lstsq(A, b, rcond=None)
    return float(np.linalg.norm(A@c - b)), c, A

best = 1e9
for restart in range(6):
    S = [int(x) for x in rng.choice(NT, k, replace=False)]
    r, c, A = resid(S)
    for sweep in range(60):
        improved = False
        for pos in range(k):
            rest = [S[j] for j in range(k) if j != pos]
            rr, cc, AA = resid(rest)
            res = b - AA@cc
            if np.linalg.norm(res) < 1e-9:
                S = rest + [S[pos]]; break
            cand, _ = best_addition(res)
            if cand in rest: continue
            newS = rest + [cand]
            rn, _, _ = resid(newS)
            if rn < r - 1e-12:
                S, r = newS, rn; improved = True
        if not improved or r < 1e-12: break
    if r < best:
        best = r
        print(f"restart {restart}: residual {r:.3e}", flush=True)
    if best < 1e-9:
        rr, c, A = resid(S)
        if np.all(np.abs(c) > 1e-9):
            print(f"*** {k}-TERM DECOMPOSITION OF F_5 FOUND ***", flush=True)
            print("terms:", sorted(S), flush=True)
            print("residual", rr, flush=True)
            break
print(f"k={k} seed={seed} best residual {best:.6e}")

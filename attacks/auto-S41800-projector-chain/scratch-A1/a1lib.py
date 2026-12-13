"""Referee A1: common objects for the checks (pure Python, exact integers where possible).
Conventions: a=(x,y) has flat index x+(y<<k); a two-register vector |u,v> has flat index u+(v<<k);
u sits at site A (rows) or A' (columns), v at B or B'. Bell columns are stored times 2^(k/2) (entries 0,+1,-1).
"""
import itertools, random

def par(v): return bin(v).count("1") & 1
def mm(P, Q):
    Qt = list(zip(*Q))
    return [[sum(p*q for p, q in zip(row, col) if p and q) for col in Qt] for row in P]
def tr(P): return [list(c) for c in zip(*P)]

def build(k, gens, seed=1):
    random.seed(seed)
    n = 2*k; N = 1 << n; K = 1 << k; r = len(gens)
    D = set()
    for cs in itertools.product([0, 1], repeat=r):
        w = 0
        for c_, g in zip(cs, gens):
            if c_: w ^= g
        D.add(w)
    D = sorted(D); assert len(D) == 1 << r
    Bell = [[0]*N for _ in range(N)]          # times 2^(k/2)
    for x in range(K):
        for y in range(K):
            for b in range(K):
                Bell[b+((b ^ x) << k)][x+(y << k)] = (-1)**par(b & y)
    def S(dd):
        M = [[0]*N for _ in range(N)]
        for u in range(K):
            for v in range(K):
                u2 = (u & ~dd) | (v & dd); v2 = (v & ~dd) | (u & dd)
                M[u2+(v2 << k)][u+(v << k)] = 1
        return M
    Sd = {dd: S(dd) for dd in D}
    sect = {}
    for a in range(N):
        x = a & (K-1); y = a >> k
        sect.setdefault(tuple(par(dd & x & y) for dd in D), []).append(a)
    key = min(sect, key=lambda t: len(sect[t])); Sec = sect[key]
    sigma = {dd: (-1)**key[i] for i, dd in enumerate(D)}
    SecSet = set(Sec)
    U = [[Bell[i][a] if a in SecSet else 0 for a in range(N)] for i in range(N)]  # times 2^(k/2)
    ell = n-r+1; J = n+1
    hv = lambda h, a: sum(par(row & a) << i for i, row in enumerate(h))
    tries = 0
    while True:
        tries += 1
        hs = [[random.randrange(N) for _ in range(ell)] for _ in range(J)]   # J uniform linear hashes
        assign = {}
        for a in Sec:
            for j, h in enumerate(hs):
                if sum(1 for a2 in Sec if hv(h, a2) == hv(h, a)) == 1:
                    assign[a] = j; break
        if len(assign) == len(Sec): break
    return dict(k=k, n=n, N=N, K=K, r=r, D=D, Bell=Bell, Sd=Sd, sect=sect, Sec=Sec, sigma=sigma, U=U,
                ell=ell, J=J, hs=hs, hv=hv, assign=assign, tries=tries)

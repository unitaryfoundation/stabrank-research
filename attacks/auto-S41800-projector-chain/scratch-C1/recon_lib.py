"""Referee C1, S47905: the reconstruction pipeline in explicit indices (pure Python).
Vectors on 3k qubits are indexed by i = (x << 2k) | (y << k) | z.  Labels a = (x << k) | y.
Everything after the projection is written in Bell coordinates: the matrix G with
hat U = Bell * G, where Bell is the real orthogonal matrix with columns B_a.  Hence
E^dagger E = (G - G0)^dagger (G - G0) and ||X - I||_F = 2^r ||G G'^dagger - G0||_F."""
import random

def pc(v):
    return bin(v).count("1") & 1

class Setup:
    def __init__(self, k, gens):
        self.k, self.r = k, len(gens)
        D = {0}
        for g in gens:
            D |= {d ^ g for d in D}
        self.D = sorted(D)
        self.n, self.N, self.m = 1 << 2 * k, 1 << 3 * k, (1 << k) - 1
        self.ell, self.J, self.M = 2 * k - self.r + 1, 2 * k + 1, 2 ** (2 * k - self.r)
        sec = {}
        for a in range(self.n):
            sec.setdefault(tuple(pc(d & (a >> k) & a & self.m) for d in self.D), []).append(a)
        self.sig = min(sec, key=lambda s: (len(sec[s]), s))
        self.S = sec[self.sig]
        self.sec = sec
        self.c = [2 ** (-1.5 * k) * (-1) ** self.g(i) for i in range(self.N)]

    def g(self, i):                       # cubic phase of CCZ^{(x)k}
        k = self.k
        return pc((i >> 2 * k) & (i >> k) & i & self.m)

    def twirl(self, b, v):                # T_b v = C X^b C v
        return [(-1) ** (self.g(i) ^ self.g(i ^ b)) * v[i ^ b] for i in range(self.N)]

    def zc(self, e):                      # Z^e c_k
        return [(-1) ** pc(e & i) * self.c[i] for i in range(self.N)]

    def project(self, v):                 # w[a] = 2^{(3k-r)/2} (<D,sigma| on register 3) v
        k, r = self.k, self.r
        s = 2 ** ((3 * k - r) / 2) * 2 ** (-r / 2)
        return [s * sum((-1) ** self.sig[t] * v[(a << k) | d] for t, d in enumerate(self.D))
                for a in range(self.n)]

    def draw_hashes(self, rng):           # J uniform linear maps F_2^{2k} -> F_2^ell, as value tables
        hs = []
        for _ in range(self.J):
            rows = [rng.randrange(self.n) for _ in range(self.ell)]
            hs.append([sum(pc(row & a) << i for i, row in enumerate(rows)) for a in range(self.n)])
        return hs

    def assign(self, hs):                 # asg[a] = first j isolating a inside S, or None if event G fails
        asg = {}
        for a in self.S:
            for j, h in enumerate(hs):
                if sum(h[a2] == h[a] for a2 in self.S) == 1:
                    asg[a] = j
                    break
            else:
                return None
        return asg

    def draw_good(self, rng):             # hashes conditioned on the isolation event (rejection)
        tries = 0
        while True:
            tries += 1
            hs = self.draw_hashes(rng)
            asg = self.assign(hs)
            if asg is not None:
                return hs, asg, tries

    def decode(self, hs, asg, v, only_j=None):
        """G[a'][a] = sum_j [asg(a)=j][h_j(a')=h_j(a)] w[a'] : column a is the decoded bucket."""
        w = self.project(v)
        G = [[0j] * self.n for _ in range(self.n)]
        for a, j in asg.items():
            if only_j is not None and j != only_j:
                continue
            h = hs[j]
            for a2 in range(self.n):
                if h[a2] == h[a]:
                    G[a2][a] = w[a2]
        return G

def gram(Ea, Eb, cols):                   # (Ea^dagger Eb) restricted to the columns in cols
    n = len(Ea)
    return [[sum(Ea[t][p].conjugate() * Eb[t][q] for t in range(n)) for q in cols] for p in cols]

def lam_max(P, iters=300):                # largest eigenvalue of a PSD matrix (power iteration)
    m = len(P); v = [1.0 + 0.1 * i for i in range(m)]; lam = 0.0
    for _ in range(iters):
        w = [sum(P[i][j] * v[j] for j in range(m)) for i in range(m)]
        lam = max(abs(z) for z in w) or 0.0
        if lam == 0.0:
            return 0.0
        v = [z / lam for z in w]
    nv = sum(abs(z) ** 2 for z in v)
    return (sum((v[i].conjugate() * sum(P[i][j] * v[j] for j in range(m))) for i in range(m)) / nv).real

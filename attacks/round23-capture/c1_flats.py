"""Route 27: non-interval ("looped") chains of general linear flats (route 28 residual C1*).
Piece = span(v_i..v_{i+m-1}) for a generator sequence v_s in F_2^n (n <= 62), Z4 phase in
the local coordinates c (x = sum c_t v_{i+t}).  Entries by exact point intersection."""
import numpy as np, sys, math, time
from c1_gram import Ybits, I4, lmin, rho, f2rank

class FPiece:
    def __init__(self, gens, a, Q, n):
        self.m = len(gens)
        Y = Ybits(self.m)
        X = np.zeros(1 << self.m, dtype=np.int64)
        for t, g in enumerate(gens):
            X ^= Y[:, t] * np.int64(g)
        self.X = X
        self.a = np.array(a) % 4
        self.Q = np.triu(np.array(Q) % 2, 1)
        self.ph = (Y @ self.a + 2 * ((Y @ self.Q) * Y).sum(1)) % 4
        order = np.argsort(X)
        self.Xs, self.phs = X[order], self.ph[order]
        self.wt = np.array([bin(int(x)).count('1') for x in X])
        assert len(np.unique(X)) == len(X), 'dependent generators'


def fentry(p, q):
    _, ip, iq = np.intersect1d(p.Xs, q.Xs, assume_unique=True, return_indices=True)
    v = I4[(q.phs[iq] - p.phs[ip]) % 4].sum()
    return v * 2.0 ** (-(p.m + q.m) / 2)


def fgram(pcs):
    M = len(pcs)
    G = np.eye(M, dtype=complex)
    for i in range(M):
        for j in range(i + 1, M):
            G[i, j] = fentry(pcs[i], pcs[j])
            G[j, i] = np.conj(G[i, j])
    return G


def private_min(pcs):
    allx = np.concatenate([p.Xs for p in pcs])
    u, cnt = np.unique(allx, return_counts=True)
    single = set(u[cnt == 1].tolist())
    return min(np.mean([int(x) in single for x in p.Xs]) for p in pcs)


def fb(pcs, k):
    return np.array([I4[(-p.ph[p.wt == k]) % 4].sum() * 2.0 ** (-p.m / 2) for p in pcs])


def fcap(G, pcs, k, n):
    b = fb(pcs, k)
    c = float(np.real(np.conj(b) @ np.linalg.solve(G, b)))
    fid = float((np.abs(b) ** 2).sum())
    return c / (len(pcs) * rho(k, n)), (c / fid if fid > 0 else float('nan'))


def hulldim(gens):
    n = 62
    A = np.array([[(g >> t) & 1 for t in range(n)] for g in gens], dtype=np.int64)
    return f2rank(A)


def seq_lfsr(m, p, taps, L):
    """v_0..v_{p-1} = e_0..e_{p-1}; v_{s+p} = sum_{t in taps} v_{s+t}: hull dim p (a loop)."""
    v = [1 << s for s in range(p)]
    while len(v) < L + m - 1:
        s = len(v) - p
        x = 0
        for t in taps:
            x ^= v[s + t]
        v.append(x)
    return v


def seq_longrange(rng, m, L, prob, qlo, qhi):
    """v_s = e_s + (with prob) e_{s-q}, q in [qlo,qhi]: non-interval, hull grows linearly."""
    v = []
    for s in range(L + m - 1):
        x = 1 << s
        if s >= qhi and rng.random() < prob:
            x ^= 1 << (s - int(rng.integers(qlo, qhi + 1)))
        v.append(x)
    return v


def build(rng, v, m, L, phase):
    pcs = []
    for i in range(L):
        gens = v[i:i + m]
        if phase == 'const':
            a, Q = np.zeros(m, int), np.zeros((m, m), int)
        elif phase == 'rand':
            a, Q = rng.integers(0, 4, m), rng.integers(0, 2, (m, m))
        elif phase == 'ex12_11':
            a, Q = np.zeros(m, int), np.zeros((m, m), int)
            a[0], a[1], Q[0, 1] = 2, 2, 1
        pcs.append(FPiece(gens, a, Q, None))
    return pcs


def anneal(rng, pcs, iters, T0=0.02):
    G = fgram(pcs)
    cur = lmin(G)
    best, bestp = cur, list(pcs)
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-6
        i = int(rng.integers(0, len(pcs)))
        p = pcs[i]
        a, Q = p.a.copy(), p.Q.copy()
        if rng.random() < 0.5:
            s, t = sorted(rng.choice(p.m, 2, replace=False))
            Q[s, t] ^= 1
        else:
            s = rng.integers(0, p.m)
            a[s] = (a[s] + rng.integers(1, 4)) % 4
        gens = p._gens
        newp = FPiece(gens, a, Q, None)
        newp._gens = gens
        Gn = G.copy()
        for j in range(len(pcs)):
            if j != i:
                Gn[i, j] = fentry(newp, pcs[j])
                Gn[j, i] = np.conj(Gn[i, j])
        new = lmin(Gn)
        if new <= cur or rng.random() < math.exp(-(new - cur) / T):
            cur, G = new, Gn
            pcs[i] = newp
            if cur < best:
                best, bestp = cur, list(pcs)
    return best, bestp


if __name__ == '__main__':
    mode = sys.argv[1]
    rng = np.random.default_rng(int(sys.argv[2]))
    m = int(sys.argv[3])
    Ls = [int(x) for x in sys.argv[4].split(',')]
    phases = sys.argv[5].split(',')
    iters = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    for L in Ls:
        for ph in phases:
            t0 = time.time()
            if mode.startswith('lfsr'):
                p = int(mode[4:])
                taps = [0, 1] if p != m + 1 else [0, 1]
                v = seq_lfsr(m, p, taps, L)
            elif mode == 'long':
                v = seq_longrange(rng, m, L, 0.5, m + 1, 2 * m)
            elif mode == 'longnear':
                v = seq_longrange(rng, m, L, 0.5, 2, m - 1)
            try:
                pcs = build(rng, v, m, L, ph)
            except AssertionError:
                print(mode, 'L', L, 'dependent generators; skip')
                continue
            for i, pc in enumerate(pcs):
                pc._gens = v[i:i + m]
            nX = len(np.unique(np.concatenate([pc.Xs for pc in pcs])))
            ndist = len({tuple(pc.Xs.tolist()) for pc in pcs})
            if iters and ph != 'const':
                best, pcs = anneal(rng, pcs, iters)
            G = fgram(pcs)
            n = 62
            R3, A3 = fcap(G, pcs, 3, n)
            print(f'{mode:8s} m={m} L={L:4d} phase={ph:8s} adv={iters} | distinct flats {ndist} hull {hulldim(v)} '
                  f'priv_min {private_min(pcs):.3f} | lmin {lmin(G):.5f} | k=3 A {A3:.4f}', f'({time.time()-t0:.1f}s)', flush=True)

"""Route 27: D=2 (and D=3) product-window lattices (route 29 §5.2(iii)) and a
generic piece-level annealer. Uses c1_gram.Piece (coordinate subcubes, Z4 phases)."""
import numpy as np, sys, math, time, itertools
from c1_gram import Piece, gram, update_row, lmin, bvec, capR, relrank


def ex12(m, sg, mu):
    a = np.zeros(m, int)
    Q = np.zeros((m, m), int)
    a[0], a[1], Q[0, 1] = 2 * sg, 2 * mu, 1
    return a, Q


def lattice(rng, Ls, m, fam):
    """D = len(Ls) directions; window (i_1..i_D) = union of [i_d, i_d+m) in block d."""
    D = len(Ls)
    offs = np.cumsum([0] + [L + m - 1 for L in Ls])
    n = int(offs[-1])
    pcs = []
    for idx in itertools.product(*[range(L) for L in Ls]):
        S = np.concatenate([offs[d] + idx[d] + np.arange(m) for d in range(D)])
        a = np.zeros(D * m, int)
        Q = np.zeros((D * m, D * m), int)
        if fam.startswith('prodex12'):
            sg, mu = int(fam[9]), int(fam[10])
            for d in range(D):
                a1, Q1 = ex12(m, sg, mu)
                a[d * m:(d + 1) * m] = a1
                Q[d * m:(d + 1) * m, d * m:(d + 1) * m] = Q1
        elif fam == 'stall':     # beta = 0 plus eps [u.y], u random on the window
            u = (rng.random(D * m) < 0.5).astype(int)
            if not u.any():
                u[0] = 1
            e = int(rng.choice([-1, 1]))
            a = (e * u) % 4
            Q = np.triu(np.outer(u, u), 1) % 2
        elif fam == 'rand':
            a = rng.integers(0, 4, D * m)
            Q = np.triu(rng.integers(0, 2, (D * m, D * m)), 1)
        elif fam == 'const':
            pass
        pcs.append(Piece(S, a, Q))
    return pcs, n


def anneal(rng, pcs, iters, T0=0.02, obj='lmin', k=3, n=None):
    G = gram(pcs)

    def score(G):
        if obj == 'lmin':
            return lmin(G)
        return -capR(G, bvec(pcs, k), k, n)[1]
    cur = score(G)
    best, bestp = cur, [(p.a.copy(), p.Q.copy()) for p in pcs]
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-6
        i = int(rng.integers(0, len(pcs)))
        p = pcs[i]
        a, Q = p.a.copy(), p.Q.copy()
        mm = p.m
        if rng.random() < 0.5 and mm >= 2:
            s, t = sorted(rng.choice(mm, 2, replace=False))
            Q[s, t] ^= 1
        else:
            s = rng.integers(0, mm)
            a[s] = (a[s] + rng.integers(1, 4)) % 4
        old = pcs[i]
        pcs[i] = Piece(old.S, a, Q)
        Gn = G.copy()
        update_row(Gn, pcs, i)
        new = score(Gn)
        if new <= cur or rng.random() < math.exp(-(new - cur) / T):
            cur, G = new, Gn
            if cur < best:
                best, bestp = cur, [(q.a.copy(), q.Q.copy()) for q in pcs]
        else:
            pcs[i] = old
    out = [Piece(p.S, a, Q) for p, (a, Q) in zip(pcs, bestp)]
    return best, out


def report(tag, pcs, n, t0):
    G = gram(pcs)
    s = f'{tag} | M={len(pcs)} lmin {lmin(G):.5f} |'
    for k in (3, 5):
        c, R, A = capR(G, bvec(pcs, k), k, n)
        s += f' k={k}: R {R:.4f} A {A:.4f} |'
    print(s, f'({time.time()-t0:.1f}s)', flush=True)


if __name__ == '__main__':
    mode = sys.argv[1]
    rng = np.random.default_rng(int(sys.argv[2]))
    if mode == 'scan':
        fams = sys.argv[3].split(',')
        m = int(sys.argv[4])
        sizes = [tuple(int(v) for v in s.split('x')) for s in sys.argv[5].split(',')]
        for fam in fams:
            for Ls in sizes:
                t0 = time.time()
                pcs, n = lattice(rng, Ls, m, fam)
                report(f'lattice {fam:11s} m={m} size={"x".join(map(str, Ls))}', pcs, n, t0)
    if mode == 'adv':
        start = sys.argv[3]
        m = int(sys.argv[4])
        sizes = [tuple(int(v) for v in s.split('x')) for s in sys.argv[5].split(',')]
        iters = int(sys.argv[6])
        obj = sys.argv[7] if len(sys.argv) > 7 else 'lmin'
        for Ls in sizes:
            t0 = time.time()
            pcs, n = lattice(rng, Ls, m, start)
            best, pcs = anneal(rng, pcs, iters, obj=obj, n=n)
            report(f'adv({obj}) from {start:11s} m={m} size={"x".join(map(str, Ls))}', pcs, n, t0)

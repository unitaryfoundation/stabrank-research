"""Route 27: Gram matrices of sliding-window chains (C1) and hubs (C2).

Pieces are coordinate subcubes V_S (through 0) with a Z4 stabilizer phase
phi(y) = a.y + 2 sum_{s<t} Q_st y_s y_t (mod 4), tau = 2^{-|S|/2} i^phi 1[supp y in S].
<tau_p, tau_q> = 2^{-(m_p+m_q)/2} sum_{y subset S_p cap S_q} i^{phi_q(y)-phi_p(y)} (exact).
Target D^n_k: b_p = N^{1/2} <tau_p, D> = 2^{-m_p/2} sum_{|y|=k, y subset S_p} i^{-phi_p(y)} (N cancels in R).
"""
import numpy as np, sys, math, time
from math import comb

I4 = np.array([1, 1j, -1, -1j])
_Y = {}


def Ybits(z):
    if z not in _Y:
        idx = np.arange(1 << z, dtype=np.int64)
        _Y[z] = ((idx[:, None] >> np.arange(z)) & 1).astype(np.int64)
    return _Y[z]


def rho(k, n):
    return max(comb(s, k) ** 2 / 2.0 ** (s - 1) for s in range(k, n + 1))


class Piece:
    def __init__(self, S, a, Q):
        self.S = np.array(sorted(S), dtype=int)
        self.m = len(S)
        self.pos = {int(g): t for t, g in enumerate(self.S)}
        self.a = np.array(a, dtype=int) % 4
        self.Q = np.triu(np.array(Q, dtype=int) % 2, 1)

    def phase_on(self, coords, Y):
        idx = np.array([self.pos[int(g)] for g in coords], dtype=int)
        a = self.a[idx]
        Q = self.Q[np.ix_(idx, idx)]
        return (Y @ a + 2 * ((Y @ Q) * Y).sum(1)) % 4


def entry(p, q):
    ov = np.intersect1d(p.S, q.S)
    z = len(ov)
    if z == 0:
        v = 1.0
    else:
        Y = Ybits(z)
        v = I4[(q.phase_on(ov, Y) - p.phase_on(ov, Y)) % 4].sum()
    return v * 2.0 ** (-(p.m + q.m) / 2)


def gram(pieces):
    M = len(pieces)
    G = np.zeros((M, M), dtype=complex)
    for i in range(M):
        G[i, i] = 1.0
        for j in range(i + 1, M):
            G[i, j] = entry(pieces[i], pieces[j])
            G[j, i] = np.conj(G[i, j])
    return G


def update_row(G, pieces, i):
    for j in range(len(pieces)):
        if j != i:
            G[i, j] = entry(pieces[i], pieces[j])
            G[j, i] = np.conj(G[i, j])


_W = {}


def wk(m, k):
    if (m, k) not in _W:
        Y = Ybits(m)
        _W[(m, k)] = Y[Y.sum(1) == k]
    return _W[(m, k)]


def bvec(pieces, k):
    b = np.zeros(len(pieces), dtype=complex)
    for i, p in enumerate(pieces):
        Y = wk(p.m, k)
        if len(Y):
            ph = (Y @ p.a + 2 * ((Y @ p.Q) * Y).sum(1)) % 4
            b[i] = I4[(-ph) % 4].sum() * 2.0 ** (-p.m / 2)
    return b


def lmin(G):
    return float(np.linalg.eigvalsh(G)[0])


def capR(G, b, k, n):
    """returns cap*N, R = cap/(M F), A = cap / sum fid."""
    c = float(np.real(np.conj(b) @ np.linalg.solve(G, b)))
    fid = float((np.abs(b) ** 2).sum())
    return c, c / (len(b) * rho(k, n)), c / fid if fid > 0 else float('nan')


# ---------------------------------------------------------------- families
def lift(u, eps):
    """Z4 lift of eps*[u.y mod 2]: a += eps*u, Q ^= u u^T (upper)."""
    return (eps * u) % 4, np.triu(np.outer(u, u), 1) % 2


def rand_nonzero(rng, sz, dens=0.5):
    while True:
        u = (rng.random(sz) < dens).astype(int)
        if u.any():
            return u


def global_beta(rng, n, m, kind):
    a = np.zeros(n, int)
    Q = np.zeros((n, n), int)
    if kind == 'rand':
        a = rng.integers(0, 4, n)
        for s in range(n):
            for t in range(s + 1, min(n, s + m)):
                Q[s, t] = rng.integers(0, 2)
    return a, Q


def chain(rng, L, m, fam, beta='zero', P=1, thick=0, dens=0.5):
    """L windows W_i = {i..i+m-1}. fam in const, stall1, stall2star, grow1, grow1diag, rand.
    P phases per window (extra local perturbations kappa_a). thick = number of
    thickening coordinates (pieces on W + {t}, phase independent of y_t)."""
    n = L + m - 1
    ga, gQ = global_beta(rng, n, m, beta)
    # accumulated drift for grow families (global arrays)
    acc_a = np.zeros(n, int)
    acc_Q = np.zeros((n, n), int)
    v = rand_nonzero(rng, n, 0.5)
    params = []
    wins = []
    for i in range(L):
        W = np.arange(i, i + m)
        a = ga[W].copy()
        Q = gQ[np.ix_(W, W)].copy()
        if fam == 'stall1':
            u = rand_nonzero(rng, m, dens)
            eps = 1 if rng.random() < 0.5 else -1
            da, dQ = lift(u, eps)
            a += da
            Q ^= dQ
            params.append((u, eps))
        elif fam == 'stall2star':
            w = rand_nonzero(rng, m, dens)
            vv = v[W]
            B = np.outer(vv, w) + np.outer(w, vv)
            Q ^= np.triu(B, 1) % 2
            # diagonal of 2(v.y)(w.y): 2 v_s w_s y_s
            a += 2 * vv * w
        elif fam in ('grow1', 'grow1diag'):
            a += acc_a[W]
            Q ^= acc_Q[np.ix_(W, W)]
            # step t=i: u supported on W_i cap W_{i+1} = {i+1..i+m-1}
            if fam == 'grow1':
                u = np.zeros(n, int)
                u[i + 1:i + m] = rand_nonzero(rng, m - 1, dens)
            else:
                u = np.zeros(n, int)
                u[i + 1 + rng.integers(0, m - 1)] = 1
            eps = 1 if rng.random() < 0.5 else -1
            acc_a = (acc_a + eps * u) % 4
            acc_Q ^= np.triu(np.outer(u, u), 1) % 2
        elif fam.startswith('ex12'):   # route 28 Ex 1.2, fam = ex12_<sigma><mu>
            sg, mu = int(fam[5]), int(fam[6])
            a = np.zeros(m, int)
            Q = np.zeros((m, m), int)
            a[0], a[1], Q[0, 1] = 2 * sg, 2 * mu, 1
        elif fam == 'ex13':            # route 28 Ex 1.3: i^{y_1+..+y_h}
            a = np.zeros(m, int)
            a[:m // 2] = 1
            Q = np.zeros((m, m), int)
        elif fam == 'rand':
            a = rng.integers(0, 4, m)
            Q = rng.integers(0, 2, (m, m))
        elif fam == 'const':
            pass
        wins.append((W, a % 4, np.triu(Q % 2, 1)))
    pieces = []
    tcoords = list(range(n, n + thick))
    for (W, a, Q) in wins:
        for pa in range(P):
            aa, QQ = a.copy(), Q.copy()
            if pa == 1:     # mod-4 pair partner: (-1)^{e_2(y)}
                QQ ^= np.triu(np.ones((m, m), int), 1)
            elif pa == 2:   # i^{|y|}
                aa = aa + 1
            elif pa == 3:
                aa = aa + 1
                QQ ^= np.triu(np.ones((m, m), int), 1)
            if thick == 0:
                pieces.append(Piece(W, aa, QQ))
            else:
                for t in tcoords:
                    S = list(W) + [t]
                    a2 = np.concatenate([aa, [0]])
                    Q2 = np.zeros((m + 1, m + 1), int)
                    Q2[:m, :m] = QQ
                    pieces.append(Piece(S, a2, Q2))
    return pieces, n + thick


def corner_bound(pieces, L, m, P):
    """min over windows of lambda_min of the window's P pieces restricted to the corner
    y_first = y_last = 1 (unthickened chains only; pieces ordered window-major)."""
    Y = Ybits(m)
    mask = (Y[:, 0] == 1) & (Y[:, m - 1] == 1)
    Yc = Y[mask]
    best = 9.0
    for i in range(L):
        V = []
        for p in pieces[i * P:(i + 1) * P]:
            ph = (Yc @ p.a + 2 * ((Yc @ p.Q) * Yc).sum(1)) % 4
            V.append(I4[ph] * 2.0 ** (-m / 2))
        V = np.array(V)
        best = min(best, lmin(np.conj(V) @ V.T))
    return best


def f2rank(A):
    A = A.copy() % 2
    r = 0
    rows, cols = A.shape
    for c in range(cols):
        piv = [i for i in range(r, rows) if A[i, c]]
        if not piv:
            continue
        A[[r, piv[0]]] = A[[piv[0], r]]
        for i in range(rows):
            if i != r and A[i, c]:
                A[i] ^= A[r]
        r += 1
    return r


def relrank(p, q):
    ov = np.intersect1d(p.S, q.S)
    if len(ov) == 0:
        return 0
    ip = np.array([p.pos[int(g)] for g in ov])
    iq = np.array([q.pos[int(g)] for g in ov])
    B = (q.Q[np.ix_(iq, iq)] + p.Q[np.ix_(ip, ip)]) % 2
    B = (B + B.T) % 2
    B[np.diag_indices(len(ov))] = (q.a[iq] - p.a[ip]) % 2
    return f2rank(B)


def rank_profile(pcs, dmax=5):
    """for single-phase chains: (min,max) relative rank at distance d."""
    out = []
    for d in range(1, dmax + 1):
        rs = [relrank(pcs[i], pcs[i + d]) for i in range(len(pcs) - d)]
        out.append(f'{min(rs)}-{max(rs)}')
    return ' '.join(out)


def dense_vec(p, n):
    v = np.zeros(1 << n, dtype=complex)
    Y = Ybits(p.m)
    ph = (Y @ p.a + 2 * ((Y @ p.Q) * Y).sum(1)) % 4
    x = (Y * (1 << p.S)).sum(1)
    v[x] = I4[ph] * 2.0 ** (-p.m / 2)
    return v


def build_stall1(W_list, m, U, E):
    pcs = []
    for W, u, e in zip(W_list, U, E):
        a, Q = lift(u, e)
        pcs.append(Piece(W, a, Q))
    return pcs


def build_grow1(L, m, U, E):
    n = L + m - 1
    acc_a = np.zeros(n, int)
    acc_Q = np.zeros((n, n), int)
    pcs = []
    for i in range(L):
        W = np.arange(i, i + m)
        pcs.append(Piece(W, acc_a[W], acc_Q[np.ix_(W, W)]))
        u = np.zeros(n, int)
        u[i + 1:i + m] = U[i]
        acc_a = (acc_a + E[i] * u) % 4
        acc_Q ^= np.triu(np.outer(u, u), 1) % 2
    return pcs


def build_star(L, m, v, Wv):
    pcs = []
    for i in range(L):
        W = np.arange(i, i + m)
        vv, w = v[W], Wv[i]
        B = np.outer(vv, w) + np.outer(w, vv)
        pcs.append(Piece(W, 2 * vv * w, np.triu(B, 1) % 2))
    return pcs


def adversary(rng, fam, L, m, iters, obj, T0=0.02):
    """minimise lmin (obj='lmin') or maximise R_3 (obj='R3') / R_5 over the family."""
    n = L + m - 1
    Ws = [np.arange(i, i + m) for i in range(L)]

    def score(G, pcs):
        if obj == 'lmin':
            return lmin(G)
        if obj == 'ray1':   # Rayleigh quotient at u = all ones: pushes every entry negative
            return float(np.real(G.sum())) / len(G)
        if obj == 'rayalt':  # at u_i = (-1)^i
            u = (-1.0) ** np.arange(len(G))
            return float(np.real(u @ G @ u)) / len(G)
        k = 3 if obj == 'R3' else 5
        return -capR(G, bvec(pcs, k), k, n)[1]

    if fam in ('free', 'free0', 'free11'):
        if fam == 'free11':
            state = []
            for _ in range(L):
                a = np.zeros(m, int)
                Q = np.zeros((m, m), int)
                a[0], a[1], Q[0, 1] = 2, 2, 1
                state.append((a, Q))
            fam = 'free'
        elif fam == 'free0':
            state = [(np.zeros(m, int), np.zeros((m, m), int)) for _ in range(L)]
            fam = 'free'
        else:
            state = [(rng.integers(0, 4, m), rng.integers(0, 2, (m, m))) for _ in range(L)]
        build = lambda st: [Piece(W, a, Q) for W, (a, Q) in zip(Ws, st)]
    elif fam == 'stall1':
        state = [(rand_nonzero(rng, m), int(rng.choice([-1, 1]))) for _ in range(L)]
        build = lambda st: build_stall1(Ws, m, [s[0] for s in st], [s[1] for s in st])
    elif fam == 'grow1':
        state = [(rand_nonzero(rng, m - 1), int(rng.choice([-1, 1]))) for _ in range(L)]
        build = lambda st: build_grow1(L, m, [s[0] for s in st], [s[1] for s in st])
    elif fam == 'star':
        state = [(rand_nonzero(rng, m), 0) for _ in range(L)] + [(rand_nonzero(rng, n), 0)]
        build = lambda st: build_star(L, m, st[-1][0], [s[0] for s in st[:-1]])
    pcs = build(state)
    G = gram(pcs)
    cur = score(G, pcs)
    best = cur
    best_state = [(x.copy() if hasattr(x, 'copy') else x, y.copy() if hasattr(y, 'copy') else y) for x, y in state]
    local = fam in ('free', 'stall1')
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-6
        i = int(rng.integers(0, len(state)))
        old = state[i]
        x, y = old
        x = x.copy()
        if fam == 'free':
            y = y.copy()
            if rng.random() < 0.5:
                s, t = sorted(rng.choice(m, 2, replace=False))
                y[s, t] ^= 1
            else:
                s = rng.integers(0, m)
                x[s] = (x[s] + rng.integers(1, 4)) % 4
        else:
            if rng.random() < 0.8 or fam == 'star':
                s = rng.integers(0, len(x))
                x[s] ^= 1
                if not x.any():
                    continue
            else:
                y = -y
        state[i] = (x, y)
        if local:
            pcs[i] = Piece(Ws[i], x, y) if fam == 'free' else build_stall1([Ws[i]], m, [x], [y])[0]
            Gn = G.copy()
            update_row(Gn, pcs, i)
        else:
            pcs = build(state)
            Gn = gram(pcs)
        new = score(Gn, pcs)
        if new <= cur or rng.random() < math.exp(-(new - cur) / T):
            cur, G = new, Gn
            if cur < best:
                best = cur
                best_state = [(a.copy(), b.copy() if hasattr(b, 'copy') else b) for a, b in state]
        else:
            state[i] = old
            if local:
                pcs[i] = Piece(Ws[i], *old) if fam == 'free' else build_stall1([Ws[i]], m, [old[0]], [old[1]])[0]
            else:
                pcs = build(state)
    pcs = build(best_state)
    return best, pcs, n


if __name__ == '__main__':
    mode = sys.argv[1]
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rng = np.random.default_rng(seed)
    if mode == 'check':
        for fam in ('stall1', 'grow1', 'stall2star', 'rand'):
            pcs, n = chain(rng, 5, 4, fam, P=2, thick=0)
            G = gram(pcs)
            V = np.array([dense_vec(p, n) for p in pcs])
            G2 = np.conj(V) @ V.T
            D = np.zeros(1 << n)
            wt = np.array([bin(x).count('1') for x in range(1 << n)])
            D[wt == 3] = 1.0
            b = bvec(pcs, 3)
            b2 = np.conj(V) @ D
            print(fam, 'gram err', np.abs(G - G2).max(), 'b err', np.abs(b - b2).max())
    if mode == 'adv':
        fam, obj = sys.argv[3], sys.argv[4]
        ms = [int(x) for x in sys.argv[5].split(',')]
        Ls = [int(x) for x in sys.argv[6].split(',')]
        iters = int(sys.argv[7])
        for m in ms:
            for L in Ls:
                t0 = time.time()
                best, pcs, n = adversary(rng, fam, L, m, iters, obj)
                G = gram(pcs)
                out = f'adv {fam:6s} obj={obj} m={m:2d} L={L:4d} | lmin {lmin(G):.5f} |'
                for k in (3, 5):
                    c, R, A = capR(G, bvec(pcs, k), k, n)
                    out += f' k={k}: R {R:.4f} A {A:.4f} |'
                print(out, f'({time.time()-t0:.1f}s)', flush=True)
    if mode == 'scan':
        fams = sys.argv[3].split(',')
        ms = [int(x) for x in sys.argv[4].split(',')]
        Ls = [int(x) for x in sys.argv[5].split(',')]
        P = int(sys.argv[6]) if len(sys.argv) > 6 else 1
        beta = sys.argv[7] if len(sys.argv) > 7 else 'zero'
        thick = int(sys.argv[8]) if len(sys.argv) > 8 else 0
        print('fam m L P beta | lmin | k=3: R A | k=5: R A')
        for fam in fams:
            for m in ms:
                for L in Ls:
                    t0 = time.time()
                    pcs, n = chain(rng, L, m, fam, beta=beta, P=P, thick=thick)
                    if P > 1 and thick == 0:
                        print(f'   corner bound {corner_bound(pcs, L, m, P):.5f}', end='')
                    G = gram(pcs)
                    lm = lmin(G)
                    out = f'{fam:10s} {m:2d} {L:4d} {P} {beta} | {lm:.5f} |'
                    for k in (3, 5):
                        b = bvec(pcs, k)
                        c, R, A = capR(G, b, k, n)
                        out += f' {R:.4f} {A:.4f} |'
                    if P == 1:
                        out += ' rk(d=1..5) ' + rank_profile(pcs)
                    print(out, f'({time.time()-t0:.1f}s)', flush=True)

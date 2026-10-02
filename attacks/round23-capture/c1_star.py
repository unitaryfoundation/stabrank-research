"""Route 27, requests of route 33.
(a) dependent-triple star: hub A = F_2^m (coords 0..m-1); for b < q and each functional
    f in {x_{2b}, x_{2b+1}, x_{2b}+x_{2b+1}} a neighbour H_f + span(e_t) with H_f = ker f in A and a
    fresh outside coordinate t.  p = 3q neighbours.  Random Z4 phases on every piece.
    Reports lambda_min, lambda_min*(p+4), and point capture max_{x in A} ||P_V delta_x||^2.
(b) route 04 Conj 3.2: N phase states on the full d-cube; maximise the point capture at 0,
    cap = 2^{-d} 1^T G^{-1} 1, and compare with N^2 2^{-d}."""
import numpy as np, sys, math, time
from c1_flats import FPiece, fentry, fgram
from c1_gram import Piece, gram, update_row, lmin, I4, Ybits


def kernel_basis(m, f):
    """basis (as ints) of {x in F_2^m : f.x = 0}, f an int mask."""
    piv = f.bit_length() - 1
    B = []
    for s in range(m):
        if s == piv:
            continue
        v = 1 << s
        if (f >> s) & 1:
            v ^= 1 << piv
        B.append(v)
    return B


PH = 'rand'


def ph(rng, m):
    if PH == 'const':
        return np.zeros(m, int), np.zeros((m, m), int)
    if PH == 'real':      # real (+-1) phases only
        return 2 * rng.integers(0, 2, m), rng.integers(0, 2, (m, m))
    return rng.integers(0, 4, m), rng.integers(0, 2, (m, m))


def star(rng, m, q):
    pcs = []
    hub = [1 << s for s in range(m)]
    pcs.append(FPiece(hub, *ph(rng, m), None))
    t = m
    for b in range(q):
        for f in (1 << (2 * b), 1 << (2 * b + 1), (1 << (2 * b)) | (1 << (2 * b + 1))):
            gens = kernel_basis(m, f) + [1 << t]
            t += 1
            pcs.append(FPiece(gens, *ph(rng, m), None))
    return pcs


def point_capture_hub(pcs, m):
    G = fgram(pcs)
    Gi = np.linalg.inv(G)
    X = np.arange(1 << m, dtype=np.int64)          # hub points
    B = np.zeros((len(X), len(pcs)), dtype=complex)
    cnt = np.zeros(len(X))
    for j, p in enumerate(pcs):
        pos = np.searchsorted(p.Xs, X)
        pos = np.minimum(pos, len(p.Xs) - 1)
        hit = p.Xs[pos] == X
        B[hit, j] = np.conj(I4[p.phs[pos[hit]]]) * 2.0 ** (-p.m / 2)
        cnt += hit
    # cap(x) = b^* G^{-1} b with b_j = <tau_j, delta_x> = conj(tau_j(x))
    cap = np.real(np.sum((np.conj(B) @ Gi) * B, axis=1))
    return float(np.linalg.eigvalsh(G)[0]), cap, cnt


def conj32(rng, d, N, iters, T0=0.1, init='rand'):
    S = list(range(d))
    pcs = [Piece(S, rng.integers(0, 4, d), rng.integers(0, 2, (d, d))) for _ in range(N)]
    G = gram(pcs)
    one = np.ones(N)

    def capf(G):
        # b = V^* delta_0 lies in range(G), so the pseudo-inverse gives the exact projection
        c = float(np.real(one @ np.linalg.pinv(G, rcond=1e-10, hermitian=True) @ one)) * 2.0 ** (-d)
        return c
    if init == 'zero':
        for i in range(N):
            pcs[i] = Piece(S, np.zeros(d, int), np.zeros((d, d), int))
        G = gram(pcs)
    cur = capf(G)
    best = cur
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-9
        i = int(rng.integers(0, N))
        old = pcs[i]
        a, Q = old.a.copy(), old.Q.copy()
        if rng.random() < 0.5:
            s, t = sorted(rng.choice(d, 2, replace=False))
            Q[s, t] ^= 1
        else:
            s = rng.integers(0, d)
            a[s] = (a[s] + rng.integers(1, 4)) % 4
        pcs[i] = Piece(S, a, Q)
        Gn = G.copy()
        update_row(Gn, pcs, i)
        new = capf(Gn)
        # maximise log capture (Metropolis on log cap)
        if new >= cur or rng.random() < math.exp((math.log(new) - math.log(cur)) / T):
            cur, G = new, Gn
            best = max(best, cur)
        else:
            pcs[i] = old
    return best, lmin(G)


if __name__ == '__main__':
    mode = sys.argv[1]
    rng = np.random.default_rng(int(sys.argv[2]))
    if mode == 'star':
        trials = int(sys.argv[3])
        PH = sys.argv[4] if len(sys.argv) > 4 else 'rand'
        print('phases:', PH)
        for m in (8, 10):
            for q in (1, 2, 3, 4):
                p = 3 * q
                lms, caps, ratios = [], [], []
                t0 = time.time()
                for _ in range(trials):
                    pcs = star(rng, m, q)
                    lm, cap, cnt = point_capture_hub(pcs, m)
                    lms.append(lm)
                    caps.append(cap.max() * 2 ** m)
                    ratios.append((cap * 2 ** m / cnt).max())
                print(f'star m={m} q={q} p={p:2d} | lmin min {min(lms):.4f} mean {np.mean(lms):.4f} | '
                      f'min*(p+4) {min(lms)*(p+4):.3f} | max point cap *2^m {max(caps):.3f} '
                      f'| max cap/(#pieces at x * 2^-m) {max(ratios):.3f} ({time.time()-t0:.1f}s)', flush=True)
    if mode == 'c32':
        iters = int(sys.argv[3])
        for d in [int(x) for x in sys.argv[4].split(',')]:
            for N in [int(x) for x in sys.argv[5].split(',')]:
                t0 = time.time()
                best, lm = conj32(rng, d, N, iters, init=(sys.argv[6] if len(sys.argv) > 6 else 'rand'))
                print(f'conj3.2 d={d} N={N:3d} | max point cap {best:.5f} | cap/(N 2^-d) {best*2**d/N:.3f} '
                      f'| cap/(N^2 2^-d) {best*2**d/N**2:.3f} | lmin at end {lm:.2e} ({time.time()-t0:.1f}s)', flush=True)

"""Route 27, route 43 Q 2.5: Gram lambda_min of stabilizer states supported on affine HYPERPLANES
{x : a.x = b} of F_2^n, with Clifford phases i^{l(x)} (-1)^{q(x)} (restricted to the hyperplane),
minimised over the phases by annealing.  Dense vectors, n <= 12."""
import numpy as np, sys, math, time

I4 = np.array([1, 1j, -1, -1j])


def setup(n):
    idx = np.arange(1 << n, dtype=np.int64)
    return ((idx[:, None] >> np.arange(n)) & 1).astype(np.int64)


def vec(Y, n, a, b, L, Q):
    mask = ((Y @ a) % 2) == b
    ph = (Y @ L + 2 * ((Y @ np.triu(Q, 1)) * Y).sum(1)) % 4
    return np.where(mask, I4[ph], 0) * 2.0 ** (-(n - 1) / 2)


def family(rng, n, kind, M):
    H = []
    if kind == 'coord':        # x_i = 0 and x_i = 1
        for i in range(n):
            for b in (0, 1):
                a = np.zeros(n, int); a[i] = 1
                H.append((a, b))
    elif kind == 'prefix':     # e_1 + ... + e_j, offsets 0/1
        for j in range(1, n + 1):
            for b in (0, 1):
                a = np.zeros(n, int); a[:j] = 1
                H.append((a, b))
    elif kind == 'rand':
        seen = set()
        while len(H) < M:
            a = rng.integers(0, 2, n)
            if not a.any():
                continue
            b = int(rng.integers(0, 2))
            key = (tuple(a), b)
            if key in seen:
                continue
            seen.add(key)
            H.append((a, b))
    elif kind == 'rand2':      # random hyperplanes, each carrying 2 phases (duplicated supports)
        seen = set()
        while len(H) < M:
            a = rng.integers(0, 2, n)
            if not a.any():
                continue
            b = int(rng.integers(0, 2))
            key = (tuple(a), b)
            if key in seen:
                continue
            seen.add(key)
            H.append((a, b)); H.append((a, b))
        H = H[:M]
    return H


def run(rng, n, kind, M, iters, T0=0.02):
    Y = setup(n)
    H = family(rng, n, kind, M)
    M = len(H)
    ph = [(rng.integers(0, 4, n), rng.integers(0, 2, (n, n))) for _ in range(M)]
    V = np.array([vec(Y, n, a, b, L, Q) for (a, b), (L, Q) in zip(H, ph)])
    G = np.conj(V) @ V.T
    cur = float(np.linalg.eigvalsh(G)[0])
    start = cur
    best = cur
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-9
        i = int(rng.integers(0, M))
        L, Q = ph[i][0].copy(), ph[i][1].copy()
        if rng.random() < 0.5:
            s, t = sorted(rng.choice(n, 2, replace=False))
            Q[s, t] ^= 1
        else:
            s = rng.integers(0, n)
            L[s] = (L[s] + rng.integers(1, 4)) % 4
        v = vec(Y, n, H[i][0], H[i][1], L, Q)
        row = np.conj(V) @ v
        Gn = G.copy()
        Gn[:, i] = row
        Gn[i, :] = np.conj(row)
        Gn[i, i] = 1.0
        new = float(np.linalg.eigvalsh(Gn)[0])
        # anneal on log lambda_min
        if new <= cur or rng.random() < math.exp(-(math.log(max(new, 1e-300)) - math.log(max(cur, 1e-300))) / T):
            cur, G = new, Gn
            V[i] = v
            ph[i] = (L, Q)
            best = min(best, cur)
    return start, best, M


if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]))
    iters = int(sys.argv[2])
    kind = sys.argv[3]
    for n in [int(x) for x in sys.argv[4].split(',')]:
        Ms = {'n': n, '2n': 2 * n, 'n2/2': n * n // 2, 'n2': n * n}
        for lab in sys.argv[5].split(','):
            M = Ms[lab]
            t0 = time.time()
            st, best, MM = run(rng, n, kind, M, iters)
            print(f'hyper {kind:6s} n={n:2d} M={MM:3d} ({lab}) | random-phase lmin {st:.3e} | annealed min lmin {best:.3e} '
                  f'| log2 {math.log2(max(best,1e-300)):.2f} ({time.time()-t0:.1f}s)', flush=True)

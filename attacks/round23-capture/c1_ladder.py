"""Route 27: nested ladders (route 30 PCC test, referee 32 sanity check).
Pieces tau_j = 2^{-(m-j)/2} i^{phi_j} 1[supp y subset [j,m)], j = 0..L-1 (dims m..m-L+1).
phi_{j+1} = phi_j|_{S_{j+1}} + step_j, step = eps [u.y] (rank-1 Z4) or 2 (u.y)(v.y) (rank 2),
u, v supported on S_{j+1}.  Dense vectors on F_2^m (m <= 18)."""
import numpy as np, sys, math, time

I4 = np.array([1, 1j, -1, -1j])


def setup(m):
    idx = np.arange(1 << m, dtype=np.int64)
    Y = ((idx[:, None] >> np.arange(m)) & 1).astype(np.int64)
    return Y


def vectors(Y, m, L, steps, kind):
    """steps[j] = (u, v_or_eps) as int arrays / ints over m coords (u zero outside S_{j+1})."""
    a = np.zeros(m, int)
    Q = np.zeros((m, m), int)
    V = []
    for j in range(L):
        supp = np.all(Y[:, :j] == 0, axis=1)
        ph = (Y @ a + 2 * ((Y @ np.triu(Q, 1)) * Y).sum(1)) % 4
        v = np.where(supp, I4[ph], 0) * 2.0 ** (-(m - j) / 2)
        V.append(v)
        if j < L - 1:
            u, w = steps[j]
            if kind == 'r1':
                a = (a + w * u) % 4
                Q ^= np.outer(u, u) % 2
            elif kind == 'r2':
                B = (np.outer(u, w) + np.outer(w, u)) % 2
                Q ^= B
                a = (a + 2 * u * w) % 4
            elif kind == 'eq':
                pass
    return np.array(V)


def rand_steps(rng, m, L, kind):
    st = []
    for j in range(L - 1):
        u = np.zeros(m, int)
        u[j + 1:] = (rng.random(m - j - 1) < 0.5)
        if not u.any():
            u[m - 1] = 1
        if kind == 'r1':
            st.append((u, int(rng.choice([-1, 1]))))
        else:
            w = np.zeros(m, int)
            w[j + 1:] = (rng.random(m - j - 1) < 0.5)
            st.append((u, w))
    return st


def lmins(V, m, T):
    G = np.conj(V) @ V.T
    lm = float(np.linalg.eigvalsh(G)[0])
    # peeled: low pieces = dim <= T, i.e. j >= m - T; U = V_{[m-T, m)}; restrict high pieces to U^c
    Y_low = None
    L = len(V)
    hi = [j for j in range(L) if m - j > T]
    if not hi or len(hi) == L:
        return lm, float('nan')
    idx = np.arange(1 << m)
    inU = (idx & ((1 << (m - T)) - 1)) == 0
    W = V[hi][:, ~inU]
    Gp = np.conj(W) @ W.T
    # normalise restricted pieces (lambda_min of the correlation matrix and of the raw restricted Gram)
    return lm, float(np.linalg.eigvalsh(Gp)[0])


if __name__ == '__main__':
    mode = sys.argv[1]
    rng = np.random.default_rng(int(sys.argv[2]))
    kind = sys.argv[3]
    ms = [int(x) for x in sys.argv[4].split(',')]
    T = int(sys.argv[5])
    iters = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    obj = sys.argv[7] if len(sys.argv) > 7 else 'full'
    Lsel = [int(x) for x in sys.argv[8].split(',')] if len(sys.argv) > 8 else None
    for m in ms:
        Y = setup(m)
        for L in (Lsel or range(2, m + 1, 1 if m <= 10 else 2)):
            t0 = time.time()
            st = rand_steps(rng, m, L, kind if kind != 'eq' else 'r1')
            V = vectors(Y, m, L, st, kind)
            cur = lmins(V, m, T)[0 if obj == 'full' else 1]
            if obj != 'full' and math.isnan(cur):
                cur = lmins(V, m, T)[0]
            best, bst = cur, st
            for it in range(iters):
                if kind == 'eq' or L < 3:
                    break
                j = int(rng.integers(0, L - 1))
                u, w = st[j]
                u, w = u.copy(), (w.copy() if kind == 'r2' else w)
                if kind == 'r1' and rng.random() < 0.3:
                    w = -w
                else:
                    s = int(rng.integers(j + 1, m))
                    if kind == 'r2' and rng.random() < 0.5:
                        w[s] ^= 1
                    else:
                        u[s] ^= 1
                if not u.any():
                    continue
                st2 = list(st)
                st2[j] = (u, w)
                V2 = vectors(Y, m, L, st2, kind)
                r = lmins(V2, m, T)
                new = r[0] if obj == 'full' or math.isnan(r[1]) else r[1]
                Tm = 0.01 * (1 - it / iters) + 1e-9
                if new <= cur or rng.random() < math.exp(-(new - cur) / Tm):
                    st, cur = st2, new
                    if cur < best:
                        best, bst = cur, st2
            V = vectors(Y, m, L, bst, kind)
            lm, lp = lmins(V, m, T)
            print(f'ladder {kind} m={m} L={L:2d} T={T} adv={iters}({obj}) | lmin {lm:.3e} | peeled lmin {lp:.3e}',
                  f'({time.time()-t0:.1f}s)', flush=True)

"""Route 27 (C2): distinct-phase hubs. Hub(s) A_h = V_{Z cup H_h}, neighbours B_j = V_{Z cup T_j},
Z = [0, m-c) the common flat (codim c in every piece), |H_h| = |T_j| = c, T_j drawn from a pool of
P disjoint c-sets (P = 1: all neighbours on one flat; P = K: pairwise meeting only in Z).
Neighbour phase on Z = hub phase + relative form of rank r < 2c; arbitrary on T_j."""
import numpy as np, sys, math, time
from c1_gram import Piece, gram, update_row, lmin, bvec, capR, relrank


def rel_form(rng, z, r):
    """random Z4 form on z coords of F2-rank exactly r (r <= z)."""
    while True:
        a = rng.integers(0, 4, z)
        Q = np.triu(rng.integers(0, 2, (z, z)), 1)
        # restrict support to r random coords to keep rank <= r, then check
        S = rng.choice(z, min(z, r), replace=False)
        mask = np.zeros(z, int)
        mask[S] = 1
        a = a * mask
        Q = Q * np.outer(mask, mask)
        B = (Q + Q.T) % 2
        B[np.diag_indices(z)] = a % 2
        from c1_gram import f2rank
        if f2rank(B) == r:
            return a, Q


def build(rng, m, c, K, P, H, r, hubphase='zero'):
    z = m - c
    n = z + c * (P + H)
    pcs = []
    base_a = np.zeros(z, int) if hubphase == 'zero' else rng.integers(0, 4, z)
    base_Q = np.zeros((z, z), int) if hubphase == 'zero' else np.triu(rng.integers(0, 2, (z, z)), 1)
    for h in range(H):
        S = list(range(z)) + list(range(z + c * (P + h), z + c * (P + h + 1)))
        a = np.concatenate([base_a, rng.integers(0, 4, c)])
        Q = np.zeros((m, m), int)
        Q[:z, :z] = base_Q
        Q[:, z:] = rng.integers(0, 2, (m, c))
        pcs.append(Piece(S, a, Q))
    for j in range(K):
        p = j % P
        S = list(range(z)) + list(range(z + c * p, z + c * (p + 1)))
        da, dQ = rel_form(rng, z, r)
        a = np.concatenate([(base_a + da) % 4, rng.integers(0, 4, c)])
        Q = np.zeros((m, m), int)
        Q[:z, :z] = base_Q ^ dQ
        Q[:, z:] = rng.integers(0, 2, (m, c))
        pcs.append(Piece(S, a, Q))
    return pcs, n


if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]))
    m = int(sys.argv[2])
    trials = int(sys.argv[3])
    print('m c K P H r | lmin (min over trials) | k=3 R, A at the worst | max A_3 over trials')
    for c in (2, 3, 4):
        K = 2 ** c
        for P in (1, 2, K):
            for H in (1, 2):
                for r in sorted({0, 1, 2, c, 2 * c - 1}):
                    if r > m - c:
                        continue
                    worst, wR, wA, maxA = 9, 0, 0, 0
                    for t in range(trials):
                        pcs, n = build(rng, m, c, K, P, H, r)
                        G = gram(pcs)
                        lm = lmin(G)
                        _, R, A = capR(G, bvec(pcs, 3), 3, n)
                        maxA = max(maxA, A)
                        if lm < worst:
                            worst, wR, wA = lm, R, A
                    print(f'{m} {c} {K:2d} {P:2d} {H} {r} | {worst:.4f} | {wR:.4f} {wA:.4f} | {maxA:.4f}', flush=True)

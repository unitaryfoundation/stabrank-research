"""Lemma 1 in the paper's convention: Q = i^{u.z} X^u Z^z (Hermitian), X^u Z^z |x> =
(-1)^{z.x} |x+u>; restriction of (psi + eps Q psi)/2 to x_p = 0 has weight 1/2 on rows
i not in {p,q} and (1 + kappa_j)/2 at (q,j), kappa_j = eps i^{u.z} (-1)^{z_p + z_j};
type B: (1 + kappa)/2 at (q,q') with kappa = eps i^{u.z} (-1)^{z.(e_p + f_p')}."""
import sys, os, itertools
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "structured_rank"))
import sr
def pc(x): return bin(x).count("1")
def check(a, b):
    n = a + b; N = 1 << n; idx = np.arange(N)
    psi = sr.psi_uncompressed(a, b).astype(complex)
    B = np.array([[(x >> k) & 1 for k in range(n)] for x in range(N)])
    lay = {(i, j): (1 << i) | (1 << (a + j)) for i in range(a) for j in range(b)}
    def Qapply(v, u, z):
        # (X^u Z^z v)(y) = (-1)^{z.(y+u)} v(y+u); Q = i^{u.z} X^u Z^z
        ph = (1j) ** (pc(u & z) % 4)
        return ph * (1 - 2 * ((B @ B[z]) & 1))[idx ^ u] * v[idx ^ u]
    cnt = 0
    for p, q in itertools.combinations(range(a), 2):
        u = (1 << p) | (1 << q)
        for z in range(N):
            for eps in (1, -1):
                v = np.where(((idx >> p) & 1) == 0, (psi + eps * Qapply(psi, u, z)) / 2, 0)
                pred = np.zeros(N, dtype=complex)
                for (i, j), x in lay.items():
                    if i == p: continue
                    kap = eps * (1j) ** (pc(u & z) % 4) * (-1) ** (((z >> p) & 1) + ((z >> (a + j)) & 1))
                    pred[x] = 0.5 if i != q else (1 + kap) / 2
                assert np.max(np.abs(v - pred)) < 1e-12, (p, q, z, eps); cnt += 1
    for p, q in itertools.combinations(range(a), 2):
        for pp, qq in itertools.combinations(range(b), 2):
            u = (1 << p) | (1 << q) | (1 << (a + pp)) | (1 << (a + qq))
            for z in range(0, N, 5):
                for eps in (1, -1):
                    keep = (((idx >> p) & 1) == 0) & (((idx >> (a + pp)) & 1) == 0)
                    v = np.where(keep, (psi + eps * Qapply(psi, u, z)) / 2, 0)
                    pred = np.zeros(N, dtype=complex)
                    for (i, j), x in lay.items():
                        if i == p or j == pp: continue
                        pred[x] = 0.5
                    kap = eps * (1j) ** (pc(u & z) % 4) * (-1) ** pc(z & lay[(p, pp)])
                    pred[lay[(q, qq)]] = (1 + kap) / 2
                    assert np.max(np.abs(v - pred)) < 1e-12, ("B", p, q, pp, qq, z, eps); cnt += 1
    print(f"({a},{b}): paper-convention identities hold in {cnt} cases")
for a, b in [(3, 3), (3, 4), (4, 4), (4, 5), (5, 5)]: check(a, b)

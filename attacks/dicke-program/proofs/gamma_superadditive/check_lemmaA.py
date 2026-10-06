"""Direct identity check of Lemma A (no decomposition involved): for every Hermitian
Q = theta X^u Z^z with u = e_p + e_q on L (u_R = 0), both eigenvalue choices eta, and
every z, the restriction to x_p = 0 of (psi - eta theta Q psi)/2 is the layer vector
with weight 1/2 on rows i not in {p,q} and (1 - eta theta (-1)^{z_q + z_j})/2 at (q,j).
Covers theta = i (z_p + z_q odd), which does not occur in the lists.  Also checks the
type-B identity (u = e_p+e_q+f_p'+f_q', restrict x_p = x_p' = 0) and the (2,>=4) junk."""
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
    nA = nAi = nB = 0
    for p, q in itertools.combinations(range(a), 2):
        u = (1 << p) | (1 << q)
        for z in range(N):
            theta = 1.0 if pc(z & u) % 2 == 0 else 1j
            sign = 1 - 2 * ((B @ B[z]) & 1)
            Mpsi = sign * psi[idx ^ u]
            for eta in (1, -1):
                v = (psi - eta * theta * Mpsi) / 2
                v = np.where(((idx >> p) & 1) == 0, v, 0)
                pred = np.zeros(N, dtype=complex)
                for (i, j), x in lay.items():
                    if i == p: continue
                    pred[x] = 0.5 if i != q else (1 - eta * theta * (-1) ** (((z >> q) & 1) + ((z >> (a + j)) & 1))) / 2
                assert np.max(np.abs(v - pred)) < 1e-12, (p, q, z, eta)
                nA += 1; nAi += (theta == 1j)
    # type B
    for p, q in itertools.combinations(range(a), 2):
        for pp, qq in itertools.combinations(range(b), 2):
            u = (1 << p) | (1 << q) | (1 << (a + pp)) | (1 << (a + qq))
            for z in range(0, N, 7):
                theta = 1.0 if pc(z & u) % 2 == 0 else 1j
                sign = 1 - 2 * ((B @ B[z]) & 1)
                for eta in (1, -1):
                    v = (psi - eta * theta * sign * psi[idx ^ u]) / 2
                    keep = (((idx >> p) & 1) == 0) & (((idx >> (a + pp)) & 1) == 0)
                    v = np.where(keep, v, 0)
                    pred = np.zeros(N, dtype=complex)
                    for (i, j), x in lay.items():
                        if i == p or j == pp: continue
                        pred[x] = 0.5
                    y0 = lay[(q, qq)]
                    pred[y0] = (1 - eta * theta * (-1) ** pc(z & y0)) / 2
                    assert np.max(np.abs(v - pred)) < 1e-12, ("B", p, q, pp, qq, z, eta)
                    nB += 1
    print(f"({a},{b}): Lemma A identity holds for {nA} (p,q,z,eta) cases ({nAi} with theta = i); type-B identity holds for {nB} cases")

for a, b in [(3, 3), (3, 4), (4, 4), (4, 5), (5, 5)]:
    check(a, b)

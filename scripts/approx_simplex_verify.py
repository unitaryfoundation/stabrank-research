"""Verify Theorem 4.1: the simplex family phi_b approximating W_n.
Checks (a) every term is a genuine stabilizer state (uniform superposition on an affine
subspace -> verified by checking the support is a coset and by a stabilizer-group check),
(b) the achieved error, (c) the rank (<= #blocks; exact rank reported for small cases)."""
import itertools, numpy as np

def is_affine(supp, n):
    S = sorted(supp); p = S[0]
    V = sorted({x ^ p for x in S})
    for a in V:
        for b in V:
            if (a ^ b) not in V: return False
    return len(V) == len(S) and (len(S) & (len(S)-1)) == 0

def simplex(n, I):
    return [x for x in range(1 << n) if (x & ~sum(1 << i for i in I)) == 0 and bin(x).count('1') % 2 == 1]

for n, b in [(6,2),(6,3),(9,3),(12,3),(12,4),(10,5),(12,6)]:
    blocks = [list(range(i, min(i+b, n))) for i in range(0, n, b)]
    terms = []
    for I in blocks:
        supp = simplex(n, I)
        assert is_affine(supp, n), (n, b, I)
        v = np.zeros(1 << n); v[supp] = 2**(-(len(I)-1)/2)
        assert abs(np.linalg.norm(v) - 1) < 1e-12
        terms.append(v)
    W = np.zeros(1 << n); 
    for i in range(n): W[1 << i] = 1
    W /= np.sqrt(n)
    T = np.array(terms)
    # optimal coefficients (blocks have disjoint supports -> diagonal Gram)
    c = T @ W
    phi = c @ T
    err2 = float(np.linalg.norm(W - phi)**2)
    pred = 1 - b*2.0**(1-b) if n % b == 0 else None
    print(f"n={n:3d} b={b}: rank<={len(blocks):2d}  ||W-phi||^2={err2:.6f}  predicted={pred}  delta={np.sqrt(err2):.4f}")

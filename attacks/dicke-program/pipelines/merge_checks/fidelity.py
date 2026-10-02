import numpy as np, itertools, math, time
from fractions import Fraction
t0 = time.time()


def rref_matrices(r, n):
    """All r x n matrices over F2 in reduced row echelon form of rank r (one per r-dimensional row space)."""
    for piv in itertools.combinations(range(n), r):
        free = []
        for i, p in enumerate(piv):
            for c in range(p + 1, n):
                if c not in piv:
                    free.append((i, c))
        base = np.zeros((r, n), dtype=np.uint8)
        for i, p in enumerate(piv):
            base[i, p] = 1
        for bits in range(2 ** len(free)):
            M = base.copy()
            for t, (i, c) in enumerate(free):
                if (bits >> t) & 1:
                    M[i, c] = 1
            yield M


def rho_layer(n, k):
    """rho(Lambda_k) = max over affine A of |A cap Lambda_k|^2 / 2^dim A, exact; A = {x : Hx = b}, cosets are buckets."""
    pts = np.array([[int(b) for b in format(x, f'0{n}b')] for x in range(2 ** n) if bin(x).count('1') == k], dtype=np.uint8)
    best = Fraction(0)
    bestinfo = None
    for c in range(0, n + 1):
        d = n - c
        gen = [np.zeros((0, n), dtype=np.uint8)] if c == 0 else rref_matrices(c, n)
        for H in gen:
            if c == 0:
                cnt = len(pts)
            else:
                b = (pts @ H.T) % 2
                keys = b @ (1 << np.arange(c))
                cnt = int(np.bincount(keys).max())
            val = Fraction(int(cnt) ** 2, 2 ** d)
            if val > best:
                best = val
                bestinfo = (d, int(cnt))
    return best, bestinfo


for n in range(3, 9):
    for k in range(1, n // 2 + 1):
        r, info = rho_layer(n, k)
        N = math.comb(n, k)
        F = r / N
        print(f"n={n} k={k}: rho={r} ({float(r):.4f}) F={F} ({float(F):.5f}) maximiser dim={info[0]} |A cap L|={info[1]}  time {time.time() - t0:.0f}s", flush=True)
print("His table: F(W4)=9/16, F(W5)=9/20, F(D5_2)=5/8, F(D6_2)=15/32, F(D6_3)=5/8, F(D7_3)=35/64, F(D8_4)=35/64; rho_2=225/32 for n>=6; F(W_n)=9/(4n)")

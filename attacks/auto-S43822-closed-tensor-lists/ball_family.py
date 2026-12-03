"""Word lists W = Hamming ball B(m,r) over the closed pair (a,b), <a|b> = mu = 2^-1.5, nu^2 = 1-mu^2.
Test vector: c = 1 on the top layer |u| = r; lower layers solved so that every Moebius sum
(Mc)(S) = sum_{u in W, u >= S} mu^{|u|-|S|} c_u vanishes for |S| < r. By symmetry c_u = c_{|u|}.
Then Q(c) = sum_S nu^{2|S|} |(Mc)(S)|^2 = nu^{2r} C(m,r), and the Rayleigh quotient Q/||c||^2 bounds lambda_min(K_W).
Exact rational arithmetic in mu^2 is avoided: mu^j appears with c_j scaled; we use mpmath-free floats in log form.
Usage: ball_family.py check   (direct eigenvalue comparison, small m)  |  ball_family.py table"""
import sys, math
import numpy as np

mu = 2 ** -1.5; nu2 = 1 - mu * mu

def ball_vector(m, r):
    c = [0.0] * (r + 1); c[r] = 1.0
    for j in range(r - 1, -1, -1):                        # (Mc)(S) = 0 for |S| = j
        c[j] = -sum(math.comb(m - j, i - j) * mu ** (i - j) * c[i] for i in range(j + 1, r + 1))
    return c

def rayleigh_log(m, r):
    c = ball_vector(m, r)
    norm2 = sum(math.comb(m, j) * c[j] ** 2 for j in range(r + 1))
    Q = nu2 ** r * math.comb(m, r)
    N = sum(math.comb(m, j) for j in range(r + 1))
    return math.log(Q / norm2), math.log(N), c

if sys.argv[1] == "check":
    for m, r in [(8, 2), (10, 3), (12, 3), (12, 4)]:
        pts = [u for u in range(2 ** m) if bin(u).count("1") <= r]
        D = np.array([[bin(u ^ v).count("1") for v in pts] for u in pts]); K = mu ** D
        c = ball_vector(m, r); x = np.array([c[bin(u).count("1")] for u in pts])
        lr, lN, _ = rayleigh_log(m, r)
        print(f"m={m} r={r} N={len(pts)} lam_min={np.linalg.eigvalsh(K)[0]:.6e} "
              f"rayleigh(direct)={x @ K @ x / (x @ x):.6e} rayleigh(formula)={math.exp(lr):.6e}", flush=True)
else:   # exact: c_u = (-mu)^(r-|u|) C(m-|u|, r-|u|), Rayleigh = (1-mu^2)^r / sum_s C(r,s) C(m-r+s,s) mu^(2s), mu^2 = 1/8
    for m in [20, 40, 80, 160, 320, 640, 1280]:
        for r in sorted({1, 2, 3, 4, 8, m // 8, m // 4, 3 * m // 8, m // 2, 3 * m // 4, m}):
            if r < 1: continue
            den = sum(math.comb(r, s) * math.comb(m - r + s, s) * 8 ** (r - s) for s in range(r + 1))  # times 8^r
            l2inv = math.log2(den) - r * math.log2(7)          # log2(1/lam) <= this; (1-mu^2)^r = 7^r / 8^r
            l2N = math.log2(sum(math.comb(m, j) for j in range(r + 1)))
            print(f"m={m} r={r} log2N={l2N:.1f} log2(1/lam)>={l2inv:.1f} exponent>={l2inv / l2N:.3f}", flush=True)

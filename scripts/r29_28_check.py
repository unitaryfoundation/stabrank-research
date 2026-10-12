"""Route 28 (round 29): independent checks of route 26 (S1120 to S1123).

Usage: uv run --with numpy python scripts/r29_28_check.py NMAX
(i)   per-piece exemption threshold T_l of S1120 against a brute-force scan
      with exact fractions, k = 2..8, a = 1..40, delta = 0..20;
(ii)  2 D_2(T) <= (T+1)^2 + 1 and (a+3+d)^2 + 1 <= 2((a+3)^2+1) + 2 d^2;
(iii) S1122 thresholds recomputed with a different a(N) routine and the
      bound M >= N / D_2(a+2+e) compared in exact rationals, n <= NMAX;
(iv)  the tail: a <= 2 log2 n and (2 log2 n + 5)^2 < n - 1 on a grid.
"""
import sys
from fractions import Fraction as F
from math import comb, log2


def a_N(N):
    a = 0
    while 2 ** a < N:
        a += 1
    return a


def D(k, T):
    return sum(comb(T, j) for j in range(k + 1))


def check_threshold():
    bad = 0
    for k in range(2, 9):
        for a in range(1, 41):
            for dl in range(0, 21):
                # exempt iff d + (k/2) v < a + 3k/2 with v = -dl
                brute = max(d for d in range(0, 400)
                            if F(d) - F(k, 2) * dl < a + F(3 * k, 2))
                Tl = a - 1 + -(-(k * (3 + dl)) // 2)
                bad += brute != Tl
    print("(i) T_l mismatches:", bad)


def check_ineq():
    b1 = sum(2 * D(2, T) > (T + 1) ** 2 + 1 for T in range(0, 2000))
    b2 = sum((a + 3 + d) ** 2 + 1 > 2 * ((a + 3) ** 2 + 1) + 2 * d * d
             for a in range(0, 60) for d in range(0, 2000))
    print("(ii) violations:", b1, b2)


def check_S1122(nmax):
    for e in (0, 2, 4, 6, 10, 11):
        last = None
        for n in range(2, nmax + 1):
            N = comb(n, 2)
            if not F(N, D(2, a_N(N) + 2 + e)) > n:
                last = n
        print("(iii) e <=", e, ": last n <=", nmax, "with N/D2 <= n:", last)
    n = 1000
    N = comb(n, 2)
    print("(iii) n=1000: a =", a_N(N), " N/D2(a+12) =",
          float(F(N, D(2, a_N(N) + 12))), " N/D2(a+13) =",
          float(F(N, D(2, a_N(N) + 13))))


def check_tail():
    bad = 0
    for n in list(range(10 ** 4, 2 * 10 ** 5, 7)) + [10 ** j for j in range(5, 30)]:
        N = comb(n, 2)
        if a_N(N) > 2 * log2(n) or (2 * log2(n) + 5) ** 2 >= n - 1:
            bad += 1
    print("(iv) tail violations:", bad)


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    check_threshold()
    check_ineq()
    check_S1122(nmax)
    check_tail()

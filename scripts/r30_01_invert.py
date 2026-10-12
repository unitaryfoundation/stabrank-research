"""Round 30 route 01: invert S0620 at bounded depth.

If e_min(1_{Lambda_k}) <= e then chi(D^n_k) >= F(n,k,e) := ceil(N / D_k(T)),
T = a_N - 1 + ceil(k(e+3)/2), N = C(n,k), a_N = ceil(log2 N).
Checks the clean bound G = ((n-k+1)/(k(log2 n + (e+5)/2)))^k <= F and prints,
for k = 3, 4 and e = 2, 4, the first n from which F >= n^2 (resp. n^2.5)
holds for every n up to NMAX.
Usage: uv run --with numpy python scripts/r30_01_invert.py [NMAX]
"""
import math
import sys


def D(k, T):
    return sum(math.comb(T, j) for j in range(k + 1))


def F(n, k, e):
    N = math.comb(n, k)
    a = (N - 1).bit_length()  # ceil(log2 N) for N >= 1
    T = a - 1 + (k * (e + 3) + 1) // 2
    return -(-N // D(k, T)), T


def G(n, k, e):
    return ((n - k + 1) / (k * (math.log2(n) + (e + 5) / 2))) ** k


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    ks = [int(sys.argv[2])] if len(sys.argv) > 2 else (2, 3, 4)
    es = [int(sys.argv[3])] if len(sys.argv) > 3 else (0, 2, 4)
    for k in ks:
        for e in es:
            bad = 0
            last2 = last25 = None
            for n in range(k + 1, nmax + 1):
                f, _ = F(n, k, e)
                if G(n, k, e) > f + 1e-9:
                    bad += 1
                if f < n * n:
                    last2 = n
                if f < n ** 2.5:
                    last25 = n
            samples = [(n, F(n, k, e)[0]) for n in (100, 1000, 10000)
                       if n <= nmax]
            print(f"k={k} e={e} clean-bound violations={bad} "
                  f"last n with F<n^2: {last2} last n with F<n^2.5: {last25} "
                  f"F at n=100,1000,10000: {samples}")


if __name__ == "__main__":
    main()

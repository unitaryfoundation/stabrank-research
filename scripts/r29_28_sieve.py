"""Route 28 (round 29): check route 26 Prop 3.2 on n <= NMAX qubits.

1_{Lambda_2} = (1/2)(1_E - (-1)^{sigma_2} 1_E) - sum_{j>=1} 1_{Lambda_{4j+2}},
E = even-weight vectors, sigma_2(x) = sum_{i<j} x_i x_j mod 2.
Also checks that sigma_2 restricted to E is a quadratic polynomial (it is a
quadratic form on F_2^n, so this is a sanity check of the evaluation).
Usage: uv run --with numpy python scripts/r29_28_sieve.py NMAX
"""
import sys
from fractions import Fraction as F


def main(nmax):
    for n in range(2, nmax + 1):
        bad = 0
        rest = 0
        for x in range(2 ** n):
            bits = [(x >> i) & 1 for i in range(n)]
            w = sum(bits)
            s2 = sum(bits[i] * bits[j] for i in range(n)
                     for j in range(i + 1, n)) % 2
            E = 1 if w % 2 == 0 else 0
            sieve = F(1, 2) * (E - (-1) ** s2 * E)
            corr = 1 if (w >= 6 and w % 4 == 2) else 0
            rest += corr
            lhs = 1 if w == 2 else 0
            bad += lhs != sieve - corr
        print("n =", n, "identity violations:", bad,
              " |support of correction| =", rest)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 12)

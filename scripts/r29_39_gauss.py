"""Route 39 (round 29), referee of route 38: Gauss-sum valuations and stabilizer counts (S1364).

Usage: uv run --with numpy python scripts/r29_39_gauss.py sums DMAX
       uv run --with numpy python scripts/r29_39_gauss.py count
sums : every Z4 quadratic form Q(x)=sum a_i x_i + 2 sum_{i<j} b_ij x_i x_j on F_2^d, d<=DMAX;
       S = sum_x i^Q(x) in Z[i]; assert S = 0 or N(S) = 2^(d+rho), rho = dim rad of the
       symplectic part b, and S=0 iff Q is a nontrivial character on rad. Independent of r29_38.
count: exact fraction of stabilizer rays with support dimension < m, versus route 38's bound
       m 2^(nm+2m+m^2/2-n-n(n+1)/2) and the sharp form 2^(-(n-m+1)(n-m+2)/2).
"""
import sys, itertools, math
from fractions import Fraction as Fr

UN = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def rank2(rows):
    rows = [r for r in rows]; rk = 0
    for bit in range(64):
        p = next((i for i in range(rk, len(rows)) if (rows[i] >> bit) & 1), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(len(rows)):
            if i != rk and (rows[i] >> bit) & 1:
                rows[i] ^= rows[rk]
        rk += 1
    return rk


def sums(dmax):
    for d in range(dmax + 1):
        pairs = list(itertools.combinations(range(d), 2)); hist = {}
        for a in itertools.product(range(4), repeat=d):
            for bm in range(1 << len(pairs)):
                b = [(i, j) for k, (i, j) in enumerate(pairs) if (bm >> k) & 1]
                Q = [(sum(a[i] for i in range(d) if (x >> i) & 1)
                      + 2 * sum(1 for i, j in b if (x >> i) & 1 and (x >> j) & 1)) % 4
                     for x in range(1 << d)]
                S = (sum(UN[q][0] for q in Q), sum(UN[q][1] for q in Q))
                # B(x,y) = (Q(x^y)-Q(x)-Q(y))/2 mod 2: off-diagonal b_ij, diagonal a_i mod 2
                adj = [sum(1 << j for j in range(d) if (i, j) in b or (j, i) in b)
                       | ((a[i] & 1) << i) for i in range(d)]
                rho = d - rank2(adj)
                N = S[0] ** 2 + S[1] ** 2
                if N:
                    assert N == 2 ** (d + rho), (d, a, b, S, rho)
                    hist[d + rho] = hist.get(d + rho, 0) + 1
                else:
                    hist[None] = hist.get(None, 0) + 1
        print(f"d={d}: all asserts passed; N(S)=2^j counts", sorted(hist.items(), key=lambda kv: -1 if kv[0] is None else kv[0]))


def gauss_binom(n, d):
    num = den = 1
    for i in range(d):
        num *= (1 << (n - i)) - 1; den *= (1 << (i + 1)) - 1
    return num // den


def nstab(n):
    return (1 << n) * math.prod((1 << j) + 1 for j in range(1, n + 1))


def by_dim(n, d):
    return (1 << (n - d)) * gauss_binom(n, d) * (1 << (2 * d + d * (d - 1) // 2))


def count():
    for n in (1, 2, 3, 4):
        print(f"n={n}: by-dim counts {[by_dim(n, d) for d in range(n + 1)]}, sum {sum(by_dim(n, d) for d in range(n + 1))}, |Stab| {nstab(n)}")
        assert sum(by_dim(n, d) for d in range(n + 1)) == nstab(n)
    for n in (20, 40, 80, 160):
        for c in (0.3, 0.41, 0.42, 0.5, 0.9):
            m = int(c * n)
            f = Fr(sum(by_dim(n, d) for d in range(m)), nstab(n))
            lf = math.log2(f.numerator) - math.log2(f.denominator) if f else float('-inf')
            assert lf <= math.log2(m) + n * m + 2 * m + m * m / 2 - n - n * (n + 1) / 2
            lb = math.log2(m) + n * m + 2 * m + m * m / 2 - n - n * (n + 1) / 2
            ls = -(n - m + 1) * (n - m + 2) / 2
            print(f"n={n} m={m}: log2 exact {lf:.1f}  route-38 bound {lb:.1f}  sharp {ls:.1f}")


if __name__ == "__main__":
    if sys.argv[1] == "sums":
        sums(int(sys.argv[2]))
    else:
        count()

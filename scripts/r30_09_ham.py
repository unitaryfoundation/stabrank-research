"""Round 30 route 09 (referee of route 02): exact checks of S1642 and S1644.
(1) Hamming / shortened Hamming cosets: partition (so doubled = exact 2-cover), dims, sigma,
    transpositions fixing each coset (support), layer counts per coset.
(2) even-block codes: p(r) = [t^k] cosh(t)^r, monotonicity of p(r)/r, exact densities.
Usage: r30_09_ham.py
"""
from fractions import Fraction
from math import comb, factorial
from itertools import combinations

def cosets(n, cols):
    syn = {}
    for x in range(1 << n):
        s = 0
        for a in range(n):
            if x >> a & 1: s ^= cols[a]
        syn.setdefault(s, set()).add(x)
    return list(syn.values())

def swap(x, a, b):
    return x ^ ((1 << a) | (1 << b)) if ((x >> a) ^ (x >> b)) & 1 else x

def ham(n, c):
    cols = list(range(1, 1 << c))[:n]
    cs = cosets(n, cols)
    cover = [0] * (1 << n)
    for A in cs + cs:
        for x in A: cover[x] += 1
    dims = sorted(set(len(A).bit_length() - 1 for A in cs))
    sig = max(cols.count(v) for v in set(cols))  # equal columns = swap classes; no zero column
    fixers = [sum(1 for a, b in combinations(range(n), 2) if {swap(x, a, b) for x in A} == A)
              for A in cs]
    print("n=%d c=%d M=%d cover-multiplicities=%s dims=%s sigma=%d transpositions-fixing-coset=%s"
          % (n, c, 2 * len(cs), sorted(set(cover)), dims, sig, fixers))
    d = n - c
    for k in range(1, min(4, d) + 1):
        L = [sum(1 for x in A if bin(x).count("1") == k) for A in cs]
        avg = Fraction(sum(L), len(cs) * comb(d, k))
        print("   k=%d layer counts %s rel.density avg=%.4f 1/(n+1)=%.4f max/binom(d,k)=%.4f"
              % (k, L, float(avg), 1 / (n + 1), max(L) / comb(d, k)))
    if c == 3 and n == 7:
        code = [A for A in cs if 0 in A][0]
        print("   weight-3 codewords:", sum(1 for x in code if bin(x).count("1") == 3),
              "binom(7,2)/3 =", comb(7, 2) // 3)

def p(k, r):  # [t^k] cosh(t)^r, exactly
    poly = [Fraction(1)]
    ch = [Fraction(1, factorial(j)) if j % 2 == 0 else Fraction(0) for j in range(k + 1)]
    for _ in range(r):
        poly = [sum(poly[i] * ch[j - i] for i in range(min(j, len(poly) - 1) + 1))
                for j in range(k + 1)]
    return poly[k]

def evenblock(k, q, s):
    def cnt(sizes):  # weight-k words with every block part even
        f = [1] + [0] * k
        for sz in sizes:
            g = [0] * (k + 1)
            for i in range(k + 1):
                for a in range(0, k - i + 1, 2): g[i + a] += f[i] * comb(sz, a)
            f = g
        return f[k]
    tot = cnt([s] * q)
    eps = tot / comb(q * s, k)
    rmin = min(r for r in range(q + 1) if cnt([s] * r) >= tot / 4)
    lim = factorial(k) * p(k, q) / q ** k
    dfact = 1
    for j in range(k - 1, 0, -2): dfact *= j
    print("even-block k=%d q=%d s=%d eps=%.5f limit=%.5f (k-1)!!q^(-k/2)=%.5f min blocks r for 1/4 = %d"
          " (q/4=%.2f)" % (k, q, s, eps, float(lim), dfact * q ** (-k / 2), rmin, q / 4))

if __name__ == "__main__":
    for n, c in [(3, 2), (5, 3), (6, 3), (7, 3), (15, 4)]: ham(n, c)
    for k in (4, 6):
        vals = [p(k, r) for r in range(1, 25)]
        mono = all(vals[i] / (i + 1) <= vals[i + 1] / (i + 2) for i in range(23))
        print("k=%d p(r) r=1..6: %s ; p(r)/r nondecreasing r<=24: %s" % (k, [str(v) for v in vals[:6]], mono))
    for k, q, s in [(4, 4, 60), (4, 8, 40), (6, 6, 30), (2, 8, 80)]: evenblock(k, q, s)

"""Rational checks for projection onto stabilizer codes, signed Pauli checks and orbits."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import comb


def check(ok, what):
    if not ok:
        raise ArithmeticError(what)


def local():
    a, b = Q("1.41421356237"), Q("1.41421356238")
    check(a*a < 2 < b*b, "bounds on sqrt(2)")
    rho = a/2
    t = b-1
    check(t*t < 1-b/2 and 4*t*t < 1 and 2*t < 1, "one axis")
    # The ratio S/S0 is less than R = (sqrt(2)-1)*2*t^2/(rho-2*t^2).
    R = (b-1)*2*t*t/(rho-2*t*t)
    check(0 < R < 1 and R/(1-R) < Q(641, 1000), "two-axis threshold")
    # xi = 4-2 sqrt(2).
    xi = 4-2*a
    first = []
    for j in range(1, 7):
        m = 0
        while xi**m <= 2**j:
            m += 1
        check(2**j * ((2+b)/4)**m < 1, "dense endpoint")
        first.append(m)
        check(5*m >= 22*j and (j < 6 or 2*m >= 9*j), "density")
    print("First possible block sizes", first)


def ceil_power(y):
    # Upper bound on 2^(-y/2) proved by an integer comparison.
    h = Q(int(2.**(-float(y)/2)*10**9)+2, 10**9)
    check(h**(2*y.denominator)*2**y.numerator > 1, "power estimate")
    return h


F = (2+Q("1.41421356237"))/4


def coeffs(k, L, a):
    def bound(z):
        return (1+a*z)*ceil_power(L*z)

    # Chord between 5/L and 2, extrapolated back to 1.
    h = 5/L
    y = [Q(0), Q(0)] + [bound(j) for j in range(2, k+1)]
    y[1] = y[2] + (bound(h)-y[2])/(2-h)
    check(1 < h < 2 and y[1] > y[2], "first interval")
    check(all(y[j-1]+y[j+1] >= 2*y[j] for j in range(2, k)), "convex")
    check(L >= 4 and 2*a < 1, "analytic chord bound")
    d = [sum((-1)**(j-i)*comb(j, i)*y[k-i] for i in range(j+1))
         for j in range(k)]
    check(min(d) > 0, "nonnegative binomial coefficients")
    check(all(y[k-i] == sum(comb(i, j)*d[j] for j in range(i+1))
              for i in range(k)), "inversion")
    return d


def histograms(k):
    # h[j] counts proper closed subsets of size j in a functional graph.
    count = 0
    seen = set()
    for f in product(*([j for j in range(k) if j != i] for i in range(k))):
        mask = [0]*(1 << k)
        h = [1]+[0]*(k-1)
        for S in range(1, (1 << k)-1):
            j = (S & -S).bit_length()-1
            mask[S] = mask[S ^ (1 << j)] | (1 << f[j])
            if not mask[S] & ~S:
                h[S.bit_count()] += 1
        seen.add(tuple(h))
        count += 1
    check(count == (k-1)**k, "number of maps")
    return seen


def small_rank(k):
    H = histograms(k)

    def total(d, negative):
        def cost(dim):
            if negative:
                return (1 << dim) // 2
            return (1 << dim)-1
        return max(sum(d[j]*(h[j]*cost(k-j)
                       +(comb(k, j)-h[j])*cost(k-j-1))
                       for j in range(k)) for h in H)

    def absolute(x):
        return total([x**(k-j)*(1-x)**j for j in range(k)], False)

    L = Q(22, 5) if k <= 5 else Q(9, 2)
    a = Q(641, 1000*k)
    score = total(coeffs(k, L, a), True)
    limit = [0, 0, 156, 346, 546, 766, 985][k]
    check(1000*score < limit, "sparse test")
    direct, variance, nonzero = [], [], []
    for m in range((k+1)//2, 5*k+1):
        if 2**k*F**m < 1:
            continue
        D = 2**k*F**m
        lam = Q(m, k)
        if 1+absolute(ceil_power(lam)) <= D:
            direct.append(m)
        elif lam > 1 and 1+absolute(ceil_power(2*(lam-1)))/2 <= D:
            variance.append(m)
        else:
            check(lam > 4 and lam < 5 and total(coeffs(k, lam, 0), True) < 1,
                  ("no vanishing signs", k, m))
            nonzero.append(m)
    check(len(direct)+len(variance)+len(nonzero)
          == [0, 0, 8, 12, 16, 19, 24][k], "dense range")
    print(k, (k-1)**k, "maps, sparse upper", round(float(score), 9),
          "direct through", max(direct), "second moment", variance, "nonzero", nonzero)


def dense_four():
    # Trivial count when m/k < 2. For k=7 necessarily m<=13.
    check(2**3 * F**13 > 1 and 2*F**4 > 1, "small ratio")
    # For 2 <= m/k <= 7/2 compare the variance with 2^k F^m.
    for a, b in [(Q(2), Q(14, 5)), (Q(14, 5), Q(16, 5)), (Q(16, 5), Q(7, 2))]:
        K = 1+15*ceil_power(2*a)
        check(K**b.denominator < 2**(7*b.denominator)*F**(7*b.numerator),
              "second moment intervals")
    # At m >= 25 use the chord from 4 to m. The analytic tail
    # at w=7 is 1/32 and at w=m is at most 2^-12.
    def line(w, m):
        return (Q(m-w, 16) + Q(w-4, 4096))/(m-4)

    check(line(7, 25) > Q(1, 32) and Q(3*25, 7)+2 > 12, "chord endpoints")
    for w in (4, 5, 6):
        check(line(w, 25) >= Q(1, 2**w), "short mask")
    check(1+Q(7, 16) < 2**7 * F**28, "fewer masks")
    for m in (25, 26):
        bound = 1+(Q(7*m, 16)+Q(8*m-60, 4096))/(m-4)
        check(bound < 2**7 * F**(25 if m == 25 else 28), "long masks")
    check(4*Q(4377, 1000) > 17 and F**4377 > Q(1, 2**1000), "sparse density")
    print("Four-mask second moments checked")


def four_masks(weighted):
    # The outside quotient has rank at least seven. Its X/Z masks
    # span at most four dimensions. Bound the sum of the negative terms.
    if weighted:
        L, m0, a = Q(4377, 1000), 31, Q(641, 1000)
    else:
        L, m0, a = Q(4), 29, Q(0)
    H = [1+int(i*L) for i in range(6)]
    M = 10**9
    rho = Q(7071067812, 10**10)
    check(2*rho**2 > 1 and 2*rho**4*(1+4*a/m0) < 1, "geometric decay")
    vals = [(1+a*j/m0)*rho**j for j in range(130)]
    unit = [int(M*q)+1 for q in vals]
    # The dimension of a group supported on w sites is strictly below w/L.
    mult = [int(M*q*(1 << max(0, (j*L.denominator-1)//L.numerator-1)))+1
            for j, q in enumerate(vals)]
    tail = [max(mult[j], mult[j+2]) for j in range(126)]
    check(rho*(1+a/m0) < 1 and 4*a < m0, "individual cost and tail")
    long_score = max(tail[31], tail[32])
    short = [0]
    for p in range(1, 5):
        mx = 0
        parts = [tuple(j for j in range(p) if b >> j & 1) for b in range(1, 1 << p)]
        for V in combinations_with_replacement(range(5, 31), p):
            t = sum(V)
            if p == 4 and t < m0:
                continue
            z = []
            for I in parts:
                q = len(I)
                w = sum(V[j] for j in I)
                if q == 1:
                    z.append(mult[w])
                    continue
                b = max(V[I[-1]], 2*H[q]-w, w+2*(m0-t) if p == 4 else 0)
                b += (w-b) % 2
                if b > w:
                    z.append(0)
                    continue
                # If the mask has two or more representatives the support
                # of the chosen q basis masks has rank at least q+1.
                e = max(b, 2*H[q+1]-w)
                z.append(max(unit[b], tail[e] if e <= w else 0))
            if p >= 2 and V[0]+V[1] < H[3]:
                z[2] -= min(z[:3])
            mx = max(mx, sum(z))
        short.append(mx)
    # With a long basis vector, at most three short vectors occur.
    # Bound contributions in their span first, then count the others.
    best = max([short[4]] + [short[p]+(16-(1 << p))*long_score for p in range(4)])
    check(1000*best < M*(950 if weighted else 920), "four-mask estimate")
    print("Four masks, weighted" if weighted else "Four masks, unweighted",
          [x/M for x in short], "total", best/M)


if __name__ == "__main__":
    local()
    for k in range(2, 7):
        small_rank(k)
    dense_four()
    four_masks(False)
    four_masks(True)
    print("PASS")

"""Finite checks for the three-state capture argument. Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations, product


def check(claim, message):
    if not claim:
        raise ArithmeticError(message)


def constants():
    # Use endpoints separately according to monotonicity.
    l, u = Q(141421356237, 10**11), Q(141421356238, 10**11)
    check(l*l < 2 < u*u, "sqrt(2)")
    a, b = 12-8*u, 12-8*l  # lower and upper theta
    f, h = (2+l)/4, (2+u)/4
    s, t = l/4, u/4  # lower and upper sigma
    check(b/l < Q(1, 2), "two non-top branches")
    check(((1+(u-1)**2)/2)**2 < Q(1, 2), "two non-top letters")
    check(a > Q(1, 2) and b < Q(687, 1000), "second fidelity")
    check(3*s > 1 and s/32 > Q(1, 128), "Gram determinant")
    check(h**-3 + Q(27, 20) > Q(2958, 1000), "factor lower endpoint")
    check(f**-3 + Q(27, 20) < Q(2959, 1000), "factor upper endpoint")
    check(f**-6 < Q(259, 100), "small code")
    check(f**-2 + (1+u/8)/(1-u/8) < Q(281, 100), "m <= 2")
    check(b < (Q(9, 8)-Q(1, 4))**2, "non-top third")
    check((Q(9, 8)**2)/(1-Q(1, 16)) == Q(27, 20), "m = 3")
    check((2*b+Q(1, 2))/(1-t) < Q(29, 10), "no top, low")
    check(3*b*(Q(3, 2)-s)/(Q(3, 2)*(1-t)) < Q(244, 100), "no top, high")
    check(Q(9, 10) <= 4*a/3, "one top, low")
    check((1+8*b/3)/4 <= 2*a-Q(1, 2), "one top, high")
    check(1+8*b/3 < Q(284, 100), "one top")
    check(Q(3, 4)-b > Q(6, 100), "two top, high")
    check(Q(13, 4*256)+Q(1, 32) == Q(45, 1024) > Q(43, 1000), "two top, equal")
    check(Q(3, 4)-2*Q(3, 32)-Q(1, 4)-u/8 > Q(13, 100), "two top, unequal")
    check(f**-8 < 4 and h**-9 > 4, "cutoff")
    print("All rational comparisons passed")


def phase_cases():
    # The sign of the real part in (3) is bilinear in t^k and t^l.
    # Check the four corners of the slightly larger square [0,5/12]^2
    # using Gaussian integers. 5/12 > sqrt(2)-1.
    check(17**2 > 2*12**2, "enclosing interval")
    pairs = list(product((0, 1), repeat=2))
    domains = [[(0, 0)]] + [[(0, 0), p] for p in pairs[1:]] + [pairs]
    n = 0
    for domain, a, b, sign in product(domains, (1, 1j, -1j), (1, 1j, -1j), (1, -1)):
        L = sum(a.conjugate()**j*b**k*sign**(j*k) for j, k in domain)
        for x, y in product((0, 5), repeat=2):
            w = L*(12+a*x)*(12+b.conjugate()*y)
            check(w.real >= 0, "high pair alignment")
            n += 1
    print("Phase corners checked", n)


def quadratic_averages():
    n = 0
    for d in range(1, 5):
        edges = list(combinations(range(d), 2))
        for linear in product(range(4), repeat=d):
            for q in product(range(2), repeat=len(edges)):
                total = 0
                for x in product(range(2), repeat=d):
                    exponent = sum(i*j for i, j in zip(x, linear))
                    exponent += 2*sum(a*x[i]*x[j] for a, (i, j) in zip(q, edges))
                    total += (1, 1j, -1, -1j)[exponent % 4]
                r, s = int(total.real), int(total.imag)
                check(abs(s) <= 2**(d-1), "imaginary part")
                check(r >= 0 or r*r+s*s <= 4**(d-1), "negative half-plane")
                if d == 1:
                    check(2*r >= r*r+s*s, "support intersection dimension one")
                n += 1
    print("Quadratic averages through dimension four", n)


def check_two_top():
    # The difference after clearing denominators has degree <= 3 in
    # each of c,A,B,p,R after multiplying by 1+c. Interpolation on a rational grid checks it identically.
    for c, A, B, p, R in product((Q(0), Q(1, 16), Q(1, 8), Q(1, 4)), repeat=5):
        D = 1-c*c-A+c*B
        w = 2/(1+c)+(p-2*R/(1+c)+(A+B)/(1+c)**2)*(1-c*c)/D
        rhs = 1-p+(3+p)*c*c-2*A+2*(1-c)*R
        check((3-w)*D-rhs == (1-3*c)*(2*c-B), "equation (8)")
    print("Two-top identity checked by rational interpolation")


if __name__ == "__main__":
    constants()
    phase_cases()
    quadratic_averages()
    check_two_top()
    print("PASS")

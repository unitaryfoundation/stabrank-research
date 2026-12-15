"""Certificate for the 110-qubit cat decomposition. Python 3.10+, no dependencies.

Every amplitude in the calculation is a Gaussian dyadic rational. We store
pairs of integers for the exact grouped-word test, with the common denominator
of a coefficient moved to the other side of an equality. The small amplitude
examples only use Gaussian dyadics with fewer than 53 bits of precision.
"""
from collections import Counter
from itertools import product
from math import comb, log2


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


ROOTS = (1, 1j, -1, -1j)
A = (2, (-1+1j)/2, (-1-1j)/2)
B = (4, -1, -1)
D = (1, 1j, -1j)
BD = tuple(b*d for b, d in zip(B, D))
BINV = tuple(b/d for b, d in zip(B, D))
V = [x for x in product((0, 1), repeat=5) if sum(x) % 2 == 0]


def sign_q(x):
    return (-1)**sum(x[j]*x[k] for j in range(5) for k in range(j))


def sign_r(x):
    return (-1)**sum(x[j]*x[j-1] for j in range(5))


def basis(x):
    return (int(not any(x)), 1, sign_q(x))


def evaluate(c, x):
    return sum(p*q for p, q in zip(c, basis(x)))


def local():
    # Contraction with <00| - i<11|, expressed in exponents of zeta.
    for p, q in product(range(2), repeat=2):
        possible = [z for z in (0, 1) if p == z == q]
        check(len(possible) == int((p+q) % 2 == 0), "edge parity")
        for z in possible:
            check((z+z-2*z) % 8 == 0, "edge phase")
    for y in product((0, 1), repeat=6):
        w = sum(y)
        a = int(w == 0)-1j*int(w == 6)
        b = int(w % 2 == 0)
        c = b*(-1)**comb(w, 2)
        check(A[0]*a+A[1]*b+A[2]*c == b*(1j)**(w//2), "six-bit QPG")
    for x in V:
        g = 1j**(sum(x)//2)
        check(evaluate(A, x) == g, "five-bit slice")
        check(evaluate(B, x) == sign_r(x)*(1+sign_q(x)), "five-cycle")
        for z in (0, 1):
            y = tuple(bit ^ z for bit in x)
            check(sum(y) % 2 == z, "reset the tag")
            val = (-1j)**z * 1j**((sum(y)+z)//2)
            check(val == (g if z == 0 else -g.conjugate()), "contraction")
    for j in range(3):
        check(A[j].conjugate() == A[j]*D[j], "fourth root phase")
        check(BINV[j]*D[j] == B[j] and B[j]*D[j] == BD[j], "same ratio")
    print("All local identities passed")


def small_example():
    # Replace 11+11 leaves by 1+1, retain the tag and use a nonreal mu.
    mu = (1-1j)/4
    lam = -1j
    for x, y in product(V, repeat=2):
        left = 1j**((sum(x)+sum(y))//2)
        expected = (left, lam*left.conjugate())
        tag0 = mu*evaluate(B, x)*evaluate(BINV, y)
        tag1 = mu*lam*evaluate(BD, x)*evaluate(B, y)
        for j, k in product(range(3), repeat=2):
            coeff = A[j]*A[k] - mu*B[j]*BINV[k]
            term = coeff*basis(x)[j]*basis(y)[k]
            tag0 += term
            tag1 += term*lam*D[j]*D[k]
        check(expected == (tag0, tag1), "two-leaf reconstruction")
    print("Two leaves: both branches at every input passed")


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def pair(z):
    a, b = int(z.real), int(z.imag)
    check(a+1j*b == z, "integrality")
    return a, b


def scale(x, n):
    return x[0]*n, x[1]*n


def tensor(coefficients, counts):
    out = (1, 0)
    for x, n in zip(coefficients, counts):
        for _ in range(n):
            out = mul(out, pair(x))
    return out


def half_counts(n, first):
    half = []
    for i in range(n+1):
        for j in range(n-i+1):
            counts = (i, j, n-i-j)
            multiplicity = comb(n, i)*comb(n-i, j)
            coeff = tensor([2*x for x in A], counts)  # 2^n times a_t
            h0 = tensor(B if first else BINV, counts)
            h1 = tensor(BD if first else B, counts)
            half.append((coeff, h0, h1, multiplicity))
    check(sum(item[-1] for item in half) == 3**n, "half total")
    return half


def certificate():
    # Five internal vertices, with four internal edges and 22 leaves.
    leaves = 6*5-2*4
    qubits = 6*(leaves+5)-2*(leaves+4)
    check(leaves == 22 and qubits == 110, "tree size")
    lam = (-1j)**(5+4)*(-1)**leaves
    check(lam == -1j, "shared phase")
    zeros = total = 0
    ratios = Counter()
    for l, r in product(half_counts(11, True), half_counts(11, False)):
        a, b, c = [mul(l[i], r[i]) for i in range(3)]
        times = l[-1]*r[-1]
        # Everything below is scaled by 2^22. mu*2^22 = 128*(1-i).
        def subtract_mu(x, y):
            z = mul((128, -128), y)
            return x[0]-z[0], x[1]-z[1]
        out0 = subtract_mu(a, b)
        out1 = mul(pair(lam), subtract_mu((a[0], -a[1]), c))
        total += times
        if out0 == (0, 0):
            check(out1 == (0, 0), "both coefficients vanish")
            zeros += times
        else:
            good = [z for z in ROOTS if mul(pair(z), out0) == out1]
            check(len(good) == 1, "surviving tag must be a stabilizer")
            ratios[good[0]] += times
    closed = comb(22, 15)*sum(comb(15, j) for j in range(3, 16, 4))
    check(zeros == closed == 1_408_011_264, "zero count")
    check(total == 3**22 == sum(ratios.values())+zeros, "word total")
    cost = (3**5-1)*3**22 + sum(ratios.values()) + 2*6**11
    check(cost == 7_624_915_067_835 < 3**27, "strict saving")
    print("Cancelled", zeros, "words. Remaining tag counts", dict(ratios))
    print("Cost", cost, "saving", 3**27-cost)
    print("Exponent for display only", log2(cost)/108, "vs", log2(3)/4)


if __name__ == "__main__":
    local()
    small_example()
    certificate()
    print("PASS")

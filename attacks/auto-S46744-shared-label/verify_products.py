"""Integer checks of PRODUCTS.md, no dependencies."""
from itertools import product
from fractions import Fraction as Q

PRIME = 1009


def check(ok, tag):
    if not ok:
        raise ArithmeticError(tag)


def rank(rows):
    basis = {}
    for row in rows:
        w = {j: a % PRIME for j, a in row.items() if a % PRIME}
        while w:
            i = min(w)
            if i not in basis:
                a = pow(w[i], -1, PRIME)
                basis[i] = {j: v*a % PRIME for j, v in w.items()}
                break
            t = w[i]
            for j, v in basis[i].items():
                h = (w.get(j, 0)-v*t) % PRIME
                if h:
                    w[j] = h
                else:
                    w.pop(j, None)
    return len(basis)


def koszul(T, Z):
    # Entries in T are slice, input, output, coefficient.
    rows = {}
    for a, i, j, v in T:
        for r, s in [(0, 1), (0, 2), (1, 2)]:
            w = rows.setdefault((r, s, j), {})
            for k, h in ((r, -Z[a][s]), (s, Z[a][r])):
                w[k, i] = w.get((k, i), 0)+h*v
    return rank(rows.values())


def flatten(T, axis):
    rows = {}
    for i, j, k, x in T:
        if axis == 2:
            j, k = k, j
        w = rows.setdefault(j, {})
        w[i, k] = w.get((i, k), 0)+x
    return rank(rows.values())


def usual(m, rev=False):
    return [(i, j+i if rev else j, j if rev else j+i, 1)
            for j in range(m) for i in (0, 1)]


def regular(m, jordan=False):
    # With a fixed eigenbasis or a single Jordan block, allowing m=1.
    u = [(0, i, i, 1) for i in range(m)]
    u += [(1, i, i, 2 if jordan else (i+3)**2) for i in range(m)]
    if jordan:
        u += [(1, i, i+1, 1) for i in range(m-1)]
    return u


def mixed(a, b):
    return [(i, (x, j), (x, k), c) for x, t in enumerate((a, b))
            for i, j, k, c in t]


def tensor(X, Y):
    return [(2*i+r, (j, s), (k, t), a*b)
            for i, j, k, a in X for r, s, t, b in Y]


def matrix_product():
    pencils = ([usual(m, t) for m in range(1, 9) for t in (False, True)]
               + [regular(m, t) for m in (1, 2, 4, 7) for t in (False, True)]
               + [mixed(usual(2), usual(3, True)), mixed(regular(2), usual(2))])
    sizes = [(flatten(p, 1), flatten(p, 2)) for p in pencils]
    z = [(1, 0, 0), (0, 1, 0), (0, 1, 0), (0, 0, 1)]
    z2 = [(3, 4, 5), (2, 7, 1), (7, -2, 4), (-4, 6, 3)]
    count = 0
    for (P, (b, c)), (R, (d, e)) in product(zip(pencils, sizes), repeat=2):
        Y = tensor(P, R)
        test = 3*b*d-(2*b-c)*(2*d-e)
        check(test == 2*b*e+2*c*d-b*d-c*e, "product expression")
        for pi in (z, z2):
            check(koszul(Y, pi) == test, "Koszul rank")
            count += 1
        for a, h in [(1, 0), (0, 1), (2, 3), (7, 7)]:
            check(2*(a*b+h*c)*(a*d+h*e) == 2*(a*a*b*d+h*h*c*e)
                  + a*h*(b*d+c*e+test), "two charges")
    print(count, "pencil product ranks")


def rectangles():
    v = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 4, 1)]
    for p, q, r in [(1, 1, 2), (1, 2, 3), (1, 3, 3), (1, 4, 3), (2, 2, 6)]:
        for a, b in ((p, q), (q, p)):
            entries = [(b*i+j, i, j, 1) for i in range(a) for j in range(b)]
            check(koszul(entries, v) == r, "rectangle")
            check(Q(3*a+3*b+r, 18) >= Q(a*b, 4), "rectangle charge")
    print("Rectangle tests passed")


def exchange():
    proj = [(1, 0, 0), (0, 1, 0), (0, 1, 0), (0, 0, 1)]
    for s in range(1, 65):
        for v in (0, 1, 13, 47):
            # A unit triangular change followed by reversal.
            T = [(i, j, k, a) for i, j, k, a in usual(s)]
            for i, j, k, a in usual(s):
                T.append((i+2, s-1-j, s+1+k, a))
                if j:
                    T.append((i+2, s-j, s+1+k, v))
            check(koszul(T, proj) == 3*s, "two output summands")
    check(11*2 < 3*8 and 11*4 < 3*15 and 16 > 15 and 36 > 32, "examples")
    print("256 exchanges and dimension tests passed")


if __name__ == "__main__":
    matrix_product()
    rectangles()
    exchange()
    print("PASS")

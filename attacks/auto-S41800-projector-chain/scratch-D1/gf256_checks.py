"""Referee D1: independent checks of the two F_256 facts used in S47910.

K = F_2[X]/(X^8+X^4+X^3+X+1); an integer is the polynomial with those bits,
bit i = coefficient of X^i.  lam = constant coefficient.
(1) lam(e_i e_j e_k) = [i=j=k] for (e_1..e_4) = (1,12,120,122).
(2) lam(xyz) is a sum of 27 products of binary linear forms, built here from
    the tower F_2 < F_4 < F_16 < F_256 with a three-point (0,1,infinity)
    formula at each quadratic step.  Pure Python, no repository imports.
"""
import random

MOD = 0x11B


def mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        if a & 0x100:
            a ^= MOD
        b >>= 1
    return r


def power(a, n):
    r = 1
    for _ in range(n):
        r = mul(r, a)
    return r


def lam(a):
    return a & 1


# ---- sanity of the field: X is invertible, group order divides 255, no zero divisors
assert all(mul(a, b) != 0 for a in range(1, 256) for b in range(1, 256))
assert all(power(a, 255) == 1 for a in range(1, 256))
print("field: no zero divisors, a^255 = 1 for all nonzero a")

# ---- (1) the four packing elements
E = (1, 12, 120, 122)
bad = 0
for i in range(4):
    for j in range(4):
        for k in range(4):
            v = lam(mul(mul(E[i], E[j]), E[k]))
            if v != (1 if i == j == k else 0):
                bad += 1
print("fact 1: lam(e_i e_j e_k) = [i=j=k] on 64 triples, violations:", bad)
# linear independence over F_2 of the e_i
span = set()
for m in range(16):
    x = 0
    for i in range(4):
        if (m >> i) & 1:
            x ^= E[i]
    span.add(x)
print("fact 1: the 16 binary combinations of e_i are distinct:", len(span) == 16)

# ---- (2) tower
F4 = [a for a in range(256) if power(a, 4) == a]
F16 = [a for a in range(256) if power(a, 16) == a]
assert len(F4) == 4 and len(F16) == 16 and set(F4) <= set(F16)
omega = min(a for a in F4 if a not in (0, 1))
alpha = min(a for a in F16 if a not in F4)
beta = min(a for a in range(256) if a not in F16)
print("tower generators (omega, alpha, beta):", omega, alpha, beta)


def coords(big, small, theta):
    """dict x -> (x0, x1) with x = x0 + x1*theta, x0, x1 in small."""
    d = {}
    for x0 in small:
        for x1 in small:
            d[x0 ^ mul(x1, theta)] = (x0, x1)
    assert len(d) == len(big) and set(d) == set(big)
    return d


C16 = coords(list(range(256)), F16, beta)   # K over F_16
C4 = coords(F16, F4, alpha)                  # F_16 over F_4
C2 = coords(F4, [0, 1], omega)               # F_4 over F_2


def three(c):
    """the three 'evaluations' of x0 + x1*theta: at 0, at 1, at infinity."""
    return (c[0], c[0] ^ c[1], c[1])


def consts(theta):
    # (x0+x1 th)(y0+y1 th) = x0y0 (1+th) + (x0+x1)(y0+y1) th + x1y1 (th+th^2)
    return (1 ^ theta, theta, theta ^ mul(theta, theta))


K16, K4, K2 = consts(beta), consts(alpha), consts(omega)

# the 27 binary forms n[pqr](x) and the 27 constants
forms = []   # list of 256-entry tables with values in {0,1}
cst = []
for p in range(3):
    for q in range(3):
        for r in range(3):
            tab = []
            for x in range(256):
                a = three(C16[x])[p]
                b = three(C4[a])[q]
                c = three(C2[b])[r]
                tab.append(c)
            forms.append(tab)
            cst.append(mul(mul(K16[p], K4[q]), K2[r]))
print("number of terms:", len(forms))

# each form is F_2-linear
lin = all(t[x ^ y] == t[x] ^ t[y] for t in forms for x in range(256) for y in range(256))
print("all 27 forms are additive on K (checked on all pairs):", lin)

# bilinear identity xy = sum_c cst[c] n_c(x) n_c(y), all 65536 pairs
viol = 0
for x in range(256):
    for y in range(256):
        acc = 0
        for c in range(27):
            if forms[c][x] & forms[c][y]:
                acc ^= cst[c]
        if acc != mul(x, y):
            viol += 1
print("xy = sum_c C_c n_c(x) n_c(y) on all 65536 pairs, violations:", viol)

# third forms z -> lam(C_c z); trilinear identity
third = [[lam(mul(cst[c], z)) for z in range(256)] for c in range(27)]
lin3 = all(t[x ^ y] == t[x] ^ t[y] for t in third for x in range(256) for y in range(256))
print("third forms additive:", lin3)


def tri(x, y, z):
    s = 0
    for c in range(27):
        s ^= forms[c][x] & forms[c][y] & third[c][z]
    return s


v1 = sum(tri(1 << a, 1 << b, 1 << c) != lam(mul(mul(1 << a, 1 << b), 1 << c))
         for a in range(8) for b in range(8) for c in range(8))
print("lam(xyz) = 27-term formula on the 512 basis triples, violations:", v1)
random.seed(20261213)
v2 = 0
for _ in range(300000):
    x, y, z = random.randrange(256), random.randrange(256), random.randrange(256)
    if tri(x, y, z) != lam(mul(mul(x, y), z)):
        v2 += 1
print("lam(xyz) = 27-term formula on 300000 random triples, violations:", v2)
nz = sum(1 for c in range(27) if any(third[c]) and any(forms[c]))
print("terms with all three forms nonzero:", nz)

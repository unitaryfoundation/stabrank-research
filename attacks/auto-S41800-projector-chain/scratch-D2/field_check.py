# Referee D2, independent check of the F_256 facts used by S47910.
# Pure Python. Integers encode polynomials over F_2, bit i = coefficient of X^i.
MOD = 0b100011011  # X^8+X^4+X^3+X+1


def mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0x100:
            a ^= MOD
    return r


def lam(a):
    return a & 1


# 1. field: every nonzero element has an inverse, no zero divisors
for a in range(1, 256):
    prods = {mul(a, b) for b in range(1, 256)}
    assert 0 not in prods and len(prods) == 255 and 1 in prods, a
print("F_2[X]/(X^8+X^4+X^3+X+1): all 255 nonzero classes invertible -> field")
# associativity / distributivity spot check on all pairs with a third fixed set
for a in range(256):
    for b in range(256):
        assert mul(a, b) == mul(b, a)
for a in (3, 29, 87, 200, 255):
    for b in range(256):
        for c in (2, 77, 131, 254):
            assert mul(mul(a, b), c) == mul(a, mul(b, c))
            assert mul(a, b ^ c) == mul(a, b) ^ mul(a, c)

# 2. e = (1,12,120,122)
e = (1, 12, 120, 122)
bad = 0
for i in range(4):
    for j in range(4):
        for k in range(4):
            v = lam(mul(mul(e[i], e[j]), e[k]))
            if v != (1 if i == j == k else 0):
                bad += 1
print("lambda(e_i e_j e_k) = [i=j=k]: mismatches =", bad)
assert bad == 0
# packing consequence on all 2^12 bit triples
for x in range(16):
    fx = 0
    for i in range(4):
        if x >> i & 1:
            fx ^= e[i]
    for y in range(16):
        gy = 0
        for i in range(4):
            if y >> i & 1:
                gy ^= e[i]
        fg = mul(fx, gy)
        for z in range(16):
            hz = 0
            for i in range(4):
                if z >> i & 1:
                    hz ^= e[i]
            want = bin(x & y & z).count("1") & 1
            assert lam(mul(fg, hz)) == want
print("packing: lambda(f g h) = sum_i x_i y_i z_i on all 4096 inputs")


# 3. 27-term decomposition through F_2 < F_4 < F_16 < F_256 (Karatsuba)
def power(a, n):
    r = 1
    for _ in range(n):
        r = mul(r, a)
    return r


F4 = sorted(a for a in range(256) if power(a, 4) == a)
F16 = sorted(a for a in range(256) if power(a, 16) == a)
assert len(F4) == 4 and len(F16) == 16 and set(F4) <= set(F16)
towers = [[0, 1], F4, F16, list(range(256))]
print("F_4 =", F4, " |F_16| =", len(F16))


def decomp(level):
    """list of (A, B, c): A, B dicts field->bit (F_2-linear), c in field,
    with x*y = sum A[x] B[y] c on towers[level]."""
    if level == 0:
        return [({0: 0, 1: 1}, {0: 0, 1: 1}, 1)]
    k, L = towers[level - 1], towers[level]
    theta = min(a for a in L if a not in set(k))
    coord = {}
    for a0 in k:
        for a1 in k:
            coord[a0 ^ mul(a1, theta)] = (a0, a1)
    assert len(coord) == len(L)
    th2 = mul(theta, theta)
    out = []
    for (A, B, c) in decomp(level - 1):
        out.append(({x: A[coord[x][0]] for x in L},
                    {x: B[coord[x][0]] for x in L}, c ^ mul(c, theta)))
        out.append(({x: A[coord[x][1]] for x in L},
                    {x: B[coord[x][1]] for x in L}, mul(c, th2 ^ theta)))
        out.append(({x: A[coord[x][0] ^ coord[x][1]] for x in L},
                    {x: B[coord[x][0] ^ coord[x][1]] for x in L},
                    mul(c, theta)))
    return out


D = decomp(3)
print("number of terms:", len(D))
assert len(D) == 27
# linearity of every form
for (A, B, c) in D:
    for x in range(256):
        for b in range(8):
            assert A[x ^ (1 << b)] == A[x] ^ A[1 << b]
            assert B[x ^ (1 << b)] == B[x] ^ B[1 << b]
# bilinear identity on all 65536 pairs
for x in range(256):
    for y in range(256):
        s = 0
        for (A, B, c) in D:
            if A[x] and B[y]:
                s ^= c
        assert s == mul(x, y)
print("x*y = sum_q A_q(x) B_q(y) c_q on all 65536 pairs")
# third forms C_q(z) = lambda(c_q z); trilinear identity on a sample grid
C = [[lam(mul(c, z)) for z in range(256)] for (_, _, c) in D]
import random
random.seed(5)
for _ in range(200000):
    x, y, z = random.randrange(256), random.randrange(256), random.randrange(256)
    s = 0
    for q, (A, B, c) in enumerate(D):
        s ^= A[x] & B[y] & C[q][z]
    assert s == lam(mul(mul(x, y), z))
print("lambda(xyz) = sum of 27 products of F_2-linear forms: 200000 random triples OK")
rkA = len({tuple(A[1 << b] for b in range(8)) for (A, _, _) in D})
print("distinct first forms:", rkA, "(27 forms on an 8-dim space are dependent)")
print("ALL OK")

"""Exact and numerical checks for the cards S47903-S47911 (projector paper).

Pure Python, standard library only. Run from the repository root:
  uv run python scripts/run_capped.py --gib 1 --floor 10 \
      attacks/auto-S41800-projector-chain/verify_projector.py
Nothing here tests the planar stability input S47901 or the tower S47909.
"""
from fractions import Fraction as Fr
from itertools import product
from math import log2, sqrt

# ---------------------------------------------------------------- 1. geometry
def y(t):
    return sqrt(1 - t * t)

def L(x, b):
    return 1 - x * b - y(x) * y(b)

x, u, b = 0.6, 0.84, 0.5
W_u = 2 * (u + y(u))
lam = 4 * (1 - y(u)) / W_u
code_margin = 1 - log2(1 + 2 ** (-lam)) - 4 * L(x, u) / W_u
rate = ((1 - b) * 0.2035 - 2 * L(x, b)) / (1 + b)
print(f"lambda = {lam:.6f} (< 1: {lam < 1})")
print(f"L_x(u) = {L(x, u):.6f}, L_x(b) = {L(x, b):.6f}, W_u = {W_u:.6f}")
print(f"1 - log2(1+2^-lambda) - 4 L_x(u)/W_u = {code_margin:.6f} (> 0.2036)")
print(f"((1-b) 0.2035 - 2 L_x(b))/(1+b) = {rate:.6f} (> 0.0582)")
assert lam < 1 and code_margin > 0.2036 and rate > 0.0582
assert Fr(2035, 10000) / 2 == Fr(10175, 100000)
assert Fr(10175, 100000) / 4 == Fr(254375, 10000000)
assert Fr(582, 10000) / 4 == Fr(1455, 100000)
# widths: triangle 1 + b, rectangle 2 (x + y_x); x = 3/5 gives 8/5 and 14/5
assert Fr(1) + Fr(3, 5) == Fr(8, 5) and 2 * (Fr(3, 5) + Fr(4, 5)) == Fr(14, 5)

# ------------------------------------------------- 2. fixed-error parameters
lhs = 2.25 * log2(255) - 22356 / 6000
print(f"(9/4) log2 255 - 22356/6000 = {lhs:.6f} (> {0.10175 * 130:.4f})")
assert lhs > 0.10175 * 130
assert Fr(130) * Fr(582, 10000) / 22356 > Fr(1, 3000)
print(f"130*0.0582/22356 = {130 * 0.0582 / 22356:.9f} (> 1/3000 = {1 / 3000:.9f})")
for i in range(1, 6):
    uu = 16 ** i
    r, t = 130 * uu, 9 * uu // 2
    s = -(-r // 4)
    d = 32 * uu + s + t - 1
    P = 3 * d + 1
    assert 2 * s == 65 * uu and 2 * t == 9 * uu
    assert d == 69 * uu - 1 and P == 207 * uu - 2 and s + P <= 240 * uu
    assert 108 * P == 22356 * uu - 216
    assert d - s - t == 32 * uu - 1          # >= 2g - 1 when g <= 16u
print("tower parameters r=130u, t=9u/2: identities hold for u = 16..16^5")

# --------------------------------------------------- 3. phase polynomials
for a, bb, c in product((0, 1), repeat=3):
    assert 4 * a * bb * c == a + bb + c - (a ^ bb) - (a ^ c) - (bb ^ c) + (a ^ bb ^ c)
    # temporary AND: ancilla a, data bb, c
    assert a - (a ^ bb) - (a ^ c) + (a ^ bb ^ c) == (-2 + 4 * a) * bb * c
print("seven-T identity and four-T temporary-AND identity hold on all inputs")

# ------------------------------------------------------- 4. CCZ twirl, k = 1
def ccz(v):
    return [(-1) ** (i == 7) * a for i, a in enumerate(v)]

def xflip(v, bmask):
    return [v[i ^ bmask] for i in range(8)]

def zflip(v, e):
    return [(-1) ** bin(i & e).count("1") * a for i, a in enumerate(v)]

c1 = ccz([1] * 8)
for bmask, e in product(range(8), repeat=2):
    w = zflip(c1, e)
    tw = ccz(xflip(ccz(w), bmask))
    sgn = (-1) ** bin(bmask & e).count("1")
    assert tw == [sgn * a for a in w]
print("T_b = C X^b C acts on Z^e c_1 by (-1)^(b.e) for all b, e")

# ------------------------------------------------ 5. trace of partial swaps
k = 3
for dmask in range(1 << k):
    fixed = sum(1 for a in range(1 << k) for c in range(1 << k)
                if (a ^ c) & dmask == 0)
    assert fixed == 2 ** (2 * k - bin(dmask).count("1"))
print("tr S_d = 2^(2k-|d|) for k = 3")

# ------------------------------------------------------------- 6. GF(256)
MOD = 0x11B  # X^8 + X^4 + X^3 + X + 1

def mul(a, c):
    r = 0
    while c:
        if c & 1:
            r ^= a
        a <<= 1
        if a & 0x100:
            a ^= MOD
        c >>= 1
    return r

def power(a, n):
    r = 1
    for _ in range(n):
        r = mul(r, a)
    return r

# irreducible of degree 8 iff X^(2^8) = X and gcd conditions; here: X has
# multiplicative order dividing 255 and X^(2^4) != X, X^(2^2) != X, X^2 != X
X = 2
assert power(X, 255) == 1 and power(X, 16) != X and power(X, 4) != X
assert all(mul(a, c) != 0 for a in range(1, 256) for c in range(1, 256))
lam0 = lambda a: a & 1
e = (1, 12, 120, 122)
for i, j, l in product(range(4), repeat=3):
    assert lam0(mul(mul(e[i], e[j]), e[l])) == int(i == j == l)
print("GF(256) mod 0x11B is a field; lambda(e_i e_j e_k) = [i=j=k] for (1,12,120,122)")

# tower F_2 < F_4 < F_16 < F_256 and the 27-term bilinear algorithm
F4 = [a for a in range(256) if power(a, 4) == a]
F16 = [a for a in range(256) if power(a, 16) == a]
assert len(F4) == 4 and len(F16) == 16
om = next(a for a in F4 if a > 1)
th = next(a for a in F16 if a not in F4 and (mul(a, a) ^ a) in F4)
et = next(a for a in range(256) if a not in F16 and (mul(a, a) ^ a) in F16)
gens = [om, th, et]
basis = [mul(mul(om if i else 1, th if j else 1), et if l else 1)
         for l in (0, 1) for j in (0, 1) for i in (0, 1)]
coords = {}
for mask in range(256):
    v = 0
    for q in range(8):
        if mask >> q & 1:
            v ^= basis[q]
    coords[v] = mask
assert len(coords) == 256

def sym_mul(fa, fb, level):
    """fa, fb: lists of 2^level coordinate masks. Returns (maskx, masky, out)."""
    if level == 0:
        return [(fa[0], fb[0], 1)]
    h = len(fa) // 2
    g = gens[level - 1]
    cst = mul(g, g) ^ g
    a0, a1, b0, b1 = fa[:h], fa[h:], fb[:h], fb[h:]
    s0 = [p ^ q for p, q in zip(a0, a1)]
    s1 = [p ^ q for p, q in zip(b0, b1)]
    out = [(mx, my, mul(w, 1 ^ g)) for mx, my, w in sym_mul(a0, b0, level - 1)]
    out += [(mx, my, mul(w, cst)) for mx, my, w in sym_mul(a1, b1, level - 1)]
    out += [(mx, my, mul(w, g)) for mx, my, w in sym_mul(s0, s1, level - 1)]
    return out

terms = sym_mul([1 << q for q in range(8)], [1 << q for q in range(8)], 3)
assert len(terms) == 27
par = lambda m: bin(m).count("1") & 1
for a in range(256):
    ca = coords[a]
    for c in range(256):
        cc = coords[c]
        v = 0
        for mx, my, w in terms:
            if par(mx & ca) and par(my & cc):
                v ^= w
        assert v == mul(a, c)
print("x*y = sum of 27 products of binary linear forms (checked on all 65536 pairs)")
# trilinear form lambda(xyz) = sum_i alpha_i(x) beta_i(y) lambda(w_i z)
for a, c, z in product(basis, repeat=3):
    v = 0
    for mx, my, w in terms:
        if par(mx & coords[a]) and par(my & coords[c]):
            v ^= lam0(mul(w, z))
    assert v == lam0(mul(mul(a, c), z))
print("lambda(xyz) has a 27-term decomposition (checked on all basis triples)")
print("ALL CHECKS PASSED")

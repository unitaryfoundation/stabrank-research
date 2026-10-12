"""Round 30 route 01: pointwise check of the pi-adic level relations 2 and 3.

At one point x, the pieces through x are described by (lam, l, B, z):
level lam, odd digit l, quadric digit B, unit 1 + pi^3 z.  The value is
Y = sum pi^lam (1 + pi^3 z) i^(l + 2B).  Claims checked (D >= 3 form):
  digits 0, 1 of Y vanish  =>  digit 2 = alpha + h0 + q0 + h1 + a2   (mod 2)
  digits 0, 1, 2 vanish    =>  digit 3 = beta + p0 + e0 + q1 + (a2 + h2) + a3
where m0 = #I0, alpha = m0/2, h0 = #{I0: l}, a1 = #I1, beta = (h0 + a1)/2,
q0 = #{I0: B}, p0 = #{I0: l B}, e0 = #{I0: z odd}, h1 = #{I1: l},
q1 = #{I1: B}, a2 = #I2, h2 = #{I2: l}, a3 = #I3 (all mod 2).
Usage: uv run --with numpy python scripts/r30_01_levels.py [samples]
"""
import itertools
import random
import sys

PI = (1, 1)


def mul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def pipow(k):
    r = (1, 0)
    for _ in range(k):
        r = mul(r, PI)
    return r


IPOW = [(1, 0), (0, 1), (-1, 0), (0, -1)]
ZS = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (3, 2), (-1, 4)]


def digits(y, k=4):
    a, b = y
    out = []
    for _ in range(k):
        d = (a + b) & 1
        out.append(d)
        a -= d
        a, b = (a + b) // 2, (b - a) // 2
    return out


def value(pieces):
    y = (0, 0)
    for lam, l, B, z in pieces:
        unit = add((1, 0), mul(pipow(3), z))
        y = add(y, mul(mul(pipow(lam), unit), IPOW[(l + 2 * B) % 4]))
    return y


def predicted(pieces):
    cnt = lambda f: sum(1 for p in pieces if f(p))
    m0 = cnt(lambda p: p[0] == 0)
    h0 = cnt(lambda p: p[0] == 0 and p[1])
    a1 = cnt(lambda p: p[0] == 1)
    if m0 % 2 or (h0 + a1) % 2:
        return None, None
    alpha, beta = (m0 // 2) % 2, ((h0 + a1) // 2) % 2
    q0 = cnt(lambda p: p[0] == 0 and p[2])
    p0 = cnt(lambda p: p[0] == 0 and p[1] and p[2])
    e0 = cnt(lambda p: p[0] == 0 and (p[3][0] + p[3][1]) % 2)
    h1 = cnt(lambda p: p[0] == 1 and p[1])
    q1 = cnt(lambda p: p[0] == 1 and p[2])
    a2 = cnt(lambda p: p[0] == 2)
    h2 = cnt(lambda p: p[0] == 2 and p[1])
    a3 = cnt(lambda p: p[0] == 3)
    d2 = (alpha + h0 + q0 + h1 + a2) % 2
    d3 = (beta + p0 + e0 + q1 + a2 + h2 + a3) % 2
    return d2, d3


def check(pieces, stats):
    dg = digits(value(pieces))
    if dg[0] or dg[1]:
        return
    d2, d3 = predicted(pieces)
    stats["l2"] += 1
    if d2 != dg[2]:
        stats["bad2"] += 1
        return
    if dg[2]:
        return
    stats["l3"] += 1
    if d3 != dg[3]:
        stats["bad3"] += 1


def main():
    samples = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    stats = {"l2": 0, "bad2": 0, "l3": 0, "bad3": 0}
    small = [(lam, l, B, z) for lam in range(5) for l in (0, 1)
             for B in (0, 1) for z in ZS[:2]]
    for r in range(0, 5):
        for ms in itertools.combinations_with_replacement(small, r):
            check(ms, stats)
    print("exhaustive r<=4, z in {0,1}:", stats)
    full = [(lam, l, B, z) for lam in range(6) for l in (0, 1)
            for B in (0, 1) for z in ZS]
    rng = random.Random(1)
    for _ in range(samples):
        r = rng.randint(1, 9)
        check([rng.choice(full) for _ in range(r)], stats)
    print("after", samples, "random multisets (r<=9, all z):", stats)
    print("OK" if stats["bad2"] == 0 and stats["bad3"] == 0 else "FAIL")


if __name__ == "__main__":
    main()

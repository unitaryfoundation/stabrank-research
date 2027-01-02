"""Verify the rectangle ceilings in RECTANGLES.md using only integer arithmetic.

All scaled integers represent multiples of 2**(-64). The search for
multipliers uses a concave envelope. The proof only uses the final tests.
"""

from functools import cache
from math import comb, isqrt

S = 1 << 64
# Upper ceilings in units of 10**(-9).
CEILINGS = {
    3: 69463482,
    4: 75745710,
    5: 80744194,
    6: 86371230,
    7: 91012570,
    8: 94824762,
    9: 97641360,
    10: 100087305,
}


def check(condition, info):
    if not condition:
        raise ArithmeticError(info)


def ceil(a, b):
    return -(-a // b)


@cache
def loghi(n):
    # Lower bound on log2(1/n) by successive squaring, then negate.
    e = -n.bit_length()
    y = (S * S << -e) // n
    if y >= 2 * S * S:
        e += 1
        y //= 2
    for _ in range(64):
        y = y * y // (S * S)
        e *= 2
        if y >= 2 * S * S:
            y //= 2
            e += 1
    return -e


def roots():
    z = 2 * S
    for i in range(64):
        z = isqrt(z * S - 1) + 1
        yield 1 << (63 - i), z


POWERS = tuple(roots())


def exp2hi(x):
    e, r = divmod(x, S)
    ans = S
    for mask, y in POWERS:
        if r & mask:
            ans = ceil(ans * y, S)
    return (ans << e) if e >= 0 else ceil(ans, 1 << -e)


def Cscore(b, c, p, q):
    # f is increasing on [0,1/2]. Round its argument up and sqrt down.
    # Use the same (down-rounded) c throughout.
    m = min(S // 2, ceil(loghi(p * q), 2 * b))
    a = S + c
    f = ceil(a - m - isqrt(a * (a - 2 * m)), 2)
    check(0 <= f and 6 * f <= S, "curvature")
    return loghi(p), loghi(q), f


def score(b, c, params, z):
    lp, lq, f = params
    v = (S // 2 + z) * lp + (S // 2 - z) * lq - b * c * S
    x = ceil(v * S + b * (S * S - 4 * z * z) * f, S * S)
    return exp2hi(x)


def charge(p, q, P, Q):
    # Round a lower bound DOWN.
    d = P + Q - 1
    if p >= P or q >= Q:
        return min(S * d * p // P, S * d * q // Q, S * d)
    e = p + q - 1
    total = sum(
        min(p * comb(e, i), q * comb(e, i + 1)) * comb(d - e, Q - 1 - i)
        for i in range(max(0, Q - 1 - (d - e)), min(e, Q - 1) + 1)
    )
    return S * total // comb(d - 1, Q - 1)


def multipliers(corners, targets):
    # Slopes of the least concave majorant at the outer corners.
    stack = [(0, 1, 0, None)]
    for p, q in corners:
        v = targets[p, q]
        while True:
            P, Q, V, s = stack[-1]
            k = (v * Q - V * q) // (p * Q - P * q)
            if s is None or s > k:
                break
            stack.pop()
        stack.append((p, q, v, k))
    result = {}
    previous = 0
    for p, q, _, k in stack[:0:-1]:
        if k > previous:
            result[p, q] = ceil((k - previous) * p, p + q - 1) + 8
            previous = k
    # Retain slack at very small rectangles and exact endpoints.
    D = corners[-1][0]
    for pq in ((1, D), (D, 1)):
        result[pq] = result.get(pq, 0) + 32
    return result


def verify(b, n):
    D = 1 << b
    c = S * n // 10**9
    shapes = [(p, q) for p in range(1, D + 1) for q in range(1, D // p + 1)]
    corners = [(p, q) for p, q in shapes if (p + 1) * q > D and p * (q + 1) > D]
    params = {s: Cscore(b, c, *s) for s in shapes}
    values = {r: [charge(*s, *r) for s in shapes] for r in corners}
    knots = [0] + [S >> k for k in range(17, 0, -1)]
    costs = []
    for z in knots:
        targets = {s: score(b, c, params[s], z) for s in shapes}
        bids = multipliers(corners, targets)
        check(all(x >= 0 for x in bids.values()), "negative weight")
        lhs = [0] * len(shapes)
        for r, x in bids.items():
            lhs = [a + x * v for a, v in zip(lhs, values[r])]
        for i, s in enumerate(shapes):
            check(lhs[i] >= targets[s] * S, ("point", b, z, s, lhs[i], targets[s] * S))
        costs.append(sum(bids.values()))
    for i, z in enumerate(knots[:-1]):
        gap = knots[i + 1] - z
        worst = max(costs[i], costs[i + 1])
        check(worst * exp2hi(ceil(b * gap**2, 6 * S)) <= S * S, ("gap", b, z, worst))
    print(
        f"b={b}  ceiling 0.{n:09d}  {len(shapes)} shapes, {len(corners)} columns, {len(knots)} nodes"
    )
    return len(shapes) * len(knots)


def conversion():
    # z - (x xor z) - (y xor z) + (x xor y xor z) modulo 8.
    for x in range(2):
        for y in range(2):
            for z in range(2):
                check(
                    (z - (x ^ z) - (y ^ z) + (x ^ y ^ z) + 2 * x * y - 4 * x * y * z)
                    % 8
                    == 0,
                    "phase",
                )


if __name__ == "__main__":
    conversion()
    print(sum(verify(b, v) for b, v in CEILINGS.items()), "pointwise tests")

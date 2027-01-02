"""Finite check for SIX-BINARY.md. All scores are in tenths."""

from functools import cache
from itertools import product
from math import comb


def check(ok, item):
    if not ok:
        raise ArithmeticError(item)


@cache
def projections(n, k, m):
    if not m or k < 0 or k > n:
        return 0
    if k == 0:
        return 1
    # Split a set of m distinct words on its last coordinate.
    vals = []
    for a in range((m + 1) // 2, min(m, 1 << (n - 1)) + 1):
        b = m - a
        vals.append(
            projections(n - 1, k, a)
            + projections(n - 1, k - 1, a)
            + projections(n - 1, k - 1, b)
        )
    return min(vals)


def shadow(m):
    return min(projections(5, 3, j) + projections(5, 3, m - j) for j in range(m + 1))


def pairs(d):
    # Ranks on a set with input dimension d and on its complement.
    e = 64 // d
    for x, y in product(range(d // 2 + 1, 2 * d + 1), range(e // 2 + 1, 2 * e + 1)):
        if x == 2 * d or y == 2 * e or (2 * x >= 3 * d and 2 * y >= 3 * e):
            yield x, y


@cache
def possible(p, q, f, d, m, e):
    """All permitted evaluation ranks from q to p. Here d is the product of the remaining input dimensions."""
    ans = []
    for r in range(min(p, q) + 1):
        if 3 * r < p + q or d * (q - r) < m or p - r > d * e:
            continue
        for h in (1, 2, 3):
            loss = h * e
            if loss >= 32:
                continue
            short = max(0, p - r - (3 * r - p - q) // h)
            bound = p - 2 * short
            a, b = 32 // d, 2 * d
            if bound * b < 32 - loss:
                break
            deficit = min(4 * (a - bound), 2 * a - bound)
            if deficit * (2 * b - f) > 8 * loss:
                break
        else:
            ans.append(r)
    return tuple(ans)


def local():
    inf = 10**6
    scores = {}
    orientations = tuple(pairs(8))
    shadow_cost = [shadow(m) for m in range(16)]
    check(shadow_cost[10:] == [47, 50, 51, 54, 55, 56], shadow_cost)
    count = 0
    for v in range(17, 64):
        for a in range((v + 34) // 3, min(v, 32) + 1):
            m, e = 32 - a, v - a
            for x, y in pairs(4):
                for w, z in orientations:
                    # w is the rank on the triple containing i.
                    left = possible(x, w, y, 8, m, e)
                    right = possible(z, y, w, 4, m, e)
                    if not left or not right:
                        continue
                    count += len(left) * len(right)
                    base = 58 + 6 * v + 15 * (x + y) + 10 * (z + w)
                    cost = 10 * base
                    if m >= 10:
                        # The smallest right rank gives the largest possible kernel.
                        cost += 7 * (shadow_cost[m] - 10 * min(m, y - min(right)))
                    for j in range(3):
                        if (j and y < 13) or (j < 2 and x < 4):
                            continue
                        key = (int(v >= 25), j, w, z)
                        scores[key] = min(scores.get(key, inf), cost)
    print("Local cases", count)

    def subtotal(i, w, z):
        total = 0
        if i:
            total += i * scores.get((1, i - 1, w, z), inf)
        if i < 3:
            total += (3 - i) * scores.get((0, i, w, z), inf)
        return total

    return [
        [
            min(subtotal(i, w, z) + subtotal(j, z, w) for w, z in orientations)
            for i in range(4)
        ]
        for j in range(4)
    ]


def run():
    table = local()
    print("Two triples")
    for row in table:
        print(*row)
    vals = []
    for n in range(7):
        # Count each of the ten partitions twice.
        v = sum(
            comb(n, i) * comb(6 - n, 3 - i) * table[i][n - i]
            for i in range(4)
            if 0 <= n - i <= 3
        )
        check(v > 1200 * 729, (n, v))
        vals.append(v)
    print("Lower bounds times 1200", *vals)
    print("PASS")


if __name__ == "__main__":
    run()

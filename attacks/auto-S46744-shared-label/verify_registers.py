"""Finite checks for REGISTERS.md. Only integer arithmetic is needed."""

from itertools import permutations
from math import isqrt


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def edges(n, k):
    # Equitable parts give the most cross pairs.
    q, r = divmod(n, k)
    return (n * n - q * q * (k - r) - (q + 1) ** 2 * r) // 2


def minimum(s):
    n = isqrt(8 * s * (s - 1) + 1)
    v = (3 + n) // 2
    return v + int(v * v - 3 * v + 2 * s + 2 < 2 * s * s)


def dimensions():
    # Compare the closed bound with a direct sum over primitive corners.
    best = [0]
    for s in range(1, 201):
        k = next(m for m in range(s + 1, 2 * s + 1) if edges(m, s) >= s * s - 1)
        check(k == minimum(s), "quadratic formula")
        check(
            (2 * k - 1) ** 2 > 8 * s * s and (k - 1) ** 2 < 2 * s * s + 2 * k,
            "bounds on the ceiling",
        )
        best.append(min(best[s - d] + minimum(d) for d in range(1, s + 1)))
        check(best[-1] == k, "splitting corners")
    check(all(5 * minimum(s) >= 8 * s for s in (1, 2, 3, 4, 5, 6, 8)), "1.6")
    check(all(2 * minimum(s) >= 3 * s for s in range(1, 15)), "1.5")
    gaps = []
    for s in range(1, 151):
        for r in range(s, 150 // s + 1):
            base = minimum(s) * r + minimum(r) * s - 3 * s * r
            if s * r < 150:
                check(base >= 0, "small wire product")
            for p in range(s + 1, 2 * s):
                q, rem = divmod(2 * r * s, p)
                if rem:
                    continue
                diff = r * max(p, minimum(s)) + s * max(q, minimum(r)) - 3 * s * r
                if diff < 0:
                    gaps.append((s, r, p, q, diff))
    check(gaps == [(10, 15, 15, 20, -5)], "first arithmetic gap")
    check(8 * 6**2 < 17**2 and 8 * 5**2 > 14**2, "integer deficit")
    print("Primitive corner counts through 200. First gap", gaps[0])


def hom(dim, p, u, change):
    # T_i has dimensions p by q, T_j has u by v. Both are coordinate
    # permutations. Eliminate X and Y from equation (8). Each scalar equality
    # is a variable identification or sets one variable to zero.
    q = dim // p
    v = dim // u
    zero = p * u + v * q
    parent = list(range(zero + 1))

    def find(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def equal(x, y):
        parent[find(x)] = find(y)

    for row, permuted in enumerate(change):
        i, j = divmod(row, q)
        a, b = divmod(permuted, v)
        for k in range(p):
            equal(k * u + a, p * u + b * q + j if k == i else zero)
        for k in range(v):
            if k != b:
                equal(p * u + k * q + j, zero)
    return len({find(x) for x in range(zero + 1)}) - 1


def intertwining():
    n = 0
    for dim in range(1, 8):
        ds = [d for d in range(1, dim + 1) if dim % d == 0]
        for p in ds:
            for u in ds:
                seen = 0
                for change in permutations(range(dim)):
                    d = hom(dim, p, u, change)
                    check(d * p <= u, "stacked image")
                    seen = max(seen, d)
                    n += 1
                if u % p == 0:
                    check(seen * p == u, "divisible dimensions")
    print(n, "pairs with arbitrary relative permutation through dimension seven")
    # A nontrivial off-diagonal block can have more than one parameter.
    for p in range(1, 7):
        for v in range(1, 7):
            for h in range(1, 7):
                dim = p * h * v
                check(hom(dim, p, p * h, range(dim)) == h, "nested factors")
    print("216 nested-factor tests attain the block estimate.")


if __name__ == "__main__":
    dimensions()
    intertwining()

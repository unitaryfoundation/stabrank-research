"""Exact tests of UNITARY.md using Gaussian integers and a modular rank lower bound.

From the repository root run through scripts/run_capped.py. No dependencies.
"""

import argparse
import itertools
import random
from fractions import Fraction

PRIME = 65537  # 256^2 = -1 mod PRIME


def check(ok, *details):
    if not ok:
        raise ArithmeticError(details)


def gram(rows):
    """Return squared Frobenius norm of the row Gram matrix, exactly."""
    total = 0
    for i, row in enumerate(rows):
        for j in range(i + 1):
            other = rows[j]
            a = b = 0
            for k, (x, y) in row.items():
                if k in other:
                    u, v = other[k]
                    a += x * u + y * v
                    b += x * v - y * u
            total += (1 if i == j else 2) * (a * a + b * b)
    return total


def rank_lower(rows):
    """Nonzero minors in the residue field lift to nonzero Gaussian integers."""
    pivots = {}
    for entries in rows:
        row = {k: (x + 256 * y) % PRIME for k, (x, y) in entries.items()}
        while row:
            k = min(row)
            v = row.pop(k)
            if not v:
                continue
            if k not in pivots:
                t = pow(v, -1, PRIME)
                pivots[k] = {i: t * z % PRIME for i, z in row.items()}
                break
            for i, z in pivots[k].items():
                row[i] = (row.get(i, 0) - v * z) % PRIME
    return len(pivots)


def compare(b, l, d, r, yy, xx, scale=1):
    w = Fraction(b * yy, l * d * d * scale**2) - 1
    u = Fraction(b * xx, d * l * l * scale**2) - 1
    v = b * b - 1 - w
    check(0 <= u <= v <= b * b - 1)
    check((b * r - l) * b * b * r >= 2 * l * (v * r + b * l * u), b, l, d, r, w, u)
    return w


def matrix_test(U, b, l):
    # Rows of W with unnormalized entries (real, imaginary).
    n = len(U)
    c = n // b
    d = n // l
    check(b * c == n == d * l)
    scale = sum(a * a + h * h for a, h in U[0].values())
    # Equal row norms and equality in the diagonal lower bound imply unitarity.
    check(
        scale > 0
        and all(sum(a * a + h * h for a, h in row.values()) == scale for row in U)
    )
    check(gram(U) == n * scale**2)
    MY = [{} for _ in range(b * l)]
    MX = [{} for _ in range(b * d)]
    for q, row in enumerate(U):
        y, x = divmod(q, d)
        for t, z in row.items():
            i, j = divmod(t, c)
            MY[y * b + i][x * c + j] = z
            MX[x * b + i][y * c + j] = z
    compare(b, l, d, rank_lower(MY), gram(MY), gram(MX), scale)


def matrices(rng):
    count = 0
    for n in (4, 6, 8, 12, 16, 18, 24):
        p = list(range(n))
        rng.shuffle(p)
        v = [(rng.randrange(-2, 3), rng.randrange(-2, 3)) for _ in p]
        s = sum(x * x + y * y for x, y in v)
        samples = [[{i: (1, 0)} for i in range(n)], [{i: (0, 1)} for i in p]]
        # A dense complex reflection followed by a row permutation.
        samples.append(
            [
                {
                    j: ((i == j) * s - 2 * (x * u + y * w), 2 * (x * w - y * u))
                    for j, (u, w) in enumerate(v)
                }
                for i in p
                for x, y in [v[i]]
            ]
        )
        for U in samples:
            for b in range(2, n + 1):
                for l in range(1, n + 1):
                    if n % b == 0 and n % l == 0:
                        matrix_test(U, b, l)
                        count += 1
    return count


def permutation_ranks(a, S):
    # The tuple a sends a computational basis index to the pair (b,c)
    # encoded with b in the least significant position.
    rows = {}
    for x, v in enumerate(a):
        y = (x & S) * 2 + (v & 1)
        k = (x & ~S, v >> 1)
        rows.setdefault(y, set()).add(k)
    # Distinct column vectors have at most two ones, and a pair joins
    # opposite b values. Negating all b=1 rows gives an oriented incidence
    # matrix with possible singletons. Its rank is the same modulo two.
    indices = {}
    pivots = {}
    total = 0
    for i, t in enumerate(rows.values()):
        total += len(t) ** 2
        for j, h in enumerate(rows.values()):
            if j >= i:
                break
            total += 2 * len(t & h) ** 2
        r = sum(1 << indices.setdefault(k, len(indices)) for k in t)
        while r:
            q = r.bit_length()
            if q not in pivots:
                pivots[q] = r
                break
            r ^= pivots[q]
    return len(pivots), total


def perm_test(a):
    N = len(a)
    n = N.bit_length() - 1
    check(sorted(a) == list(range(N)) and N == 1 << n)
    table = [permutation_ranks(a, S) for S in range(N)]
    w = []
    for S, (r, g) in enumerate(table):
        l = 1 << S.bit_count()
        w.append(compare(2, l, N // l, r, g, table[S ^ (N - 1)][1]))
    # Recover the whole Pauli support distribution by inclusion-exclusion.
    for i in range(n):
        for S in range(N):
            if (S >> i) & 1:
                w[S] -= w[S ^ (1 << i)]
    check(w[0] == 0 and sum(w) == 3 and min(w) >= 0)
    mass = sum(x for S, x in enumerate(w) if S.bit_count() >= 3)
    value = sum(r for r, _ in table)
    check(54 * (value - 3**n) >= 3**n * mass)
    check((value == 3**n) == any(table[1 << i][0] == 1 for i in range(n)))
    return value == 3**n


def main():
    print(
        "Largest exact matrix test has 576 rows and 576 entries in total. "
        "Permutation tables have at most 128 rows.",
        flush=True,
    )
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--all", action="store_true", help="include every 3-qubit permutation"
    )
    args = parser.parse_args()
    rng = random.Random(246)
    print("Gaussian integer cuts", matrices(rng), flush=True)
    for n in range(1, 8):
        p = list(range(1 << n))
        if n <= 2 or (n == 3 and args.all):
            examples = itertools.permutations(p)
        else:

            def sample(p=p):
                yield tuple(p)
                for _ in range(24):
                    rng.shuffle(p)
                    yield tuple(p)

            examples = sample()
        hits = 0
        for count, perm in enumerate(examples, 1):
            hits += int(perm_test(perm))
        print("n", n, "permutations", count, "equality", hits, flush=True)


if __name__ == "__main__":
    main()

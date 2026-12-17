"""A first-moment bound for random lifts of the port graph.
Use only integers and rational numbers. The largest matrix is 4 by 4.
"""

from fractions import Fraction as F
from itertools import product

from cycles import RAW, TURN, certify, counts, require

# Port order A_left, B_left, A_right, B_right per pair.
# The first four pairs lack B on their left side. Consecutive entries
# of MATCH are paired with one another.
MATCH = (
    3,
    42,
    41,
    12,
    29,
    24,
    44,
    46,
    4,
    33,
    6,
    19,
    43,
    14,
    26,
    38,
    23,
    2,
    40,
    15,
    16,
    25,
    36,
    31,
    35,
    10,
    0,
    21,
    39,
    34,
    7,
    20,
    17,
    8,
    32,
    37,
    30,
    45,
    18,
    27,
    22,
    11,
    47,
    28,
)
T = ((0, 30, 9, 18), (48, 0, 18, 36), (9, 18, 0, 30), (18, 36, 48, 0))

DOUBLE = ((4, 8), (8, 12))


def log_bounds(n):
    """Enclose ln n by the first 24 terms of 2*atanh((n-1)/(n+1)).
    Reduce the argument to [1,2] by powers of two.
    """
    n = F(n)
    require(n >= 1, "log argument")
    if n > 2:
        k = 0
        while n > 2:
            k += 1
            n /= 2
        return tuple(a + k * b for a, b in zip(log_bounds(n), log_bounds(2)))
    z = (n - 1) / (n + 1)
    a = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(24))
    return a, a + 2 * z**49 / (49 * (1 - z * z))


def check_pairs():
    certify()

    # A local transition goes from incoming i to outgoing j.
    # The unused port 0 carries a shift of 1, with left digit - right digit = 1.
    def visit(i):
        return TURN[2, 1] if i % 2 == 0 else TURN[1, 2]

    ordinary = counts(RAW, RAW)
    require(ordinary == 189, "unmarked")
    for i, j in product(range(4), repeat=2):
        if i == j:
            val = 0
        elif i // 2 == j // 2:
            val = counts(visit(i), RAW) if i < 2 else counts(RAW, visit(i))
        else:
            val = len(TURN[0, 1 + i % 2]) * len(TURN[1 + j % 2, 0])
        require(val == T[i][j], ("one visit", i, j, val))
    margins = []
    for i, k in product((0, 1), (2, 3)):
        j, l = i ^ 1, k ^ 1
        actual = ordinary * counts(visit(i), visit(k))
        require(actual == 189 * DOUBLE[i][k - 2], "two-visit count")
        bound = T[i][j] * T[k][l] + T[i][l] * T[k][j]
        require(actual <= bound, ("two visits", i, k))
        margins.append(bound - actual)
    print("Two-visit margins", margins)


def check_walks():
    check_pairs()
    active = [j for j in range(48) if j not in (1, 5, 9, 13)]
    require(sorted(MATCH) == active, "template")
    mate = {x: MATCH[h ^ 1] for h, x in enumerate(MATCH)}
    w = {j: 10**6 for j in active}
    for _ in range(2048):
        u = {}
        for i in active:
            base = i - i % 4
            size = sum(
                k * w[mate[base + j]]
                for j, k in enumerate(T[i % 4])
                if base + j in mate
            )
            u[i] = (size + 62) // 63
        w = u
    print("Maximum after 2048 steps", max(w.values()))
    require(max(w.values()) <= 604949, "walk bound")
    require(189**12 == 3**22 * (21**6 * 3) ** 2 and 20 * 6 + 4 * 8 == 152, "count")
    require(
        log_bounds(21**12 * 9)[1] < 152 * F(367616672, 10**9) * log_bounds(2)[0],
        "face exponent",
    )
    print("12 pairs: c_F < 0.367616672")


if __name__ == "__main__":
    check_walks()

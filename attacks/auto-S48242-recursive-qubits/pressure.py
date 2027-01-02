"""Rational check of the local estimates in PAIRS.md for 13 pairs.
The largest matrices are 4 by 4. No floating point comparison is used.
"""

from fractions import Fraction as F

from pairs import DOUBLE, T, check_pairs, log_bounds, require

# Each two consecutive entries of EDGE form an external edge.
EDGE = [
    45,
    24,
    40,
    43,
    48,
    21,
    6,
    29,
    31,
    8,
    42,
    3,
    11,
    34,
    39,
    28,
    26,
    37,
    12,
    35,
    36,
    17,
    20,
    22,
    23,
    18,
    33,
    14,
    2,
    15,
    50,
    16,
    30,
    47,
    7,
    32,
    51,
    38,
    46,
    49,
    19,
    44,
    10,
    27,
    4,
    25,
    0,
    41,
]
# The four missing ports have tilt zero.
TILTS = [
    14123026,
    0,
    12610271,
    5460631,
    27582329,
    0,
    22441433,
    8311737,
    28169532,
    0,
    22962844,
    7580634,
    19977794,
    0,
    16249678,
    5958284,
    22715145,
    15398846,
    27007081,
    13884736,
    26143771,
    18430164,
    26156420,
    18410897,
    25435300,
    6624709,
    24421718,
    8696240,
    24126358,
    9188294,
    25461120,
    6399870,
    17548124,
    6612788,
    18183670,
    4827718,
    24386719,
    11238747,
    24299539,
    11554510,
    10821942,
    3489294,
    10191112,
    4594906,
    25751171,
    10131274,
    25803717,
    10112944,
    26990178,
    13867157,
    22574938,
    15556845,
]
RHO = F(1014591, 10**6)


def positive_def(matrix):
    """Eliminate one row and column at a time, checking every pivot."""
    while matrix:
        y = matrix[0]
        require(y[0] > 0, "pivot")
        m = range(1, len(matrix))
        matrix = [[matrix[i][j] - y[i] * y[j] / y[0] for i in m] for j in m]


def bound_row(M, d, rho=RHO):
    # ||M||_2 < rho and d*rho <= 1/2.
    require(rho > 1 and 0 <= d and d * rho <= F(1, 2), "quartic and cubic")
    positive_def(
        [
            [
                rho**2 * (i == j) - sum(u * v for u, v in zip(M[i], M[j]))
                for i in range(4)
            ]
            for j in range(4)
        ]
    )
    caps = []
    for i, row in enumerate(M):
        m = max(sum(t * t for t in row), sum(w[i] ** 2 for w in M))
        caps.append(m / (1 + m))
    require(max(caps) < F(1, 2), "port cap")
    # A majorizing vector is obtained by filling the largest caps first.
    rem = F(1)
    L = F(0)
    for cap in sorted(caps, reverse=True):
        t = min(cap, rem)
        rem -= t
        L += t * t
    require(rem == 0, "caps")
    g = (1 - L) / 2 - rho**2 / 4 - d / 8
    require(g > 0, "quadratic")

    def enough(e):
        return e >= 0 and (rho - 1 <= e or (rho - 1 - e) ** 2 <= 4 * g * e)

    p = 10**8
    low, high = 0, p
    while high - low > 1:
        mid = (low + high) // 2
        if enough(F(mid, p)):
            high = mid
        else:
            low = mid
    e = F(high, p)
    require(enough(e), "local upper bound")
    return 1 + e


def pressure():
    check_pairs()
    active = [j for j in range(52) if j not in (1, 5, 9, 13)]
    require(sorted(EDGE) == active and len(TILTS) == 52, "template")
    require(
        all(x >= 0 and (x > 0) == (j in active) for j, x in enumerate(TILTS)), "tilts"
    )
    pi = {a: EDGE[i ^ 1] for i, a in enumerate(EDGE)}
    A = [F(x, 10**7) for x in TILTS]
    W = F(1)
    for i in range(13):
        U = [A[j] for j in range(4 * i, 4 * i + 4)]
        V = [1 / A[pi[j]] if j in pi else F(0) for j in range(4 * i, 4 * i + 4)]
        M = [
            [F(t, 63) * U[j] * V[l] for l, t in enumerate(row)]
            for j, row in enumerate(T)
        ]
        d = max(
            F(t, 21) * U[j] * V[j ^ 1] * U[l + 2] * V[(l ^ 1) + 2]
            for j, row in enumerate(DOUBLE)
            for l, t in enumerate(row)
        )
        W *= bound_row(M, d)
    cap = F(101056, 100000)
    require(W < cap, "product of local bounds")
    require(
        13 * 6 * 2 + 4 * 2 == 164 and 189**13 == 3**24 * 9 * 21**13,
        "physical width and word count",
    )
    require(
        log_bounds(21**13 * 9)[1] + log_bounds(cap)[1] / 2
        < 164 * F(367547, 10**6) * log_bounds(2)[0],
        "face rate",
    )
    print("Product of squared bounds < 1.01056. 13 pairs: c_F < 0.367547")
    return W


if __name__ == "__main__":
    pressure()

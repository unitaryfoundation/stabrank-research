"""Check SPLIT.md, including both tails. Requires python-flint."""

import json
from fractions import Fraction as Q
from pathlib import Path

import verify_entropy as e
from verify_coupling import coupled
from verify_entropy import ONE, SMALL, A, Poly, charge, dec, ln, old, require, terms

MARKS = [
    [
        1,
        2,
        7,
        14,
        22,
        29,
        34,
        38,
        40,
        42,
        56,
        57,
        62,
        63,
        76,
        78,
        86,
        87,
        96,
        99,
        100,
        107,
        109,
        110,
        118,
        125,
    ],
    [
        2,
        4,
        6,
        14,
        19,
        22,
        33,
        41,
        46,
        54,
        56,
        60,
        63,
        77,
        79,
        81,
        84,
        86,
        87,
        90,
        97,
        114,
        124,
    ],
]
X = old.circle_pair(10619, 36794)
RHO = Q(16194133, 10**8)


def factors(D, g, steps, probs, prof, q, z):
    a, b = ONE, ONE
    for p, step, r in zip(dec(probs), steps, g, strict=True):
        require(0 <= p < 1, "tail probability")
        a = (
            -step
            * ln((1 - p) * (-ln(a) / step).exp() + p * ((128 - D) * r / step).exp())
        ).exp()
        b *= (-step * ln(1 - p)).exp()
    c = [b * f * (k * z).exp() for k, f in enumerate(terms(prof, D, q))]
    c[0] += a
    return c


def tail(row, profs):
    l, r, angles, raw, prob = row
    steps = SMALL if len(angles) > 1 else []
    q, g, target = charge(angles, steps)
    z = A(raw) / 10**9

    def passall(left, right, depth):
        # Projective coordinates with nonnegative coefficients.
        v = Poly([left[0], right[0]])
        u = Poly([left[1], right[1]])
        rhs = (u * u + v * v) ** 598 * (598 * target).exp()
        lhs = Poly([1])
        for D, t, p, pr in zip((26, 23), (z, -z), prob, profs, strict=True):
            coeff = factors(D, g, steps, p, pr, q, t)
            F = sum((a * v**k * u ** (D - k) for k, a in enumerate(coeff)), Poly([]))
            lhs *= F ** (598 // D)
        if all(lhs[i] < rhs[i] for i in range(1197)):
            return 1
        require(depth < 12, ("polynomial", l, r, left, right))
        a, b = left
        c, d = right
        mid = (a + c, b + d)
        return passall((2 * a, 2 * b), mid, depth + 1) + passall(
            mid, (2 * c, 2 * d), depth + 1
        )

    return passall((l, 10**6), (r, 10**6) if r else (10**6, 0), 0)


def proof(profs):
    b, y = old.circle_pair(2963, 11243)
    x, w = X
    c = ((1 - b) * RHO / 2 - 2 * (1 - x * b - w * y)) / (3 * (1 + b))
    require(
        c == Q(321298221413734557483, 36995929413928286500000)
        and c > Q(868469116, 10**11),
        "T rate",
    )
    print("T exponent", c, float(c))
    e.DL, e.DR = 26, 23
    e.X, e.RHO = X, RHO
    e.DA, e.DS, e.DT = [A(i) / 1000 for i in (56, 61, 99)]
    e.VARIANCE = A(83) / 10
    data = json.loads(Path(__file__).with_name("split.json").read_text())
    rows = data["tails"]
    require(len(rows) == 22, "tail intervals")
    pieces = 0
    for a, b, section in [(0, 669000, rows[:15]), (860000, 0, rows[15:])]:
        pos = a
        for row in section:
            require(
                pos == row[0] and (pos < row[1] or row[1] == b == 0), "tail endpoints"
            )
            pieces += tail(row, profs)
            pos = row[1]
        require(pos == b, "last endpoint")
    require(pieces == 23, "tails")
    print("tail pieces", pieces)
    pos = 669000
    tests = pivots = choices = 0
    for row in data["central"]:
        apply = 767000 <= pos <= 818000
        margins = e.check_row(pos, row, profs, coupled if apply else None)
        if margins is not None:
            require(all(10**7 * x > 1 for x in margins), ("interval", pos))
            pivots += len(margins)
            tests += 8
            choices += int(apply)
        else:
            tests += 1
        pos = row[0]
    require(
        pos == 860000
        and (len(data["central"]), tests, pivots, choices) == (66, 507, 126, 27),
        "interval coverage",
    )
    print(
        "middle intervals, exterior tests, quadratic forms, coupled rows",
        len(data["central"]),
        tests,
        pivots,
        choices,
    )


if __name__ == "__main__":
    require([len(m) for m in MARKS] == [26, 23], "degrees")
    proof([old.fixed_profile(m) for m in MARKS])
    print("PASS")

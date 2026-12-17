"""Verify Section 38 with general directions and mixed mask sizes."""

from fractions import Fraction as Q
from itertools import pairwise
from math import comb

import verify_controls as base
from verify_controls import (
    ENDPOINTS,
    SHARE,
    R,
    both,
    check,
    cross,
    inputs,
    p,
    v,
    w,
)

GOAL = 2670622900
PRICE = Q(1421988277871453547385995025163317189338954082153, 22314115516810000000000000)


def excluded(ms):
    # Meeting any mask on any of the three endings is equivalent to
    # meeting one on the A ending. Project the masks to the prefix.
    rows = p.histogram(24, [e & (2**24 - 1) for e in ms])
    out = {}
    for (t, _, _), ways, h in ENDPOINTS:
        count = sum(rows[h])
        signs, r = divmod(ways, comb(24, h))
        check(not r and count <= comb(24, h), "affected prefixes")
        out[t] = count * signs
    return out


def mixed_table(ms):
    check(ms and len(ms) == len(set(ms)), "distinct masks")
    fees = [0, Q(), Q()]
    for e in ms:
        # Check alternation on each residual path separately.
        check(1 < e.bit_count() < 25 and 0 < e < 1 << 25, "mask")
        free = [i for i in range(25) if not (e >> i) & 1]
        check(all((y - x) % 2 for x, y in pairwise(free)), "alternation")
        for i in (1, 2):
            fees[i] += p.cost(len(free), i, R)
    hist = p.histogram(25, ms)
    for h, row in enumerate(hist):
        check(sum(row) <= comb(25, h), "position sets")
        check(
            sum(i * b for i, b in enumerate(row, 1))
            == sum(comb(25 - e.bit_count(), h) for e in ms),
            "total hits",
        )
    return hist, excluded(ms), fees


def verify():
    direct, rows, states = both.verify(return_counts=True)
    base.discounts()
    lists, changes, tests = inputs("mixed_masks")
    check(v.ints([lists, changes, tests]), "integer certificate")
    check(len(lists) == 80 and len(changes) == 532, "control changes")
    check(
        list(map(len, tests)) == [30, 44, 45, 45, 43, 43, 41, 40, 1],
        "multiplier stages",
    )
    data, prefixes, initial, savings = base.rebuild(
        lists, changes, mixed_table, 15546686596278250045416, general=True
    )
    check(sum(savings.values()) == 15546686596278250044688, "rounded product credits")
    masks, controls = base.outside(excluded, 2578673807058226801493606400000000)
    check(
        initial - masks
        == Q(222963364918795170388002154268221851410779, 3486580549501562500),
        "revised starting cost",
    )
    product = {j: int(SHARE * value) + savings[j] for j, value in rows.items()}
    single = {k: int(SHARE * value) + prefixes.get(k, 0) for k, value in states.items()}
    print("All product deductions", sum(product.values()))
    table, values, lower = p.strengthen(cross.deduct(data, product), single)
    w.verify_tests(table, values, lower, tests, GOAL)
    price = initial - masks - SHARE * direct - controls - Q(GOAL * 3**48, 10**12)
    check(price == PRICE, "final cost")
    lo, hi = v.base.ln(Q(2))
    c = Q("0.394553642332")
    check(v.base.ln(price / 2**75)[1] < (192 * c - 75) * lo, "first branch")
    t = v.base.ln(price * R**2 / 2**76)
    check(
        (194 * Q("0.394553642331") - 76) * hi < t[0] and t[1] < (194 * c - 76) * lo,
        "second branch",
    )
    print("Final price", price)
    print("Exact T exponent below 0.394553642332")
    print("PASS")


if __name__ == "__main__":
    verify()

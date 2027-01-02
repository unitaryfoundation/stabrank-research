"""Verify Section 37, including all earlier endpoint estimates.

Use integer counts for words and exact fractions for prices. The only
numerical search inputs are mask lists, directions and multiplier tests.
"""

from collections import Counter
from fractions import Fraction as Q
from math import comb

import verify_both as both
import verify_cross as cross
import verify_offsets as old
from verify_cross import R_CONTROLS as R
from verify_cross import G, b, check, m, mask, n, p, v, w
from verify_offsets import DEN, ENDPOINTS, credit, inputs, last, triples

SHARE = Q(19999, 20000)
SEED = Q(300008, DEN)
GOAL = 2661677500
PRICE = Q(1422004224499198522207459725776163313659424560409, 22314115516810000000000000)
P = v.base.branch_cost
kind = v.base.kind
Q23 = old.CAP * (P(23) - (1 - 1 / R) * P(22))
SHORT = (0, G * P(23), int(G * Q23))
LONG = (0, G * P(25), int(G * old.CAP * P(25)) - int(G * old.CAP * (1 - 1 / R) * P(24)))


def discounts():
    # Recheck every old discount at the new projection denominator.
    M = 2 * comb(61, 21) * comb(40, 20)
    check(
        3**61 - M + old.CAP * (2 + 1 / R) ** 61 < (3 * (1 - SEED)) ** 61,
        "initial triple",
    )

    def line(k, flag, pts, h):
        removed, free = old.rates(k, flag, pts, h)
        q = (1 + old.CAP) / 2 if flag else old.CAP
        cost = 3**k - removed - 3 * free * SEED + q * (2 + 1 / R) ** k
        check(cost < (3 * (1 - SHARE * Q(h, DEN))) ** k, "scaled triple")

    for tag, (k, flag, _) in last.TARIFF.items():
        pts = [
            (j, l)
            for j in range(k + 1)
            for l in range(k - j + 1)
            if last.selected(tag, k - j - l, j, l)
        ]
        line(k, flag, pts, old.TABLE[tag])
    for row in ((17, 18, 20), (16, 18, 19)):
        line(54, False, [(i, 18) for i in row], old.SHIFT)
    for a, b0, c, h, k, pairs in inputs("offsets"):
        pts = list(map(tuple, pairs))
        line(k, old.plane(a, b0, c, pts), pts, h)
    # The equal-coefficient estimate follows from the bound on x itself,
    # which was proved with the Section 36 denominator.
    cap = 3 * (1 - SHARE * Q(old.EQUAL, DEN))
    check(
        both.PRICE < cap**48 and (both.PRICE * both.R**2) ** 2 < cap**97, "equal triple"
    )
    print("All scaled triple discounts verified")


def excluded(masks):
    # If a mask hits any completion, it hits the A completion.
    out = {}
    for (t, _, _), ways, h in ENDPOINTS:
        signs, rem = divmod(ways, comb(24, h))
        check(not rem, "prefix signs")
        count = sum(comb(24 - (e % (1 << 24)).bit_count(), h) for e in masks)
        out[t] = min(ways, signs * count)
    return out


def collinear(controls, prices, ends=ENDPOINTS, skip=None):
    # Any axis on which the common direction has a nonzero component
    # supplies the three coefficients, up to one common scale.
    total = 0
    for labels, ways, _ in ends:
        t = labels[0]
        if skip is not None:
            ways -= skip[t]
        if ways <= 0 or not all(z in controls for z in labels):
            continue
        u, r, s = (controls[z] for z in labels)
        if u == b.Z or any(u[0] * y != u[1] * x for x, y in (r, s)):
            continue
        i = int(u[0] == 0)
        total += 3 * ways * prices[kind(u)] * credit(u[i], r[i], s[i])
    return total


def outside(omit=excluded, expected=2468636515451225534400921600000000):
    fee, counts, _ = mask.totals()
    costs = [0, P(23), Q23]
    gain = sum(h * (costs[i] - costs[j]) for (i, j), h in counts.items()) - fee * P(23)
    check(gain == Q(8022137626066556707605182840439, 25674532812500), "23-site masks")
    right = {t: v.base.rule32(25, t) for t in n}
    a = collinear(right, SHORT, skip=omit(mask.MASKS))
    refs = {tuple(k) for row in inputs("pairs730")[0] for k in row[:2]}
    left = {z: v.base.rule32(23, z) for z in m if (0,) + z not in refs}
    d = collinear(left, LONG, triples(23, m))
    check(
        a == expected and d == 30691529301073110738659100000000,
        "direct terms",
    )
    print("Control triples outside products", a, d)
    return gain, SHARE * Q(a + d, G * DEN)


def uniform_table(ms):
    _, size, copies, hist = p.template(25, ms)
    fees = (0, *(copies * p.cost(25 - size, i, R) for i in (1, 2)))
    return hist, excluded(ms), fees


def replace(controls, action, tables, general=False):
    dx, dy, a, b0, k = action
    dk = kind((dx, dy))
    check(0 <= k < len(tables) and dk and (a or b0), "mask direction")
    check(general or dk == 1, "Section 37 uses an axis or diagonal")
    hist, drop, fees = tables[k]
    cost = LONG[dk] * fees[kind((a, b0))]
    net = 0
    for z in n:
        dot = a * z[0] + b0 * z[1]
        if not dot:
            continue
        h = 27 - v.dot(z, z).bit_length()
        signs, rem = divmod(n[z], comb(25, h))
        check(not rem, "sign multiplicity")
        # If Section 33 can change the whole control, its direction may
        # depend on the word. Pay for a separate copy of the change.
        x, y = controls.get(z, b.Z)
        for hits, count in enumerate(hist[h], 1):
            if count:
                t = kind((16384 * x - hits * dot * dx, 16384 * y - hits * dot * dy))
                net += signs * count * (LONG[kind((x, y))] - LONG[t])
    remaining = collinear(controls, LONG, skip=drop)
    return net - cost + SHARE * Q(remaining, DEN)


def rebuild(masks, changes, table_for, expected, general=False):
    tables = [table_for(ms) for ms in masks]
    plan = {(j, i): u for j, i, *u in changes}
    check(len(plan) == len(changes), "distinct control lists")
    savings = Counter()
    plain = total = 0

    def price(j, args, matrices, moves, requests):
        nonlocal plain, total
        _, _, left, right, children, cut = args
        check(LONG[2] == w.norm((1, 2), cut), "25-site control price")
        U, V = matrices.get(j, ((0,) * 4, (0,) * 4))
        A, B = moves.get(j, ({}, {}))
        H, K = {}, {}
        for z in n:
            l = b.Z if (j,) + z in children else left[z][0]
            H[z] = b.shifted(l, b.apply(b.transpose(U), z), A.get(z, b.Z))
            options = requests.get(j, {}).get(z, ())
            if not any(act[0] is not None for act, _ in options):
                K[z] = b.shifted(right[z], b.apply(V, z), B.get(z, b.Z))
        for i, controls in enumerate((H, K)):
            value = SHARE * Q(collinear(controls, LONG), DEN)
            plain += value
            if (j, i) in plan:
                before = value
                value = replace(controls, plan.pop((j, i)), tables, general)
                check(value > before, "profitable mask")
            total += value
            savings[j] += int(value / G)

    data, prefixes, initial, _ = cross.build(R, price)
    check(not plan and len(savings) == 730, "control coverage")
    check(
        int(plain / G) == 4251134557571494489140 and int(total / G) == expected,
        "correction savings",
    )
    print("Product control deductions", sum(savings.values()))
    return data, prefixes, initial, savings


def verify():
    direct, rows, states = both.verify(return_counts=True)
    discounts()
    masks, changes, tests = inputs("controls")
    check(v.ints([masks, changes, tests]), "integer certificate")
    check(len(masks) == 64 and len(changes) == 356, "mask actions")
    check(
        list(map(len, tests)) == [29, 34, 32, 28, 27, 28, 28, 28, 1], "auxiliary stages"
    )
    data, prefixes, initial, savings = rebuild(
        masks, changes, uniform_table, 9717851381591194957203
    )
    masks, controls = outside()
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
    c = Q("0.394553725728")
    check(v.base.ln(price / 2**75)[1] < (192 * c - 75) * lo, "first branch")
    t = v.base.ln(price * R**2 / 2**76)
    check(
        (194 * Q("0.394553725727") - 76) * hi < t[0] and t[1] < (194 * c - 76) * lo,
        "second branch",
    )
    print("Final price", price)
    print("Exact T exponent below 0.394553725728")
    print("PASS")


if __name__ == "__main__":
    verify()

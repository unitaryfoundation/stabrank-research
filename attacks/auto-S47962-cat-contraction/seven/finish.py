"""Check the sum of charges after one contraction with 24 to 26 terms."""

from collections import Counter
from math import lcm

from common import Q, param, read_plain, rows, v


def signs(s):
    """All possible scores on one dependent support, over the complex numbers."""
    c, b = param(6, s)
    critical = set()
    for (x, y), d in zip(c, b):
        if not d:
            if not x and not y:
                return
            continue
        for u in range(6):
            a, e = v.zp(u)
            critical.add((Q(a - x, d), Q(e - y, d)))
    # Away from the finite exceptional set only constant coefficients
    # can be units. Discard points giving a zero coefficient.
    generic = tuple(v.score([u]) if not d else 0 for u, d in zip(c, b))
    profiles = {generic}
    for a, e in critical:
        L = [(x + a * d, y + e * d) for (x, y), d in zip(c, b)]
        if all(map(any, L)):
            profiles.add(tuple(v.score([u]) for u in L))
    yield from profiles


den = lcm(*range(1, 8))


def tables():
    # At each shift r[j], count occurrences of both surviving letters.
    # A negative score contributes at least min(a, c) / (1 + a + c).
    # A positive score contributes at least -max(a, c) / (1 + a + c).
    words = v.data(6)[0]
    tab = []
    for w in words:
        lo, hi = [], []
        for r in words:
            digits = [(x - y) % 3 for x, y in zip(w, r)]
            a, c = digits.count(0), digits.count(2)
            d = den // (1 + a + c)
            lo.append(d * min(a, c))
            hi.append(-d * max(a, c))
        tab.append((lo, hi))
    return tab


def check(tab, profiles):
    least = {}
    scores = Counter()
    for words, sign in profiles:
        assert len(words) == len(sign) and 24 <= len(sign) <= 26
        p = sign.count(1)
        scores[sum(sign)] += 1
        costs = [tab[i][int(e > 0)] for i, e in zip(words, sign) if e]
        best = min(map(sum, zip(*costs)))
        least[p] = min(least.get(p, best), best)
    print(
        sum(scores.values()), "profiles. Minimum by positive count", least, "over", den
    )
    return scores, least


def independent(file):
    for s, c, d in rows(file):
        assert d == 1
        yield s, tuple(v.score([u]) for u in c)


if __name__ == "__main__":
    print("Largest new tables 729 x 729 integers for each sign.")
    table = tables()
    score, charge = check(table, independent("six_small.txt"))
    assert sum(score.values()) == 57 and max(score) <= -15
    assert charge == {0: 1472, 1: 1052, 2: 737}

    score, charge = check(table, independent("I6.txt"))
    assert score == {
        -24: 11,
        -21: 64,
        -18: 1133,
        -17: 16,
        -16: 13,
        -15: 2466,
        -12: 1694,
    }
    assert charge == {0: 1304, 1: 1031, 2: 652, 3: 312, 4: 2}

    supports = read_plain("dep6.in")
    assert len(supports) == 62
    score, charge = check(table, ((s, h) for s in supports for h in signs(s)))
    assert sum(score.values()) == 435 and max(score) == -15
    assert charge == {0: 1304, 1: 982, 2: 712, 3: 422}
    print("In Bevins's dictionary R7 >= 41 and R8 >= 62.")

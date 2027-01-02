"""Check the integer combination of inequalities from PRICES.md.

Run from the repository root via scripts/run_capped.py. No dependencies.
"""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json

import verify_nested as v

check, m, n = v.check, v.m, v.n
G = 10**8
L = 10**15


def norm(f):
    return int(G*v.norm(f))


def single(f, r):
    return norm(f)+G*sum(n[w] for w in n if r[w])


def aggregate(data, roots):
    # Prices have denominator G. A relative residual has denominator
    # 512 at roots and 512^2 in children. A direction has denominator
    # 1/16 of the corresponding residual denominator.
    states = {(0,)+z: item for z, item in roots.items()}
    budget = Counter({(0,)+z: 9*L*G*m[z] for z in m})
    for z, _, _ in v.PATCHES:
        budget[(0,)+z] = 0
    used = Counter()
    gain = 0
    refs = {tuple(r) for line in data for r in line[:2]}
    for j, (left, right, numerator, dx, dy) in enumerate(data, 1):
        l, k = tuple(left), tuple(right)
        check(l in states and k in states and numerator > 0, "references and weight")
        f, p = states[l]
        g, q = states[k]
        d, e = v.table(dx), v.table(dy)
        r, s = v.trim(p,d,e), v.trim(q,e,d)
        a, b = single(f,r), single(g,s)
        used[l] += numerator*b
        used[k] += numerator*a
        joint = norm(f)*norm(g) + G*sum(
            n[t]*norm(v.times(s[t], f, e.get(t,v.ZERO))) for t in n)
        for w in n:
            change = d.get(w,v.ZERO)
            h = v.times(r[w], g, change)
            y = {t: r[w]*s[t]-v.dot(change,t)-v.dot(e.get(t,v.ZERO),w)
                 for t in n}
            joint += G*n[w]*single(h,y)
            name = (j,)+w
            if name in refs:
                check(l[0] == k[0] == 0, "children of root pairs only")
                states[name] = h,y
                budget[name] = numerator*G*n[w]
        gain += numerator*(a*b-joint)

    excess = sum(max(0, used[i]-budget[i])*single(*states[i]) for i in refs)
    raw = Q(gain, 9*L*G*G)
    penalty = Q(excess, 9*L*G*G)
    value = raw-penalty
    check(raw*10**12/3**48 > Q("2373408356.70"), "gross saving")
    check(penalty*10**12/3**48 < Q(".067"), "rounding cost")
    check(Counter(bool(l[0])+bool(k[0]) for l,k,*_ in data) ==
          {0:44, 1:11, 2:447}, "row counts by number of child inputs")
    print(len(data), "pairs,", len(refs), "states,", len({i[0] for i in refs})-1,
          "pairs contributing children")
    print("Total scaled gain", float(raw*10**12/3**48))
    print("Rounding penalty in the same units", float(penalty*10**12/3**48))
    return int(value*10**12/3**48)


def verify():
    v.q = v.flag_test()
    check(v.q*G == 131506809, "control price")
    states, base = v.starting_point()
    data = json.loads(Path(__file__).with_name("pool.json").read_text())
    check(v.ints(data), "integer certificate")
    ticks = aggregate(data, states)
    print("Verified saving in units of 3^48/10^12", ticks)

    # Only the two roots from Section 23 are charged separately.
    used = {tuple(r[1:]) for line in data for r in line[:2] if r[0] == 0}
    check(all(z not in used for z,d,t in v.PATCHES), "masks separate")
    base -= v.extra_masks([], states)
    base -= Q(ticks*3**48, 10**12)
    check(ticks == 2373408356, "integer combination")
    check(base == Q(15983498355125814541772934537768871, 250000000000),
          "combined price")
    v.capped(base, "0.3945664846108", "0.3945664846109")
    print("PASS")


if __name__ == "__main__":
    verify()

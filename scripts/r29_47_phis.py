#!/usr/bin/env python3
"""Round 29 route 47: value sets D_phi = {sum_y phi(y) b_y : b 0/1} of full-support stabilizer
functionals phi on k ancillas, up to the symmetries c -> u c (u in mu_4) and c -> conj(c)
(both preserve chi, V and e^min since V is real).  Prints, for each class, a code string usable
as DSET 'phi:...' in r29_47_vals.py, |D|, and the number of mu_4-classes of nonzero values
(Theorem 3.2 needs <= 2).
Usage: python scripts/r29_47_phis.py k
"""
import sys, itertools


def gm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


MU = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def states(k):
    """full-support stabilizer states i^{l.y} (-1)^{q(y)}, first entry 1 (global phase fixed)."""
    ys = list(range(1 << k))
    bit = lambda y, j: (y >> j) & 1
    pairs = [(a, b) for a in range(k) for b in range(a + 1, k)]
    out = set()
    for l in itertools.product((0, 1), repeat=k):
        for lin in itertools.product((0, 1), repeat=k):
            for qq in itertools.product((0, 1), repeat=len(pairs)):
                codes = []
                for y in ys:
                    e = sum(l[j] * bit(y, j) for j in range(k))
                    q = sum(lin[j] * bit(y, j) for j in range(k)) + sum(
                        c * bit(y, a) * bit(y, b) for c, (a, b) in zip(qq, pairs))
                    codes.append((e + 2 * q) % 4)
                out.add(tuple(codes))
    return sorted(out)


def dset(codes):
    D = set()
    for b in itertools.product((0, 1), repeat=len(codes)):
        z = (0, 0)
        for c, x in zip(codes, b):
            if x:
                u = MU[c]
                z = (z[0] + u[0], z[1] + u[1])
        D.add(z)
    return frozenset(D)


def canon(D):
    forms = []
    for u in MU:
        for conj in (False, True):
            E = [gm(u, (z[0], -z[1]) if conj else z) for z in D]
            forms.append(tuple(sorted(E)))
    return min(forms)


def classes(D):
    seen = set()
    n = 0
    for z in D:
        if z == (0, 0) or z in seen:
            continue
        n += 1
        seen |= {gm(u, z) for u in MU}
    return n


if __name__ == "__main__":
    k = int(sys.argv[1])
    found = {}
    for codes in states(k):
        key = canon(dset(codes))
        found.setdefault(key, codes)
    for key, codes in sorted(found.items(), key=lambda kv: len(kv[0])):
        print("phi:%s  |D|=%d  classes=%d  D=%s" % (",".join(map(str, codes)), len(key),
                                                     classes(key), sorted(key)))

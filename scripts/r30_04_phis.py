"""r30_04_phis.py -- full-support stabilizer functionals phi on k ancillas up to the symmetries of
the lift problem: affine relabelling of y (keeps t~ 0/1), phi -> u phi (u in mu_4; c -> u c) and
complex conjugation (c -> conj c; V is real).  Prints one representative code string per class
(phi(y) = i^code_y, usable as PHI = phi:...) and the class size.
Usage: python scripts/r30_04_phis.py k
"""
import sys, itertools
sys.path.insert(0, 'scripts')
from r29_47_phis import states


def affine_maps(k):
    ys = range(1 << k)
    out = []
    for cols in itertools.product(range(1, 1 << k), repeat=k):
        img = []
        for y in ys:
            v = 0
            for j in range(k):
                if (y >> j) & 1:
                    v ^= cols[j]
            img.append(v)
        if len(set(img)) == 1 << k:
            for b in ys:
                out.append([v ^ b for v in img])
    return out


if __name__ == '__main__':
    k = int(sys.argv[1])
    A = affine_maps(k)
    seen, reps = set(), []
    for codes in states(k):
        if codes in seen:
            continue
        orb = set()
        for f in A:
            g = [None] * (1 << k)
            for y in range(1 << k):
                g[f[y]] = codes[y]
            for u in range(4):
                for conj in (False, True):
                    h = tuple(((-c if conj else c) + u) % 4 for c in g)
                    orb.add(h)
        seen |= orb
        reps.append((min(orb), len(orb)))
    for r, sz in reps:
        print("phi:%s  class size %d" % (",".join(map(str, r)), sz))
    print("%d classes, %d functionals (with global phases)" % (len(reps), sum(s for _, s in reps)))

"""Checks for Section 7 of the README (hitting families).

1. The Paley tiling: 14 pairwise disjoint subcubes of dimension 3 in F_2^7 that
   leave 16 points (not a linear code); on 3 bits it gives the three NAE tiles.
2. Exhaustive table on 4 bits: for every zero set Z, the least number c of
   disjoint subcubes tiling the complement, against 1/F_prod and 1/F.
Pure Python, no numpy. Run through scripts/run_capped.py.
"""
import itertools
from fractions import Fraction


def subcubes(m):
    """All subcubes of F_2^m as (mask over points, size)."""
    out = []
    for free in range(1 << m):
        fixed_bits = [j for j in range(m) if not free >> j & 1]
        for vals in itertools.product([0, 1], repeat=len(fixed_bits)):
            base = sum(v << j for v, j in zip(vals, fixed_bits))
            mask = 0
            sub = free
            while True:
                mask |= 1 << (base | sub)
                if sub == 0:
                    break
                sub = (sub - 1) & free
            out.append((mask, 1 << bin(free).count("1")))
    return out


def affine_subspaces(m):
    """All affine subspaces of F_2^m as (mask over points, size)."""
    spaces = {frozenset([0])}
    frontier = [frozenset([0])]
    while frontier:
        new = []
        for s in frontier:
            for v in range(1, 1 << m):
                if v not in s:
                    t = frozenset(s | {x ^ v for x in s})
                    if t not in spaces:
                        spaces.add(t)
                        new.append(t)
        frontier = new
    out = set()
    for s in spaces:
        for shift in range(1 << m):
            mask = 0
            for x in s:
                mask |= 1 << (x ^ shift)
            out.add((mask, len(s)))
    return sorted(out)


def fidelity(zmask, family):
    """max over the family of |Z cap A|^2 / (|A| |Z|), as a Fraction."""
    nz = bin(zmask).count("1")
    best = Fraction(0)
    for mask, size in family:
        k = bin(zmask & mask).count("1")
        if k:
            best = max(best, Fraction(k * k, size * nz))
    return best


def fast_fidelity(zmask, family):
    """Same as fidelity, comparing integers and building one Fraction."""
    num, den = 0, 1
    for mask, size in family:
        k = (zmask & mask).bit_count()
        if k * k * den > num * size:
            num, den = k * k, size
    return Fraction(num, den * zmask.bit_count())


def paley_check(q, residues):
    tiles = []
    for j in range(q):
        out = [(j + a) % q for a in residues]
        inn = [(j - a) % q for a in residues]
        tiles.append({j: 1, **{l: 0 for l in out}})
        tiles.append({j: 0, **{l: 1 for l in inn}})
    masks = set()
    for t in tiles:
        mask = 0
        for y in range(1 << q):
            if all((y >> j & 1) == b for j, b in t.items()):
                mask |= 1 << y
        masks.add(mask)
    masks = sorted(masks)
    union = 0
    for mk in masks:
        assert union & mk == 0, "tiles overlap"
        union |= mk
    zeros = [y for y in range(1 << q) if not union >> y & 1]
    zset = set(zeros)
    linear = all((a ^ b) in zset for a in zeros for b in zeros)
    weights = sorted(bin(a).count("1") for a in zeros)
    zmask = sum(1 << y for y in zeros)
    fp = fidelity(zmask, subcubes(q))
    print(f"Paley q={q}: {len(masks)} disjoint tiles of size {2 ** (q - len(residues) - 1)},",
          f"{len(zeros)} zeros, linear={linear}, weights={weights},",
          f"F_prod={fp}, F={hull_fidelity(zeros)}")


def hull_fidelity(zeros):
    """max over affine subspaces A of |Z cap A|^2 / (|A| |Z|), for a small set Z.

    It is enough to take A the affine hull of a subset S of Z and count S.
    """
    best = Fraction(0)
    k = len(zeros)
    for sub in range(1, 1 << k):
        pts = [zeros[i] for i in range(k) if sub >> i & 1]
        basis = []
        for p in pts[1:]:
            v = p ^ pts[0]
            for b in basis:
                v = min(v, v ^ b)
            if v:
                basis.append(v)
        best = max(best, Fraction(len(pts) ** 2, (1 << len(basis)) * k))
    return best


def table(m):
    cubes = subcubes(m)
    aff = affine_subspaces(m)
    full = (1 << (1 << m)) - 1
    by_low = {p: [mk for mk, _ in cubes if mk >> p & 1 and not mk & ((1 << p) - 1)]
              for p in range(1 << m)}
    part = [0] * (full + 1)
    for s in range(1, full + 1):
        p = (s & -s).bit_length() - 1
        best = 99
        for mk in by_low[p]:
            if mk & ~s == 0:
                best = min(best, 1 + part[s & ~mk])
        part[s] = best
    rows = {}
    for z in range(1, full + 1):
        c = part[full & ~z]
        fp, fa = fast_fidelity(z, cubes), fast_fidelity(z, aff)
        r = rows.setdefault(c, [Fraction(1), Fraction(1), None, None])
        if fp < r[0]:
            r[0], r[2] = fp, z
        if fa < r[1]:
            r[1], r[3] = fa, z
    print(f"m={m}: c, least F_prod, least F, (1/F_prod)/c, (1/F)/c")
    for c in sorted(rows):
        fp, fa, zp, za = rows[c]
        if c:
            print(f"  c={c:2d}  F_prod>={fp}  F>={fa}  ratio_prod={float(1 / fp / c):.3f}"
                  f"  ratio={float(1 / fa / c):.3f}  argmin_prod={zp:#06x}  argmin={za:#06x}")


if __name__ == "__main__":
    paley_check(3, [1])
    paley_check(7, [1, 2, 4])
    table(3)
    table(4)

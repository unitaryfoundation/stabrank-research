"""Route 44: flats of F_2^n, Clifford phases on flats, exact rank <= 2 test for 0/1 targets.

Rank <= 2 test follows the refereed classification S0180 (a 0/1 target of rank 2 is a flat
difference A2 minus A1 (A1 in A2), a symmetric difference of incomparable flats, or a degree-2
level set inside its affine hull); the converse (sufficiency) is checked here explicitly:
the X case needs Clifford phases tau1, tau2 that cancel on the intersection.
"""
import itertools
from r29_44_lib import anf_degree


def subspaces(n):
    seen = {1}  # mask of {0}
    frontier = [1]
    while frontier:
        new = []
        for m in frontier:
            pts = [p for p in range(2 ** n) if (m >> p) & 1]
            for v in range(1, 2 ** n):
                if (m >> v) & 1:
                    continue
                mm = m
                for p in pts:
                    mm |= 1 << (p ^ v)
                if mm not in seen:
                    seen.add(mm)
                    new.append(mm)
        frontier = new
    return sorted(seen)


def flats(n):
    out = set()
    for V in subspaces(n):
        pts = [p for p in range(2 ** n) if (V >> p) & 1]
        for a in range(2 ** n):
            out.add(sum(1 << (a ^ p) for p in pts))
    return sorted(out)


def points(m):
    out, p = [], 0
    while m:
        if m & 1:
            out.append(p)
        m >>= 1
        p += 1
    return out


def param(mask):
    """Base point a and basis v_1..v_d of a flat; returns (a, basis)."""
    pts = points(mask)
    a = pts[0]
    basis, span = [], {0}
    for p in pts:
        w = p ^ a
        if w not in span:
            basis.append(w)
            span |= {s ^ w for s in span}
    return a, basis


def phase_exponents(mask):
    """All Clifford phases on the flat as dicts point -> Z4 exponent (unnormalised)."""
    a, B = param(mask)
    d = len(B)
    zs = list(itertools.product((0, 1), repeat=d))
    pt = [a ^ _xor([B[k] for k in range(d) if z[k]]) for z in zs]
    pairs = list(itertools.combinations(range(d), 2))
    for lin in itertools.product(range(4), repeat=d):
        for quad in itertools.product((0, 1), repeat=len(pairs)):
            e = {}
            for z, p in zip(zs, pt):
                v = sum(lin[k] * z[k] for k in range(d))
                v += 2 * sum(q * z[i] * z[j] for q, (i, j) in zip(quad, pairs))
                e[p] = v % 4
            yield e


def _xor(vs):
    r = 0
    for v in vs:
        r ^= v
    return r

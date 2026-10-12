"""Route 44: exact chi <= 2 test for 0/1 targets (S0180 shapes + explicit sufficiency)."""
from functools import lru_cache
from r29_44_flats import flats, param, points, phase_exponents, _xor
from r29_44_lib import anf_degree

_CACHE = {}


def flat_set(n):
    if n not in _CACHE:
        _CACHE[n] = set(flats(n))
    return _CACHE[n]


def hull(mask):
    pts = points(mask)
    a = pts[0]
    span = {0}
    for p in pts:
        w = p ^ a
        if w not in span:
            span |= {s ^ w for s in span}
    return sum(1 << (a ^ s) for s in span)


def degree_on_hull(mask):
    H = hull(mask)
    a, B = param(H)
    d = len(B)
    vec = []
    for zi in range(2 ** d):
        p = a ^ _xor([B[k] for k in range(d) if (zi >> k) & 1])
        vec.append((mask >> p) & 1)
    return anf_degree(vec)


@lru_cache(maxsize=None)
def _restrictions(A, I):
    """Z4 exponent patterns on I of Clifford phases on A that are 1 on A minus I."""
    out = set()
    rest = points(A & ~I)
    Ipts = points(I)
    for e in phase_exponents(A):
        c = e[rest[0]]
        if all(e[p] == c for p in rest):
            out.add(tuple((e[p] - c) % 4 for p in Ipts))
    return out


def x_ok(A1, A2):
    I = A1 & A2
    if I == 0:
        return True
    R1 = _restrictions(A1, I)
    R2 = _restrictions(A2, I)
    return any(tuple((v + 2) % 4 for v in g) in R1 for g in R2)


def chi_le2(mask, n):
    """Return 0, 1, 2 if chi(1_S) equals that, else 3 meaning chi >= 3."""
    if mask == 0:
        return 0
    F = flat_set(n)
    if mask in F:
        return 1
    if degree_on_hull(mask) <= 2:
        return 2
    for A in F:
        if A & mask == mask and (A & ~mask) in F:
            return 2  # A minus a subflat
        B = A ^ mask
        if B in F and (A & B) != A and (A & B) != B and A < B and x_ok(A, B):
            return 2  # symmetric difference of incomparable flats
    return 3

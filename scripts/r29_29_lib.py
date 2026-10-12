"""Round 29 route 29: shared exact routines for chi(D^7_2).

Points of F_2^m are ints 0..2^m-1 (bit k = coordinate k+1).  A set or 0/1 function is an
int bitmask over the 2^m points.  A stabilizer state is (A, q): A = flat (mask), q = dict
point -> exponent in Z_4 (value i^q), normalised q(a0) = 0 at the least point a0 of A.
"""
import itertools


def popc(x):
    return bin(x).count("1")


def mask_of(points):
    m = 0
    for p in points:
        m |= 1 << p
    return m


def members(mask):
    out, k = [], 0
    while mask:
        if mask & 1:
            out.append(k)
        mask >>= 1
        k += 1
    return out


def subspaces(m):
    """All linear subspaces of F_2^m as (mask, basis) with a basis in increasing order."""
    seen = {1: []}
    frontier = [(1, [], [0])]
    while frontier:
        new = []
        for mask, basis, mem in frontier:
            for v in range(1, 1 << m):
                if (mask >> v) & 1:
                    continue
                mem2 = mem + [x ^ v for x in mem]
                mk = mask_of(mem2)
                if mk not in seen:
                    seen[mk] = basis + [v]
                    new.append((mk, basis + [v], mem2))
        frontier = new
    return [(mk, b) for mk, b in seen.items()]


def flats(m):
    """All affine flats of F_2^m as (mask, a0, basis), a0 = least point."""
    out, seen = [], set()
    for mk, basis in subspaces(m):
        mem = members(mk)
        for a in range(1 << m):
            pts = [x ^ a for x in mem]
            fm = mask_of(pts)
            if fm in seen:
                continue
            seen.add(fm)
            out.append((fm, min(pts), basis))
    return out


def flat_points(a0, basis):
    """Points of the flat in the order of t = 0..2^d-1 (t bit k <-> basis[k])."""
    pts = []
    for t in range(1 << len(basis)):
        p = a0
        for k, b in enumerate(basis):
            if (t >> k) & 1:
                p ^= b
        pts.append(p)
    return pts


def states_on_flat(a0, basis):
    """All stabilizer states with support exactly this flat, value 1 at a0: list of dicts."""
    d = len(basis)
    pts = flat_points(a0, basis)
    pairs = list(itertools.combinations(range(d), 2))
    out = []
    for ls in itertools.product(range(4), repeat=d):
        for qs in itertools.product(range(2), repeat=len(pairs)):
            q = {}
            for t, p in enumerate(pts):
                e = sum(ls[k] for k in range(d) if (t >> k) & 1)
                e += 2 * sum(qs[j] for j, (k, l) in enumerate(pairs) if (t >> k) & 1 and (t >> l) & 1)
                q[p] = e % 4
            out.append(q)
    return out

"""Independent exact re-check of card S3610 (two-qubit stabilizer plane census).

Written 2026-12-02 by agent B without reading attacks/round33-xenon/scripts.
Exact arithmetic: Gaussian rationals Q(i), and Q(i, sqrt3) for the face-centre check.
Basis order |00>,|01>,|10>,|11>, first tensor factor = first bit.
"""
from fractions import Fraction as Fr
from itertools import combinations, product


class F:
    """Element a + b*s of Q(i)[s]/(s^2 - S) with a, b Gaussian rationals (pairs of Fractions)."""
    S = 3

    def __init__(self, a=(0, 0), b=(0, 0)):
        self.a = (Fr(a[0]), Fr(a[1]))
        self.b = (Fr(b[0]), Fr(b[1]))

    @staticmethod
    def _m(x, y):
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    @staticmethod
    def _ad(x, y, sgn=1):
        return (x[0] + sgn * y[0], x[1] + sgn * y[1])

    def __add__(self, o):
        return F(self._ad(self.a, o.a), self._ad(self.b, o.b))

    def __sub__(self, o):
        return F(self._ad(self.a, o.a, -1), self._ad(self.b, o.b, -1))

    def __mul__(self, o):
        m = self._m
        a = self._ad(m(self.a, o.a), tuple(F.S * c for c in m(self.b, o.b)))
        b = self._ad(m(self.a, o.b), m(self.b, o.a))
        return F(a, b)

    def iszero(self):
        return self.a == (0, 0) and self.b == (0, 0)

    def inv(self):
        # (a + b s)^{-1} = (a - b s) / (a^2 - S b^2); the norm is nonzero since sqrt3 is not in Q(i)
        m = self._m
        n = self._ad(m(self.a, self.a), tuple(F.S * c for c in m(self.b, self.b)), -1)
        d = n[0] * n[0] + n[1] * n[1]
        ninv = (n[0] / d, -n[1] / d)
        return F(m(self.a, ninv), m((-self.b[0], -self.b[1]), ninv))

    def key(self):
        return (self.a, self.b)


ZERO, ONE, I = F((0, 0)), F((1, 0)), F((0, 1))
SQ3 = F((0, 0), (1, 0))


def g(re, im=0):
    return F((re, im))


def rank(vectors):
    rows = [list(v) for v in vectors]
    r, ncol = 0, len(rows[0])
    for c in range(ncol):
        piv = next((k for k in range(r, len(rows)) if not rows[k][c].iszero()), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = rows[r][c].inv()
        for k in range(len(rows)):
            if k != r and not rows[k][c].iszero():
                f = rows[k][c] * inv
                rows[k] = [x - f * y for x, y in zip(rows[k], rows[r])]
        r += 1
    return r


# ---- the stabilizer states: Dehaene-De Moor normal form ----------------------------------
# psi(x0 + G y) = i^(l.y) (-1)^(q(y)), y in F_2^d, for an affine support x0 + span(G);
# q runs over all quadratic forms (with linear part), l over F_2^d. Every such vector is a
# stabilizer state and every stabilizer state is such a vector up to a scalar.

def subspaces():
    yield []                                       # d = 0
    for v in [(0, 1), (1, 0), (1, 1)]:             # d = 1
        yield [v]
    yield [(1, 0), (0, 1)]                         # d = 2


def idx(x):
    return 2 * x[0] + x[1]


def raykey(vec):
    first = next(c for c in vec if not c.iszero())
    inv = first.inv()
    return tuple((c * inv).key() for c in vec)


def stabilizer_rays():
    rays = {}
    for G in subspaces():
        d = len(G)
        span = {tuple((sum(y[j] * G[j][t] for j in range(d))) % 2 for t in range(2))
                for y in product([0, 1], repeat=d)}
        cosets = {frozenset(tuple((a + b) % 2 for a, b in zip(x0, s)) for s in span)
                  for x0 in product([0, 1], repeat=2)}
        for coset in cosets:
            x0 = min(coset)
            pairs = [(j, k) for j in range(d) for k in range(j + 1, d)]
            for lin in product([0, 1], repeat=d):
                for lq in product([0, 1], repeat=d):
                    for qq in product([0, 1], repeat=len(pairs)):
                        vec = [ZERO] * 4
                        for y in product([0, 1], repeat=d):
                            x = tuple((x0[t] + sum(y[j] * G[j][t] for j in range(d))) % 2
                                      for t in range(2))
                            e = 2 * (sum(lq[j] * y[j] for j in range(d))
                                     + sum(qq[p] * y[j] * y[k] for p, (j, k) in enumerate(pairs)))
                            e += sum(lin[j] * y[j] for j in range(d))
                            vec[idx(x)] = [ONE, I, g(-1), g(0, -1)][e % 4]
                        rays.setdefault(raykey(vec), vec)
    return list(rays.values())


def single_qubit_stab_products():
    """psi (x) psi for the six single-qubit stabilizer states psi = (1, r) or (0, 1)."""
    out = []
    for p, q in [(ONE, ZERO), (ZERO, ONE), (ONE, ONE), (ONE, g(-1)), (ONE, I), (ONE, g(0, -1))]:
        out.append([p * p, p * q, q * p, q * q])
    return out


def face_centre_products():
    """psi (x) psi for psi with Bloch vector (s1,s2,s3)/sqrt3: psi ~ (sqrt3 + s3, s1 + i s2)."""
    out = {}
    for s1, s2, s3 in product([1, -1], repeat=3):
        p = SQ3 + g(s3)
        q = g(s1, s2)
        out[(s1, s2, s3)] = [p * p, p * q, q * p, q * q]
    return out


def in_plane(a, b, v):
    return rank([a, b, v]) == 2


def symmetric_rank_one_count(a, b):
    """Number of rays in span(a, b) of the form psi (x) psi (nonzero symmetric rank-one 2x2)."""
    ca, cb = a[1] - a[2], b[1] - b[2]
    if not (ca.iszero() and cb.iszero()):
        al, be = cb, g(0) - ca                     # the unique symmetric ray of the plane
        v = [al * x + be * y for x, y in zip(a, b)]
        det = v[0] * v[3] - v[1] * v[2]
        return ("unique", 1 if det.iszero() else 0, v)
    A = a[0] * a[3] - a[1] * a[2]
    C = b[0] * b[3] - b[1] * b[2]
    B = a[0] * b[3] + b[0] * a[3] - a[1] * b[2] - b[1] * a[2]
    if A.iszero() and B.iszero() and C.iszero():
        return ("infinite", None, None)
    disc = B * B - g(4) * A * C
    return ("quadratic", 1 if disc.iszero() else 2, None)


def main():
    rays = stabilizer_rays()
    print("stabilizer rays:", len(rays))
    n = len(rays)
    plane_of_pair, planes = {}, []
    for i, j in combinations(range(n), 2):
        if (i, j) in plane_of_pair:
            continue
        members = frozenset(k for k in range(n) if k in (i, j) or in_plane(rays[i], rays[j], rays[k]))
        planes.append((i, j, members))
        for p in combinations(sorted(members), 2):
            plane_of_pair[p] = len(planes) - 1
    hist = {}
    for _, _, m in planes:
        hist[len(m)] = hist.get(len(m), 0) + 1
    print("distinct planes:", len(planes), "by number of rays:", dict(sorted(hist.items())))
    print("pair check: sum C(r,2) =", sum(len(m) * (len(m) - 1) // 2 for _, _, m in planes),
          "= C(60,2) =", n * (n - 1) // 2)

    stab = single_qubit_stab_products()
    fc = face_centre_products()
    total_nonstab, fc_hits, flags = 0, {s: [] for s in fc}, []
    for pi, (i, j, m) in enumerate(planes):
        if len(m) < 3:
            continue
        a, b = rays[i], rays[j]
        kind, cnt, v = symmetric_rank_one_count(a, b)
        n_stab = sum(1 for s in stab if in_plane(a, b, s))
        if kind == "infinite":
            flags.append(("infinite", pi))
            continue
        nonstab = cnt - n_stab
        if kind == "unique" and nonstab > 0:
            flags.append(("rational non-stabilizer solution", pi, [c.key() for c in v]))
        total_nonstab += nonstab
        for s, w in fc.items():
            if in_plane(a, b, w):
                fc_hits[s].append((pi, len(m)))
    print("planes with >= 3 rays:", sum(1 for _, _, m in planes if len(m) >= 3))
    print("non-stabilizer symmetric rank-one rays in planes with >= 3 rays (exact count):",
          total_nonstab)
    print("face-centre memberships:", {s: h for s, h in fc_hits.items()})
    print("face-centre memberships total:", sum(len(h) for h in fc_hits.values()))
    print("flags (infinite families or rational non-stabilizer solutions):", flags)

    E2 = [ONE, ZERO, ZERO, I]
    O2 = [ZERO, ONE, ONE, ZERO]
    # T(x)T = E2 + omega O2 (S3601), so span(E2, O2) is the plane of T(x)T.
    print("rays in span(E2, O2):", sum(1 for r in rays if in_plane(E2, O2, r)))


if __name__ == "__main__":
    main()

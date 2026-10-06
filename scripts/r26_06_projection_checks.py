#!/usr/bin/env python3
"""Round 26, referee 06 (round 25 route 06, termwise Pauli projections): exact checks.

All arithmetic is exact: Gaussian rationals as pairs of Fractions; valuations
v = v_{1+i}(z) = v_2(N(z)).  Runs locally in a few seconds.

Parts:
  A  S0201 exhaustively on n<=3: every Hermitian Pauli P and stabilizer piece s,
     Pi_{+P}s is s, 0, or u*s' with s' a mu4-valued stabilizer piece and
     (type, v(u), support) as claimed: D (a notin dir A): v(u)=-2, supp A+<a>;
     H (ratio +-1): v(u)=0, supp a hyperplane of A; T (ratio +-i): v(u)=-1, supp A.
  B  S0205 exhaustively on n=2: for every s and P notin +-S_s the span {s,Ps} has
     exactly 6 stabilizer rays = {s,Ps,s+-Ps,s+-iPs}; depth relations among the
     three axis bases on a coefficient grid; the smallest-support basis attains
     the minimum over all 15 stabilizer bases of the span.
  C  S0205 Description: a piece and its half span 6 rays (not 3) and are
     Pauli-invariant.
  D  S0203: a doubling pair {s,Ps}: the induced decompositions are not
     rank-attaining; tightness of e^min(Pi w) <= e_W + 2 (1-qubit t = d0 + 2 d1),
     and the S0210 general-P depth clause fails for general targets.
  E  S0208: the deep chain at T=1, L=2 (n=6): sum, independence, Z^{c0}
     invariance and dims; all Z-type b killing all 2L decorating pieces.
"""
from fractions import Fraction as Fr
from itertools import product, combinations
import random


# ---------- Gaussian rationals ----------
class G:
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = Fr(re)
        self.im = Fr(im)

    def __add__(self, o):
        o = o if isinstance(o, G) else G(o)
        return G(self.re + o.re, self.im + o.im)

    __radd__ = __add__

    def __sub__(self, o):
        o = o if isinstance(o, G) else G(o)
        return G(self.re - o.re, self.im - o.im)

    def __rsub__(self, o):
        return G(o) - self

    def __neg__(self):
        return G(-self.re, -self.im)

    def __mul__(self, o):
        o = o if isinstance(o, G) else G(o)
        return G(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    __rmul__ = __mul__

    def norm(self):
        return self.re * self.re + self.im * self.im

    def conj(self):
        return G(self.re, -self.im)

    def __truediv__(self, o):
        o = o if isinstance(o, G) else G(o)
        n = o.norm()
        c = self * o.conj()
        return G(c.re / n, c.im / n)

    def iszero(self):
        return self.re == 0 and self.im == 0

    def __eq__(self, o):
        o = o if isinstance(o, G) else G(o)
        return self.re == o.re and self.im == o.im

    def __hash__(self):
        return hash((self.re, self.im))

    def __repr__(self):
        return f"({self.re}+{self.im}i)"


I = G(0, 1)
ONE = G(1)
ZERO = G(0)
MU4 = [G(1), G(0, 1), G(-1), G(0, -1)]


def v2(q):
    q = Fr(q)
    num, den, k = q.numerator, q.denominator, 0
    while num % 2 == 0:
        num //= 2
        k += 1
    while den % 2 == 0:
        den //= 2
        k -= 1
    return k


def val(z):
    return None if z.iszero() else v2(z.norm())


def depth(coeffs):
    vs = [val(c) for c in coeffs if not c.iszero()]
    return max(0, -min(vs)) if vs else 0


# ---------- vectors ----------
def bits(x, n):
    return [(x >> j) & 1 for j in range(n)]


def dot(a, b):
    return bin(a & b).count("1") & 1


def ipow(k):
    return MU4[k % 4]


def pauli(c, a, b, f, n):
    """(Pf)(x) = i^c (-1)^{b.(x+a)} f(x+a)."""
    return tuple(ipow(c) * (-1 if dot(b, x ^ a) else 1) * f[x ^ a] for x in range(2 ** n))


def hermitian_paulis(n):
    out = []
    for a in range(2 ** n):
        for b in range(2 ** n):
            for c in range(4):
                if c % 2 == dot(a, b):
                    out.append((c, a, b))
    return out


def proj(sign, P, f, n):
    Pf = pauli(*P, f, n)
    h = Fr(1, 2)
    return tuple((f[x] + (Pf[x] if sign > 0 else -Pf[x])) * h for x in range(2 ** n))


def normalise(f):
    for z in f:
        if not z.iszero():
            return tuple(w / z for w in f)
    return f


def rank(vecs):
    rows = [list(v) for v in vecs]
    r = 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = None
        for i in range(r, len(rows)):
            if not rows[i][col].iszero():
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pr = rows[r]
        for i in range(len(rows)):
            if i != r and not rows[i][col].iszero():
                fac = rows[i][col] / pr[col]
                rows[i] = [rows[i][k] - fac * pr[k] for k in range(ncol)]
        r += 1
    return r


def solve2(b1, b2, w):
    """coefficients (x,y) with x b1 + y b2 = w (assumes independent, w in span)."""
    n = len(w)
    for p in range(n):
        for q in range(p + 1, n):
            det = b1[p] * b2[q] - b1[q] * b2[p]
            if not det.iszero():
                x = (w[p] * b2[q] - w[q] * b2[p]) / det
                y = (b1[p] * w[q] - b1[q] * w[p]) / det
                assert all((x * b1[k] + y * b2[k]) == w[k] for k in range(n))
                return x, y
    raise ValueError


# ---------- stabilizer pieces (mu4-normalised, first nonzero entry 1) ----------
def flats(n):
    """all affine flats as (x0, generators) with canonical point sets."""
    seen = {}
    vecs = list(range(1, 2 ** n))
    for d in range(n + 1):
        for gens in combinations(vecs, d):
            span = {0}
            for g in gens:
                span |= {s ^ g for s in span}
            if len(span) != 2 ** d:
                continue
            for x0 in range(2 ** n):
                pts = frozenset(x0 ^ s for s in span)
                if pts not in seen:
                    seen[pts] = (min(pts), gens)
    return seen


def stabilizer_pieces(n):
    out = set()
    for pts, (x0, gens) in flats(n).items():
        d = len(gens)
        for c in product(range(2), repeat=d):
            for q in product(range(2), repeat=d * (d + 1) // 2):
                f = [ZERO] * (2 ** n)
                for y in range(2 ** d):
                    yb = bits(y, d)
                    x = x0
                    for j in range(d):
                        if yb[j]:
                            x ^= gens[j]
                    e = sum(c[j] * yb[j] for j in range(d))
                    k, s = 0, 0
                    for j in range(d):
                        for l in range(j, d):
                            if q[k] and yb[j] and yb[l]:
                                s ^= 1
                            k += 1
                    f[x] = ipow(e + 2 * s)
                out.add(normalise(tuple(f)))
    return sorted(out, key=lambda f: tuple((z.re, z.im) for z in f))


def support(f):
    return frozenset(x for x, z in enumerate(f) if not z.iszero())


def dir_of(pts):
    x0 = min(pts)
    return frozenset(x ^ x0 for x in pts)


def is_flat(pts):
    D = dir_of(pts)
    return all((u ^ w) in D for u in D for w in D)


# ---------- Part A ----------
def part_A(n, stabs, stabset):
    counts = {"fixed/killed": 0, "D": 0, "H": 0, "T": 0}
    for s in stabs:
        A = support(s)
        dA = dir_of(A)
        for P in hermitian_paulis(n):
            c, a, b = P
            Ps = pauli(c, a, b, s, n)
            g = proj(+1, P, s, n)
            if all(Ps[x] == s[x] for x in range(2 ** n)) or all(Ps[x] == -s[x] for x in range(2 ** n)):
                assert g == s or all(z.iszero() for z in g)
                counts["fixed/killed"] += 1
                continue
            assert not all(z.iszero() for z in g) and g != s
            sp = normalise(g)
            assert sp in stabset, "projected piece not a stabilizer piece"
            x1 = min(support(g))
            u = g[x1] / sp[x1]
            supp = support(g)
            if a not in dA:
                typ = "D"
                assert val(u) == -2 and supp == A | frozenset(x ^ a for x in A)
            else:
                ratios = {Ps[x] / s[x] for x in A}
                if ratios <= {G(1), G(-1)}:
                    typ = "H"
                    assert val(u) == 0 and len(supp) * 2 == len(A) and is_flat(supp) and supp <= A
                else:
                    assert ratios <= {G(0, 1), G(0, -1)}
                    typ = "T"
                    assert val(u) == -1 and supp == A
            counts[typ] += 1
    return counts


# ---------- Part B ----------
def rays_in_span(basis, stabs):
    r0 = rank(basis)
    return [s for s in stabs if rank(list(basis) + [s]) == r0]


def same_ray(f, g):
    return rank([f, g]) == 1


GRID = [G(1), G(0, 1), G(1, 1), G(2), G(3), G(1, 2), G(Fr(1, 2)), G(Fr(1, 2), Fr(1, 2)),
        G(Fr(-1, 4), Fr(1, 4)), G(Fr(3, 2)), G(5, -3), G(Fr(1, 8), Fr(-1, 8)), G(0)]


def part_B(n, stabs):
    nchecked = 0
    worst = {"e_small>min(e',e'')": 0, "max>e_small+2": 0, "|e'-e''|>1": 0, "e_small>min over 15 bases": 0}
    for s in stabs:
        S = [P for P in hermitian_paulis(n) if pauli(*P, s, n) == s]
        for P in hermitian_paulis(n):
            Ps = pauli(*P, s, n)
            if same_ray(s, Ps):
                continue
            rays = rays_in_span([s, Ps], stabs)
            assert len(rays) == 6, len(rays)
            expect = [s, Ps, tuple(s[x] + Ps[x] for x in range(2 ** n)), tuple(s[x] - Ps[x] for x in range(2 ** n)),
                      tuple(s[x] + I * Ps[x] for x in range(2 ** n)), tuple(s[x] - I * Ps[x] for x in range(2 ** n))]
            for e in expect:
                assert any(same_ray(e, r) for r in rays)
            # Q in S_s anticommuting with P: check via Q P s = - P Q s = -P s
            Q = next(Qp for Qp in S if pauli(*Qp, Ps, n) == tuple(-z for z in Ps))
            BQ = [s, Ps]
            BP = [normalise(proj(+1, P, s, n)), normalise(proj(-1, P, s, n))]
            iPs = tuple(I * z for z in Ps)
            BI = [normalise(tuple((s[x] + iPs[x]) * Fr(1, 2) for x in range(2 ** n))),
                  normalise(tuple((s[x] - iPs[x]) * Fr(1, 2) for x in range(2 ** n)))]
            bases = {"Q": BQ, "P": BP, "I": BI}
            sizes = {k: len(support(B[0])) for k, B in bases.items()}
            small = min(sizes, key=lambda k: sizes[k])
            assert list(sizes.values()).count(sizes[small]) == 1
            others = [k for k in bases if k != small]
            all_bases = [(r1, r2) for r1, r2 in combinations(rays, 2) if not same_ray(r1, r2)]
            assert len(all_bases) == 15
            for beta, betap in product(GRID, repeat=2):
                if beta.iszero() and betap.iszero():
                    continue
                w = tuple(beta * s[x] + betap * Ps[x] for x in range(2 ** n))
                dep = {k: depth(solve2(B[0], B[1], w)) for k, B in bases.items()}
                es, e1, e2 = dep[small], dep[others[0]], dep[others[1]]
                emin = min(depth(solve2(r1, r2, w)) for r1, r2 in all_bases)
                worst["e_small>min(e',e'')"] += es > min(e1, e2)
                worst["max>e_small+2"] += max(e1, e2) > es + 2
                worst["|e'-e''|>1"] += abs(e1 - e2) > 1
                worst["e_small>min over 15 bases"] += es > emin
                nchecked += 1
    return nchecked, worst


# ---------- Part E: deep chain ----------
def chain(T, L):
    # coordinates: base bits 0..T-1, then c0, a1, c1, ..., aL, cL
    n = T + 1 + 2 * L
    c = lambda t: T + 2 * t          # c_t
    a = lambda t: T + 2 * t - 1      # a_t (t>=1)

    def X(t):
        pts = []
        for x in range(2 ** n):
            ok = all((x >> c(j)) & 1 for j in range(t)) and not (x >> a(t)) & 1
            free = set(range(T)) | {a(j) for j in range(1, t)} | {c(j) for j in range(t)}
            ok = ok and all(not (x >> k) & 1 for k in range(T, n) if k not in free)
            if ok:
                pts.append(x)
        return set(pts)

    Xs = {t: X(t) for t in range(1, L + 1)}
    Ys = {t: {x ^ (1 << a(t)) for x in Xs[t]} for t in range(1, L + 1)}
    H0 = {x for x in range(2 ** n) if x < 2 ** T}
    pieces, coeffs, names = [], [], []

    def vec(pts, ph):
        return tuple(G(ph(x)) if x in pts else ZERO for x in range(2 ** n))

    pieces.append(vec(H0 | Xs[1], lambda x: 1)); coeffs.append(G(1)); names.append("P0")
    for t in range(1, L + 1):
        Qt = Xs[t] | Ys[t]
        Pt = Qt | Xs[t + 1] if t < L else Qt
        pieces.append(vec(Pt, lambda x, t=t: (-1) ** t)); coeffs.append(G(Fr(1, 2 ** t))); names.append(f"P{t}")
        pieces.append(vec(Qt, lambda x, t=t: (-1) ** (t + ((x >> a(t)) & 1)))); coeffs.append(G(Fr(1, 2 ** t))); names.append(f"Q{t}")
    return n, pieces, coeffs, names, H0, c


def part_E(T=1, L=2):
    n, pieces, coeffs, names, H0, c = chain(T, L)
    w = tuple(sum((coeffs[l] * pieces[l][x] for l in range(len(pieces))), ZERO) for x in range(2 ** n))
    assert w == tuple(G(1) if x in H0 else ZERO for x in range(2 ** n))
    out = {"n": n, "M": len(pieces), "rank": rank(pieces), "depth": depth(coeffs)}
    Zc0 = (0, 0, 1 << c(0))
    plus = [proj(+1, Zc0, p, n) for p in pieces]
    minus = [proj(-1, Zc0, p, n) for p in pieces]
    out["dim Pi+V"] = rank([p for p in plus if any(not z.iszero() for z in p)])
    out["dim Pi-V"] = rank([p for p in minus if any(not z.iszero() for z in p)])
    out["Z^c0-invariant"] = rank(pieces + plus) == len(pieces)
    # Z-type b with all decorating pieces inside a common hyperplane {b.x = eta}
    killers = []
    for b in range(1, 2 ** n):
        vals = set()
        for p in pieces[1:]:
            vals |= {dot(b, x) for x in support(p)}
        if len(vals) == 1:
            kills_P0 = len({dot(b, x) for x in support(pieces[0])}) == 1 and vals == {dot(b, min(support(pieces[0])))}
            nm = "+".join(("c%d" % ((k - T) // 2) if (k - T) % 2 == 0 else "a%d" % ((k - T + 1) // 2)) if k >= T else "u%d" % k
                          for k in range(n) if (b >> k) & 1)
            killers.append((nm, vals.pop(), "also kills P0" if kills_P0 else "P0 survives"))
    out["Z-type killers of all decorating pieces"] = killers
    return out


def main():
    print("Part A (S0201, exhaustive):")
    for n in (1, 2, 3):
        stabs = stabilizer_pieces(n)
        print(f"  n={n}: #stabilizer rays = {len(stabs)};", part_A(n, stabs, set(stabs)))
    print("Part B (S0205, exhaustive over (s,P) at n=2, coefficient grid):")
    stabs2 = stabilizer_pieces(2)
    nb, worst = part_B(2, stabs2)
    print(f"  checked {nb} (s,P,w) triples; violations: {worst}")
    print("Part C (S0205 Description: piece and its half):")
    s = (G(1), G(1), G(1), G(1))
    h = (G(1), ZERO, G(1), ZERO)  # restriction of s to {x_1 = 0}  (x = x_1 + 2 x_2)
    rays = rays_in_span([s, h], stabs2)
    Z1 = (0, 0, 1)
    print(f"  #rays in span(s, half) = {len(rays)}; Z_1-invariant: {rank([s, h, pauli(*Z1, s, 2), pauli(*Z1, h, 2)]) == 2}")
    print("Part D (S0203 / S0210, one qubit, P = X, s = d0, Ps = d1, t = d0 + 2 d1):")
    stabs1 = stabilizer_pieces(1)
    t = (G(1), G(2))
    print(f"  t proportional to a stabilizer state: {any(rank([t, r]) == 1 for r in stabs1)}  (so chi(t) = 2)")
    depths = sorted(depth(solve2(r1, r2, t)) for r1, r2 in combinations(stabs1, 2) if rank([r1, r2]) == 2)
    print(f"  depths of t over all 15 stabilizer bases of C^2: {depths}; min = {depths[0]} (basis {{d0,d1}}, X-invariant span)")
    X = (0, 1, 0)
    for sg in (+1, -1):
        g = proj(sg, X, t, 1)
        r = normalise(g)
        print(f"  Pi_{'+' if sg > 0 else '-'}X t = {g[0]} * {r}; e^min = {depth([g[0]])}")
    s0, s1 = (G(1), ZERO), (ZERO, G(1))
    ind = [proj(+1, X, s0, 1), proj(+1, X, s1, 1)]
    print(f"  induced decomposition of Pi_+X t: {sum(1 for f in ind if any(not z.iszero() for z in f))} nonzero terms, rank {rank(ind)}")
    print("Part E (S0208, deep chain T=1, L=2):")
    for k, v in part_E(1, 2).items():
        print(f"  {k}: {v}")
    print("Part E' (S0208, deep chain T=1, L=3):")
    out = part_E(1, 3)
    print(f"  n={out['n']} rank={out['rank']} dims=({out['dim Pi+V']},{out['dim Pi-V']}) invariant={out['Z^c0-invariant']}")
    print(f"  killers: {out['Z-type killers of all decorating pieces']}")


if __name__ == "__main__":
    main()

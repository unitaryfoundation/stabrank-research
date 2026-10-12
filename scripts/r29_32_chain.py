#!/usr/bin/env python3
"""Round 29 route 32 (referee of route 19): independent rebuild of sign chains (S0562) from the
definition, atom classification (S0980), the M = 6 example (S0981), the cubic atom count (S0982) and
the enlargement V' of S0983 on small instances.  Reuses only scripts/r26_04_amax.py.
Usage: uv run --with numpy python scripts/r29_32_chain.py [s0981|hr2|cubic S|all]
"""
import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax, smith_exponents, atoms_of, I4


def is_flat(S):
    S = list(S)
    if not S or len(S) & (len(S) - 1):
        return False
    st, x0 = set(S), S[0]
    return all((a ^ b ^ x0) in st for a in S for b in S)


class Chain:
    """levels 0..L on F_2^m x F_2^r; point (x, k) is x | (k << m).
    T[k] = list of (set of base points, q: dict point -> 0/1); F[k] (k < L) = list of (set, c, e)."""

    def __init__(self, m, L, T, F, r=None):
        self.m, self.L, self.T, self.F = m, L, T, F
        self.r = r if r is not None else max(1, L.bit_length())
        self.n = m + self.r
        N0 = 1 << m
        G, eps = set(range(N0)), {x: 1 for x in range(N0)}
        self.G, self.eps, self.Z = [G], [eps], []
        for k in range(L + 1):
            cells = T[k]
            assert sorted(x for s, _ in cells for x in s) == sorted(G), "T^k not a partition of G_k"
            for s, q in cells:
                assert is_flat(s)
            Z = {x for s, q in cells for x in s if eps[x] == (-1) ** q[x]}
            self.Z.append(Z)
            if k == L:
                break
            assert sorted(x for s, _, _ in F[k] for x in s) == sorted(Z), "F^k not a partition of Z_k"
            G2, eps2 = set(), {}
            for s, c, e in F[k]:
                assert is_flat(s) and len({eps[x] for x in s}) == 1
                tr = {x ^ c for x in s}
                assert not (tr & G2), "translates not disjoint"
                G2 |= tr
                for x in tr:
                    eps2[x] = e
            G, eps = G2, eps2
            self.G.append(G)
            self.eps.append(eps)

    def pt(self, x, k):
        return x | (k << self.m)

    def pieces(self):
        """list of (state array, coefficient c_k)."""
        N, L, out = 1 << self.n, self.L, []
        ck = lambda k: Fr((-1) ** k) * Fr(2) ** (k - L - 1)
        for k in range(L + 1):
            for s, q in self.T[k]:
                a = [-1] * N
                for x in s:
                    a[self.pt(x, k)] = 2 * q[x]
                out.append((a, ck(k)))
                if k == 0:
                    out.append(([0 if (p < (1 << self.m) and p in s) else -1 for p in range(N)], ck(0)))
            if k < L:
                for s, c, e in self.F[k]:
                    a = [-1] * N
                    for x in s:
                        a[self.pt(x, k)] = 0 if self.eps[k][x] == 1 else 2
                        a[self.pt(x ^ c, k + 1)] = 0 if e == 1 else 2
                    out.append((a, ck(k + 1)))
        return out

    def check_sum(self):
        """the chain sum equals +- eps_L 1_{Z_L x L} (S0562); returns the sign."""
        N, tot = 1 << self.n, None
        acc = [[Fr(0), Fr(0)] for _ in range(N)]
        for a, c in self.pieces():
            for p in range(N):
                if a[p] >= 0:
                    acc[p][0] += c * I4[a[p]][0]
                    acc[p][1] += c * I4[a[p]][1]
        for sgn in (1, -1):
            if all(acc[p] == [Fr(sgn * self.eps[self.L][p & ((1 << self.m) - 1)])
                              if (p >> self.m == self.L and (p & ((1 << self.m) - 1)) in self.Z[self.L])
                              else Fr(0), Fr(0)] for p in range(N)):
                return sgn
        return None

    def predicted_atoms(self):
        """Theorem 3.1 of route 19, from the chain data (not from signatures)."""
        out = []
        for k in range(self.L + 1):
            trans = [{x ^ c for x in s} for s, c, e in self.F[k - 1]] if k else [set(range(1 << self.m))]
            for s, q in self.T[k]:
                for tr in trans:
                    E = s & tr
                    if not E:
                        continue
                    epsE = self.eps[k][next(iter(E))]
                    if k < self.L:
                        for f, _, _ in self.F[k]:
                            out.append(frozenset(self.pt(x, k) for x in E & f))
                        out.append(frozenset(self.pt(x, k) for x in E if (-1) ** q[x] != epsE))
                    else:
                        for v in (0, 1):
                            out.append(frozenset(self.pt(x, k) for x in E if q[x] == v))
        return {a for a in out if a}


def atom_sets(states):
    atom, sig = atoms_of(states)
    cl = {}
    for p, a in enumerate(atom):
        if any(v >= 0 for v in sig[a]):
            cl.setdefault(a, set()).add(p)
    return {frozenset(v) for v in cl.values()}


def aff(S):
    S = list(S)
    x0, basis = S[0], {}
    for x in S:
        d = x ^ x0
        while d:
            h = d.bit_length() - 1
            if h in basis:
                d ^= basis[h]
            else:
                basis[h] = d
                break
    pts = {x0}
    for b in basis.values():
        pts |= {p ^ b for p in pts}
    return pts


def is_free(N, atoms):
    """N free iff the least atom-union flat containing N has no other non-flat atom and stays in supp."""
    C, supp = set(N), set().union(*atoms)
    while True:
        C2 = aff(C)
        if not C2 <= supp:
            return False
        C2 = set().union(*[a for a in atoms if a & C2])
        if C2 == C:
            break
        C = C2
    return all(is_flat(a) for a in atoms if a <= C and a != N)


def ladder(Epts, qv, val, lift):
    """S0822 ladder for {x in E : q(x) = val}: list of (support set, phase dict) in base points,
    by an independent symplectic (Dickson) reduction.  lift(x) maps base points to chain points."""
    E = sorted(Epts)
    x0, bas = E[0], []
    for x in E:
        d = x ^ x0
        for b in bas:
            d = min(d, d ^ b)
        if d:
            bas.append(d)
    d = len(bas)
    f =[qv[_pt(x0, bas, y)] for y in range(1 << d)]
    for i in range(d):                        # ANF by Moebius transform
        for y in range(1 << d):
            if y >> i & 1:
                f[y] ^= f[y ^ (1 << i)]
    assert all(bin(y).count("1") <= 2 for y in range(1 << d) if f[y])
    Q = {(i, j) for i in range(d) for j in range(i + 1, d) if f[(1 << i) | (1 << j)]}
    lin = sum(1 << i for i in range(d) if f[1 << i])   # affine forms: (mask, const)
    con, prods = f[0], []
    while Q:
        i, j = min(Q)
        A = [sum(1 << k for k in range(d) if k not in (i, j) and tuple(sorted((i, k))) in Q), lin >> i & 1]
        B = [sum(1 << k for k in range(d) if k not in (i, j) and tuple(sorted((j, k))) in Q), lin >> j & 1]
        prods.append(((B[0] | 1 << i, B[1]), (A[0] | 1 << j, A[1])))
        Q = {e for e in Q if i not in e and j not in e}
        lin &= ~((1 << i) | (1 << j))
        for a in range(d):                    # add A*B
            for b in range(d):
                if A[0] >> a & 1 and B[0] >> b & 1:
                    if a == b:
                        lin ^= 1 << a
                    else:
                        Q ^= {tuple(sorted((a, b)))}
        lin ^= (A[0] if B[1] else 0) ^ (B[0] if A[1] else 0)
        con ^= A[1] & B[1]
    ev = lambda af, y: (bin(af[0] & y).count("1") + af[1]) & 1
    ps = [lambda y, l1=l1, l2=l2: ev(l1, y) & ev(l2, y) for l1, l2 in prods]
    ps.append(lambda y: ev((lin, con ^ val ^ 1), y))
    out, tot = [], [0] * (1 << d)
    for jj in range(len(ps)):
        sup = [y for y in range(1 << d) if ps[jj](y)]
        if not sup:
            continue
        ph = {y: sum(ps[i](y) for i in range(jj + 1, len(ps))) & 1 for y in sup}
        for y in sup:
            tot[y] += (-1) ** ph[y]
        out.append(({lift(_pt(x0, bas, y)) for y in sup}, {lift(_pt(x0, bas, y)): 2 * ph[y] for y in sup}))
    assert tot == [int(qv[_pt(x0, bas, y)] == val) for y in range(1 << d)], "ladder identity fails"
    assert len(prods) <= d // 2
    return out, len(prods)


def _pt(x0, bas, y):
    for i, b in enumerate(bas):
        if y >> i & 1:
            x0 ^= b
    return x0


def indep(states):
    import numpy as np
    out = []
    for s in states:
        cand = out + [s]
        A = np.array([[0 if v < 0 else complex(*I4[v]) for v in t] for t in cand])
        if np.linalg.matrix_rank(A) == len(cand):
            out.append(s)
    return out


def in_LS(states, vecs):
    """for each integral vector (dict point -> Gaussian int), least e with varpi^e v in L_S(span)."""
    o = sigma_and_amax(states, return_sigma=True)
    atom, sig, K = o["atom"], o["sigma"], o["K"]
    base = smith_exponents(sig)
    res = []
    for v in vecs:
        vals = {}
        for p in range(len(atom)):
            vals.setdefault(atom[p], set()).add(v.get(p, (0, 0)))
        if any(len(s) > 1 for s in vals.values()):
            res.append("not atom-constant")
            continue
        col = [next(iter(vals[a])) for a in range(K)]
        e_found = None
        for e in range(9):
            sc = 1 << (e // 2)
            c2 = [(a * sc, b * sc) for a, b in col]
            if e % 2:
                c2 = [(a - b, a + b) for a, b in c2]
            ex = smith_exponents(sig + [c2])
            if len(ex) == len(base) and sum(ex) == sum(base):
                e_found = e
                break
        res.append(e_found)
    return o, res


def report(name, ch, extra_states=()):
    pcs = [a for a, c in ch.pieces()]
    sgn = ch.check_sum()
    at = atom_sets(pcs)
    pred = ch.predicted_atoms()
    nonflat = [a for a in at if not is_flat(a)]
    print("%s: n=%d M=%d chain sum sign=%s; atoms=%d predicted=%d equal=%s; non-flat=%d free=%s"
          % (name, ch.n, len(pcs), sgn, len(at), len(pred), at == pred, len(nonflat),
             [is_free(a, at) for a in nonflat]))
    return pcs, at


def theorem_Vprime(ch, at):
    """S0983's V': flat atoms, cells E x k (k < L), top cells and one top atom's ladder."""
    N, sts, rsum = 1 << ch.n, [], 0
    st = lambda S, ph=None: [(ph or {}).get(p, 0) if p in S else -1 for p in range(N)]
    sts += [st(a) for a in at if is_flat(a)]
    for k in range(ch.L + 1):
        trans = [{y ^ c for y in s} for s, c, e in ch.F[k - 1]] if k else [set(range(1 << ch.m))]
        for s, q in ch.T[k]:
            for tr in trans:
                E = s & tr
                if not E:
                    continue
                sts.append(st({ch.pt(x, k) for x in E}))
                if k == ch.L and len({q[x] for x in E}) == 2:
                    lad, rE = ladder(E, q, 1, lambda x, k=k: ch.pt(x, k))
                    rsum += rE + 1
                    sts += [st(S, ph) for S, ph in lad]
    return sts, rsum


def analyse(name, ch, amax_V=True):
    pcs, at = report(name, ch)
    sgn = ch.check_sum()
    mask = (1 << ch.m) - 1
    t = {p: (-sgn * 0 + sgn * ch.eps[ch.L][p & mask], 0) for p in range(1 << ch.n)
         if p >> ch.m == ch.L and (p & mask) in ch.Z[ch.L]}
    V = indep(pcs)
    print("  dim V = %d, |atoms| = %d" % (len(V), len(at)))
    if amax_V and len(V) <= 8:
        o, (e,) = in_LS(V, [t])
        print("  V : |Sigma|=%d exps=%s a_max=%s e_min(V,t)=%s" % (o["nsigma"], o["exps"], o["amax"], e))
    sts, rsum = theorem_Vprime(ch, at)
    Vp = indep(sts)
    M = len(pcs)
    bound = 2 * M ** 3 + (ch.m // 2 + 2) * M ** 2
    print("  V' (S0983): %d states listed, dim %d, ladder states %d; bound 2M^3+(m/2+2)M^2 = %d"
          % (len(sts), len(Vp), rsum, bound))
    if len(Vp) <= 8:
        vecs = [t] + [{p: (1, 0) for p in a} for a in at]
        vecs += [{p: I4[v[p]] for p in range(len(v)) if v[p] >= 0} for v in pcs]
        o, res = in_LS(Vp, vecs)
        print("  V': |Sigma|=%d exps=%s a_max=%s; depth of t, atoms, pieces in L_S(V'): %s"
              % (o["nsigma"], o["exps"], o["amax"], sorted(set(map(str, res)))))
    return V, Vp, t


def bits(x, *js):
    return [(x >> (j - 1)) & 1 for j in js]


def s0981(top="x2x3+x4"):
    m = 4 if top == "x2x3+x4" else 5
    A = set(range(1 << m))
    x = lambda p, j: (p >> (j - 1)) & 1
    F1 = {p for p in A if x(p, 1) == 0}
    F2 = {p for p in A if x(p, 1) == 1 and x(p, m) == 0}
    qtop = (lambda p: (x(p, 2) & x(p, 3)) ^ x(p, 4)) if m == 4 else (lambda p: (x(p, 2) & x(p, 3)) ^ (x(p, 4) & x(p, 5)))
    T0 = [(A, {p: x(p, 1) & x(p, m) for p in A})]
    T1 = [(F1, {p: qtop(p) for p in F1}), (F2, {p: 0 for p in F2})]
    return Chain(m, 1, [T0, T1], [[(F1, 0, 1), (F2, 0, 1)]])


def cubic(s, nonzero_q=False):
    """S0982: coordinates y1,y2,y3 (s bits each), z1, z2; L = 2.  nonzero_q: top q = y3-parity
    times z... is not used; all q = 0 except q^0 = z1 z2."""
    m = 3 * s + 2
    A = set(range(1 << m))
    y = lambda p, b: (p >> (s * (b - 1))) & ((1 << s) - 1)
    z1 = lambda p: (p >> (3 * s)) & 1
    z2 = lambda p: (p >> (3 * s + 1)) & 1
    rest = {p for p in A if z1(p) == 1 and z2(p) == 0}
    zero = lambda S: {p: 0 for p in S}
    cell = lambda b, v: {p for p in A if z1(p) == 0 and y(p, b) == v}
    p_ = 1 << s
    T0 = [(A, {p: z1(p) & z2(p) for p in A})]
    F0 = [(cell(1, v), 0, 1) for v in range(p_)] + [(rest, 0, 1)]
    T1 = [(cell(2, w), zero(cell(2, w))) for w in range(p_)] + [(rest, zero(rest))]
    F1 = [(cell(3, u), 0, 1) for u in range(p_)] + [(rest, 0, 1)]
    Z1 = {p for p in A if z1(p) == 0}
    T2 = [(Z1, zero(Z1)), (rest, zero(rest))]
    return Chain(m, 2, [T0, T1, T2], [F0, F1])


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("s0981", "all"):
        analyse("S0981 chain (top q = x2x3+x4)", s0981())
    if what in ("hr2", "all"):
        analyse("variant, top q = x2x3+x4x5 (half-rank 2)", s0981("hr2"))
    if what in ("cubic", "all"):
        for s in ([int(sys.argv[2])] if what == "cubic" else [1, 2]):
            ch = cubic(s)
            V, Vp, t = analyse("S0982 chain s=%d" % s, ch, amax_V=False)
            print("  p^3 = %d; M = 3*2^s+7 = %d" % (8 ** s, 3 * 2 ** s + 7))

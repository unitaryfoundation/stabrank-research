#!/usr/bin/env python3
"""Round 26 route 05 (referee of round-25 route 03): exact checks of the counterexamples.

Part A  S = {x in F_2^5 : x1x2 + x3x4 + x5 = 1}: |S| = 16, S is not a flat, contains no
        3-flat, and is not the symmetric difference of two distinct affine flats.
        (Used for S0153(4),(6): the pair 1_S = 1/2*1 - 1/2*(-1)^q is totally deep and
        exchange-stable; its multiple (1+i)*1_S violates the unit test vector.)
Part B  S0145 last clause: a 2-qubit exact decomposition where the ratio-flip deficit is
        absorbed by two third pieces of valuation m+1, none at m+delta = m+2.
Part C  S0146(4): (i) depth-1 same-flat pair with ratio i^x whose sum is a stabilizer state;
        (ii) depth-2 same-flat pair with real ratio whose sum has full support.
Part D  S0148 triangle: an independent uniformly deep triangle of depth 2 whose sum is not
        a stabilizer state (support of size 3).
All arithmetic is exact in Z[i] (pairs of Python ints); v = v_{1+i}(z) = v_2(N(z)).
"""
from itertools import product

# ---------- Gaussian integers ----------
def gadd(a, b): return (a[0] + b[0], a[1] + b[1])
def gmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def gneg(a): return (-a[0], -a[1])
ZERO, ONE, I = (0, 0), (1, 0), (0, 1)
W = (1, 1)  # varpi = 1+i
INF = 10**9

def v(z):
    """(1+i)-adic valuation of a Gaussian integer = 2-adic valuation of its norm."""
    n = z[0] * z[0] + z[1] * z[1]
    if n == 0:
        return INF
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k

def gpow(a, k):
    r = ONE
    for _ in range(k):
        r = gmul(r, a)
    return r

def det(M):
    """Exact determinant over Z[i] by cofactor expansion (small matrices only)."""
    n = len(M)
    if n == 1:
        return M[0][0]
    s = ZERO
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = gmul(M[0][j], det(minor))
        s = gadd(s, term if j % 2 == 0 else gneg(term))
    return s

# ---------- Part A ----------
def part_A():
    n = 5
    pts = list(range(2 ** n))
    bit = lambda x, i: (x >> i) & 1
    q = lambda x: (bit(x, 0) * bit(x, 1) + bit(x, 2) * bit(x, 3) + bit(x, 4)) % 2
    S = sum(1 << x for x in pts if q(x) == 1)
    # all linear subspaces of F_2^5 as frozensets
    subspaces = {frozenset([0])}
    frontier = [frozenset([0])]
    while frontier:
        new = []
        for U in frontier:
            for a in pts:
                if a not in U:
                    U2 = frozenset(U | {u ^ a for u in U})
                    if U2 not in subspaces:
                        subspaces.add(U2)
                        new.append(U2)
        frontier = new
    flats = {}
    for U in subspaces:
        for a in pts:
            mask = sum(1 << (u ^ a) for u in U)
            flats[mask] = len(U)
    print("Part A: |S| =", bin(S).count("1"), "; #subspaces =", len(subspaces), "; #flats =", len(flats))
    print("  S is a flat:", S in flats)
    big_in_S = [m for m, sz in flats.items() if sz >= 8 and (m & ~S) == 0]
    print("  flats of size >= 8 inside S:", len(big_in_S),
          "; largest flat inside S has size", max(sz for m, sz in flats.items() if (m & ~S) == 0))
    symdiff = [(A, S ^ A) for A in flats if (S ^ A) in flats and (S ^ A) != A]
    print("  pairs of distinct flats with A xor A' = S:", len(symdiff))
    # the decomposition 1_S = 1/2*1 - 1/2*(-1)^q, checked as 2*1_S = 1 - (-1)^q
    ok = all((2 if q(x) else 0) == 1 - (-1) ** q(x) for x in pts)
    print("  identity 2*1_S = 1 - (-1)^q holds:", ok)

# ---------- Part B ----------
def part_B():
    # points of F_2^2 indexed x = x1 + 2*x2: (0,0),(1,0),(0,1),(1,1)
    P = [(0, 0), (1, 0), (0, 1), (1, 1)]
    s_l = [ONE] * 4                                        # 1
    s_lp = [ONE if x1 == 0 else gneg(ONE) for x1, x2 in P]  # (-1)^{x1}
    s_j1 = [ONE if (x1, x2) == (1, 0) else ZERO for x1, x2 in P]  # delta_{(1,0)}
    s_j2 = [ONE if x2 == 0 else ZERO for x1, x2 in P]      # 1_{x2=0}
    pieces = [s_l, s_lp, s_j1, s_j2]
    # coefficients b = varpi^{-3} * B with B integral; valuations of b are v(B)-3
    B = [ONE, gneg(ONE), gneg(W), gmul(I, W)]
    vb = [v(c) - 3 for c in B]
    print("Part B: valuations of b:", vb)
    Tsc = [ZERO] * 4  # varpi^3 * t
    for c, s in zip(B, pieces):
        Tsc = [gadd(Tsc[k], gmul(c, s[k])) for k in range(4)]
    vt = [v(z) - 3 if z != ZERO else INF for z in Tsc]
    print("  v(t(x)) at (00,10,01,11):", vt)
    for k in (0, 1):
        cover = [i for i in range(4) if pieces[i][k] != ZERO]
        m = min(vb[i] for i in cover)
        mins = [i for i in cover if vb[i] == m]
        r = ZERO
        for i in cover:
            if i not in (0, 1):
                r = gadd(r, gmul(B[i], pieces[i][k]))
        delta = (v(gadd(Tsc[k], gneg(r))) - 3) - m
        third = [vb[i] for i in cover if i not in (0, 1)]
        rho = gmul(s_l[k], s_lp[k])  # conj(tau_l)*tau_l' with tau_l = 1
        print(f"  point {P[k]}: m={m}, minimal pieces={mins}, rho={rho}, delta={delta if delta < INF/2 else 'inf'},"
              f" v(t)={vt[k] if vt[k] < INF/2 else 'inf'}, third-piece valuations={third}")
    M = [[pieces[i][k] for i in range(4)] for k in range(4)]
    print("  det of the 4x4 evaluation matrix:", det(M), "(nonzero: independent)")

# ---------- Part C ----------
def part_C():
    # (i) A = F_2, s_l = 1, s_l' = i^x, b = (varpi^{-1}, -varpi^{-1})
    # varpi*t = 1 - i^x
    Tsc = [gadd(ONE, gneg(gpow(I, x))) for x in (0, 1)]
    print("Part C(i): varpi*t =", Tsc, "; v(t) =", [v(z) - 1 if z != ZERO else 'inf' for z in Tsc],
          "; support size", sum(z != ZERO for z in Tsc))
    # (ii) A = F_2, s_l = 1, s_l' = (-1)^x, b = varpi^{-2}*(1, c), c = -1 + varpi^3
    c = gadd(gneg(ONE), gpow(W, 3))
    print("Part C(ii): c =", c, "v(c) =", v(c))
    Tsc = [gadd(ONE, gmul(c, ONE)), gadd(ONE, gneg(c))]  # varpi^2 * t at x=0,1
    print("  varpi^2*t =", Tsc, "; v(t) =", [v(z) - 2 for z in Tsc], "(both >= 0: integral, full support)")

# ---------- Part D ----------
def part_D():
    P = [(0, 0), (1, 0), (0, 1), (1, 1)]
    A1 = {(0, 0), (1, 0)}; A2 = {(0, 0), (0, 1)}; A3 = {(1, 0), (0, 1)}
    pieces = [[ONE if p in A else ZERO for p in P] for A in (A1, A2, A3)]
    Tsc = [ZERO] * 4  # varpi^2 * t with b = varpi^{-2} for all three
    for s in pieces:
        Tsc = [gadd(Tsc[k], s[k]) for k in range(4)]
    print("Part D: varpi^2*t =", Tsc, "; v(t) =", [v(z) - 2 if z != ZERO else 'inf' for z in Tsc])
    M = [[pieces[i][k] for i in range(3)] for k in range(3)]  # rows 00,10,01
    print("  det on rows 00,10,01:", det(M), "; support of t has size", sum(z != ZERO for z in Tsc),
          "(3 is not a power of 2: t is not a stabilizer state)")

def part_B2():
    """Integral target, on F_2^3 (x = (x1,x2,x3)); the pieces are dependent (allowed by S0145)."""
    P = list(product((0, 1), repeat=3))
    P = [(x1, x2, x3) for (x3, x2, x1) in P]  # any fixed order
    def ind(cond): return [ONE if cond(p) else ZERO for p in P]
    s_l = ind(lambda p: p[2] == 0)
    s_lp = [ (ONE if p[0] == 0 else gneg(ONE)) if p[2] == 0 else ZERO for p in P]
    j1 = ind(lambda p: p == (1, 0, 0))
    j2 = ind(lambda p: p[1] == 0 and p[2] == 0)
    k00 = ind(lambda p: p[0] == 0 and p[1] == 0)
    d001 = ind(lambda p: p == (0, 0, 1))
    k11 = ind(lambda p: p[0] == 1 and p[1] == 1)
    d111 = ind(lambda p: p == (1, 1, 1))
    pieces = [s_l, s_lp, j1, j2, k00, d001, k11, d111]
    # coefficients times varpi^3 (all integral):
    w3 = gpow(W, 3)
    B = [ONE, gneg(ONE), gneg(W), gmul(I, W),
         gadd(w3, gneg(gmul(I, W))),     # varpi^3*(1 - i varpi^{-2})
         gmul(I, W),                     # varpi^3*(i varpi^{-2})
         gadd(w3, (-2, 0)),              # varpi^3*(1 - 2 varpi^{-3})
         (2, 0)]                         # varpi^3*(2 varpi^{-3})
    vb = [v(c) - 3 for c in B]
    Tsc = [ZERO] * 8
    for c, s in zip(B, pieces):
        Tsc = [gadd(Tsc[k], gmul(c, s[k])) for k in range(8)]
    tvals = {}
    for k, p in enumerate(P):
        z = Tsc[k]
        # divide by varpi^3 exactly: z / varpi^3, varpi^3 = -2+2i, N = 8
        num = gmul(z, (-2, -2))  # z * conj(varpi^3)
        assert num[0] % 8 == 0 and num[1] % 8 == 0, (p, z)
        tvals[p] = (num[0] // 8, num[1] // 8)
    print("Part B2: valuations of b:", vb)
    print("  t =", {p: tvals[p] for p in P if tvals[p] != ZERO}, "(integral)")
    for x in [(0, 0, 0), (1, 0, 0)]:
        k = P.index(x)
        cover = [i for i in range(8) if pieces[i][k] != ZERO]
        m = min(vb[i] for i in cover)
        mins = [i for i in cover if vb[i] == m]
        r = ZERO
        for i in cover:
            if i not in (0, 1):
                r = gadd(r, gmul(B[i], pieces[i][k]))
        delta = (v(gadd(Tsc[k], gneg(r))) - 3) - m
        rho = gmul(s_l[k], s_lp[k])
        vt = v(tvals[x])
        print(f"  point {x}: m={m}, minimal={mins}, rho={rho}, delta={delta if delta < INF/2 else 'inf'},"
              f" v(t)={vt if vt < INF/2 else 'inf'}, third-piece valuations={[vb[i] for i in cover if i not in (0, 1)]}")
    M = [[pieces[i][k] for i in range(8)] for k in range(8)]
    print("  det of the 8x8 evaluation matrix:", det(M),
          "(zero: these 8 pieces are dependent; S0145 is stated for any exact decomposition)")

if __name__ == "__main__":
    part_A(); part_B(); part_B2(); part_C(); part_D()

"""Exact verification of point-capture families printed by ptcap (route 53).
usage: python ptcap_verify.py LOGFILE [all]
For the last FAM block (or all blocks with 'all'): builds the Clifford phases over Z[i],
computes the exact capture c = ||P_V delta_0||^2 as a rational number (Gram system solved
over Q(i) with Fractions), reports rank, and whether delta_0 lies in the span exactly,
and gives the exact coefficients when it does. Also computes the principal-minor (pm)
vectors of the F_2 forms beta_j (39 Lemma 6.1) and their F_2-rank (pm-independence).
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations


class Q:  # element of Q(i)
    __slots__ = ("r", "i")

    def __init__(s, r=0, i=0):
        s.r, s.i = Fr(r), Fr(i)

    def __add__(s, o): return Q(s.r + o.r, s.i + o.i)
    def __sub__(s, o): return Q(s.r - o.r, s.i - o.i)
    def __mul__(s, o): return Q(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
    def conj(s): return Q(s.r, -s.i)
    def n2(s): return s.r * s.r + s.i * s.i
    def inv(s):
        d = s.n2()
        return Q(s.r / d, -s.i / d)
    def iszero(s): return s.r == 0 and s.i == 0
    def __repr__(s):
        return f"({s.r}{'+' if s.i >= 0 else ''}{s.i}i)"


I4 = [Q(1, 0), Q(0, 1), Q(-1, 0), Q(0, -1)]


def parse(path):
    fams, cur, hdr = [], None, None
    for line in open(path):
        line = line.strip()
        if line.startswith("FAM"):
            hdr, cur = line, []
        elif line.startswith("PH") and cur is not None:
            parts = line.split()
            a = [int(ch) for ch in parts[1][2:]]
            bs = parts[2][2:]
            b = [tuple(map(int, e.split("-"))) for e in bs.split(",") if e]
            cur.append((a, b))
        elif line.startswith("END") and cur is not None:
            fams.append((hdr, cur))
            cur = None
    return fams


def phase_vec(h, a, b):
    v = []
    for x in range(1 << h):
        bits = [(x >> s) & 1 for s in range(h)]
        q = sum(a[s] * bits[s] for s in range(h)) + 2 * sum(bits[s] * bits[t] for s, t in b)
        v.append(q % 4)
    return v  # exponents of i


def pm_vec(h, a, b):
    """principal minors det(beta_S) over F_2 for all S (bitmask), beta_ss = a_s mod 2."""
    beta = [[0] * h for _ in range(h)]
    for s in range(h):
        beta[s][s] = a[s] & 1
    for s, t in b:
        beta[s][t] ^= 1
        beta[t][s] ^= 1
    out = 0
    for S in range(1 << h):
        idx = [s for s in range(h) if (S >> s) & 1]
        M = [[beta[i][j] for j in idx] for i in idx]
        # det over F_2
        n, d = len(M), 1
        M = [row[:] for row in M]
        for c in range(n):
            piv = next((r for r in range(c, n) if M[r][c]), None)
            if piv is None:
                d = 0
                break
            M[c], M[piv] = M[piv], M[c]
            for r in range(c + 1, n):
                if M[r][c]:
                    M[r] = [x ^ y for x, y in zip(M[r], M[c])]
        if d:
            out |= 1 << S
    return out


def f2rank(vecs):
    basis = []
    for v in vecs:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v)
    return len(basis)


def solve(Arows, rhs):
    """Gaussian elimination over Q(i): A (m x n, list of rows) y = rhs. Returns (consistent, y, rank)."""
    m, n = len(Arows), len(Arows[0])
    M = [row[:] + [rhs[k]] for k, row in enumerate(Arows)]
    piv_cols, r = [], 0
    for c in range(n):
        pr = next((k for k in range(r, m) if not M[k][c].iszero()), None)
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        iv = M[r][c].inv()
        M[r] = [x * iv for x in M[r]]
        for k in range(m):
            if k != r and not M[k][c].iszero():
                f = M[k][c]
                M[k] = [x - f * y for x, y in zip(M[k], M[r])]
        piv_cols.append(c)
        r += 1
        if r == m:
            break
    consistent = all(M[k][n].iszero() for k in range(r, m))
    y = [Q() for _ in range(n)]
    for k, c in enumerate(piv_cols):
        y[c] = M[k][n]
    return consistent, y, r


def analyse(hdr, fam):
    h = len(fam[0][0])
    N = 1 << h
    p = len(fam)
    V = [phase_vec(h, a, b) for a, b in fam]
    W = [[I4[V[j][x]] for j in range(p)] for x in range(N)]  # N x p
    # Gram G_{jk} = <w_j, w_k> = sum conj(w_j) w_k ; e_j = <w_j, delta_0> = conj(w_j(0)) = 1 (w_j(0)=1 since Q(0)=0)
    G = [[Q() for _ in range(p)] for _ in range(p)]
    for j in range(p):
        for k in range(p):
            s = [0, 0, 0, 0]
            for x in range(N):
                s[(V[k][x] - V[j][x]) % 4] += 1
            G[j][k] = Q(s[0] - s[2], s[1] - s[3])
    e = [W[0][j].conj() for j in range(p)]
    ok, y, rank = solve(G, e)
    cap = Fr(0)
    for j in range(p):
        cap += (e[j].conj() * y[j]).r
    # exact containment: solve W c = delta_0
    delta = [Q(1 if x == 0 else 0) for x in range(N)]
    cons, coef, rkW = solve(W, delta)
    pms = [pm_vec(h, a, b) for a, b in fam]
    print(hdr)
    print(f"  h={h} p={p} rank={rkW} exact capture c={cap} = {float(cap):.12f}; 2^h c = {cap * N} ; (2^h c)/p^2 = {float(cap * N / (p * p)):.6f}")
    print(f"  delta_0 in span exactly: {cons}")
    if cons:
        # check
        for x in range(N):
            s = Q()
            for j in range(p):
                s = s + W[x][j] * coef[j]
            assert (s - delta[x]).iszero()
        print("  coefficients (verified W c = delta_0):", coef)
    print(f"  pm vectors F_2-rank = {f2rank(pms)} of {p}")
    if cons:
        # 39 Cor 6.3: J = {j : pi^h c_j is a unit}, i.e. v_2(|c_j|^2) = -h
        def v2(fr):
            if fr == 0:
                return 10 ** 9
            n, d, v = fr.numerator, fr.denominator, 0
            while n % 2 == 0:
                n //= 2; v += 1
            while d % 2 == 0:
                d //= 2; v -= 1
            return v
        J = [j for j in range(p) if v2(coef[j].n2()) == -h]
        s = 0
        for j in J:
            s ^= pms[j]
        print(f"  Cor 6.3 set J = {J} (|J|={len(J)}); sum of pm over J = top monomial only: {s == 1 << ((1 << h) - 1)}")
    # route 52 radical splitting: B_j = beta_j - beta_1; e admissible iff e^T B_j e = 0 for all j;
    # r(e) = F_2-rank of {B_j e}; rho = min over admissible e != 0
    betas = []
    for a, b in fam:
        B = [[0] * h for _ in range(h)]
        for s_ in range(h):
            B[s_][s_] = a[s_] & 1
        for s_, t_ in b:
            B[s_][t_] ^= 1
            B[t_][s_] ^= 1
        betas.append(B)
    Bd = [[[betas[j][u][v] ^ betas[0][u][v] for v in range(h)] for u in range(h)] for j in range(p)]
    rho, arg, nadm = None, None, 0
    for e in range(1, 1 << h):
        ev = [(e >> s_) & 1 for s_ in range(h)]
        if any(sum(Bd[j][s_][s_] * ev[s_] for s_ in range(h)) % 2 for j in range(p)):
            continue
        nadm += 1
        vecs = []
        for j in range(p):
            w = 0
            for u in range(h):
                if sum(Bd[j][u][v] * ev[v] for v in range(h)) % 2:
                    w |= 1 << u
            vecs.append(w)
        r = f2rank(vecs)
        if rho is None or r < rho:
            rho, arg = r, e
    print(f"  route-52 rho = min_e r(e) = {rho} (h-1 = {h - 1}); admissible e count = {nadm}; argmin e = {arg:0{h}b}" if rho is not None else "  route-52: no admissible e")
    distinct_beta = len(set((tuple(x & 1 for x in a), tuple(sorted(b))) for a, b in fam))
    print(f"  distinct F_2 forms beta: {distinct_beta}")
    return cap, cons


if __name__ == "__main__":
    fams = parse(sys.argv[1])
    todo = fams if (len(sys.argv) > 2 and sys.argv[2] == "all") else fams[-1:]
    for hdr, fam in todo:
        analyse(hdr, fam)

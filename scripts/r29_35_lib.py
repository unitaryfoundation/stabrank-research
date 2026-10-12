"""Round 29 route 35: exact pi-adic depth of decompositions of the T state t_n = sum_x w^|x| e_x.

Conventions (attacks/round29-depth/35-tstate-depth.md, Def 0.1): K = Q(w), w = zeta_8, pi = 1 - w,
v_pi(x) = v_2(N_{K/Q}(x)).  Stabilizer states are int code arrays (as in r26_04_amax): -1 off the
support, k in {0,1,2,3} meaning i^k.  t = t^+ + w t^-, t^+-, coefficients over Q(i) (Prop 1.2).
Exact arithmetic only: GQ (Gaussian rationals, from r26_04_amax) and Z[zeta_8] 4-vectors of Fractions.
"""
import itertools
import math
from fractions import Fraction
import numpy as np
from r26_04_amax import GQ, gq_inverse, pick_pivot_rows, gval, sigma_and_amax, is_stabilizer, I4

INF = 10 ** 9


def popcount(x):
    return bin(x).count("1")


def tpm(n):
    """(t^+, t^-) as lists of GQ: t^+ = sum_{|x| even} i^{|x|/2}, t^- = sum_{|x| odd} i^{(|x|-1)/2}."""
    tp, tm = [], []
    for x in range(1 << n):
        w = popcount(x)
        if w % 2 == 0:
            tp.append(GQ(*I4[(w // 2) % 4])); tm.append(GQ(0))
        else:
            tp.append(GQ(0)); tm.append(GQ(*I4[((w - 1) // 2) % 4]))
    return tp, tm


def v2(q):
    """2-adic valuation of a Fraction."""
    if q == 0:
        return INF
    a, b = q.numerator, q.denominator
    return ((a & -a).bit_length() - 1) - ((b & -b).bit_length() - 1)


def vvarpi(z):
    """varpi-adic valuation of a GQ."""
    if z.iszero():
        return INF
    D = z.re.denominator * z.im.denominator // math.gcd(z.re.denominator, z.im.denominator)
    g = (int(z.re * D), int(z.im * D))
    return gval(g) - 2 * v2(Fraction(D))


def vpi_pair(a, b):
    """v_pi(a + w b) for a, b in Q(i) by Prop 1.2(b)."""
    va, vb = vvarpi(a), vvarpi(b)
    if va == INF and vb == INF:
        return INF
    if va == vb:
        return 2 * va + 1
    return 2 * min(va, vb)


# ---------------------------------------------------------- Z[zeta_8] as 4-vectors (cross-check)
def zmul(x, y):
    out = [Fraction(0)] * 4
    for i in range(4):
        for j in range(4):
            k = i + j
            if k < 4:
                out[k] += x[i] * y[j]
            else:
                out[k - 4] -= x[i] * y[j]
    return out


def zgal(x, k):
    """sigma_k: w -> w^k (k odd)."""
    out = [Fraction(0)] * 4
    for i in range(4):
        e = (i * k) % 8
        if e < 4:
            out[e] += x[i]
        else:
            out[e - 4] -= x[i]
    return out


def zfrom_pair(a, b):
    """a + w b with a, b GQ (i = w^2) as a 4-vector."""
    return [a.re, b.re, a.im, b.im]


def vpi_norm(x):
    """v_pi(x) = v_2(N_{K/Q}(x)), exact via the four conjugates."""
    if all(c == 0 for c in x):
        return INF
    p = x
    for k in (3, 5, 7):
        p = zmul(p, zgal(x, k))
    assert p[1] == p[2] == p[3] == 0
    return v2(p[0])


# ---------------------------------------------------------- exact solving and span analysis
from r26_04_amax import smith_exponents

CODE = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}


def gq_of(code):
    return GQ(0) if code < 0 else GQ(*I4[code])


def solve_exact(states, target):
    """coefficients (GQ) of target in the independent code arrays `states`; None if not in span."""
    M = len(states)
    N = [[gq_of(int(s[x])) for s in states] for x in range(len(target))]
    piv = pick_pivot_rows(N)
    if len(piv) < M:
        return "dependent"
    Np = gq_inverse([N[i] for i in piv])
    c = [GQ(0) for _ in range(M)]
    for j in range(M):
        for l, i in enumerate(piv):
            if not target[i].iszero():
                c[j] = c[j] + Np[j][l] * target[i]
    for x in range(len(target)):
        acc = GQ(0)
        for j in range(M):
            if not N[x][j].iszero() and not c[j].iszero():
                acc = acc + N[x][j] * c[j]
        if not (acc - target[x]).iszero():
            return None
    return c


def is_independent(states):
    N = [[gq_of(int(s[x])) for s in states] for x in range(len(states[0]))]
    return len(pick_pivot_rows(N)) == len(states)


def basis_depth(states, tp, tm, check_norm=True):
    """pi-depth d_pi(B) of t = t^+ + w t^- in basis `states`, plus varpi depths of t^+, t^-."""
    a = solve_exact(states, tp)
    b = solve_exact(states, tm)
    if a is None or b is None or a == "dependent":
        return None
    vp = [vpi_pair(x, y) for x, y in zip(a, b)]
    if check_norm:
        for x, y, v in zip(a, b, vp):
            assert vpi_norm(zfrom_pair(x, y)) == v, "v_pi cross-check failed"
    d = max(0, -min(vp))
    ep = max(0, -min(vvarpi(x) for x in a))
    em = max(0, -min(vvarpi(y) for y in b))
    return dict(d=d, ep=ep, em=em, vpi=vp, a=a, b=b)


def full_code(col, atom):
    return np.array([CODE[col[atom[x]]] if col[atom[x]] != (0, 0) else -1 for x in range(len(atom))],
                    dtype=np.int64)


def span_report(states, n, tp=None, tm=None, max_bases=100000):
    """rays, R-Smith exponents of L_V/L_S, presented depth, and e_min over all stabilizer bases."""
    if tp is None:
        tp, tm = tpm(n)
    M = len(states)
    r = sigma_and_amax(states, return_sigma=True)
    rays = [full_code(col, r["atom"]) for col in r["sigma"]]
    pres = basis_depth(states, tp, tm)
    out = dict(M=M, nrays=len(rays), exps=r["exps"], exps_B=r["exps_B"], pres=pres["d"] if pres else None,
               pres_pm=(pres["ep"], pres["em"]) if pres else None)
    out["emin_lat"] = lattice_emin(rays, tp, tm)
    if math.comb(len(rays), M) > max_bases:
        out["emin"] = out["emin_lat"][0]
        out["bases_enumerated"] = False
        return out, rays
    ds, lm = [], []
    for k, B in enumerate(itertools.combinations(range(len(rays)), M)):
        sts = [rays[j] for j in B]
        res = basis_depth(sts, tp, tm, check_norm=False)
        if res is None:
            continue
        ex = smith_exponents([[I4[c] if c >= 0 else (0, 0) for c in s] for s in sts])
        latmax = (sum(ex) == sum(r["exps"]))
        ds.append((res["d"], res["ep"], res["em"], latmax))
    out["nbases"] = len(ds)
    out["dist"] = sorted(set(ds))
    out["emin"] = min(d[0] for d in ds)
    out["emin_latmax"] = sorted(set(d[0] for d in ds if d[3]))
    out["emin_pm"] = (min(d[1] for d in ds), min(d[2] for d in ds))
    return out, rays


def ls_basis(rays):
    """an R-basis of L_S = sum_s R s (columns, GQ) by valuation-pivoted column elimination."""
    K = len(rays[0])
    work = [[gq_of(int(c)) for c in s] for s in rays]
    basis = []
    for row in range(K):
        cand = [j for j, c in enumerate(work) if not c[row].iszero()]
        if not cand:
            continue
        p = min(cand, key=lambda j: vvarpi(work[j][row]))
        inv = work[p][row].inv()
        for j in cand:
            if j != p:
                f = work[j][row] * inv
                work[j] = [a - f * b for a, b in zip(work[j], work[p])]
        basis.append(work.pop(p))
    assert all(all(z.iszero() for z in c) for c in work)
    return basis


def solve_cols(cols, target):
    M = len(cols)
    N = [[cols[j][x] for j in range(M)] for x in range(len(target))]
    piv = pick_pivot_rows(N)
    assert len(piv) == M
    Np = gq_inverse([N[i] for i in piv])
    c = [GQ(0) for _ in range(M)]
    for j in range(M):
        for l, i in enumerate(piv):
            if not target[i].iszero():
                c[j] = c[j] + Np[j][l] * target[i]
    for x in range(len(target)):
        acc = GQ(0)
        for j in range(M):
            acc = acc + N[x][j] * c[j]
        assert (acc - target[x]).iszero(), "target not in span"
    return c


def lattice_emin(rays, tp, tm):
    """S0101 over O_(pi): e_min_pi(V,t) = order of t modulo L_S (x) O; also varpi orders of t^+, t^-."""
    B = ls_basis(rays)
    a = solve_cols(B, tp)
    b = solve_cols(B, tm)
    d = max(0, -min(vpi_pair(x, y) for x, y in zip(a, b)))
    return d, max(0, -min(vvarpi(x) for x in a)), max(0, -min(vvarpi(y) for y in b))


def single_depth(states, target):
    """varpi-depth of a Q(i)-rational target (e.g. cat) in a basis."""
    a = solve_exact(states, target)
    if a is None or a == "dependent":
        return None
    return max(0, -min(vvarpi(x) for x in a)), [vvarpi(x) for x in a]


# ---------------------------------------------------------- stabilizer states for small n
def affine_flats(n):
    """all affine flats of F_2^n as sorted tuples."""
    pts = [frozenset([x]) for x in range(1 << n)]
    flats, layer = set(pts), set(pts)
    while layer:
        new = set()
        for F in layer:
            x0 = min(F)
            for d in range(1, 1 << n):
                if (x0 ^ d) in F:
                    continue
                G = F | frozenset(y ^ d for y in F)
                if G not in flats:
                    new.add(G)
        flats |= new
        layer = new
    return [tuple(sorted(F)) for F in flats]


def flat_basis(F):
    x0 = F[0]
    lead = {}
    for x in F:
        d = x ^ x0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                break
    return x0, list(lead.values())


def all_stab(n):
    """all stabilizer states of n qubits as code arrays (first support entry has phase 0)."""
    out = []
    for F in affine_flats(n):
        x0, bs = flat_basis(F)
        k = len(bs)
        pairs = list(itertools.combinations(range(k), 2))
        for lin in itertools.product(range(4), repeat=k):
            for quad in itertools.product((0, 2), repeat=len(pairs)):
                s = -np.ones(1 << n, dtype=np.int64)
                for y in range(1 << k):
                    x = x0
                    for j in range(k):
                        if (y >> j) & 1:
                            x ^= bs[j]
                    ph = sum(lin[j] for j in range(k) if (y >> j) & 1)
                    ph += sum(q for (j, l), q in zip(pairs, quad) if (y >> j) & 1 and (y >> l) & 1)
                    s[x] = ph % 4
                out.append(s)
    return out


def code_to_complex(s):
    return np.array([0 if c < 0 else 1j ** int(c) for c in s], dtype=complex)


def complex_to_code(v, tol=1e-7):
    """unit-normalise a numerically stabilizer vector to a code array (None if entries not mu_4 * const)."""
    nz = np.flatnonzero(np.abs(v) > tol)
    v = v / v[nz[0]]
    out = -np.ones(len(v), dtype=np.int64)
    for x in nz:
        k = int(np.round(np.angle(v[x]) / (np.pi / 2))) % 4
        if abs(v[x] - 1j ** k) > 1e-6:
            return None
        out[x] = k
    return out

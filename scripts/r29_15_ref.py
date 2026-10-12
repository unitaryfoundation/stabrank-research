#!/usr/bin/env python3
"""Round 29 route 15: independent referee check of route 02's sign chains (S0640-S0642).
Self-contained (stdlib + numpy); imports NO r29_02_* / r28_02_exact_support / r26_04_amax code
for the evaluation.  Steps: (1) load pieces (route-02 dump, or rebuild with a builder);
(2) exact target identity (Fractions); (3) structure check against Definition 2.3 of S0562;
(4) atoms = classes of equal exact signature on U; (5) every atom-union flat inside U by the
DIRECTION method: S = {(x,y): y in P, x in c(y)+D} (P label flat, D subspace of F_2^m, c affine
mod D), each slice a coset inside U that is a union of level-slices of atoms; (6) rays on S: all
mu_4 atom-value vectors z on S with Y z = 0 (Y = exact left kernel of the atom matrix) via exact
RREF and 4^d enumeration of the free values, then a Clifford test i^(c+a.y+2 y^T B y);
(7) Smith exponents over R = Z[i]_(1+i) by own elimination mod 2^h.
Usage: r29_15_ref.py dump FILE L m
       r29_15_ref.py build L seed trial maxflats m same|free bias fc [dumpcompare FILE]
"""
import sys, os, math, time, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

U4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]


# ---------- exact Gaussian rationals as pairs of Fractions ----------
def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def ginv(a):
    n = a[0] * a[0] + a[1] * a[1]
    return (a[0] / n, -a[1] / n)


def gzero(a):
    return a[0] == 0 and a[1] == 0


def rref(rows, ncol):
    """exact RREF over Q(i); returns (reduced rows, pivot columns)."""
    A = [[(Fr(e[0]), Fr(e[1])) for e in r] for r in rows]
    piv, rk = [], 0
    for c in range(ncol):
        pr = next((i for i in range(rk, len(A)) if not gzero(A[i][c])), None)
        if pr is None:
            continue
        A[rk], A[pr] = A[pr], A[rk]
        iv = ginv(A[rk][c])
        A[rk] = [gmul(e, iv) for e in A[rk]]
        for i in range(len(A)):
            if i != rk and not gzero(A[i][c]):
                f = A[i][c]
                A[i] = [gsub(a, gmul(f, b)) for a, b in zip(A[i], A[rk])]
        piv.append(c)
        rk += 1
    return A[:rk], piv


def nullspace(rows, ncol):
    """basis of {z : rows z = 0} over Q(i): list of (free column, vector)."""
    R, piv = rref(rows, ncol) if rows else ([], [])
    free = [c for c in range(ncol) if c not in piv]
    out = []
    for f in free:
        v = [(Fr(0), Fr(0))] * ncol
        v[f] = (Fr(1), Fr(0))
        for i, pc in enumerate(piv):
            e = R[i][f]
            v[pc] = (-e[0], -e[1])
        out.append((f, v))
    return out, piv, R

# ---------- Smith exponents over R = Z[i] localised at w = 1+i, computed mod 2^H ----------
H = 2048


def v2(a):
    return (a & -a).bit_length() - 1 if a else 10 ** 9


def vw(z, prec):
    """w-adic valuation of the Gaussian integer z = (a, b) known mod 2^prec; None if z = 0 there."""
    Q = 1 << prec
    a, b = z[0] % Q, z[1] % Q
    if a == 0 and b == 0:
        return None
    g = min(v2(a), v2(b))
    a2, b2 = a >> g, b >> g
    return 2 * g + (1 if (a2 & 1) and (b2 & 1) else 0)


def smith_exps(cols):
    """elementary-divisor exponents of the R-module spanned by the columns (lists of Gaussian
    integers (re, im)); a column of length K each.  Returns the sorted list of exponents of the
    nonzero invariant factors (so len = rank)."""
    if not cols:
        return []
    A = [[(int(c[i][0]), int(c[i][1])) for c in cols] for i in range(len(cols[0]))]
    prec = H
    exps = []
    while A and A[0]:
        best = None
        for i, row in enumerate(A):
            for j, z in enumerate(row):
                v = vw(z, prec)
                if v is not None and (best is None or v < best[0]):
                    best = (v, i, j)
        if best is None:
            break
        e, r, c = best
        if e >= prec // 2:
            raise RuntimeError("precision exhausted")
        p = A[r][c]
        Q = 1 << prec
        nrm = p[0] * p[0] + p[1] * p[1]
        g = v2(nrm)                      # = e (norm of w is 2)
        assert g == e
        oinv = pow((nrm >> g) % Q, -1, Q)
        pc = (p[0], -p[1])
        newprec = prec - e
        Q2 = 1 << newprec
        prow = A[r]
        newA = []
        for i, row in enumerate(A):
            if i == r:
                continue
            x = row[c]
            w = gmul(x, pc)
            w = ((w[0] % Q) >> e, (w[1] % Q) >> e)          # exact division by 2^e
            q = ((w[0] * oinv) % Q2, (w[1] * oinv) % Q2)    # q = x / p mod 2^newprec
            nr = []
            for j, y in enumerate(row):
                if j == c:
                    continue
                qy = gmul(q, prow[j])
                nr.append(((y[0] - qy[0]) % Q2, (y[1] - qy[1]) % Q2))
            newA.append(nr)
        A = newA
        prec = newprec
        exps.append(e)
    return sorted(exps)

# ---------- loading ----------
def load_dump(fn):
    pieces, coeffs, n = [], [], None
    with open(fn) as f:
        for line in f:
            if line.startswith("#"):
                t = line.split()
                if len(t) > 2 and t[1] == "n":
                    n = int(t[2])
                continue
            t = line.split()
            coeffs.append(Fr(float(t[0])))          # dyadic: exact
            d = {}
            for tok in t[1:]:
                x, e = tok.split(":")
                d[int(x)] = int(e)
            pieces.append(d)
    return pieces, coeffs, n


def build(L, seed, trial, maxflats, m, mode, bias, fc):
    import random
    rng = random.Random(seed)
    if fc == 0:
        from r28_02_chain import build_chain          # round-28 constructor
        mk = lambda: build_chain(L, rng, m=m, maxflats=maxflats, same_T=(mode == "same"), bias=bias)
    else:
        from r29_02_chain import build_chain_rec       # route-02 constructor (fc option)
        mk = lambda: build_chain_rec(L, rng, m=m, maxflats=maxflats, same_T=(mode == "same"),
                                     bias=bias, force_codim=fc)
    ch = None
    for _ in range(trial + 1):
        ch = mk()
    assert ch is not None, "trial gives no chain"
    pieces = [{int(x): int(s[x]) for x in np.nonzero(s >= 0)[0]} for s in ch["states"]]
    coeffs = [Fr(c) for c in ch["coeffs"]]
    return pieces, coeffs, ch["n"]


def target(pieces, coeffs):
    t = {}
    for d, c in zip(pieces, coeffs):
        for x, e in d.items():
            u = U4[e]
            a = t.get(x, (Fr(0), Fr(0)))
            t[x] = (a[0] + c * u[0], a[1] + c * u[1])
    return {x: v for x, v in t.items() if not gzero(v)}

# ---------- flats and the Clifford test ----------
def flat_basis(pts):
    """(p0, basis) if the point set is an affine flat, else None."""
    pts = sorted(pts)
    p0, lead = pts[0], {}
    for x in pts:
        d = x ^ p0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                break
    B = list(lead.values())
    return (p0, B) if (1 << len(B)) == len(pts) else None


def clifford(val):
    """val: dict point -> exponent in Z_4 (value i^e) on its support.  True iff it is (a multiple
    of) a stabilizer state: support a flat and e = c + sum a_j y_j + 2 sum b_jl y_j y_l mod 4."""
    fb = flat_basis(val.keys())
    if fb is None:
        return False
    p0, B = fb
    d = len(B)
    def pt(y):
        x = p0
        for j in range(d):
            if (y >> j) & 1:
                x ^= B[j]
        return x
    phi = [val[pt(y)] for y in range(1 << d)]
    c = phi[0]
    a = [(phi[1 << j] - c) % 4 for j in range(d)]
    b = {}
    for j in range(d):
        for l in range(j + 1, d):
            dl = (phi[(1 << j) | (1 << l)] - phi[1 << j] - phi[1 << l] + c) % 4
            if dl % 2:
                return False
            b[(j, l)] = dl // 2
    for y in range(1 << d):
        bits = [j for j in range(d) if (y >> j) & 1]
        e = c + sum(a[j] for j in bits) + 2 * sum(b[(j, l)] for j in bits for l in bits if j < l)
        if (e - phi[y]) % 4:
            return False
    return True

# ---------- Definition 2.3 of S0562 ----------
def check_def23(pieces, coeffs, L, m, t):
    msk = (1 << m) - 1
    errs = []
    E = lambda s: errs.append(s)
    ck = lambda k: Fr((-1) ** k) * Fr(2) ** (k - L - 1)
    single = {k: [] for k in range(L + 1)}
    Bs = {k: [] for k in range(L)}
    for i, d in enumerate(pieces):
        levs = sorted({x >> m for x in d})
        if len(levs) == 1 and levs[0] <= L:
            single[levs[0]].append(i)
        elif len(levs) == 2 and levs[1] == levs[0] + 1 and levs[1] <= L:
            Bs[levs[0]].append(i)
        else:
            E("piece %d on levels %s" % (i, levs))
    G = set(range(1 << m)); eps = {x: 1 for x in G}
    mult = {}
    for d in pieces:
        for x in d:
            mult[x] = mult.get(x, 0) + 1
    sizes, nT, nF, zsets = [], 0, 0, []
    for k in range(L + 1):
        us = [i for i in single[k] if k == 0 and all(e == 0 for e in pieces[i].values())]
        ups = [i for i in single[k] if i not in us]
        for i in single[k]:
            if coeffs[i] != ck(k):
                E("coefficient of level-%d piece %d" % (k, i))
        Ts = [frozenset(x & msk for x in pieces[i]) for i in ups]
        nT += len(Ts)
        if k == 0 and sorted(Ts, key=sorted) != sorted([frozenset(x & msk for x in pieces[i]) for i in us], key=sorted):
            E("level 0: u^0 and u'^0 supports differ")
        if sum(len(T) for T in Ts) != len(G) or set().union(*Ts) != G:
            E("level %d: T-partition is not a partition of G_k" % k)
        Z = set()
        for i, T in zip(ups, Ts):
            if flat_basis(T) is None:
                E("level %d: T not a flat" % k)
            vals = pieces[i]
            if any(e not in (0, 2) for e in vals.values()) or not clifford(vals):
                E("level %d: u' not of the form (-1)^q, q quadratic" % k)
            Z |= {x & msk for x, e in vals.items() if eps[x & msk] == (1 if e == 0 else -1)}
        sizes.append(("T", k, sorted(len(T) for T in Ts), len(Z)))
        zsets.append({(x | (k << m)): eps[x] for x in Z})
        if k == L:
            want = {(x | (k << m)): eps[x] for x in Z}
            sgn = None
            for x, v in t.items():
                if x not in want or v[1] != 0 or abs(v[0]) != 1:
                    E("target not supported on Z_L x L with values +-1"); break
                s = v[0] * want[x]
                if sgn is None: sgn = s
                if s != sgn: E("target is not +-eps_L 1_{Z_L}"); break
            if set(t) != set(want):
                E("supp(target) != Z_L x L")
            break
        Fs, newG, neweps = [], set(), {}
        for i in Bs[k]:
            if coeffs[i] != ck(k + 1):
                E("coefficient of B^%d piece %d" % (k, i))
            d = pieces[i]
            lo = {x & msk: e for x, e in d.items() if x >> m == k}
            hi = {x & msk: e for x, e in d.items() if x >> m == k + 1}
            F, Fp = set(lo), set(hi)
            if flat_basis(F) is None or len(set(lo.values())) != 1 or len(set(hi.values())) != 1:
                E("B^%d: level part not a flat or sign not constant" % k)
            c = min(F) ^ min(Fp)
            if {x ^ c for x in F} != Fp:
                E("B^%d: upper part is not a translate" % k)
            if any((1 if lo[x] == 0 else -1) != eps[x] for x in F):
                E("B^%d: lower sign is not eps_k" % k)
            if newG & Fp:
                E("B^%d: translates not disjoint" % k)
            Fs.append(F); newG |= Fp
            for x in Fp:
                neweps[x] = 1 if hi[x] == 0 else -1
        nF += len(Fs)
        if sum(len(F) for F in Fs) != len(Z) or set().union(*Fs) != Z:
            E("level %d: F-partition is not a partition of Z_k" % k)
        sizes.append(("F", k, sorted(len(F) for F in Fs)))
        G, eps = newG, neweps
    nu0 = sum(1 for i in single[0] if all(e == 0 for e in pieces[i].values()))
    if nu0 + nT + nF != len(pieces):
        E("piece count: %d u^0 + %d u' + %d B != M=%d" % (nu0, nT, nF, len(pieces)))
    return dict(errors=errs, mult=max(mult.values()), structure=sizes, nT=nT, nF=nF, nu0=nu0,
                zsets=zsets)

# ---------- atoms and atom-union flats (direction method) ----------
def atoms(pieces, n):
    N = 1 << n
    sig = {}
    for b, d in enumerate(pieces):
        for x, e in d.items():
            sig.setdefault(x, [-1] * len(pieces))[b] = e
    ids, aid = {}, np.full(N, -1, dtype=np.int64)
    for x in sorted(sig):
        key = tuple(sig[x])
        if key not in ids:
            ids[key] = len(ids)
        aid[x] = ids[key]
    keys = sorted(ids, key=ids.get)
    P = [[U4[e] if e >= 0 else (0, 0) for e in key] for key in keys]      # K x M
    return aid, P


def subspaces(m, dmax):
    """all linear subspaces of F_2^m of dim <= dmax, as echelon bases (descending pivots)."""
    for d in range(dmax + 1):
        for pv in itertools.combinations(range(m - 1, -1, -1), d):
            slots = [[b for b in range(p) if b not in pv] for p in pv]
            for fill in itertools.product(*[itertools.product((0, 1), repeat=len(s)) for s in slots]):
                B = []
                for p, s, f in zip(pv, slots, fill):
                    v = 1 << p
                    for b, t in zip(s, f):
                        if t:
                            v |= 1 << b
                    B.append(v)
                yield B


def reduce_all(B, m):
    r = np.arange(1 << m, dtype=np.int64)
    for v in B:                                   # descending pivots: canonical representative
        hb = v.bit_length() - 1
        r = np.where((r >> hb) & 1 == 1, r ^ v, r)
    return r


def label_flats(r, used):
    """affine subspaces of F_2^r contained in the set `used`, as (y0, [basis])."""
    out = []
    for B in subspaces(r, r):
        span = [0]
        for v in B:
            span = span + [s ^ v for s in span]
        seen = set()
        for y0 in range(1 << r):
            cos = frozenset(y0 ^ s for s in span)
            if cos in seen:
                continue
            seen.add(cos)
            if cos <= used:
                out.append((y0, B))
    return out

def atom_union_flats(aid, n, m):
    """every affine flat S of F_2^n, contained in U = {aid >= 0}, that is a union of atoms.
    Returned as frozensets of atom ids.  Complete: S projects onto a label flat P, its slices
    are cosets c(y)+D of one subspace D of F_2^m with c affine; each slice lies in U_y and contains
    every level-y point of each atom it meets."""
    r = n - m
    Mpts = 1 << m
    lev = {y: aid[y * Mpts:(y + 1) * Mpts] for y in range(1 << r)}
    used = {y for y in lev if (lev[y] >= 0).any()}
    Kn = int(aid.max()) + 1
    asize = np.bincount(aid[aid >= 0], minlength=Kn)
    dmax = max(int((lev[y] >= 0).sum()) for y in used).bit_length() - 1
    LF = label_flats(r, used)
    found = set()
    nsub = 0
    for B in subspaces(m, dmax):
        nsub += 1
        d = len(B)
        rep = reduce_all(B, m)
        valid = {}
        for y in used:
            a = lev[y]
            msk = a >= 0
            cnt = np.bincount(rep[msk], minlength=Mpts)
            full = cnt == (1 << d)
            if not full.any():
                continue
            amin = np.full(Kn, Mpts, dtype=np.int64); amax = np.full(Kn, -1, dtype=np.int64)
            np.minimum.at(amin, a[msk], rep[msk]); np.maximum.at(amax, a[msk], rep[msk])
            impure = (amax >= 0) & (amin != amax)
            bad = np.zeros(Mpts, dtype=bool)
            bad[rep[msk][impure[a[msk]]]] = True
            ok = np.nonzero(full & ~bad)[0]
            if len(ok):
                valid[y] = set(int(v) for v in ok)
        if not valid:
            continue
        for y0, LB in LF:
            ys = [y0] + [y0 ^ b for b in LB]
            if any(y not in valid for y in ys):
                continue
            p = len(LB)
            for choice in itertools.product(*[sorted(valid[y]) for y in ys]):
                slices, good = [], True
                for s in range(1 << p):
                    y, rho = y0, choice[0]
                    for i in range(p):
                        if (s >> i) & 1:
                            y ^= LB[i]
                            rho ^= choice[i + 1] ^ choice[0]
                    rho = int(rep[rho])
                    if y not in valid or rho not in valid[y]:
                        good = False; break
                    slices.append((y, rho))
                if not good:
                    continue
                pts = np.concatenate([np.nonzero(rep == rho)[0] + y * Mpts for y, rho in slices])
                A = np.unique(aid[pts])
                if (A < 0).any() or int(asize[A].sum()) != len(pts):
                    continue                                  # an atom leaves S (across levels)
                found.add(frozenset(int(a) for a in A))
    return sorted(found, key=lambda S: (len(S), sorted(S))), nsub

def closure_flats(aid, n):
    """own implementation of the closure search (feasible for large m): cl(A) = smallest flat
    that is a union of atoms and contains the atoms A (None if it leaves U); every atom-union
    flat F is cl(a_1, ..., a_j) for atoms a_i in F chosen outside the previous closure, so a
    search from cl(a) with successors cl(F + b) reaches all of them."""
    msk = aid >= 0
    pts_of = {}
    for x in np.nonzero(msk)[0]:
        pts_of.setdefault(int(aid[x]), []).append(int(x))
    Usize = int(msk.sum())
    def span_of(A):
        p0 = pts_of[min(A)][0]
        lead = {}
        for a in A:
            for x in pts_of[a]:          # all points (atoms need not be flats)
                d = x ^ p0
                while d:
                    hb = d.bit_length() - 1
                    if hb in lead: d ^= lead[hb]
                    else: lead[hb] = d; break
        return p0, list(lead.values())
    def cl(A):
        A = frozenset(A)
        while True:
            p0, B = span_of(A)
            if (1 << len(B)) > Usize:
                return None
            pts = np.array([p0], dtype=np.int64)
            for v in B:
                pts = np.concatenate([pts, pts ^ v])
            at = aid[pts]
            if (at < 0).any():
                return None
            A2 = frozenset(int(a) for a in np.unique(at))
            if A2 == A:
                return A
            A = A2
    seen, stack = set(), []
    for a in pts_of:
        F = cl({a})
        if F is not None and F not in seen:
            seen.add(F); stack.append(F)
    while stack:
        F = stack.pop()
        for b in pts_of:
            if b not in F:
                G = cl(F | {b})
                if G is not None and G not in seen:
                    seen.add(G); stack.append(G)
    return sorted(seen, key=lambda S: (len(S), sorted(S)))


# ---------- rays ----------
def rays(aid, P, flats, stats):
    K, M = len(P), len(P[0])
    Y = [v for _, v in nullspace([[P[a][b] for a in range(K)] for b in range(M)], K)[0]]
    stats["K"], stats["codimY"] = K, len(Y)
    pts_of = {}
    for x in np.nonzero(aid >= 0)[0]:
        pts_of.setdefault(int(aid[x]), []).append(int(x))
    out, cand, rej, dmax = {}, 0, 0, 0
    for S in flats:
        A = sorted(S)
        rows = [[y[a] for a in A] for y in Y]
        rows = [r for r in rows if any(not gzero(e) for e in r)]
        ns, piv, R = nullspace(rows, len(A)) if rows else \
            ([(j, [(Fr(int(i == j)), Fr(0)) for i in range(len(A))]) for j in range(len(A))], [], [])
        d = len(ns)
        if d == 0:
            continue
        dmax = max(dmax, d)
        den = 1
        for _, v in ns:
            for e in v:
                den = den * e[0].denominator // math.gcd(den, e[0].denominator)
                den = den * e[1].denominator // math.gcd(den, e[1].denominator)
        Vz = [[(int(e[0] * den), int(e[1] * den)) for e in v] for _, v in ns]   # d x |A|
        for z in itertools.product(range(4), repeat=d):
            vals, ok = [], True
            for c in range(len(A)):
                s0 = s1 = 0
                for j in range(d):
                    a, b = Vz[j][c]
                    if a or b:
                        u = U4[z[j]]
                        s0 += a * u[0] - b * u[1]; s1 += a * u[1] + b * u[0]
                if s0 and s1 or (abs(s0) != den and abs(s1) != den) or (s0 == 0 and s1 == 0):
                    ok = False; break
                vals.append(U4.index((s0 // den, s1 // den)))
            if not ok:
                continue
            cand += 1
            vals = [(e - vals[0]) % 4 for e in vals]                 # normalise: 1 on first atom
            key = tuple(vals)
            if (A[0], key, tuple(A)) in out:
                continue
            val = {x: vals[i] for i, a in enumerate(A) for x in pts_of[a]}
            if clifford(val):
                col = [(0, 0)] * K
                for i, a in enumerate(A):
                    col[a] = U4[vals[i]]
                out[(A[0], key, tuple(A))] = col
            else:
                rej += 1
    stats.update(candidates=cand, rejected=rej, dmax=dmax)
    return list(out.values()), Y

# ---------- main ----------
def evaluate(pieces, coeffs, n, L, m, tag):
    T0 = time.time()
    M = len(pieces)
    t = target(pieces, coeffs)
    tint = all(v[0].denominator == 1 and v[1].denominator == 1 for v in t.values())
    print("[%s] n=%d m=%d levels=%d M=%d; target: integral=%s |supp|=%d values=%s" %
          (tag, n, m, L + 1, M, tint, len(t), sorted({(int(v[0]), int(v[1])) for v in t.values()})))
    D = check_def23(pieces, coeffs, L, m, t)
    print("[%s] Def 2.3 of S0562: errors=%s multiplicity=%d #u0=%d #u'=%d #B=%d" %
          (tag, D["errors"] or "none", D["mult"], D["nu0"], D["nT"], D["nF"]))
    print("[%s] structure %s" % (tag, D["structure"]))
    aid, P = atoms(pieces, n)
    K = len(P)
    rk = len(rref([[P[a][b] for a in range(K)] for b in range(M)], K)[1])
    flats, nsub = get_flats(aid, n, m)
    st = {}
    R, Y = rays(aid, P, flats, st)
    # every piece must be among the rays (sanity)
    Rset = {tuple(c) for c in R}
    def norm(col):
        a0 = next(e for e in col if e != (0, 0)); k = U4.index(a0)
        return tuple(U4[(U4.index(e) - k) % 4] if e != (0, 0) else e for e in col)
    pcols = [[P[a][b] for a in range(K)] for b in range(M)]
    npiece = sum(norm(c) in Rset for c in pcols)
    exps = smith_exps(R)
    expsB = smith_exps(pcols)
    tcol = [(0, 0)] * K
    for x, v in t.items():
        tcol[int(aid[x])] = (int(v[0]), int(v[1]))
    tinV = all(gzero(sum_g([gmul(y[a], tcol[a]) for a in range(K)])) for y in Y)
    ex_t = smith_exps(R + [tcol])
    emin = sum(exps) - sum(ex_t) if len(ex_t) == M else None
    eZ = []
    for Z in D["zsets"]:
        col = [(0, 0)] * K
        for x, e in Z.items():
            col[int(aid[x])] = (e, 0)
        ex = smith_exps(R + [col])
        eZ.append(sum(exps) - sum(ex) if len(ex) == M else None)
    print("[%s] e_min(V, eps_k 1_{Z_k}) for k = 0..L: %s" % (tag, eZ))
    print("[%s] rank(pieces)=%d K=%d codim=%d subspaces D=%d atom-union flats=%d dmax=%d "
          "mu4 candidates=%d rejected-by-Clifford=%d pieces-found=%d/%d" %
          (tag, rk, K, st["codimY"], nsub, len(flats), st["dmax"], st["candidates"], st["rejected"],
           npiece, M))
    print("[%s] |Sigma|=%d exps(L_V/L_S)=%s a_max=%s exps_B max=%d (sum %d) t in V=%s e_min(t)=%s  %.1fs" %
          (tag, len(R), compress(exps), max(exps) if len(exps) == M else None, max(expsB),
           sum(expsB), tinV, emin, time.time() - T0), flush=True)


def sum_g(lst):
    s = (Fr(0), Fr(0))
    for a in lst:
        s = (s[0] + a[0], s[1] + a[1])
    return s


def compress(ex):
    from collections import Counter
    return dict(sorted(Counter(ex).items()))


def xflat(aid, n):
    """brute force for n <= 8: every flat of F_2^n (all subspaces D, all cosets) inside U that
    is a union of atoms."""
    N = 1 << n
    msk = aid >= 0
    Kn = int(aid.max()) + 1
    dmax = int(msk.sum()).bit_length() - 1
    found = set()
    for B in subspaces(n, dmax):
        rep = reduce_all(B, n)
        cnt = np.bincount(rep[msk], minlength=N)
        full = cnt == (1 << len(B))
        if not full.any():
            continue
        amin = np.full(Kn, N, dtype=np.int64); amax = np.full(Kn, -1, dtype=np.int64)
        np.minimum.at(amin, aid[msk], rep[msk]); np.maximum.at(amax, aid[msk], rep[msk])
        impure = amin != amax
        bad = np.zeros(N, dtype=bool)
        bad[rep[msk][impure[aid[msk]]]] = True
        for rho in np.nonzero(full & ~bad)[0]:
            found.add(frozenset(int(a) for a in np.unique(aid[rep == rho])))
    return found


METHOD = "direction"


def get_flats(aid, n, m):
    if METHOD == "bfs":
        return closure_flats(aid, n), -1
    if METHOD == "both":
        F1, ns = atom_union_flats(aid, n, m)
        F2 = closure_flats(aid, n)
        print("   direction method %d flats, closure search %d, equal %s" % (len(F1), len(F2), set(F1) == set(F2)))
        return F1, ns
    return atom_union_flats(aid, n, m)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[-1] in ("bfs", "both"):
        METHOD = a.pop()
    if a[0] == "two":                   # two m L trials seed rand|zero: route 03's two-strand chains
        import random
        from r29_03_halving import build as build03
        m, L, T, seed = (int(v) for v in a[1:5])
        rng = random.Random(seed)
        for tr in range(T):
            ch = build03(m, L, rng, a[5] == "zero")
            if ch is None:
                print("trial %d rejected" % tr); continue
            T0 = time.time()
            n = ch["n"]
            pieces = [{int(x): int(s[x]) for x in np.nonzero(s >= 0)[0]} for s in ch["states"]]
            M = len(pieces)
            mult = max(np.bincount(np.concatenate([np.array(list(p)) for p in pieces])))
            aid, P = atoms(pieces, n)
            K = len(P)
            flats, nsub = get_flats(aid, n, m)
            st = {}
            R, Y = rays(aid, P, flats, st)
            exps = smith_exps(R)
            em = []
            for k, Z in enumerate(ch["tsets"]):
                col = [(0, 0)] * K
                for x, e in Z.items():
                    col[int(aid[x | (k << m)])] = (int(e), 0)
                ex = smith_exps(R + [col])
                em.append(sum(exps) - sum(ex) if len(ex) == M else None)
            print("trial %d: n=%d M=%d mult=%d K=%d flats=%d |Sigma|=%d exps=%s a_max=%s e_min(t_k)=%s "
                  "%.1fs" % (tr, n, M, mult, K, len(flats), len(R), compress(exps),
                             max(exps) if len(exps) == M else None, em, time.time() - T0), flush=True)
        sys.exit(0)
    if a[0] == "scan":                  # scan L seed T mf m mode bias fc maxchains: evaluate each chain
        import random
        from r29_02_chain import build_chain_rec
        L, seed, T, mf, m = (int(v) for v in a[1:6])
        rng = random.Random(seed)
        done = 0
        for tr in range(T):
            ch = build_chain_rec(L, rng, m=m, maxflats=mf, same_T=(a[6] == "same"), bias=float(a[7]),
                                 force_codim=(int(a[8]) or None))
            if ch is None:
                continue
            pieces = [{int(x): int(s[x]) for x in np.nonzero(s >= 0)[0]} for s in ch["states"]]
            evaluate(pieces, [Fr(c) for c in ch["coeffs"]], ch["n"], L, m, "L%d s%d t%d m%d" % (L, seed, tr, m))
            done += 1
            if done >= int(a[9]):
                break
        sys.exit(0)
    if a[0] == "trials":                # trials L seed T mf m mode bias fc: which trials give chains
        import random
        from r29_02_chain import build_chain_rec
        L, seed, T, mf, m = (int(v) for v in a[1:6])
        rng = random.Random(seed)
        for tr in range(T):
            ch = build_chain_rec(L, rng, m=m, maxflats=mf, same_T=(a[6] == "same"), bias=float(a[7]),
                                 force_codim=(int(a[8]) or None))
            if ch is not None:
                print("trial", tr, "M", len(ch["states"]), ch["info"])
        sys.exit(0)
    if a[0] == "xflat":                 # xflat L seed trial mf m mode bias fc
        L, seed, trial, mf, m = (int(v) for v in a[1:6])
        pieces, coeffs, n = build(L, seed, trial, mf, m, a[6], float(a[7]), int(a[8]))
        aid, P = atoms(pieces, n)
        F1, _ = atom_union_flats(aid, n, m)
        F2 = xflat(aid, n)
        print("n=%d direction method %d flats, brute force over all flats of F_2^n %d, equal: %s"
              % (n, len(F1), len(F2), set(F1) == F2))
        sys.exit(0)
    if a[0] == "dump":
        pieces, coeffs, n = load_dump(a[1])
        evaluate(pieces, coeffs, n, int(a[2]), int(a[3]), os.path.basename(a[1]))
    elif a[0] == "build":
        L, seed, trial, mf, m = (int(v) for v in a[1:6])
        pieces, coeffs, n = build(L, seed, trial, mf, m, a[6], float(a[7]), int(a[8]))
        if len(a) > 10 and a[9] == "dumpcompare":
            p2, c2, n2 = load_dump(a[10])
            print("rebuilt chain == dump:", (p2, c2, n2) == (pieces, coeffs, n))
        evaluate(pieces, coeffs, n, L, m, "L%d s%d t%d m%d fc%d" % (L, seed, trial, m, int(a[8])))

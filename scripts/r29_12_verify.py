#!/usr/bin/env python3
"""Round 29 route 12 (referee of route 03): independent exact check of two-strand chains.
Own construction (level labels in Gray code in the LOW bits, base point in the high bits), own
atoms, own complete ray enumeration over ALL unions of atoms (a ray of V is atom-constant, so its
support is a union of atoms; test flatness; solve for atom-constant mu_4 phases exactly through the
left kernel of the atom matrix; own Clifford test), own exact coordinate solve (dual certificate).
Imported from the base scripts: only smith_exponents/gval (r26_04_amax) and, as cross-checks,
sigma_and_amax (5^M patterns) and sigma_amax_support (all flats of F_2^n, n <= 7).
usage: python scripts/r29_12_verify.py L explicit|rand seed [x5] [xflat]
"""
import sys, os, math, random, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import smith_exponents, gval


def par(a, x):
    return bin(a & x).count("1") & 1


def span_basis(pts):
    x0, lead = pts[0], {}
    for x in pts:
        d = x ^ x0
        while d:
            h = d.bit_length() - 1
            if h in lead:
                d ^= lead[h]
            else:
                lead[h] = d
                break
    return x0, list(lead.values())


def is_flat(pts):
    s = len(pts)
    return s > 0 and not (s & (s - 1)) and (1 << len(span_basis(pts)[1])) == s


def build(L, mode, rng):
    m, r = L + 3, max(1, math.ceil(math.log2(L + 1)))
    idx = lambda x, k: (x << r) | (k ^ (k >> 1))
    full = list(range(1 << m))
    fixed = mode in ("explicit", "degen")
    if fixed:
        g = lambda x: x
    else:
        while True:
            cols = [rng.randrange(1, 1 << m) for _ in range(m)]
            if len(span_basis([0] + cols)[1]) == m:
                break
        b0 = rng.randrange(1 << m)
        g = lambda x: b0 ^ np.bitwise_xor.reduce([cols[j] for j in range(m) if x >> j & 1] + [0])
    bit = lambda x, j: (x >> j) & 1
    q0 = lambda x: (bit(x, 0) * bit(x, 1) + bit(x, 2)) & 1
    H = [[int(g(x)) for x in full if bit(x, 0) == 0 and bit(x, 2) == 0],
         [int(g(x)) for x in full if bit(x, 0) == 1 and bit(x, 2) == bit(x, 1)]]
    u0 = {idx(int(g(x)), 0): 1 for x in full}
    u1 = {idx(int(g(x)), 0): (-1 if q0(x) else 1) for x in full}
    names, P, lev = ["u0", "u'0"], [u0, u1], [0, 0]
    sgn, Zs, Gs, Us = [1, 1], [{idx(x, 0): 1 for a in (0, 1) for x in H[a]}], [None], []
    for k in range(1, L + 1):
        for _ in range(1000):
            c = [0, 0] if fixed else [rng.randrange(1 << m) for _ in (0, 1)]
            T = [sorted(x ^ c[a] for x in H[a]) for a in (0, 1)]
            if not set(T[0]) & set(T[1]):
                break
        else:
            return None
        e = [1, 1] if fixed else [rng.choice((1, -1)) for _ in (0, 1)]
        for a in (0, 1):
            B = {idx(x, k - 1): sgn[a] for x in H[a]}
            B.update({idx(x, k): e[a] for x in T[a]})
            names.append("B%d_%d" % (k - 1, a + 1)); P.append(B); lev.append(k)
        newH = []
        for a in (0, 1):
            if mode in ("explicit", "degen"):  # degen: parallel level-1 hyperplanes (Z_1 a flat)
                form, side = (1 << 1 if (mode == "degen" and k == 1) else 1 << (k + 2)), 0
            else:
                dirs = span_basis(T[a])[1]
                form = next(f for f in iter(lambda: rng.randrange(1, 1 << m), None)
                            if any(par(f, d) for d in dirs))
                side = rng.randrange(2)
            newH.append([x for x in T[a] if par(form, x) == side])
            Us.append(("u'%d_%d" % (k, a + 1), {idx(x, k): (e[a] if par(form, x) == side else -e[a]) for x in T[a]}, k))
        H, sgn = newH, e
        Gs.append(T[0] + T[1])
        Zs.append({idx(x, k): sgn[a] for a in (0, 1) for x in H[a]})
    for nm, U, k in Us:
        names.append(nm); P.append(U); lev.append(k)
    base_Z = [[p >> r for p in Z] for Z in Zs]
    if mode != "degen" and (any(is_flat(z) for z in base_Z) or any(is_flat(gk) for gk in Gs[1:])):
        return "ND-fail"
    return dict(P=P, names=names, lev=lev, Zs=Zs, n=m + r, m=m, L=L)


def nullspace(A, ncol):
    """exact rational nullspace of the integer/Fraction matrix A (rows), as integer vectors."""
    A = [[Fr(v) for v in row] for row in A]
    pc, rk = [], 0
    for c in range(ncol):
        pr = next((i for i in range(rk, len(A)) if A[i][c] != 0), None)
        if pr is None:
            continue
        A[rk], A[pr] = A[pr], A[rk]
        A[rk] = [v / A[rk][c] for v in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[rk])]
        pc.append(c); rk += 1
    out = []
    for fc in (c for c in range(ncol) if c not in pc):
        v = [Fr(0)] * ncol
        v[fc] = Fr(1)
        for i, c in enumerate(pc):
            v[c] = -A[i][fc]
        den = 1
        for x in v:
            den = den * x.denominator // math.gcd(den, x.denominator)
        out.append([int(x * den) for x in v])
    return out, pc


def clifford(pts, ph):
    """pts: list of points (a flat), ph: point -> exponent mod 4. True iff i^ph is a Clifford phase:
    ph(x0 + sum y_j b_j) = ph(x0) + sum a_j y_j + 2 sum_{j<l} c_jl y_j y_l (mod 4)."""
    x0, b = span_basis(pts)
    k, z0 = len(b), ph[x0]
    a = [(ph[x0 ^ b[j]] - z0) % 4 for j in range(k)]
    c = {}
    for j in range(k):
        for l in range(j + 1, k):
            w = (ph[x0 ^ b[j] ^ b[l]] - z0 - a[j] - a[l]) % 4
            if w % 2:
                return False
            c[j, l] = w // 2
    for y in range(1 << k):
        bits = [j for j in range(k) if y >> j & 1]
        x = x0
        for j in bits:
            x ^= b[j]
        pred = z0 + sum(a[j] for j in bits) + 2 * sum(c[j, l] for j, l in itertools.combinations(bits, 2))
        if (ph[x] - pred) % 4:
            return False
    return True


MU4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def rays_by_atom_unions(P):
    pts = sorted(set().union(*[set(p) for p in P]))
    sig = {}
    aof = {x: sig.setdefault(tuple(p.get(x, 0) for p in P), len(sig)) for x in pts}
    K, M = len(sig), len(P)
    atoms = [[] for _ in range(K)]
    for x in pts:
        atoms[aof[x]].append(x)
    Nm = [list(s) for s in sorted(sig, key=sig.get)]
    Y, _ = nullspace([[Nm[i][j] for i in range(K)] for j in range(M)], K)  # y^T N = 0
    Y = np.array(Y, dtype=np.int64).reshape(len(Y), K)
    size = [0] * (1 << K)
    rays, nflat, maxp = [], 0, 0
    for mask in range(1, 1 << K):
        low = (mask & -mask).bit_length() - 1
        size[mask] = size[mask & (mask - 1)] + len(atoms[low])
        s = size[mask]
        if s & (s - 1):
            continue
        A = [j for j in range(K) if mask >> j & 1]
        S = [x for j in A for x in atoms[j]]
        if not is_flat(S):
            continue
        nflat += 1; p = len(A); maxp = max(maxp, p)
        assert p <= 11, "too many atoms in a flat union"
        Z = np.array([(0,) + t for t in itertools.product(range(4), repeat=p - 1)], dtype=np.int64)
        re = np.array([v[0] for v in MU4])[Z]; im = np.array([v[1] for v in MU4])[Z]
        YA = Y[:, A]
        ok = np.all(YA @ re.T == 0, axis=0) & np.all(YA @ im.T == 0, axis=0)
        for zi in np.nonzero(ok)[0]:
            ex = {A[t]: int(Z[zi, t]) for t in range(p)}
            if clifford(S, {x: ex[aof[x]] for x in S}):
                rays.append([MU4[ex[j]] if j in ex else (0, 0) for j in range(K)])
    return dict(rays=rays, K=K, Nm=Nm, Y=Y, aof=aof, atoms=atoms, nflat=nflat, maxp=maxp)


def qval(re, im):
    """varpi-valuation of the Gaussian rational re + i*im."""
    if re == 0 and im == 0:
        return 10 ** 9
    D = re.denominator * im.denominator // math.gcd(re.denominator, im.denominator)
    return gval((int(re * D), int(im * D))) - 2 * ((D & -D).bit_length() - 1)


def coords_all(Nm, cols):
    """exact coordinates in the piece basis of atom-columns cols (asserts membership in V)."""
    K, M, C = len(Nm), len(Nm[0]), len(cols)
    R = [[Fr(Nm[i][j]) for j in range(M)] + [Fr(c[i][0]) for c in cols] + [Fr(c[i][1]) for c in cols]
         for i in range(K)]
    for c in range(M):
        pr = next(i for i in range(c, K) if R[i][c] != 0)
        R[c], R[pr] = R[pr], R[c]
        R[c] = [v / R[c][c] for v in R[c]]
        for i in range(K):
            if i != c and R[i][c] != 0:
                f = R[i][c]
                R[i] = [a - f * b for a, b in zip(R[i], R[c])]
    assert all(v == 0 for i in range(M, K) for v in R[i][M:]), "a column is not in V"
    return [[(R[j][M + t], R[j][M + C + t]) for j in range(M)] for t in range(C)]


def vp(col, e):
    for _ in range(e):
        col = [(a - b, a + b) for a, b in col]
    return col


def same_ray(c1, c2):
    rat = set()
    for (a, b), (x, y) in zip(c1, c2):
        if ((a, b) == (0, 0)) != ((x, y) == (0, 0)):
            return False
        if (a, b) != (0, 0):
            rat.add(next((t for t in range(4) if (a, b) == (MU4[t][0] * x - MU4[t][1] * y, MU4[t][0] * y + MU4[t][1] * x)), None))
    return len(rat) == 1 and None not in rat


def analyse(ch, x5=False, xflat=False):
    P, L, M = ch["P"], ch["L"], len(ch["P"])
    allpts = set().union(*[set(p) for p in P])
    mult = max(sum(1 for p in P if x in p) for x in allpts)
    tot = {}
    for p, k in zip(P, ch["lev"]):
        ck = Fr((-1) ** k) * Fr(2) ** (k - L - 1)
        for x, v in p.items():
            tot[x] = tot.get(x, 0) + ck * v
    tot = {x: v for x, v in tot.items() if v != 0}
    tL = ch["Zs"][L]
    ident = "+" if tot == tL else ("-" if tot == {x: -v for x, v in tL.items()} else "FAIL")
    R = rays_by_atom_unions(P)
    rays, K, aof = R["rays"], R["K"], R["aof"]
    exps = smith_exponents(rays)
    bcols = []
    for p in P:
        c = [(0, 0)] * K
        for x, v in p.items():
            c[aof[x]] = (v, 0)
        bcols.append(c)
    exps_B = smith_exponents(bcols)
    tcols = []
    for Z in ch["Zs"]:
        c = [(0, 0)] * K
        for x, v in Z.items():
            c[aof[x]] = (v, 0)
        assert all(Z.get(x, 0) == c[aof[x]][0] for x in allpts), "target not atom-constant"
        tcols.append(c)
    base, emin = sum(exps), []
    for c in tcols:
        emin.append(next(e for e in range(0, 2 * L + 8) if sum(smith_exponents(rays + [vp(c, e)])) == base))
    co = coords_all(R["Nm"], rays + [tcols[L]])
    fmin = min(qval(*x[0]) for x in co[:-1])
    allmin = min(qval(*z) for x in co[:-1] for z in x)
    sig_c = [[(a[0] - b[0], 0) for a, b in zip(bcols[ch["names"].index("u'%d_%d" % (k, a))],
              bcols[ch["names"].index("B%d_%d" % (k, a))])] for k in range(1, L) for a in (1, 2)]
    npc = sum(any(same_ray(r, b) for b in bcols) for r in rays)
    nsg = sum(any(same_ray(r, s) for s in sig_c) for r in rays)
    out = dict(M=M, n=ch["n"], K=K, mult=mult, ident=ident, nflat=R["nflat"], maxp=R["maxp"],
               nsigma=len(rays), pieces=npc, sigmas=nsg, other=len(rays) - npc - nsg,
               amax=max(exps) if len(exps) == M else None, exps_top=exps[-3:], exps_B_top=exps_B[-2:],
               emin_tk=emin, v_f_on_rays_min=fmin, v_allcoords_rays_min=allmin, v_f_tL=qval(*co[-1][0]))
    if x5 or xflat:
        N = 1 << ch["n"]
        arrs = [np.array([(-1 if x not in p else (0 if p[x] == 1 else 2)) for x in range(N)], dtype=np.int64) for p in P]
        if x5:
            from r26_04_amax import sigma_and_amax
            r5 = sigma_and_amax(arrs)
            out["x5"] = (r5["nsigma"], r5["exps"][-3:], r5["amax"])
        if xflat:
            from r28_02_exact_support import sigma_amax_support
            rf = sigma_amax_support(arrs, restrict=False)
            out["xflat"] = (rf["nsigma"], rf["exps"][-3:], rf["amax"], rf["nflats_checked"])
    return out


if __name__ == "__main__":
    L, mode, seed, trials = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    x5, xflat = "x5" in sys.argv[5:], "xflat" in sys.argv[5:]
    rng = random.Random(seed)
    done = 0
    for tr in range(1000):
        if done >= trials:
            break
        ch = build(L, mode, rng)
        if not isinstance(ch, dict):
            print("trial %d: %s" % (tr, ch), flush=True)
            continue
        done += 1
        out = analyse(ch, x5, xflat)
        print("trial %d L=%d %s: %s" % (tr, L, mode, out), flush=True)
        print("   predicted: M=%d nsigma=6L=%d amax=2(L+1)=%d emin_tk=%s" % (4 * L + 2, 6 * L, 2 * L + 2,
              [2 * (k + 1) for k in range(L + 1)]), flush=True)

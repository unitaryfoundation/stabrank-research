"""r30_04_vals.py -- verbatim copy of the functions of scripts/r29_47_vals.py used by route 04
(cells, exact_relation, left_inverse, depth, edge-DP total_cost, dset), so that the box (which
lacks r29_47_vals.py) can run r30_04_*.  No logic changed; see r29_47_vals.py for the docs.
"""
import sys, os, itertools, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import atoms_of

CODE = {0: 1, 1: 1j, 2: -1, 3: -1j}


def dset(spec):
    if spec in ("1", "i", "-1", "-i"):
        u = {"1": 1, "i": 1j, "-1": -1, "-i": -1j}[spec]
        phi = [1, u]
    else:
        phi = [0 if int(c) < 0 else CODE[int(c)] for c in spec.split(":")[1].split(",")]
    D = set()
    for b in itertools.product((0, 1), repeat=len(phi)):
        z = sum(p * x for p, x in zip(phi, b))
        D.add((int(round(z.real)), int(round(z.imag))))
    return sorted(D)


def cells(ch):
    st, m = ch["states"], ch["m"]
    L = (len(st) - 2) // 4
    atom0, sig0 = atoms_of(st)
    ua = [a for a in range(len(sig0)) if any(e >= 0 for e in sig0[a])]
    pos = {a: j for j, a in enumerate(ua)}
    sig = [sig0[a] for a in ua]
    atom = [pos.get(a, -1) for a in atom0]
    lev = lambda p: p >> m

    def atoms_at(s, k):
        return sorted({atom[p] for p in np.nonzero(s >= 0)[0] if lev(p) == k})
    B = lambda k, a: st[2 + 4 * (k - 1) + a]
    root = atoms_at(st[1], 0)
    F = [atoms_at(B(1, a), 0) for a in (0, 1)]
    assert all(len(f) == 1 for f in F)
    nu = [x for x in root if x not in (F[0][0], F[1][0])]
    assert len(nu) == 1
    strands = []
    for a in (0, 1):
        lv = []
        for k in range(1, L + 1):
            T = atoms_at(B(k, a), k)
            assert len(T) == 2
            H = atoms_at(B(k + 1, a), k) if k < L else [T[0]]
            assert len(H) == 1
            lv.append((H[0], [x for x in T if x != H[0]][0]))
        strands.append((F[a][0], lv))
    return dict(atom=atom, sig=sig, nu=nu[0], strands=strands, L=L, K=len(sig))


def exact_relation(sig, M):
    K = len(sig)
    P = [[Fr(0) if sig[a][l] < 0 else Fr(int(CODE[sig[a][l]].real)) for l in range(M)] for a in range(K)]
    A = [[P[a][l] for a in range(K)] for l in range(M)]
    piv, r = [], 0
    for col in range(K):
        pr = next((i for i in range(r, M) if A[i][col] != 0), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        A[r] = [x / A[r][col] for x in A[r]]
        for i in range(M):
            if i != r and A[i][col] != 0:
                f = A[i][col]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(col); r += 1
    free = [c for c in range(K) if c not in piv]
    assert len(free) == 1, "codim of V in atom space is not 1"
    w = [Fr(0)] * K
    w[free[0]] = Fr(1)
    for i, c in enumerate(piv):
        w[c] = -A[i][free[0]]
    den = 1
    for x in w:
        den = den * x.denominator // math.gcd(den, x.denominator)
    return [int(x * den) for x in w], P


def left_inverse(P, w, M):
    K = len(P)
    drop = next(a for a in range(K) if w[a] != 0)
    rows = [a for a in range(K) if a != drop]
    A = [[P[a][l] for l in range(M)] + [Fr(int(j == i)) for j in range(M)] for i, a in enumerate(rows)]
    for col in range(M):
        pr = next(i for i in range(col, M) if A[i][col] != 0)
        A[col], A[pr] = A[pr], A[col]
        A[col] = [x / A[col][col] for x in A[col]]
        for i in range(M):
            if i != col and A[i][col] != 0:
                f = A[i][col]
                A[i] = [x - f * y for x, y in zip(A[i], A[col])]
    inv = [row[M:] for row in A]
    den = 1
    for row in inv:
        for x in row:
            den = den * x.denominator // math.gcd(den, x.denominator)
    N = np.zeros((M, K), dtype=np.int64)
    for l in range(M):
        for i, a in enumerate(rows):
            N[l, a] = int(inv[l][i] * den)
    return N, den


def v2(x):
    return 10 ** 9 if x == 0 else (x & -x).bit_length() - 1


def gv(re, im):
    if re == 0 and im == 0:
        return 10 ** 9
    k = min(v2(re), v2(im))
    return 2 * k + (1 if ((re >> k) & 1) and ((im >> k) & 1) else 0)


def depth(N, den, cvec):
    re = N @ np.array([z[0] for z in cvec], dtype=np.int64)
    im = N @ np.array([z[1] for z in cvec], dtype=np.int64)
    vd = 2 * v2(den)
    return max(0, max(vd - gv(int(a), int(b)) for a, b in zip(re, im)))


MU = ((1, 0), (0, 1), (-1, 0), (0, -1))


def gm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def pc(p, q):
    if p == (0, 0) or q == (0, 0):
        return int(p != (0, 0) or q != (0, 0))
    return 1 if any(gm(q, u) == p for u in MU) else 2


BETA = [(a, b) for a in range(-2, 3) for b in range(-2, 3)]
sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
_memo = {}


def strand_cost(vals, d):
    key = (vals, d)
    if key in _memo:
        return _memo[key]
    (h, n), rest = vals[0], vals[1:]
    best = 99
    for b in BETA:
        c0 = pc(d, b)
        if not rest:
            best = min(best, c0 + pc(sub(h, b), sub(n, b)))
            continue
        for g, o in ((h, n), (n, h)):
            best = min(best, c0 + int(o != b) + strand_cost(rest, sub(g, b)))
    _memo[key] = best
    return best


def total_cost(f, nu, svals):
    best = 99
    for B in BETA:
        A = (nu[0] + B[0], nu[1] + B[1])
        r = int(A != (0, 0)) + int(B != (0, 0))
        r += sum(strand_cost(svals[a], sub(f[a], (A[0] + B[0], A[1] + B[1]))) for a in (0, 1))
        best = min(best, r)
    return best

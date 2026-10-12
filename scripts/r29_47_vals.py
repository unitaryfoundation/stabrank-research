#!/usr/bin/env python3
"""Round 29 route 47: which vectors of a two-strand chain span V (S0662/S0663) can be contractions
of 0/1 vectors?  A 0/1 vector t~ on n+k qubits contracted with an ancilla stabilizer functional phi
has values in D_phi = {sum_y phi(y) b_y : b in {0,1}^(2^k)}  (route file Lemma 1.1).  So every
lossless lift through phi contracts to some c in V with all atom values in D_phi.

This script enumerates V cap D^atoms exactly (meet in the middle over the two strands, using the
exact integer relation of V), computes the depth lower bound -v(x_l(c)) of the level-0 coordinates
(exact; equal to e^min(V,c) when L_V/L_S(V) is cyclic, checked), and an explicit upper bound on
chi(c) by the edge DP (route file Section 3): glued pairs on the flats supp B^{k-1}_a and
supp sigma^{k-1}_a, block constants beta chosen by DP.  Reports every c with DP bound >= M.
Usage: python scripts/r29_47_vals.py m L seed trials zero|rand DSET [show]
  DSET: 1 | i | -1 | phi:c0,c1,c2,c3 (2-ancilla phi(y) = i^c_y, c = -1 means 0)
"""
import sys, os, random, itertools, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import atoms_of
import r29_03_halving as h03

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
    """cell atoms per strand: root F_a, nu; levels k=1..L: (glue cell H, other cell N, T atoms)."""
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
    B = lambda k, a: st[2 + 4 * (k - 1) + a]      # B^{k-1}_a: level k-1 -> k  (route 03 naming)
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
    """integer row w over atoms with w . P = 0 (P = atom x piece values, real pieces)."""
    K = len(sig)
    P = [[Fr(0) if sig[a][l] < 0 else Fr(int(CODE[sig[a][l]].real)) for l in range(M)] for a in range(K)]
    # left null space of P: solve P^T w = 0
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
    """integer matrix Ninv (M x K) and den with den * x(c) = Ninv c for c in V (drop one atom)."""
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
    inv = [row[M:] for row in A]                     # inverse of P[rows]: x = inv . c[rows]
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
    """e^min(V,c) = max(0, -min_l v(x_l)) since L_S(V) = L_B (all rays are pieces or u'-B)."""
    re = N @ np.array([z[0] for z in cvec], dtype=np.int64)
    im = N @ np.array([z[1] for z in cvec], dtype=np.int64)
    vd = 2 * v2(den)
    return max(0, max(vd - gv(int(a), int(b)) for a, b in zip(re, im)))


MU = ((1, 0), (0, 1), (-1, 0), (0, -1))


def gm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def pc(p, q):
    """stabilizer cost of p 1_A + q 1_B on two complementary hyperplane cosets of a flat."""
    if p == (0, 0) or q == (0, 0):
        return int(p != (0, 0) or q != (0, 0))
    return 1 if any(gm(q, u) == p for u in MU) else 2


BETA = [(a, b) for a in range(-2, 3) for b in range(-2, 3)]
sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
_memo = {}


def strand_cost(vals, d):
    """vals = ((h^k, n^k), ..., (h^L, n^L)) from level k on; d = incoming glued difference."""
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
    """edge-DP upper bound on chi(c): root A 1 + B u^0 with A - B = nu, residuals f_a - A - B."""
    best = 99
    for B in BETA:
        A = (nu[0] + B[0], nu[1] + B[1])
        r = int(A != (0, 0)) + int(B != (0, 0))
        r += sum(strand_cost(svals[a], sub(f[a], (A[0] + B[0], A[1] + B[1]))) for a in (0, 1))
        best = min(best, r)
    return best


def run(ch, D, show):
    st = ch["states"]
    M = len(st)
    cs = cells(ch)
    L, K, sig = cs["L"], cs["K"], cs["sig"]
    assert K == M + 1
    w, P = exact_relation(sig, M)
    N, den = left_inverse(P, w, M)
    assert w[cs["nu"]] == 0
    sat = [[F] + [x for hn in lv for x in hn] for F, lv in cs["strands"]]
    nD = len(D)
    tabs = []
    for a in (0, 1):
        tab = {}
        for tup in itertools.product(range(nD), repeat=2 * L + 1):
            kr = sum(w[at] * D[j][0] for at, j in zip(sat[a], tup))
            ki = sum(w[at] * D[j][1] for at, j in zip(sat[a], tup))
            tab.setdefault((kr, ki) if a == 0 else (-kr, -ki), []).append(tup)
        tabs.append(tab)
    hist, cand, nh = {}, [], 0
    for key, l0 in tabs[0].items():
        for t0 in l0:
            for t1 in tabs[1].get(key, ()):
                for jn in range(nD):
                    cv = [(0, 0)] * K
                    for at, j in zip(sat[0], t0):
                        cv[at] = D[j]
                    for at, j in zip(sat[1], t1):
                        cv[at] = D[j]
                    cv[cs["nu"]] = D[jn]
                    if not any(z != (0, 0) for z in cv):
                        continue
                    nh += 1
                    e = depth(N, den, cv)
                    sv = [tuple((cv[sat[a][1 + 2 * i]], cv[sat[a][2 + 2 * i]]) for i in range(L))
                          for a in (0, 1)]
                    ub = total_cost((cv[sat[0][0]], cv[sat[1][0]]), cv[cs["nu"]], sv)
                    hist[(e, ub)] = hist.get((e, ub), 0) + 1
                    if ub >= M:
                        cand.append((e, ub, cv[cs["nu"]], cv[sat[0][0]], sv[0], cv[sat[1][0]], sv[1]))
    print("M=%d L=%d |D|=%d vectors in V cap D^atoms: %d" % (M, L, nD, nh), flush=True)
    print("  (depth, DP-UB): count", dict(sorted(hist.items())), flush=True)
    print("  max depth %d; vectors with DP-UB >= M: %d; max depth among them %s" %
          (max(e for e, _ in hist), len(cand), max((c[0] for c in cand), default=None)), flush=True)
    for c in sorted(cand, reverse=True)[:show]:
        print("   cand depth=%d UB=%d nu=%s | f1=%s %s | f2=%s %s" % c, flush=True)
    return hist, cand


if __name__ == "__main__":
    m, L, seed, trials = map(int, sys.argv[1:5])
    zero = sys.argv[5] == "zero"
    D = dset(sys.argv[6])
    show = int(sys.argv[7]) if len(sys.argv) > 7 else 5
    rng = random.Random(seed)
    print("D =", D, flush=True)
    done = 0
    while done < trials:
        ch = h03.build(m, L, rng, zero)
        if ch is None:
            continue
        done += 1
        print("chain %d (m=%d, n=%d):" % (done, m, ch["n"]), flush=True)
        run(ch, D, show)

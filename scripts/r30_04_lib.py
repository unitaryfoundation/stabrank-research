"""r30_04_lib.py -- round 30 route 04 (S1546): helpers for mixed k-ancilla lifts of two-strand
chain vectors.  Chain from route 03's builder with the rng stream of r29_47_vals.py (seed, trial
loop, 'rand'); pieces as Gaussian-integer arrays; exact coordinates x_l(c); depth e^min(V,c) by
S1541 (L_S = L_B, piece basis lattice-maximal); slice options 0 and mu X^a Z^b r_l (S0373(2));
an exact stabilizer test (affine support, Z4 phase of degree <= 2 with even quadratic part).
"""
import sys, os, random, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_03_halving as h03
import r30_04_vals as V          # verbatim copy of the r29_47_vals functions

CODE = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}
MU = [(1, 0), (0, 1), (-1, 0), (0, -1)]
pc = lambda x: bin(x).count("1") & 1


def chain(m, L, seed, trial):
    rng = random.Random(seed)
    done = 0
    while True:
        ch = h03.build(m, L, rng, False)
        if ch is None:
            continue
        done += 1
        if done == trial:
            return ch


def setup(ch):
    st, n = ch["states"], ch["n"]
    M, NP = len(st), 1 << ch["n"]
    cs = V.cells(ch)
    w, P = V.exact_relation(cs["sig"], M)
    N, den = V.left_inverse(P, w, M)
    R = np.zeros((M, NP), dtype=np.int64)
    I = np.zeros((M, NP), dtype=np.int64)
    for l, s in enumerate(st):
        for p in range(NP):
            if s[p] >= 0:
                R[l, p], I[l, p] = CODE[int(s[p])]
    return dict(M=M, n=n, NP=NP, cs=cs, w=w, N=N, den=den, R=R, I=I,
                atom=np.array(cs["atom"]), K=cs["K"])


def vectors(S, D):
    """all atom-value vectors with values in D (Gaussian pairs) lying in V (w . c = 0)."""
    w, K = S["w"], S["K"]
    for tup in itertools.product(range(len(D)), repeat=K):
        if sum(w[a] * D[j][0] for a, j in enumerate(tup)) or sum(w[a] * D[j][1] for a, j in enumerate(tup)):
            continue
        if all(D[j] == (0, 0) for j in tup):
            continue
        yield [D[j] for j in tup]


def coords(S, cv):
    """exact x_l(c) as (Fr re, Fr im); asserts sum_l x_l r_l = c pointwise."""
    re = S["N"] @ np.array([z[0] for z in cv], dtype=np.int64)
    im = S["N"] @ np.array([z[1] for z in cv], dtype=np.int64)
    x = [(Fr(int(a), S["den"]), Fr(int(b), S["den"])) for a, b in zip(re, im)]
    for p in range(S["NP"]):
        a = S["atom"][p]
        want = cv[a] if a >= 0 else (0, 0)
        got = [Fr(0), Fr(0)]
        for l, (xr, xi) in enumerate(x):
            r, i = int(S["R"][l, p]), int(S["I"][l, p])
            got[0] += xr * r - xi * i
            got[1] += xr * i + xi * r
        assert tuple(got) == want, "coordinates do not reproduce c"
    return x


def depth(S, cv):
    return V.depth(S["N"], S["den"], cv)


def dp_ub(S, cv):
    """route 47's edge-DP upper bound on chi(c) (explicit decompositions, S1545)."""
    cs = S["cs"]
    sat = [[F] + [x for hn in lv for x in hn] for F, lv in cs["strands"]]
    L = cs["L"]
    sv = [tuple((cv[sat[a][1 + 2 * i]], cv[sat[a][2 + 2 * i]]) for i in range(L)) for a in (0, 1)]
    return V.total_cost((cv[sat[0][0]], cv[sat[1][0]]), cv[cs["nu"]], sv)


def options(S, l):
    """slice options of a stabilizer state whose slice 0 is r_l: 0 and mu X^a Z^b r_l, deduped.
    Returns int8 arrays (nopt, NP) re, im with row 0 = zero."""
    NP, r, i = S["NP"], S["R"][l], S["I"][l]
    seen, rows = set(), [(np.zeros(NP, np.int8), np.zeros(NP, np.int8))]
    xs = np.arange(NP)
    for a in range(NP):
        for b in range(NP):
            sg = np.array([1 - 2 * pc(b & (x ^ a)) for x in range(NP)])
            br, bi = sg * r[xs ^ a], sg * i[xs ^ a]
            for (ur, ui) in MU:
                vr, vi = ur * br - ui * bi, ur * bi + ui * br
                key = (vr.tobytes(), vi.tobytes())
                if key not in seen:
                    seen.add(key)
                    rows.append((vr.astype(np.int8), vi.astype(np.int8)))
    return np.array([a for a, _ in rows]), np.array([b for _, b in rows])


def is_stab(re, im):
    """exact: entries in {0} u mu_4, affine support, phase i^f with f of Z4-degree <= 2 and even
    quadratic coefficients (= i^l (-1)^q, the stabilizer phases)."""
    supp = [p for p in range(len(re)) if re[p] or im[p]]
    if not supp or len(supp) & (len(supp) - 1):
        return False
    dirs = h03.span_dirs(supp)
    if (1 << len(dirs)) != len(supp):
        return False
    r, p0, f = len(dirs), supp[0], []
    for u in range(1 << r):
        x = p0
        for j in range(r):
            if (u >> j) & 1:
                x ^= dirs[j]
        z = (int(re[x]), int(im[x]))
        if z not in MU:
            return False
        f.append(MU.index(z))
    for j in range(r):
        for u in range(1 << r):
            if (u >> j) & 1:
                f[u] = (f[u] - f[u ^ (1 << j)]) % 4
    for u in range(1 << r):
        k = bin(u).count("1")
        if (k >= 3 and f[u]) or (k == 2 and f[u] % 2):
            return False
    return True


def columns(phi, k, emax=1):
    """phi: codes (i^code) of a full-support functional on k ancillas.  Returns dict
    c0 -> set of columns (b_z)_z = W(beta) over beta in {0..emax}^(2^k) with Phi beta = c0.
    emax = 1: 0/1 lifts.  emax = 2^(j) with k = 2: the plane quotients of a (k+j)-ancilla 0/1
    lift through phi = 1 (route file Section 5)."""
    cols = {}
    for beta in itertools.product(range(emax + 1), repeat=1 << k):
        col = []
        for z in range(1 << k):
            s = [0, 0]
            for y in range(1 << k):
                if beta[y]:
                    u, sg = MU[phi[y]], 1 - 2 * pc(z & y)
                    s[0] += sg * u[0] * beta[y]
                    s[1] += sg * u[1] * beta[y]
            col.append(tuple(s))
        cols.setdefault(col[0], set()).add(tuple(col))
    return cols

#!/usr/bin/env python3
"""Round 30 route 03: the symmetric dictionary (18 rays) - completeness, layer decompositions, E_0.

Usage:  r30_03_sym.py check N      (18 rays are stabilizer; brute-force completeness, N <= 7)
        r30_03_sym.py dec N K R    (all decompositions of 1_{|x|=K} by <= R symmetric rays)
        r30_03_sym.py emax N       (max a_max over all spans of symmetric rays on N qubits)
Exact arithmetic throughout; prints numbers only."""
import itertools
import sys

from r30_03_lib import sym_rays, is_stab_weightfn, gq, Echelon, GQ, smith_exponents, I4
from r29_06_layer import qval


def check(n):
    R = sym_rays(n)
    assert len(set(R)) == 18
    assert all(is_stab_weightfn(n, F) for F in R)
    vals = [(0, 0)] + I4
    found = 0
    for F in itertools.product(vals, repeat=n + 1):
        first = next((v for v in F if v != (0, 0)), None)
        if first != (1, 0):
            continue
        if is_stab_weightfn(n, F):
            found += 1
            assert F in R or any(tuple(gmul_unit(v, u) for v in F) in R for u in I4), F
    print("check n=%d: 18 rays stabilizer; normalised symmetric stabilizer functions found=%d"
          % (n, found), flush=True)


def gmul_unit(v, u):
    return (v[0] * u[0] - v[1] * u[1], v[0] * u[1] + v[1] * u[0])


def solve(cols, tgt):
    """exact solution b of sum_j b_j cols_j = tgt (cols independent) or None."""
    m, K = len(cols), len(tgt)
    A = [[gq(cols[j][i]) for j in range(m)] + [gq(tgt[i])] for i in range(K)]
    piv, r = [], 0
    for c in range(m):
        p = next((i for i in range(r, K) if not A[i][c].iszero()), None)
        if p is None:
            return None
        A[r], A[p] = A[p], A[r]
        iv = A[r][c].inv()
        A[r] = [e * iv for e in A[r]]
        for i in range(K):
            if i != r and not A[i][c].iszero():
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    if any(not A[i][m].iszero() for i in range(r, K)):
        return None
    return [A[i][m] for i in range(m)]


NAMES = (["full c%d d%d" % (c, d) for c in range(4) for d in range(2)]
         + ["E+", "E-", "O+", "O-"] + ["GHZ l%d" % l for l in range(4)] + ["pt0", "ptn"])


def dec(n, k, rmax):
    R = sym_rays(n)
    tgt = tuple((1, 0) if w == k else (0, 0) for w in range(n + 1))
    for r in range(1, rmax + 1):
        hits = []
        for S in itertools.combinations(range(18), r):
            E = Echelon()
            if not all(E.add([gq(v) for v in R[j]]) for j in S):
                continue
            b = solve([R[j] for j in S], tgt)
            if b is None or any(x.iszero() for x in b):
                continue
            hits.append((S, b))
        print("dec n=%d k=%d r=%d: %d decompositions" % (n, k, r, len(hits)), flush=True)
        for S, b in hits[:6]:
            print("   ", [(NAMES[j], "%s+%si" % (x.re, x.im), qval((x.re, x.im)))
                         for j, x in zip(S, b)], flush=True)
        if hits:
            return


def emax(n):
    """all distinct spans of symmetric rays (closed: Sigma(V) = rays in V); a_max of each."""
    R = sym_rays(n)
    vecs = [[gq(v) for v in F] for F in R]

    def closure(S):
        E = Echelon()
        for j in S:
            E.add(vecs[j])
        return frozenset(j for j in range(18) if E.contains(vecs[j])), E

    seen = {}
    frontier = []
    for j in range(18):
        cl, E = closure([j])
        if cl not in seen:
            seen[cl] = len(E.rows)
            frontier.append(cl)
    while frontier:
        nxt = []
        for cl in frontier:
            for j in range(18):
                if j in cl:
                    continue
                c2, E = closure(sorted(cl) + [j])
                if c2 not in seen:
                    seen[c2] = len(E.rows)
                    nxt.append(c2)
        frontier = nxt
    best, hist = 0, {}
    for cl, dim in seen.items():
        ex = smith_exponents([list(R[j]) for j in sorted(cl)])
        assert len(ex) == dim
        a = max(ex)
        hist[(dim, a)] = hist.get((dim, a), 0) + 1
        if a > best:
            best, arg = a, cl
    print("emax n=%d: %d spans; (dim, a_max) histogram %s; max a_max=%d at %s"
          % (n, len(seen), dict(sorted(hist.items())), best, [NAMES[j] for j in sorted(arg)]),
          flush=True)


if __name__ == "__main__":
    mode = sys.argv[1]
    args = [int(a) for a in sys.argv[2:]]
    {"check": check, "dec": dec, "emax": emax}[mode](*args)

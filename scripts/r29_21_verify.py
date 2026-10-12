#!/usr/bin/env python3
"""Round 29 route 21 (referee of route 08): independent check of a layer witness record.
LAPTOP ONLY when pointed at a private record; prints numbers and verdicts only.  No project imports.

Record term j: points x0 + sum_r y_r W_r, value i^{sum_r l_r y_r} (-1)^{sum_{a<=b} Q_ab y_a y_b};
coefficient coeffs_int[j] = (re, im).  Checks, all exact:
 (1) each vector is a stabilizer state, tested on the VECTOR (not the record's parameters): its
     support is closed under x+y+z and has 2^k points, and with my own basis of the direction
     space the Z4-exponent e(y) satisfies: e mod 2 affine, and (e - linear part)/2 mod 2 has
     degree <= 2 (all third differences vanish);
 (2) sum_j 2 c_j v_j = 2 * 1_{|x| = k} at every point (Gaussian integers);
 (3) real case: F2 kernel K_B of the supports, exact 2-cover test, 2-adic Smith exponents of the
     integer matrix (over R = Z[i]_(varpi) these double: v_varpi(2) = 2);
 (4) Sigma(V): every stabilizer ray of V, by enumerating normalised values {0,+-1,+-i} on 9 pivot
     atoms and solving exactly (complete: a stabilizer state scaled to value 1 at its first
     nonzero pivot atom has all values in {0} u mu_4).
Usage: r29_21_verify.py RECORD.json
"""
import itertools, json, sys
from fractions import Fraction


def pt_of(bits):
    return sum(int(b) << j for j, b in enumerate(bits))


def build(t, n):
    k, x0, W = int(t["k"]), pt_of(t["x0"]), [pt_of(w) for w in t["W"]]
    Q, l = t["Q"], t["l"]
    v = {}
    for y in range(1 << k):
        ys = [r for r in range(k) if (y >> r) & 1]
        x = x0
        for r in ys:
            x ^= W[r]
        e = sum(int(l[r]) for r in ys) + 2 * sum(int(Q[a][b]) for a in ys for b in ys if a <= b)
        assert x not in v
        v[x] = e % 4
    return v  # point -> exponent in Z4 (support = keys)


def is_stab(v):
    S = sorted(v)
    if len(S) & (len(S) - 1):
        return False
    Ss = set(S)
    if any((a ^ b ^ c) not in Ss for a, b, c in itertools.combinations(S, 3)):
        return False
    a0 = S[-1]                      # base point and basis chosen differently from the record
    basis, span = [], {0}
    for x in S:
        d = x ^ a0
        if d not in span:
            basis.append(d)
            span |= {s ^ d for s in span}
    k = len(basis)
    if 1 << k != len(S):
        return False
    P = lambda y: a0 ^ sum_xor([basis[r] for r in range(k) if (y >> r) & 1])
    e = [(v[P(y)] - v[a0]) % 4 for y in range(1 << k)]
    lin = [e[1 << r] for r in range(k)]
    rest = []
    for y in range(1 << k):
        d = (e[y] - sum(lin[r] for r in range(k) if (y >> r) & 1)) % 4
        if d % 2:
            return False
        rest.append(d // 2)
    for y in range(1 << k):
        for a, b, c in itertools.combinations(range(k), 3):
            m = [1 << a, 1 << b, 1 << c]
            if sum(rest[y ^ sum_xor(s)] for i in range(4) for s in itertools.combinations(m, i)) % 2:
                return False
    return True


def sum_xor(xs):
    out = 0
    for x in xs:
        out ^= x
    return out


def v2(a):
    return (a & -a).bit_length() - 1


def smith2(rows):
    """2-adic exponents of the nonzero elementary divisors of an integer matrix (list of rows)."""
    mat = [list(r) for r in set(tuple(r) for r in rows)]  # duplicate rows do not change it
    cols, exps = set(range(len(mat[0]) if mat else 0)), []
    while True:
        cand = [(v2(r[j]), i, j) for i, r in enumerate(mat) for j in cols if r[j]]
        if not cand:
            return sorted(exps)
        v, pi, pj = min(cand)
        exps.append(v)
        p = mat[pi][pj]
        po = p >> v
        prow = mat.pop(pi)
        cols.discard(pj)
        for i, r in enumerate(mat):
            if r[pj]:
                w = r[pj] >> v                       # exact: v2(r[pj]) >= v
                assert w << v == r[pj]
                r = [po * a - w * b for a, b in zip(r, prow)]
                g = 0
                for a in r:
                    g = abs(a) if g == 0 else __import__("math").gcd(g, abs(a))
                while g and g % 2 == 0:
                    g //= 2
                mat[i] = [a // g for a in r] if g > 1 else r


def solve_rows(U, piv):
    """T = U P^{-1} (P = rows piv of U), exact; returns integer matrix T*D and D."""
    M = len(U[0])
    A = [[Fraction(U[p][c]) for c in range(M)] + [Fraction(int(i == r)) for i in range(M)]
         for r, p in enumerate(piv)]
    for c in range(M):
        r0 = next(r for r in range(c, M) if A[r][c] != 0)
        A[c], A[r0] = A[r0], A[c]
        A[c] = [a / A[c][c] for a in A[c]]
        for r in range(M):
            if r != c and A[r][c] != 0:
                A[r] = [a - A[r][c] * b for a, b in zip(A[r], A[c])]
    Pinv = [row[M:] for row in A]
    T = [[sum(Fraction(u[l]) * Pinv[l][j] for l in range(M)) for j in range(M)] for u in U]
    D = 1
    for row in T:
        for e in row:
            D = D * e.denominator // __import__("math").gcd(D, e.denominator)
    return [[int(e * D) for e in row] for row in T], D


def main(path):
    import numpy as np
    d = json.load(open(path))
    n, k = int(d["n"]), int(d["k"])
    N = 1 << n
    vs = [build(t, n) for t in d["witness"]["terms"]]
    c2 = [(int(Fraction(a) * 2), int(Fraction(b) * 2)) for a, b in d["coeffs_int"]]
    assert all(Fraction(a) * 2 == int(Fraction(a) * 2) for a, b in d["coeffs_int"])
    M = len(vs)
    print("terms %d, dims %s, stabilizer %s" % (M, [len(v).bit_length() - 1 for v in vs],
                                                [is_stab(v) for v in vs]))
    I4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    ok = True
    for x in range(N):
        re = im = 0
        for v, (a, b) in zip(vs, c2):
            if x in v:
                ur, ui = I4[v[x]]
                re, im = re + a * ur - b * ui, im + a * ui + b * ur
        ok &= (re, im) == (2 * int(bin(x).count("1") == k), 0)
    print("identity sum c_j v_j = 1_{|x|=%d} at all %d points: %s" % (k, N, ok))
    real = all(e in (0, 2) for v in vs for e in v.values()) and all(b == 0 for a, b in c2)
    print("all pieces and coefficients real: %s" % real)
    if not real:
        return
    B = [[(1 if v[x] == 0 else -1) if x in v else 0 for v in vs] for x in range(N)]
    supp = [sum(1 << x for x in v) for v in vs]
    ker = [J for J in range(1, 1 << M) if sum_xor([supp[j] for j in range(M) if (J >> j) & 1]) == 0]
    print("F2 kernel K_B: dim %d, nonzero elements %s" % (
        len(ker).bit_length(), [[j for j in range(M) if (J >> j) & 1] for J in ker]))
    for J in ker:
        js = [j for j in range(M) if (J >> j) & 1]
        mult = [sum(1 for j in js if x in vs[j]) for x in range(N)]
        print("  J=%s: dims %s, multiplicities on F_2^n %s; values of 2*sum_J c_j s_j: %s" % (
            js, [len(vs[j]).bit_length() - 1 for j in js], sorted(set(mult)),
            sorted(set(sum(c2[j][0] * B[x][j] for j in js) for x in range(N)))))
        print("     pairwise |A_i cap A_j|: %s" % {(i, j): len(set(vs[i]) & set(vs[j]))
                                                  for i, j in itertools.combinations(js, 2)
                                                  if set(vs[i]) & set(vs[j])})
    print("2-adic Smith exponents of B (over R double them): %s" % smith2(B))
    deep = [S for S in range(1, 1 << M) if any(sm > 0 for sm in smith2([[r[j] for j in range(M)
                                               if (S >> j) & 1] for r in B]))]
    mins = [S for S in deep if not any(T != S and T & S == T for T in deep)]
    print("sub-spans (subsets of B) with a nonzero exponent: %d; inclusion-minimal: %s" % (
        len(deep), [([j for j in range(M) if (S >> j) & 1], smith2([[r[j] for j in range(M)
                     if (S >> j) & 1] for r in B])) for S in mins]))
    # Sigma(V): complete enumeration of stabilizer rays
    U = sorted(set(tuple(r) for r in B))
    atom = {tuple(r): i for i, r in enumerate(U)}
    piv, basis = [], []
    for i, u in enumerate(U):
        w = [Fraction(a) for a in u]
        for (pc, b) in basis:
            if w[pc] != 0:
                w = [a - w[pc] * c for a, c in zip(w, b)]
        pc = next((j for j in range(M) if w[j] != 0), None)
        if pc is not None:
            basis.append((pc, [a / w[pc] for a in w]))
            piv.append(i)
    assert len(piv) == M
    TD, D = solve_rows(U, piv)
    TD = np.array(TD, dtype=np.int64)
    vals = np.array([(0, 0), (1, 0), (0, 1), (-1, 0), (0, -1)], dtype=np.int64)
    found = []
    for first in range(M):
        rest = np.array(list(itertools.product(range(5), repeat=M - first - 1)),
                        dtype=np.int64).reshape(5 ** (M - first - 1), M - first - 1)
        P = np.hstack([np.zeros((len(rest), first), np.int64), np.ones((len(rest), 1), np.int64),
                       rest])
        GR, GI = TD @ vals[P][:, :, 0].T, TD @ vals[P][:, :, 1].T
        good = (((GR == 0) & ((GI == 0) | (np.abs(GI) == D))) |
                ((GI == 0) & (np.abs(GR) == D))).all(axis=0)
        for g in np.nonzero(good)[0]:
            code = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}
            col = [(int(GR[a, g]) // D, int(GI[a, g]) // D) for a in range(len(U))]
            vec = {x: code[col[atom[tuple(B[x])]]] for x in range(N) if col[atom[tuple(B[x])]] != (0, 0)}
            found.append((is_stab(vec), sorted(vec) in [sorted(v) for v in vs]))
    print("Sigma(V): %d candidate patterns with values in {0} u mu_4 on all atoms; stabilizer: %d;"
          " of these with the support of a basis term: %d" % (
              len(found), sum(a for a, b in found), sum(a and b for a, b in found)))


if __name__ == "__main__":
    main(sys.argv[1])

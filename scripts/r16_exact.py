"""R16: EXACT certification over Q(i) that a claimed set of stabilizer states spans Sym_m.

All entries of the atoms are Gaussian integers (0, +-1, +-i) and the Dicke layers are 0/1,
so the whole question "is D^m_k in the span?" is a linear system over Q(i).  We do exact
Gaussian elimination with Fraction pairs -- no floating point anywhere.

Also re-checks, exactly, that each term is a stabilizer state: support affine (full pairwise
check), amplitudes all of the same modulus and in mu_4 after dividing by the first, and the
mu_4 exponent of the form l(x) + 2 q(x) with l affine-linear and q quadratic over F_2
(GF(2) elimination, exact).

usage: uv run --with numpy python scripts/r16_exact.py m file.npz
"""
import math
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dicke_common import gf2_solve
from r16_common import weights

ZERO = (Fraction(0), Fraction(0))


def qadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def qsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def qmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def qdiv(a, b):
    d = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)


def qnz(a):
    return a[0] != 0 or a[1] != 0


def to_gaussian(v, tol=1e-7):
    """Exact Gaussian-integer form of a vector whose entries are (numerically) in Z[i]."""
    out = []
    for z in v:
        re, im = round(z.real), round(z.imag)
        if abs(z.real - re) > tol or abs(z.imag - im) > tol:
            raise ValueError(f"entry {z} is not a Gaussian integer")
        out.append((Fraction(int(re)), Fraction(int(im))))
    return out


def solve_exact(cols, rhs):
    """cols: list of r columns (each a list of n Q(i) entries); rhs: list of s columns.
    Returns (rank of cols, list over rhs of True/False = solvable)."""
    n = len(cols[0])
    r = len(cols)
    s = len(rhs)
    M = [[cols[j][i] for j in range(r)] + [rhs[j][i] for j in range(s)] for i in range(n)]
    piv_rows = []
    row = 0
    for c in range(r):
        p = None
        for i in range(row, n):
            if qnz(M[i][c]):
                p = i
                break
        if p is None:
            continue
        M[row], M[p] = M[p], M[row]
        inv = qdiv((Fraction(1), Fraction(0)), M[row][c])
        M[row] = [qmul(x, inv) for x in M[row]]
        for i in range(n):
            if i != row and qnz(M[i][c]):
                f = M[i][c]
                M[i] = [qsub(M[i][j], qmul(f, M[row][j])) for j in range(r + s)]
        piv_rows.append(row)
        row += 1
        if row == n:
            break
    rank = row
    ok = []
    for j in range(s):
        good = True
        for i in range(rank, n):
            if qnz(M[i][r + j]):
                good = False
                break
        ok.append(good)
    return rank, ok


def exact_stabilizer(v, m):
    """Exact stabilizer check of a numeric vector with entries in {0} u mu_4 * c."""
    S = np.flatnonzero(np.abs(v) > 1e-9)
    n = len(S)
    if n == 0 or (n & (n - 1)):
        return False, "support size not a power of 2"
    a0 = int(S[0])
    Sset = set(int(t) for t in S)
    basis0, span0 = [], {0}
    for y in S:
        u = int(y) ^ a0
        if u not in span0:
            basis0.append(u)
            span0 = span0 | {t ^ u for t in span0}
    if len(span0) != n or {t ^ a0 for t in span0} != Sset:
        return False, "support not affine"
    amp = v[S] / v[a0]
    if np.abs(np.abs(amp) - 1).max() > 1e-9:
        return False, "amplitudes not of equal modulus"
    ang = np.angle(amp) / (np.pi / 2)
    e = np.round(ang)
    if np.abs(ang - e).max() > 1e-7:
        return False, "phases not 4th roots of unity"
    phi = e.astype(np.int64) % 4
    basis, span = [], {0}
    for y in S:
        u = int(y) ^ a0
        if u not in span:
            basis.append(u)
            span = span | {t ^ u for t in span}
    d = len(basis)
    coord = {}
    for bits in range(1 << d):
        u = 0
        for i in range(d):
            if (bits >> i) & 1:
                u ^= basis[i]
        coord[u ^ a0] = bits
    Z = np.array([[(coord[int(y)] >> i) & 1 for i in range(d)] for y in S], dtype=np.int64)
    F1 = np.concatenate([np.ones((n, 1), np.int64), Z], axis=1)
    sol = gf2_solve(F1 % 2, phi % 2)
    if sol is None:
        return False, "odd part not affine-linear"
    q = (phi - (F1 @ sol)) % 4
    if (q % 2).any():
        return False, "residual phase not even"
    quad = [Z[:, i] * Z[:, j] for i in range(d) for j in range(i + 1, d)]
    F2 = np.concatenate([F1] + ([np.stack(quad, axis=1)] if quad else []), axis=1)
    if gf2_solve(F2 % 2, q // 2) is None:
        return False, "even part not quadratic"
    return True, "ok"


def main():
    m = int(sys.argv[1])
    z = np.load(sys.argv[2], allow_pickle=True)
    A = np.asarray(z["vecs"], dtype=np.complex128)
    if A.shape[0] == (1 << m):
        A = A.T
    r = A.shape[0]
    print(f"m={m} terms={r}", flush=True)
    bad = []
    for k in range(r):
        ok, why = exact_stabilizer(A[k], m)
        if not ok:
            bad.append((k, why))
    print(f"exact stabilizer check: {len(bad)} failures {bad[:5]}", flush=True)
    w = weights(m)
    if m <= 13:
        cols = [to_gaussian(A[k]) for k in range(r)]
        rhs = []
        for k in range(m + 1):
            rhs.append([(Fraction(1), Fraction(0)) if w[i] == k else ZERO
                        for i in range(1 << m)])
        rank, ok = solve_exact(cols, rhs)
        print(f"exact rank over Q(i) of the {r} terms: {rank}", flush=True)
        print(f"exact membership of D^{m}_k, k=0..{m}: {ok}", flush=True)
        good = (rank == r) and all(ok)
    else:
        # Large m.  The r terms are linearly independent, so the representation of D^m_k in
        # them is UNIQUE.  Pick r rows on which the r x r submatrix is invertible, solve that
        # square system EXACTLY over Q(i) (Fraction arithmetic), then verify the resulting
        # coefficients against ALL 2^m rows by exact integer arithmetic in Z[i].
        Ai_r = np.rint(A.real).astype(np.int64)
        Ai_i = np.rint(A.imag).astype(np.int64)
        assert np.abs(A.real - Ai_r).max() < 1e-7 and np.abs(A.imag - Ai_i).max() < 1e-7, \
            "atoms are not Gaussian integers"
        _, _, piv = __import__("scipy.linalg", fromlist=["qr"]).qr(A.T, pivoting=True) \
            if False else (None, None, None)
        # choose pivot rows by greedy Gram-Schmidt (no scipy dependency)
        rows, Qb = [], np.zeros((0, r), dtype=np.complex128)
        cand = np.argsort(-np.linalg.norm(A, axis=0))
        for i in cand:
            v = A[:, i].copy()
            if len(Qb):
                v = v - Qb.T @ (Qb.conj() @ v)
            nv = np.linalg.norm(v)
            if nv > 1e-6:
                rows.append(int(i))
                Qb = np.concatenate([Qb, (v / nv)[None, :]])
            if len(rows) == r:
                break
        assert len(rows) == r, "could not find r independent rows"
        cols = [[(Fraction(int(Ai_r[j, i])), Fraction(int(Ai_i[j, i]))) for i in rows]
                for j in range(r)]
        w_np = w
        rhs = [[(Fraction(1), Fraction(0)) if w_np[i] == k else ZERO for i in rows]
               for k in range(m + 1)]
        rank, ok = solve_exact(cols, rhs)
        print(f"exact rank of the {r} terms on {r} chosen rows: {rank}", flush=True)
        good = (rank == r) and all(ok)
        if good:
            # recover the exact coefficients and check ALL rows exactly
            for k in range(m + 1):
                M = [[cols[j][i] for j in range(r)] + [rhs[k][i]] for i in range(r)]
                # forward elimination (square, full rank)
                row = 0
                for c in range(r):
                    p_ = next((i for i in range(row, r) if qnz(M[i][c])), None)
                    if p_ is None:
                        continue
                    M[row], M[p_] = M[p_], M[row]
                    inv = qdiv((Fraction(1), Fraction(0)), M[row][c])
                    M[row] = [qmul(x, inv) for x in M[row]]
                    for i in range(r):
                        if i != row and qnz(M[i][c]):
                            f = M[i][c]
                            M[i] = [qsub(M[i][jj], qmul(f, M[row][jj])) for jj in range(r + 1)]
                    row += 1
                cvec = [M[i][r] for i in range(r)]
                den = 1
                for a_, b_ in cvec:
                    den = den * a_.denominator // math.gcd(den, a_.denominator)
                    den = den * b_.denominator // math.gcd(den, b_.denominator)
                pr = np.array([int(a_ * den) for a_, b_ in cvec], dtype=object)
                pi = np.array([int(b_ * den) for a_, b_ in cvec], dtype=object)
                re = (pr[:, None] * Ai_r - pi[:, None] * Ai_i).sum(axis=0)
                im = (pr[:, None] * Ai_i + pi[:, None] * Ai_r).sum(axis=0)
                tgt = den * (w_np == k).astype(object)
                if not (np.array_equal(re, tgt) and np.array_equal(im, np.zeros_like(tgt))):
                    good = False
                    print(f"  D^{m}_{k}: EXACT IDENTITY FAILS ON THE FULL SPACE", flush=True)
            print(f"exact Z[i] identity for every D^{m}_k on all {1 << m} coordinates: {good}",
                  flush=True)
    print(f"VERDICT (exact): S({m}) <= {r} certified: "
          f"{len(bad) == 0 and good}", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()

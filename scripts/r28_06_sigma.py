#!/usr/bin/env python3
"""Referee routine (round 28 route 06): exact Sigma(V) and lattice data of a stabilizer span
on n qubits, independent of scripts/r26_04_amax.py and scripts/r28_02_exact_support.py.

Pieces are exponent arrays (length 2^n, values in {0,1,2,3} on the flat, -1 outside).
Method: every ray of V has support a flat A inside U = union of the supports; for every such
flat, V_A = {v in V : v = 0 off A} is detected mod p (rank mod p <= rank over Q(i), so no
V_A != 0 is missed), then all vectors of V_A with all entries in mu_4 on A are enumerated by
pivot patterns (mod p, vectorised) and verified exactly over Q(i); the Clifford test is exact.
"""
import sys, os, itertools
from fractions import Fraction
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r28_06_lattice import lattice_data

P = 1 << 24
while True:
    P += 1
    if P % 4 == 1 and all(P % q for q in range(2, int(P ** 0.5) + 1)):
        break
OMEGA = next(w for w in (pow(g, (P - 1) // 4, P) for g in range(2, 50)) if (w * w + 1) % P == 0)
UNITS_P = [1, OMEGA, P - 1, (P - OMEGA) % P]
UNITS_C = [1, 1j, -1, -1j]


def to_complex(e):
    v = np.zeros(len(e), dtype=np.complex128)
    for x, k in enumerate(e):
        if k >= 0:
            v[x] = UNITS_C[int(k)]
    return v


def to_modp(e):
    v = np.zeros(len(e), dtype=np.int64)
    for x, k in enumerate(e):
        if k >= 0:
            v[x] = UNITS_P[int(k)]
    return v


def cx_to_modp(v):
    return np.array([(int(round(z.real)) + int(round(z.imag)) * OMEGA) % P for z in v], dtype=np.int64)


# ---------- flats ----------
def is_flat(pts):
    pts = sorted(pts)
    if len(pts) & (len(pts) - 1):
        return False
    x0 = pts[0]
    lin = {x ^ x0 for x in pts}
    return all((a ^ b) in lin for a in lin for b in lin)


def flat_basis(pts):
    pts = sorted(pts)
    x0 = pts[0]
    basis, span = [], {0}
    for x in pts:
        d = x ^ x0
        if d not in span:
            basis.append(d)
            span = span | {w ^ d for w in span}
    return x0, basis


def clifford_exponent(pts, exps):
    """pts: flat; exps: dict point -> Z_4 exponent. True iff exps(x0 + y.b) = l.y + 2 q(y) mod 4."""
    x0, basis = flat_basis(pts)
    k = len(basis)
    e0 = exps[x0]
    e = {x: (exps[x] - e0) % 4 for x in pts}
    l = [e[x0 ^ b] for b in basis]
    q = {}
    for i in range(k):
        for j in range(i + 1, k):
            d = (e[x0 ^ basis[i] ^ basis[j]] - l[i] - l[j]) % 4
            if d % 2:
                return False
            q[(i, j)] = d // 2
    for y in range(1 << k):
        x = x0
        val = 0
        for j in range(k):
            if (y >> j) & 1:
                x ^= basis[j]
                val += l[j]
        for (i, j), qq in q.items():
            if (y >> i) & 1 and (y >> j) & 1:
                val += 2 * qq
        if val % 4 != e[x]:
            return False
    return True


def is_stabilizer_state(e):
    pts = [x for x in range(len(e)) if e[x] >= 0]
    return bool(pts) and is_flat(pts) and clifford_exponent(pts, {x: int(e[x]) for x in pts})


def subspaces(n):
    """all linear subspaces of F_2^n as lists of RREF basis vectors (ints)."""
    out = [[]]
    for k in range(1, n + 1):
        for pivots in itertools.combinations(range(n), k):
            free_pos = []
            for r, pv in enumerate(pivots):
                # free positions in row r: columns < pv that are not pivots
                free_pos.append([c for c in range(pv) if c not in pivots])
            nfree = sum(len(f) for f in free_pos)
            for bits in range(1 << nfree):
                rows = []
                b = bits
                for r, pv in enumerate(pivots):
                    v = 1 << pv
                    for c in free_pos[r]:
                        if b & 1:
                            v |= 1 << c
                        b >>= 1
                    rows.append(v)
                out.append(rows)
    return out


def flats_inside(n, U):
    """all affine flats of F_2^n contained in the point set U (as frozensets)."""
    Uset = set(U)
    out = []
    for basis in subspaces(n):
        lin = [0]
        for b in basis:
            lin = lin + [w ^ b for w in lin]
        seen = set()
        for c in Uset:
            if c in seen:
                continue
            coset = [c ^ w for w in lin]
            seen.update(coset)
            if all(x in Uset for x in coset):
                out.append(frozenset(coset))
    return out


# ---------- modular linear algebra ----------
def rref_modp(A):
    """A: numpy int64 (rows x cols) mod P. Returns (R, pivots) with R reduced."""
    A = A.copy() % P
    rows, cols = A.shape
    piv = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        if i != r:
            A[[r, i]] = A[[i, r]]
        inv = pow(int(A[r, c]), P - 2, P)
        A[r] = (A[r] * inv) % P
        others = np.nonzero(A[:, c])[0]
        for i in others:
            if i != r:
                A[i] = (A[i] - A[i, c] * A[r]) % P
        piv.append(c)
        r += 1
    return A[:r], piv


def nullspace_modp(A):
    """basis of {c : A c = 0} mod P, as rows."""
    R, piv = rref_modp(A)
    cols = A.shape[1]
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for f in free:
        v = np.zeros(cols, dtype=np.int64)
        v[f] = 1
        for r, pc in enumerate(piv):
            v[pc] = (-R[r, f]) % P
        basis.append(v)
    return np.array(basis, dtype=np.int64).reshape(len(basis), cols)


# ---------- exact Q(i) linear algebra via the real embedding ----------
def embed_rows(vecs):
    rows = []
    for v in vecs:
        for w in (v, 1j * v):
            rows.append([Fraction(int(round(z.real))) for z in w] + [Fraction(int(round(z.imag))) for z in w])
    return rows


def rank_Q(rows):
    rows = [list(r) for r in rows]
    rank = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = None
        for r in range(rank, len(rows)):
            if rows[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pv = rows[rank][c]
        rows[rank] = [x / pv for x in rows[rank]]
        for r in range(len(rows)):
            if r != rank and rows[r][c] != 0:
                f = rows[r][c]
                rows[r] = [x - f * y for x, y in zip(rows[r], rows[rank])]
        rank += 1
    return rank


def in_span_exact(w, vecs):
    base = rank_Q(embed_rows(vecs))
    return rank_Q(embed_rows(list(vecs) + [w])) == base


# ---------- Sigma(V) ----------
def sigma_of(pieces, verbose=False, chunk=1 << 18):
    E = [np.asarray(e, dtype=np.int64) for e in pieces]
    N = len(E[0])
    n = N.bit_length() - 1
    M = len(E)
    for e in E:
        assert is_stabilizer_state(e), "a piece is not a stabilizer state"
    C = [to_complex(e) for e in E]
    G = np.array([to_modp(e) for e in E])  # M x N mod P
    mult = int(np.sum([e >= 0 for e in E], axis=0).max())
    U = sorted({x for e in E for x in range(N) if e[x] >= 0})
    Uarr = np.array(U)
    assert rank_Q(embed_rows(C)) == 2 * M, "pieces dependent"  # real embedding doubles the rank
    flats = flats_inside(n, U)
    if verbose:
        print(f"n={n} M={M} multiplicity={mult} |U|={len(U)} flats inside U: {len(flats)}", flush=True)
    rays = {}  # canonical exponent tuple -> complex vector
    for A in flats:
        Apts = sorted(A)
        off = np.array([x for x in U if x not in A], dtype=np.int64)
        if len(off):
            NS = nullspace_modp(G[:, off].T)  # coefficient vectors c (rows) with c.G vanishing off A
        else:
            NS = np.eye(M, dtype=np.int64)
        d = NS.shape[0]
        if d == 0:
            continue
        B = (NS @ G[:, Apts]) % P  # d x |A| : the vectors of V_A restricted to A (mod P)
        R, piv = rref_modp(B)
        if len(piv) < d:
            B = R
            d = len(piv)
            if d == 0:
                continue
        # pivot columns of B: solve for patterns phi on them
        Bp = B[:, piv]
        # inverse of Bp mod P via rref of [Bp | I]
        aug = np.concatenate([Bp, np.eye(d, dtype=np.int64)], axis=1)
        Raug, pv2 = rref_modp(aug)
        assert pv2 == list(range(d))
        Binv = Raug[:, d:]
        total = 4 ** (d - 1)
        for start in range(0, total, chunk):
            idx = np.arange(start, min(total, start + chunk), dtype=np.int64)
            digits = np.zeros((len(idx), d), dtype=np.int64)
            t = idx.copy()
            for j in range(1, d):
                digits[:, j] = t % 4
                t //= 4
            phi = np.array(UNITS_P, dtype=np.int64)[digits]  # patterns, first entry 1
            coef = (phi @ Binv) % P
            vec = (coef @ B) % P
            ok = np.ones(len(idx), dtype=bool)
            isunit = np.isin(vec, UNITS_P)
            ok &= isunit.all(axis=1)
            for h in np.nonzero(ok)[0]:
                # exact verification: exponents from the mod-P units
                lut = {u: k for k, u in enumerate(UNITS_P)}
                exps = {x: lut[int(vec[h, i])] for i, x in enumerate(Apts)}
                if not clifford_exponent(Apts, exps):
                    continue
                e = np.full(N, -1, dtype=np.int64)
                for x, k in exps.items():
                    e[x] = k
                v = to_complex(e)
                if not in_span_exact(v, C):
                    continue
                rays[tuple(e.tolist())] = v
    sig = [rays[k] for k in sorted(rays)]
    return dict(n=n, M=M, mult=mult, sigma_exps=sorted(rays), sigma=sig)


def analyse(pieces, coeffs=None, verbose=True):
    res = sigma_of(pieces, verbose=verbose)
    sig = res["sigma"]
    assert rank_Q(embed_rows(sig)) == 2 * res["M"], "rays do not span V"
    targets = []
    if coeffs is not None:
        t = sum(c * to_complex(np.asarray(e)) for c, e in zip(coeffs, pieces))
        assert np.allclose(t, np.round(t.real)) and np.allclose(t.imag, 0), "target not integral"
        targets = [t]
    ld = lattice_data(sig, targets)
    res.update(ld)
    if verbose:
        print(f"|Sigma(V)| = {len(sig)}; Z_2-invariants {ld['z2_invariants']} length {ld['length']} "
              f"a_max = {ld['a_max']}" + (f"; e_min(V,t) = {ld['e_min'][0]}" if targets else ""), flush=True)
    return res


if __name__ == "__main__":
    # self-tests: 4-qubit spans of u' x u' (a_max 2), the Pauli pair, the sieve pair on 4 qubits
    x = np.arange(16)
    b = [(x >> j) & 1 for j in range(4)]
    one = np.zeros(16, dtype=np.int64)
    g2 = 2 * ((b[0] * b[1] + b[2] * b[3]) % 2)
    d15 = np.full(16, -1, dtype=np.int64); d15[15] = 0
    analyse([one, g2, d15], [0.5, 0.5, -1])
    w = b[0] + b[1] + b[2] + b[3]
    odd = np.where(w % 2 == 1, 0, -1)
    e2 = np.where(w % 2 == 1, 2 * ((w * (w - 1) // 2) % 2), -1)
    analyse([odd, e2], [0.5, 0.5])
    # sieve tower square on 8 qubits (S0421: 4 rays, exps (2,2,4), a_max 4)
    X = np.arange(256)
    w1 = sum((X >> j) & 1 for j in range(4)); w2 = sum((X >> j) & 1 for j in range(4, 8))
    odd2 = (w1 % 2 == 1) & (w2 % 2 == 1)
    q1 = (w1 * (w1 - 1) // 2) % 2; q2 = (w2 * (w2 - 1) // 2) % 2
    pieces = [np.where(odd2, 2 * ((a * q1 + c * q2) % 2), -1) for a in (0, 1) for c in (0, 1)]
    analyse(pieces, [0.25] * 4)

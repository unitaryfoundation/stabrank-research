#!/usr/bin/env python3
"""Referee recomputation (round 28 route 06) for S0583 / S0580.

Independent of scripts/r26_01_stab.py: own enumeration of the 4-qubit stabilizer
rays, own rank-2 exclusion, own enumeration of all 3-dimensional stabilizer-spanned
spaces containing a = u' x u' (every s_1 covering x = 0000, images modulo
span(a, s_1) over F_p as a filter, exact verification over Q(i)), own lift test.

Usage:  python3 r28_06_spans.py [--limit K] [--procs P]
"""
import sys, itertools, random
from fractions import Fraction
import numpy as np

N_Q = 4
DIM = 1 << N_Q
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


P = 1 << 20
while not (is_prime(P) and P % 4 == 1):
    P += 1
OMEGA = None  # a square root of -1 mod P
for g in range(2, 100):
    w = pow(g, (P - 1) // 4, P)
    if (w * w + 1) % P == 0:
        OMEGA = w
        break
assert OMEGA is not None
INV = None  # inverse table mod P (filled lazily)


def inv_table():
    global INV
    if INV is None:
        INV = np.zeros(P, dtype=np.int64)
        INV[1:] = np.array([pow(k, P - 2, P) for k in range(1, P)], dtype=np.int64)
    return INV


# ---------- rays ----------
def flats():
    """All affine flats of F_2^4 as sorted tuples of points."""
    pts = range(DIM)
    out = []
    for size in (1, 2, 4, 8, 16):
        for S in itertools.combinations(pts, size):
            x0 = S[0]
            lin = {x ^ x0 for x in S}
            ok = all((x ^ y) in lin for x in lin for y in lin)
            if ok:
                out.append(S)
    return out


def rays():
    """Exponent arrays e in {0,1,2,3} on the flat, -1 outside; e(x0) = 0."""
    out = set()
    for S in flats():
        x0 = S[0]
        lin = sorted({x ^ x0 for x in S})
        # greedy basis of the linear part
        basis = []
        span = {0}
        for v in lin:
            if v not in span:
                basis.append(v)
                span = span | {w ^ v for w in span}
        k = len(basis)
        assert len(span) == len(S)
        # coordinates y(x) for x in S
        coords = {}
        for ys in itertools.product((0, 1), repeat=k):
            x = x0
            for yj, bj in zip(ys, basis):
                if yj:
                    x ^= bj
            coords[x] = ys
        assert len(coords) == len(S)
        pairs = list(itertools.combinations(range(k), 2))
        for l in itertools.product(range(4), repeat=k):
            for q in itertools.product((0, 1), repeat=len(pairs)):
                e = [-1] * DIM
                for x, ys in coords.items():
                    val = sum(lj * yj for lj, yj in zip(l, ys))
                    val += 2 * sum(qq * ys[j] * ys[kk] for qq, (j, kk) in zip(q, pairs))
                    e[x] = val % 4
                out.add(tuple(e))
    return np.array(sorted(out), dtype=np.int8)


def to_complex(E):
    C = np.zeros(E.shape, dtype=np.complex128)
    m = E >= 0
    pw = np.array([1, 1j, -1, -1j], dtype=np.complex128)
    C[m] = pw[E[m].astype(np.int64)]
    return C


def to_modp(E):
    M = np.zeros(E.shape, dtype=np.int64)
    m = E >= 0
    pw = np.array([1, OMEGA, P - 1, (P - OMEGA) % P], dtype=np.int64)
    M[m] = pw[E[m].astype(np.int64)]
    return M


# ---------- exact linear algebra over Q(i) via the real embedding ----------
def real_embed(v):
    """complex vector (integer entries) -> list of 2*DIM Fractions, and i*v."""
    r = [Fraction(int(round(z.real))) for z in v] + [Fraction(int(round(z.imag))) for z in v]
    iv = 1j * v
    ri = [Fraction(int(round(z.real))) for z in iv] + [Fraction(int(round(z.imag))) for z in iv]
    return r, ri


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


def rank_Qi(vecs):
    rows = []
    for v in vecs:
        r, ri = real_embed(v)
        rows += [r, ri]
    return rank_Q(rows) // 2


def in_span_Qi(w, vecs):
    return rank_Qi(list(vecs) + [w]) == rank_Qi(vecs)


# ---------- mod-p quotient images ----------
def nullspace_modp(W):
    """Rows of W (r x DIM) mod P; return basis (DIM-rank) x DIM of {f : W f = 0}."""
    W = [list(map(int, row)) for row in W]
    n = len(W[0])
    pivcols = []
    rank = 0
    for c in range(n):
        piv = None
        for r in range(rank, len(W)):
            if W[r][c] % P:
                piv = r
                break
        if piv is None:
            continue
        W[rank], W[piv] = W[piv], W[rank]
        inv = pow(W[rank][c], P - 2, P)
        W[rank] = [(x * inv) % P for x in W[rank]]
        for r in range(len(W)):
            if r != rank and W[r][c] % P:
                f = W[r][c]
                W[r] = [(x - f * y) % P for x, y in zip(W[r], W[rank])]
        pivcols.append(c)
        rank += 1
    free = [c for c in range(n) if c not in pivcols]
    basis = []
    for fc in free:
        f = [0] * n
        f[fc] = 1
        for r, pc in enumerate(pivcols):
            f[pc] = (-W[r][fc]) % P
        basis.append(f)
    return np.array(basis, dtype=np.int64), rank


def rank_modp(rows):
    """Rank mod P of small integer matrices (rows of length DIM)."""
    W = [[int(x) % P for x in row] for row in rows]
    rank = 0
    for c in range(DIM):
        piv = None
        for r in range(rank, len(W)):
            if W[r][c]:
                piv = r
                break
        if piv is None:
            continue
        W[rank], W[piv] = W[piv], W[rank]
        inv = pow(W[rank][c], P - 2, P)
        W[rank] = [(x * inv) % P for x in W[rank]]
        for r in range(len(W)):
            if r != rank and W[r][c]:
                f = W[r][c]
                W[r] = [(x - f * y) % P for x, y in zip(W[r], W[rank])]
        rank += 1
    return rank


def canon_keys(Mp, Nmat, funcs):
    """Projective canonical keys of the images Nmat @ v mod P; key 0 for zero image."""
    img = (Mp @ Nmat.T) % P  # (N, d)
    nz = img != 0
    anynz = nz.any(axis=1)
    first = np.argmax(nz, axis=1)
    lead = img[np.arange(len(img)), first]
    invl = inv_table()[lead]
    canon = (img * invl[:, None]) % P
    keys = np.zeros(len(img), dtype=np.int64)
    for f in funcs:
        keys = (keys * P + ((canon @ f) % P))
    keys[~anynz] = -1
    return keys, anynz


# ---------- main steps ----------
def target_a():
    a = np.zeros(DIM, dtype=np.complex128)
    for x in range(DIM):
        x0, x1, x2, x3 = (x >> 0) & 1, (x >> 1) & 1, (x >> 2) & 1, (x >> 3) & 1
        if x0 * x1 == 0 and x2 * x3 == 0:
            a[x] = 1
    return a


def target_b():
    b = np.zeros(DIM, dtype=np.complex128)
    for x in (0, 1, 2):
        b[x] = 1
    return b


def vec_modp(v):
    out = np.zeros(DIM, dtype=np.int64)
    for x, z in enumerate(v):
        re, im = int(round(z.real)), int(round(z.imag))
        out[x] = (re + im * OMEGA) % P
    return out


def rank2_exclusion(E, C, Mp, a):
    rng = np.random.default_rng(1)
    W = np.array([vec_modp(a)])
    Nmat, r = nullspace_modp(W)
    assert r == 1 and Nmat.shape[0] == DIM - 1
    funcs = [rng.integers(0, P, size=Nmat.shape[0], dtype=np.int64) for _ in range(3)]
    keys, anynz = canon_keys(Mp, Nmat, funcs)
    assert anynz.all(), "a ray proportional to a?"
    uniq, cnt = np.unique(keys, return_counts=True)
    coll = uniq[cnt >= 2]
    bad = 0
    for key in coll:
        idx = np.where(keys == key)[0]
        for i, j in itertools.combinations(idx, 2):
            if in_span_Qi(a, [C[i], C[j]]):
                bad += 1
                print("RANK-2 DECOMPOSITION FOUND", i, j)
    print(f"rank-2 exclusion: {len(coll)} collision classes mod P, exact 2-spans containing a: {bad}")
    return bad == 0


def spans_for_s1(args):
    i1, = args
    a = TARGET
    W = np.array([vec_modp(a), MP[i1]])
    Nmat, r = nullspace_modp(W)
    if r != 2:
        return []
    funcs = FUNCS
    keys, anynz = canon_keys(MP, Nmat, funcs)
    # rays with zero image: must be exactly s1 (chi(a) = 3 forbids a second ray in span(a, s1))
    zero = np.where(~anynz)[0]
    assert list(zero) == [i1], (i1, zero)
    uniq, cnt = np.unique(keys, return_counts=True)
    found = []
    for key in uniq[cnt >= 2]:
        idx = [int(j) for j in np.where(keys == key)[0]]
        # cheap filter: the rays s1 and the group must have rank 3 mod P (3x3 minors of
        # unit-entry vectors have norm <= 36 < P, so rank mod P = rank over Q(i) for triples)
        if rank_modp([MP[i1]] + [MP[j] for j in idx]) < 3:
            continue
        # exact: V = span(a, s1, s_idx[0]); all of idx must lie in V, rank(rays in V) must be 3
        V = [a, CC[i1], CC[idx[0]]]
        if rank_Qi(V) != 3:
            continue
        inV = [j for j in idx if in_span_Qi(CC[j], V)]
        # full Sigma(V) exactly: rays with zero image modulo V (mod P filter, then exact)
        WV = np.array([vec_modp(a), MP[i1], MP[idx[0]]])
        NV, rV = nullspace_modp(WV)
        assert rV == 3
        imgV = (MP @ NV.T) % P
        cand = np.where(~(imgV != 0).any(axis=1))[0]
        sigma = sorted(int(j) for j in cand if in_span_Qi(CC[j], V))
        if rank_Qi([CC[j] for j in sigma]) == 3:
            found.append(tuple(sigma))
    return found


MP = None
CC = None
FUNCS = None
TARGET = None


def init_globals(Mp, C, funcs, target=None):
    global MP, CC, FUNCS, TARGET
    MP, CC, FUNCS = Mp, C, funcs
    TARGET = target_a() if target is None else target


def lift_test(C, sigma, a, b, label):
    """All 65^3 twisted triples sum_j c_j mu_j P_j u_j against b (exact)."""
    U = [C[j] for j in sigma]
    # exact coefficients c_j with a = sum c_j U_j (solve over C; entries small => exact)
    A = np.array(U).T
    c, res, rk, sv = np.linalg.lstsq(A, a, rcond=None)
    c = np.round(c * 2) / 2
    assert np.allclose(A @ c, a), "coefficients not in (1/2)Z[i]"
    print(f"  {label}: coefficients {c}")
    twists = []
    for u in U:
        T = set()
        for alpha in range(DIM):
            for z in range(DIM):
                pu = np.zeros(DIM, dtype=np.complex128)
                for x in range(DIM):
                    s = -1 if bin(z & x).count("1") % 2 else 1
                    pu[x] = s * u[x ^ alpha]
                for mu in (1, 1j, -1, -1j):
                    T.add(tuple(np.round(mu * pu).astype(np.complex128)))
        twists.append([np.array(t) for t in T])
    print(f"  twist set sizes {[len(T) for T in twists]} (+ zero each)")
    T0 = [T + [np.zeros(DIM, dtype=np.complex128)] for T in twists]

    def ckey(v):
        return tuple(int(round(z.real)) for z in v) + tuple(int(round(z.imag)) for z in v)

    key3 = {}
    for t3 in T0[2]:
        key3[ckey(2 * c[2] * t3)] = key3.get(ckey(2 * c[2] * t3), 0) + 1

    def count_lifts(target):
        n = 0
        for t1 in T0[0]:
            for t2 in T0[1]:
                rem = 2 * target - 2 * c[0] * t1 - 2 * c[1] * t2
                n += key3.get(ckey(rem), 0)
        return n

    # positive controls
    rng = random.Random(7)
    ctrl_ok = count_lifts(a) >= 1
    for _ in range(5):
        tgt = sum(c[j] * rng.choice(T0[j]) for j in range(3))
        ctrl_ok &= count_lifts(tgt) >= 1
    nb = count_lifts(b)
    print(f"  positive controls pass: {ctrl_ok}; lifts to b = u' x delta_00: {nb}")
    return nb


def main():
    limit = None
    procs = 1
    args = sys.argv[1:]
    if "--limit" in args:
        limit = int(args[args.index("--limit") + 1])
    if "--procs" in args:
        procs = int(args[args.index("--procs") + 1])
    E = rays()
    print(f"flats: {len(flats())} (expect 307); rays: {len(E)} (expect 36720)")
    C = to_complex(E)
    Mp = to_modp(E)
    a = target_a()
    b = target_b()
    ok2 = rank2_exclusion(E, C, Mp, a)
    print(f"chi(a) >= 3: {ok2}")
    cover0 = [int(i) for i in np.where(E[:, 0] >= 0)[0]]
    print(f"rays covering 0000: {len(cover0)}")
    if limit is not None:
        cover0 = cover0[:limit]
    rng = np.random.default_rng(2)
    funcs = [rng.integers(0, P, size=DIM - 2, dtype=np.int64) for _ in range(3)]
    init_globals(Mp, C, funcs)
    found = set()
    if procs > 1:
        import multiprocessing as mp
        with mp.Pool(procs, initializer=init_globals, initargs=(Mp, C, funcs)) as pool:
            for res in pool.imap_unordered(spans_for_s1, [(i,) for i in cover0], chunksize=64):
                found.update(res)
    else:
        for n, i1 in enumerate(cover0):
            found.update(spans_for_s1((i1,)))
            if n % 20 == 0:
                import time
                print(f"  s1 {n}/{len(cover0)}: spans so far {len(found)}  t={time.time():.0f}", flush=True)
    found = sorted(found)
    print(f"3-dimensional stabilizer-spanned spaces containing a: {len(found)}")
    for sig in found:
        print("  Sigma(V) =", sig)
        for j in sig:
            print("     ", "".join(".0123"[e + 1] for e in E[j]))
    for k, sig in enumerate(found):
        lift_test(C, sig, a, b, f"span {k + 1}")


if __name__ == "__main__":
    main()

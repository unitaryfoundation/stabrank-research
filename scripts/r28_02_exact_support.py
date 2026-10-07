#!/usr/bin/env python3
"""Round 28 route 02: exact Sigma(V) and a_max(V) by SUPPORT enumeration (for M beyond the reach
of the 5^M pivot-pattern routine of r26_04_amax).  A stabilizer ray u in V is atom-constant, so
its support is a flat F that is a union of atoms; V_F = {v in V : v = 0 off F} is computed exactly
over Q(i) (Fractions); if dim V_F = d >= 1 the rays with support exactly F are found by
enumerating the 4^(d-1) normalised mu_4-patterns on d pivot atoms of F.  All flats of F_2^n are
enumerated (n <= 7).  Exact elementary divisors of L_V/L_S from r26_04_amax.smith_exponents.
Self-test: python3 scripts/r28_02_exact_support.py  (compares with sigma_and_amax on random spans)
"""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import (GQ, atoms_of, val_of, is_stabilizer, smith_exponents, I4, sigma_and_amax, pick_pivot_rows, gq_inverse)


def all_flats(n):
    """yield every affine flat of F_2^n as (base point, list of basis vectors) in reduced form."""
    N = 1 << n
    # linear subspaces via reduced row echelon bases (pivot structure), then cosets
    for k in range(0, n + 1):
        for pivots in itertools.combinations(range(n), k):
            # free positions: for basis vector with pivot p, bits at non-pivot positions > p... use
            # standard RREF: vector i has 1 at pivots[i], 0 at other pivots, free at non-pivot bits < pivots[i]
            # (bits ordered with pivot = highest set bit)
            free = []
            for i, p in enumerate(pivots):
                free.append([b for b in range(p) if b not in pivots])
            nfree = sum(len(f) for f in free)
            for bitsel in range(1 << nfree):
                basis = []
                pos = 0
                for i, p in enumerate(pivots):
                    v = 1 << p
                    for b in free[i]:
                        if (bitsel >> pos) & 1:
                            v |= 1 << b
                        pos += 1
                    basis.append(v)
                # cosets: representatives with zero at all pivot bits
                nonpiv = [b for b in range(n) if b not in pivots]
                for cs in range(1 << len(nonpiv)):
                    base = 0
                    for i, b in enumerate(nonpiv):
                        if (cs >> i) & 1:
                            base |= 1 << b
                    yield base, basis


def flats_in_set(U, n):
    """every flat contained in the point set U, each exactly once: (min point p, RREF basis with
    pivots = highest bits, p zero at the pivots), by recursive extension."""
    Uset = set(U)
    out = []

    def rec(p, basis, pts, pivots, maxpiv):
        out.append((p, list(basis)))
        for pv in range(maxpiv + 1, n):
            if (p >> pv) & 1:
                continue
            if any((b >> pv) & 1 for b in basis):
                continue
            free = [b for b in range(pv) if b not in pivots]
            for sel in range(1 << len(free)):
                v = 1 << pv
                for i, b in enumerate(free):
                    if (sel >> i) & 1:
                        v |= 1 << b
                if all((x ^ v) in Uset for x in pts):
                    rec(p, basis + [v], pts + [x ^ v for x in pts], pivots + [pv], pv)

    for p in sorted(Uset):
        rec(p, [], [p], [], -1)
    return out


def flat_points(base, basis):
    pts = [base]
    for v in basis:
        pts = pts + [x ^ v for x in pts]
    return pts


def nullspace_gq(rows, M):
    """exact nullspace (list of GQ vectors) of the matrix with the given GQ rows (M columns)."""
    A = [list(r) for r in rows]
    piv_cols = []
    rank = 0
    for c in range(M):
        pr = next((r for r in range(rank, len(A)) if not A[r][c].iszero()), None)
        if pr is None:
            continue
        A[rank], A[pr] = A[pr], A[rank]
        iv = A[rank][c].inv()
        A[rank] = [e * iv for e in A[rank]]
        for r in range(len(A)):
            if r != rank and not A[r][c].iszero():
                f = A[r][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[rank])]
        piv_cols.append(c)
        rank += 1
    freec = [c for c in range(M) if c not in piv_cols]
    basis = []
    for fc in freec:
        v = [GQ(0) for _ in range(M)]
        v[fc] = GQ(1)
        for i, pc in enumerate(piv_cols):
            v[pc] = GQ(0) - A[i][fc]
        basis.append(v)
    return basis


def sigma_amax_support(states, verbose=False, restrict=False):
    M = len(states)
    n = (len(states[0]) - 1).bit_length()
    atom, siglist = atoms_of(states)
    K = len(siglist)
    atom = np.array(atom)
    N = [[val_of(sg[l]) for l in range(M)] for sg in siglist]
    if len(pick_pivot_rows(N)) < M:
        raise ValueError("states are linearly dependent")
    atom_pts = [np.nonzero(atom == a)[0] for a in range(K)]
    atom_size = np.array([len(p) for p in atom_pts])
    code = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}
    inv_code = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}
    sigma = []
    seen = set()
    nflats = 0
    if restrict:
        U = [x for x in range(1 << n) if any(s[x] >= 0 for s in states)]
        flat_iter = flats_in_set(U, n)
    else:
        flat_iter = all_flats(n)
    for base, basis in flat_iter:
        pts = flat_points(base, basis)
        if len(pts) < 1:
            continue
        inF = np.zeros(1 << n, dtype=bool)
        inF[pts] = True
        cnt = np.bincount(atom[inF], minlength=K)
        if not np.all((cnt == 0) | (cnt == atom_size)):
            continue
        nflats += 1
        Fatoms = [a for a in range(K) if cnt[a] > 0]
        Catoms = [a for a in range(K) if cnt[a] == 0]
        ns = nullspace_gq([N[a] for a in Catoms], M)
        d = len(ns)
        if d == 0:
            continue
        # values of the nullspace basis on the F-atoms: W (|Fatoms| x d)
        W = [[sum((N[a][l] * ns[j][l] for l in range(M)), GQ(0)) for j in range(d)] for a in Fatoms]
        # pick d pivot atoms where W has full rank, invert once
        piv = pick_pivot_rows(W)
        if len(piv) < d:
            continue
        Wpinv = gq_inverse([W[ia] for ia in piv])
        # T = W * Wpinv (|Fatoms| x d), cleared to integers; evaluate all 4^(d-1) patterns with numpy
        T = [[sum((W[ia][l] * Wpinv[l][j] for l in range(d)), GQ(0)) for j in range(d)] for ia in range(len(Fatoms))]
        D = 1
        for row in T:
            for e in row:
                D = D * e.re.denominator // np.gcd(D, e.re.denominator)
                D = D * e.im.denominator // np.gcd(D, e.im.denominator)
        D = int(D)
        TR = np.array([[int(e.re * D) for e in row] for row in T], dtype=np.int64)
        TI = np.array([[int(e.im * D) for e in row] for row in T], dtype=np.int64)
        assert np.abs(TR).max() * d < 2 ** 60 and np.abs(TI).max() * d < 2 ** 60
        pats = np.array([[0] + list(r) for r in itertools.product(range(4), repeat=d - 1)], dtype=np.int64)
        vr = np.array([v[0] for v in I4], dtype=np.int64)[pats].T
        vi = np.array([v[1] for v in I4], dtype=np.int64)[pats].T
        chunk = 20000
        for c0 in range(0, pats.shape[0], chunk):
            R_ = vr[:, c0:c0 + chunk]
            I_ = vi[:, c0:c0 + chunk]
            GR = TR @ R_ - TI @ I_
            GI = TR @ I_ + TI @ R_
            ok = ((GR == 0) & (np.abs(GI) == D)) | ((GI == 0) & (np.abs(GR) == D))
            good = np.nonzero(ok.all(axis=0))[0]
            for g in good:
                col = [(0, 0)] * K
                for ia, a in enumerate(Fatoms):
                    col[a] = (int(GR[ia, g]) // D, int(GI[ia, g]) // D)
                key = tuple(col)
                if key in seen:
                    continue
                support = [int(x) for a in Fatoms for x in atom_pts[a]]
                zval = {x: code[col[atom[x]]] for x in support}
                if is_stabilizer(support, zval):
                    seen.add(key)
                    sigma.append(col)
    exps = smith_exponents(sigma)
    out = dict(M=M, K=K, nsigma=len(sigma), exps=exps, amax=(max(exps) if len(exps) == M else None),
               nflats_checked=nflats)
    if len(exps) != M:
        out["error"] = "L_S has rank %d < M" % len(exps)
    basis_cols = [[(I4[sg[l]] if sg[l] >= 0 else (0, 0)) for sg in siglist] for l in range(M)]
    out["exps_B"] = smith_exponents(basis_cols)
    return out


if __name__ == "__main__":
    from r26_04_search import rand_flat, rand_phase, state_from
    rng = random.Random(3)
    bad = 0
    for trial in range(40):
        n = rng.choice((3, 4))
        M = rng.choice((2, 3, 4))
        sts = []
        for _ in range(M):
            f = rand_flat(n, rng, kmin=max(0, n - 2))
            sts.append(state_from(n, f, rand_phase(len(f[1]), rng)))
        try:
            r1 = sigma_and_amax(sts)
        except ValueError:
            continue
        r2 = sigma_amax_support(sts)
        r3 = sigma_amax_support(sts, restrict=True)
        same = (r1["nsigma"] == r2["nsigma"] == r3["nsigma"] and r1["exps"] == r2["exps"] == r3["exps"])
        if not same:
            bad += 1
            print("MISMATCH", n, M, r1["nsigma"], r1["exps"], r2["nsigma"], r2["exps"])
    print("self-test mismatches:", bad)

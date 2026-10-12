#!/usr/bin/env python3
"""Round 29 route 02: exact Sigma(V) and a_max(V) for stabilizer spans on up to ~11 qubits and
M up to ~45, using the atom structure.

Every v in V is a function of the exact signature, so a stabilizer ray u of V is atom-constant and
its support supp(u) is an affine flat that is a union of atoms, contained in the union U of the
supports of the basis.  Steps (all exact):
  1. closed flats: cl(S) = smallest flat containing S that is a union of atoms (fails if it leaves
     U).  Every atom-union flat F inside U is reached by BFS: start from cl(atom), successors
     cl(F u atom).  (Any such F: pick atoms a_1 in F, a_2 in F \\ cl(a_1), ...; the chain of closures
     stays inside F and strictly grows.)
  2. for each closed F: V_F = {v in V : v = 0 on atoms outside F}.  A rigorous zero filter mod a
     prime p = 1 mod 4 (rank mod p <= rank over Q(i), so nullity mod p = 0 implies V_F = 0), then
     the exact nullspace over Q(i) (Fractions) as in r28_02_exact_support.
  3. rays with support exactly F = vectors of V_F with a mu_4 value on every atom of F, normalised
     to 1 on the first pivot atom: depth-first search over the d pivot values (mu_4 each), with
     every non-pivot atom value checked as soon as its row is complete (exact Gaussian integers),
     and a triangle-inequality bound on incomplete rows; leaves tested by is_stabilizer.
  4. exponents of L_V/L_S(V) and of L_V/L_B by r26_04_amax.smith_exponents.
Usage (self-test against sigma_and_amax):  python3 scripts/r29_02_rays.py selftest SEED TRIALS
"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import (GQ, atoms_of, is_stabilizer, smith_exponents, I4, pick_pivot_rows,
                         gq_inverse, sigma_and_amax)
from r28_02_exact_support import nullspace_gq

P_MOD = 1000000009          # prime, = 1 mod 4
S_MOD = None                # sqrt(-1) mod P_MOD, computed below


def _sqrt_m1(p):
    for g in range(2, 200):
        s = pow(g, (p - 1) // 4, p)
        if s * s % p == p - 1:
            return s
    raise RuntimeError("no sqrt(-1)")


S_MOD = _sqrt_m1(P_MOD)


def rank_mod_p(rows, M):
    """rank over F_p of integer rows (entries already reduced mod p)."""
    A = [list(r) for r in rows]
    rank = 0
    for c in range(M):
        pr = next((r for r in range(rank, len(A)) if A[r][c] % P_MOD), None)
        if pr is None:
            continue
        A[rank], A[pr] = A[pr], A[rank]
        iv = pow(A[rank][c], P_MOD - 2, P_MOD)
        A[rank] = [e * iv % P_MOD for e in A[rank]]
        for r in range(len(A)):
            if r != rank and A[r][c] % P_MOD:
                f = A[r][c]
                A[r] = [(a - f * b) % P_MOD for a, b in zip(A[r], A[rank])]
        rank += 1
        if rank == len(A):
            break
    return rank


def xor_basis_add(lead, d):
    """insert d into the xor basis `lead` (dict leading bit -> vector); True if it grew."""
    while d:
        hb = d.bit_length() - 1
        if hb in lead:
            d ^= lead[hb]
        else:
            lead[hb] = d
            return True
    return False


class AtomFlats:
    """closed flats (affine flats that are unions of atoms, inside U) of an atom partition."""

    def __init__(self, atom, uatoms):
        self.atom = atom                      # point -> atom id
        self.uatoms = sorted(uatoms)          # atoms inside U (nonzero signature)
        self.inU = set(uatoms)
        self.pts = {a: [] for a in self.uatoms}
        for x, a in enumerate(atom):
            if a in self.inU:
                self.pts[a].append(x)
        self.Usize = sum(len(v) for v in self.pts.values())
        self.gen = {}
        for a, P in self.pts.items():
            lead = {}
            for x in P:
                xor_basis_add(lead, x ^ P[0])
            self.gen[a] = (P[0], list(lead.values()))

    def closure(self, aset):
        aset = set(aset)
        while True:
            a0 = min(aset)
            p0 = self.gen[a0][0]
            lead = {}
            for a in aset:
                q, B = self.gen[a]
                xor_basis_add(lead, q ^ p0)
                for b in B:
                    xor_basis_add(lead, b)
            k = len(lead)
            if (1 << k) > self.Usize:
                return None
            pts = [p0]
            for v in lead.values():
                pts = pts + [x ^ v for x in pts]
            found = set()
            for x in pts:
                a = self.atom[x]
                if a not in self.inU:
                    return None
                found.add(a)
            if found == aset and sum(len(self.pts[a]) for a in found) == len(pts):
                return frozenset(aset)
            if found == aset:          # cannot happen: hull points are exactly the atoms' points
                return None
            aset = found

    def all_closed(self, limit=None):
        seen = set()
        order = []
        stack = []
        for a in self.uatoms:
            F = self.closure({a})
            if F is not None and F not in seen:
                seen.add(F); order.append(F); stack.append(F)
        while stack:
            F = stack.pop()
            for b in self.uatoms:
                if b in F:
                    continue
                G = self.closure(F | {b})
                if G is not None and G not in seen:
                    seen.add(G); order.append(G); stack.append(G)
                    if limit is not None and len(seen) > limit:
                        raise RuntimeError("too many closed flats")
        return order


def _gm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def nullspace_zi(rows, M):
    """exact nullspace over Q(i) of Gaussian-integer rows (tuples (re, im)), fraction-free
    elimination; returns a list of GQ vectors (basis)."""
    import math
    A = [list(r) for r in rows if any(e[0] or e[1] for e in r)]
    piv = []           # (row index, column)
    rank = 0
    for c in range(M):
        pr = next((r for r in range(rank, len(A)) if A[r][c][0] or A[r][c][1]), None)
        if pr is None:
            continue
        A[rank], A[pr] = A[pr], A[rank]
        P = A[rank][c]
        for r in range(len(A)):
            if r == rank:
                continue
            f = A[r][c]
            if f[0] == 0 and f[1] == 0:
                continue
            new = [(_gm(P, a)[0] - _gm(f, b)[0], _gm(P, a)[1] - _gm(f, b)[1]) for a, b in zip(A[r], A[rank])]
            g = 0
            for e in new:
                g = math.gcd(g, math.gcd(abs(e[0]), abs(e[1])))
            if g > 1:
                new = [(e[0] // g, e[1] // g) for e in new]
            A[r] = new
        piv.append(c)
        rank += 1
    freec = [c for c in range(M) if c not in piv]
    basis = []
    for fc in freec:
        v = [GQ(0) for _ in range(M)]
        v[fc] = GQ(1)
        for i, pc in enumerate(piv):
            e = A[i][fc]
            if e[0] or e[1]:
                v[pc] = GQ(-e[0], -e[1]) * GQ(*A[i][pc]).inv()
        basis.append(v)
    return basis


UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def mu4_solutions(T, D, stats=None):
    """T: list of rows (Gaussian ints, length d) with T[piv_j] = D e_j for some rows; find every
    z in mu_4^d with z_0 = 1 (pivot 0 is the normalisation) such that every row value
    sum_j T[a][j] z_j lies in D*mu_4.  Exact DFS; returns list of value-vectors (row values / D)."""
    nrow = len(T)
    d = len(T[0])
    supp = [[j for j in range(d) if T[a][j][0] or T[a][j][1]] for a in range(nrow)]
    if any(not s for s in supp):
        return []          # some atom of F is zero on all of V_F: no ray has support exactly F
    # greedy pivot order: maximise the number of rows completed, then rows touched
    order, chosen = [0], {0}
    while len(order) < d:
        best, bkey = None, None
        for j in range(d):
            if j in chosen:
                continue
            comp = sum(1 for s in supp if j in s and all(t in chosen or t == j for t in s))
            touch = sum(1 for s in supp if j in s)
            key = (comp, touch)
            if bkey is None or key > bkey:
                best, bkey = j, key
        order.append(best); chosen.add(best)
    pos = {j: i for i, j in enumerate(order)}
    last = [max(pos[j] for j in s) for s in supp]
    check_at = [[a for a in range(nrow) if last[a] == i] for i in range(d)]
    touch_at = [[(a, T[a][order[i]]) for a in range(nrow) if T[a][order[i]][0] or T[a][order[i]][1]]
                for i in range(d)]
    # remaining L1 mass of each row after depth i (for the triangle bound)
    rem = [[sum(abs(T[a][order[k]][0]) + abs(T[a][order[k]][1]) for k in range(i + 1, d))
            for a in range(nrow)] for i in range(d)]
    part = [(0, 0)] * nrow
    sols = []
    DD = D * D
    nodes = [0]

    def rec(i):
        nodes[0] += 1
        choices = [(1, 0)] if i == 0 else UNITS
        for z in choices:
            saved = []
            ok = True
            for a, t in touch_at[i]:
                saved.append((a, part[a]))
                tz = (t[0] * z[0] - t[1] * z[1], t[0] * z[1] + t[1] * z[0])
                part[a] = (part[a][0] + tz[0], part[a][1] + tz[1])
            for a in check_at[i]:
                p = part[a]
                if p[0] * p[0] + p[1] * p[1] != DD or (p[0] and p[1]):
                    ok = False
                    break
            if ok:
                for a, _ in touch_at[i]:
                    if last[a] > i:
                        p = part[a]
                        nr = p[0] * p[0] + p[1] * p[1]
                        R = rem[i][a]
                        if nr > (D + R) * (D + R) or (R < D and nr < (D - R) * (D - R)):
                            ok = False
                            break
            if ok:
                if i == d - 1:
                    sols.append([(p[0] // D, p[1] // D) for p in part])
                else:
                    rec(i + 1)
            for a, p in reversed(saved):
                part[a] = p

    rec(0)
    if stats is not None:
        stats["nodes"] = stats.get("nodes", 0) + nodes[0]
    return sols


def sigma_amax_rays(states, return_sigma=False, flat_limit=None, rejected=None):
    """exact Sigma(V), exps of L_V/L_S(V) and of L_V/L_B for the span of the given states."""
    import math
    M = len(states)
    atom, siglist = atoms_of(states)
    K = len(siglist)
    NZ = [[(I4[sg[l]] if sg[l] >= 0 else (0, 0)) for l in range(M)] for sg in siglist]
    NG = [[GQ(*e) for e in row] for row in NZ]
    if len(pick_pivot_rows(NG)) < M:
        raise ValueError("states are linearly dependent")
    pw = [1, S_MOD, P_MOD - 1, P_MOD - S_MOD]
    NP = [[(pw[sg[l]] if sg[l] >= 0 else 0) for l in range(M)] for sg in siglist]
    uatoms = [a for a in range(K) if any(e >= 0 for e in siglist[a])]
    AF = AtomFlats(atom, uatoms)
    closed = AF.all_closed(limit=flat_limit)
    code = {(1, 0): 0, (0, 1): 1, (-1, 0): 2, (0, -1): 3}
    stats = dict(closed=len(closed), nonzero=0, maxd=0, nodes=0)
    sigma = []
    for F in closed:
        out = [a for a in uatoms if a not in F]
        if out and rank_mod_p([NP[a] for a in out], M) == M:
            continue
        ns = nullspace_zi([NZ[a] for a in out], M) if out else \
            [[GQ(1 if i == j else 0) for i in range(M)] for j in range(M)]
        d = len(ns)
        if d == 0:
            continue
        stats["nonzero"] += 1
        stats["maxd"] = max(stats["maxd"], d)
        Fatoms = sorted(F)
        W = [[sum((NG[a][l] * ns[j][l] for l in range(M) if NZ[a][l] != (0, 0)), GQ(0))
              for j in range(d)] for a in Fatoms]
        piv = pick_pivot_rows(W)
        if len(piv) < d:
            raise RuntimeError("V_F restriction not injective")   # cannot happen
        Wpinv = gq_inverse([W[ia] for ia in piv])
        T = [[sum((W[ia][l] * Wpinv[l][j] for l in range(d)), GQ(0)) for j in range(d)]
             for ia in range(len(Fatoms))]
        D = 1
        for row in T:
            for e in row:
                for q in (e.re.denominator, e.im.denominator):
                    D = D * q // math.gcd(D, q)
        TZ = [[(int(e.re * D), int(e.im * D)) for e in row] for row in T]
        for vals in mu4_solutions(TZ, D, stats):
            col = [(0, 0)] * K
            for ia, a in enumerate(Fatoms):
                col[a] = vals[ia]
            support = [x for a in Fatoms for x in AF.pts[a]]
            zval = {x: code[col[atom[x]]] for x in support}
            if is_stabilizer(support, zval):
                sigma.append(col)
            elif rejected is not None:
                rejected.append((support, zval))
    exps = smith_exponents(sigma)
    res = dict(M=M, K=K, nsigma=len(sigma), exps=exps,
               amax=(max(exps) if len(exps) == M else None), stats=stats)
    if len(exps) != M:
        res["error"] = "L_S has rank %d < M" % len(exps)
    res["exps_B"] = smith_exponents([[NZ[a][l] for a in range(K)] for l in range(M)])
    if return_sigma:
        res["sigma"], res["atom"] = sigma, atom
    return res


def selftest(seed, trials, nset=(4, 5), Mset=(2, 3, 4, 5, 6, 7), kmin_off=2):
    """compare with r26_04_amax.sigma_and_amax (the 5^M pivot routine) on random spans."""
    import time
    from r26_04_search import rand_flat, rand_phase, state_from
    rng = random.Random(seed)
    bad = tested = 0
    hist = {}
    t0 = time.time()
    for trial in range(trials):
        n = rng.choice(nset)
        M = rng.choice(Mset)
        sts = []
        for _ in range(M):
            f = rand_flat(n, rng, kmin=max(0, n - kmin_off))
            sts.append(state_from(n, f, rand_phase(len(f[1]), rng)))
        try:
            r1 = sigma_and_amax(sts)
        except ValueError:
            continue
        r2 = sigma_amax_rays(sts)
        tested += 1
        same = (r1["nsigma"] == r2["nsigma"] and r1["exps"] == r2["exps"]
                and r1["exps_B"] == r2["exps_B"])
        if not same:
            bad += 1
            print("MISMATCH trial %d n=%d M=%d: pivot %d %s  rays %d %s" %
                  (trial, n, M, r1["nsigma"], r1["exps"], r2["nsigma"], r2["exps"]), flush=True)
        else:
            key = (r1["amax"], min(r1["nsigma"] - M, 9))
            hist[key] = hist.get(key, 0) + 1
    print("selftest seed %d: tested %d, mismatches %d, %.1f s" % (seed, tested, bad, time.time() - t0))
    print("  agreeing cases by (a_max, min(|Sigma|-M, 9)):", dict(sorted(hist.items(), key=str)))


if __name__ == "__main__":
    if sys.argv[1] == "selftest":
        nset = tuple(int(x) for x in sys.argv[4].split(",")) if len(sys.argv) > 4 else (4, 5)
        Mset = tuple(int(x) for x in sys.argv[5].split(",")) if len(sys.argv) > 5 else (2, 3, 4, 5, 6, 7)
        kof = int(sys.argv[6]) if len(sys.argv) > 6 else 2
        selftest(int(sys.argv[2]), int(sys.argv[3]), nset, Mset, kof)

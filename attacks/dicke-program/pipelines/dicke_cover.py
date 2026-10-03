"""Base-slice machinery for Dicke targets, on top of verify_challenge/slice_cover.py.

The H^6 code (CoverEnumerator, SliceMatcher) is written for a product
target psi^m whose slices are all multiples of one state psi^{n2}. A Dicke
state D(n, k) sliced along its first n1 qubits has at the point x the slice
sqrt(C(n2, k - |x|) / C(n, k)) D(n2, k - |x|), a different Dicke state at
every Hamming weight, zero when k - |x| is out of range. Dropping the
global normalisation, every slice is the 0/1 indicator of one weight on n2
qubits, so every slice target is an integer vector and reduces exactly to
any F_p. The only field element the machinery needs is i (the dictionary
entries are 0, +-1, +-i), so any prime p = 1 mod 4 works; the two primes of
slice_cover (65521 and 2013265921, both 1 mod 16) are kept, so that the
Field class and the compiled kernels are reused unchanged.

Geometry: D(n, k), n1 sliced qubits at the front (qubit 0 is the most
significant bit, as in the rest of the repository), base point x0, the
(2^n1, 2^n2) table of slice targets.

Symmetry: a unitary g on the n2 remaining qubits is admissible when it maps
every nonzero slice target T_x to lambda_x T_x with lambda_x a fourth root
of unity and the phase pattern x -> lambda_x is a diagonal Clifford on the
sliced qubits up to a global phase, i.e. lambda_x = gamma i^{l.x}
(-1)^{q(x)} for some l in Z_4^{n1} and a quadratic form q without diagonal
(checked by brute force). Then C_S (x) g with C_S = diag(lambda_x)^{-1} is
a Clifford symmetry of D(n, k) that preserves slices, so one base cover per
orbit of the admissible group suffices. Complex conjugation is admissible
for every Dicke target (all amplitudes real).
"""

from __future__ import annotations

import itertools
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
sys.path.insert(0, HERE)

import dicke_lib as dl  # noqa: E402
import slice_cover as _sc  # noqa: E402
from slice_cover import (CoverEnumerator, SliceMatcher, Field, patterns, _reduce, P1, P2,  # noqa: E402
                         exact_codes, _rank_mod, FOURTH, _annihilator_mod, slice_system)
from slice_lift import stabilizer_orbit_labels  # noqa: E402
from rank_exclusion import rank2_search  # noqa: E402
from to_witness import term_from_vector, NotStabilizer  # noqa: E402


# ------------------------------------------------------------- geometry ----

def weight_indicator(n, w):
    """0/1 vector of the n-bit strings of weight w (all zero when w is out of range)."""
    return (dl.weights(n) == w).astype(np.int64)


class Geometry:
    """D(n, k) sliced along its first n1 qubits."""

    def __init__(self, n, k, n1):
        self.n, self.k, self.n1, self.n2 = n, k, n1, n - n1
        self.P = 1 << n1
        self.table = np.array([weight_indicator(self.n2, k - bin(x).count("1")) for x in range(self.P)],
                              dtype=np.int64)
        self.full = dl.dicke_int(n, k).astype(complex)                 # unnormalised
        assert np.array_equal(self.full.reshape(self.P, -1).real.astype(np.int64), self.table)

    def rhs_tables(self):
        return self.table % P1, self.table % P2, self.table.astype(complex)

    def label(self):
        return f"D({self.n},{self.k})" if self.k != 1 else f"W_{self.n}"

    def slice_label(self, x):
        w = self.k - bin(x).count("1")
        if w < 0 or w > self.n2:
            return "0"
        if w == 0:
            return f"|0^{self.n2}>"
        return f"D({self.n2},{w})" if w != 1 else f"W_{self.n2}"


# ------------------------------------------------------------- symmetry ----

def _clifford_phase_pattern(lams, n1):
    """(l, q, gamma) with lams[x] = gamma i^{l.x} (-1)^{q(x)} for every x in
    lams (a dict x -> fourth root), or None."""
    xs = sorted(lams)
    pairs = list(itertools.combinations(range(n1), 2))
    bits = {x: [(x >> (n1 - 1 - j)) & 1 for j in range(n1)] for x in xs}
    for l in itertools.product(range(4), repeat=n1):
        for q in itertools.product(range(2), repeat=len(pairs)):
            def f(x):
                b = bits[x]
                e = sum(l[j] * b[j] for j in range(n1)) % 4
                s = sum(q[t] * b[a] * b[c] for t, (a, c) in enumerate(pairs)) % 2
                return FOURTH[e] * (-1) ** s
            gamma = lams[xs[0]] / f(xs[0])
            if all(abs(gamma * f(x) - lams[x]) < 1e-9 for x in xs):
                return l, q, gamma
    return None


def admissible(g, anti, geom):
    """The correction (l, q, gamma) when (matrix g, antiunitary flag) is an
    admissible symmetry of the geometry, else None."""
    lams = {}
    for x in range(geom.P):
        T = geom.table[x].astype(complex)
        if not T.any():
            continue
        v = g @ (T.conj() if anti else T)
        lam = np.vdot(T, v) / np.vdot(T, T)
        if np.linalg.norm(v - lam * T) > 1e-9 or abs(lam ** 4 - 1) > 1e-9:
            return None
        lams[x] = lam
    return _clifford_phase_pattern(lams, geom.n1)


def candidate_generators(n2, with_cz=True):
    """Named candidate symmetries on the n2 base qubits: the two permutation
    generators, S^{(x) n2}, the product of all CZ, CZ_{01}, complex
    conjugation."""
    w = dl.weights(n2)
    out = [("swap01", dl.perm_matrix((1, 0) + tuple(range(2, n2)), n2), False),
           ("cycle", dl.perm_matrix(tuple(range(1, n2)) + (0,), n2), False),
           ("S^n", dl.diag_gen(1j ** w), False),
           ("K_n", dl.diag_gen((-1.0) ** (w * (w - 1) // 2)), False)]
    if with_cz and n2 >= 2:
        x = np.arange(1 << n2)
        b0, b1 = (x >> (n2 - 1)) & 1, (x >> (n2 - 2)) & 1
        out.append(("CZ_01", dl.diag_gen((-1.0) ** (b0 * b1)), False))
    out.append(("conj", np.eye(1 << n2), True))
    return out


def admissible_generators(geom, verbose=False):
    """The admissible candidates as (matrix, anti) pairs, with a printed line
    per candidate when verbose."""
    gens = []
    for name, g, anti in candidate_generators(geom.n2):
        corr = admissible(g, anti, geom)
        if verbose:
            print(f"  {name:7s}: {'admissible, correction l=%s q=%s' % (corr[0], corr[1]) if corr else 'rejected'}")
        if corr is not None:
            gens.append((g, anti))
    return gens


# ----------------------------------------------------------- enumerator ----

class DickeCoverEnumerator(CoverEnumerator):
    """Full r-covers of the base slice target geom.table[x0] over the n2-qubit
    dictionary, one per orbit of the admissible group. Everything after the
    constructor is inherited from CoverEnumerator (the modular kernels, the
    exact re-checks, in_span, dependent_covers); pivot_plan drops the group
    order, which orbit_reps does not compute."""

    def __init__(self, geom, x0, D=None, gens=None, verbose=False, seed=17):
        self.geom, self.x0 = geom, x0
        n = geom.n2
        self.n = n
        self.D = dl.load_dictionary(n) if D is None else D
        self.N = self.D.shape[1]
        self.codes, self.C = patterns(self.D)
        self.F1, self.F2 = Field(P1), Field(P2)
        self.U1 = self.F1.codes_to_field(self.codes)
        self.U2 = self.F2.codes_to_field(self.codes)
        t = geom.table[x0]
        if not t.any():
            raise ValueError("the base slice target is zero")
        self.psi1, self.psi2 = t % P1, t % P2
        self.psi = t.astype(complex)
        self.gens = admissible_generators(geom, verbose=verbose) if gens is None else gens
        if self.gens:
            reps, info = dl.orbit_reps(self.psi / np.linalg.norm(self.psi), self.D, self.gens, antiunitary=True)
        else:                       # trivial group: every state its own orbit (controls only)
            reps, info = np.arange(self.N), {"roots": np.arange(self.N), "perms": [], "orbits": self.N}
        self.reps, self.info = np.sort(reps), info
        self.rng = np.random.default_rng(seed)
        self.rng_seed = seed
        self.verbose = verbose
        self.Q1, _ = _reduce(self.F1, self.U1, self.psi1)
        self.native_cover5 = None
        self.lookup = {self.codes[i].tobytes(): i for i in range(self.N)}

    def pivot_plan(self, i):
        roots = self.info["roots"]
        labels, _ = stabilizer_orbit_labels(self.info["perms"], int(i), stabilizer_order=None)
        cand = np.flatnonzero(roots >= i)
        _, first = np.unique(labels[cand], return_index=True)
        partners = cand[first]
        partners = partners[partners != i]
        return cand, partners

    # -- batched decision of modular candidates --
    def decide_batch(self, cands, chunk=100_000):
        """Full covers among the candidate index tuples: the least-squares
        coefficients and residual of every candidate at once (batched
        pseudo-inverse), the dead-coordinate test of is_full on the numeric
        covers, then the exact span test mod P2 on the survivors (as
        is_cover does; a disagreement between the two raises)."""
        out = set()
        if not cands:
            return out
        Cm = np.array(sorted(set(cands)), dtype=np.int64)
        for s in range(0, len(Cm), chunk):
            blk = Cm[s:s + chunk]
            A = np.transpose(self.C[:, blk], (1, 0, 2))                 # (M, dim, r)
            U, sv, Vh = np.linalg.svd(A, full_matrices=False)           # A = U diag(sv) Vh
            rank = (sv > 1e-8).sum(axis=1)
            inv = np.where(sv > 1e-8, 1.0 / np.where(sv > 1e-8, sv, 1.0), 0.0)
            coef = np.einsum("mji,mj->mi", U.conj(), self.psi[None, :] * np.ones((len(blk), 1)))
            d = np.einsum("mij,mj->mi", Vh.conj().transpose(0, 2, 1), inv * coef)
            res = np.linalg.norm(np.einsum("mij,mj->mi", A, d) - self.psi[None, :], axis=1)
            cover = res < 1e-9
            # kernel rows: Vh rows beyond the rank span the kernel of A
            r = A.shape[2]
            dead = np.abs(d) < 1e-9
            for m_ in np.flatnonzero(cover):
                K = Vh[m_, rank[m_]:].conj().T                        # (r, r - rank)
                if K.shape[1]:
                    dead[m_] &= np.abs(K).sum(axis=1) < 1e-9
            full = cover & ~dead.any(axis=1)
            for m_ in np.flatnonzero(full):
                idx = tuple(int(v) for v in blk[m_])
                if not self.is_cover(idx):
                    raise AssertionError(f"numeric cover fails the exact span test: {idx}")
                out.add(idx)
        return out

    def covers(self, r, max_run=64, max_found=None, pivots=None):
        """CoverEnumerator.covers with the candidates of every pivot decided in
        one batch (r = 3 and 4 only)."""
        from slice_cover import _canon_rows, _groups_by_key
        F = self.F1
        found, ncand = set(), 0
        for i in (self.reps if pivots is None else pivots):
            i = int(i)
            members, partners = self.pivot_plan(i)
            member_mask = np.zeros(self.N, dtype=bool)
            member_mask[members] = True
            Qi, _ = _reduce(F, self.Q1, self.Q1[i])
            cands = []
            if r == 3:
                keep = member_mask.copy()
                keep[i] = False
                ids = np.flatnonzero(keep)
                Rc, has = _canon_rows(F, Qi[ids])
                ids, Rc = ids[has], Rc[has]
                key = (Rc @ self.rng.integers(1, F.p, size=Rc.shape[1])) % F.p
                for g in _groups_by_key(key):
                    for a, b in itertools.combinations(sorted(ids[g].tolist()), 2):
                        cands.append(tuple(sorted((i, a, b))))
            elif r == 4:
                for j in partners:
                    j = int(j)
                    if not np.any(Qi[j]):
                        continue
                    R, _ = _reduce(F, Qi, Qi[j])
                    keep = member_mask & (np.arange(self.N) > j)
                    keep[i] = False
                    ids = np.flatnonzero(keep)
                    if len(ids) < 2:
                        continue
                    Rc, has = _canon_rows(F, R[ids])
                    ids2, Rc = ids[has], Rc[has]
                    key = (Rc @ self.rng.integers(1, F.p, size=Rc.shape[1])) % F.p
                    for g in _groups_by_key(key):
                        for a, b in itertools.combinations(sorted(ids2[g].tolist()), 2):
                            cands.append(tuple(sorted((i, j, a, b))))
            else:
                raise ValueError("r must be 3 or 4")
            ncand += len(cands)
            found.update(self.decide_batch(cands))
            if max_found is not None and len(found) >= max_found:
                break
        return sorted(found), ncand

    def covers2(self):
        """The complete list of full 2-covers (pairs spanning the target)."""
        pairs, _ = rank2_search(self.psi / np.linalg.norm(self.psi), self.D)
        if pairs == "RANK1":
            raise AssertionError("the base target is a stabilizer state")
        out = sorted(set(tuple(sorted(int(a) for a in p)) for p in pairs))
        return [p for p in out if self.is_full(p)]

    def orbit_of(self, cover):
        """Every image of the (multi)set cover under the group, as sorted tuples."""
        perms = self.info["perms"]
        start = tuple(sorted(cover))
        seen, frontier = {start}, [start]
        while frontier:
            nxt = []
            for c in frontier:
                for p in perms:
                    d = tuple(sorted(int(p[a]) for a in c))
                    if d not in seen:
                        seen.add(d)
                        nxt.append(d)
            frontier = nxt
        return seen

    def index_of_vector(self, v):
        """Dictionary index of a stabilizer vector (up to scalar), or None."""
        try:
            codes, _ = exact_codes(v)
        except (AssertionError, IndexError):
            return None
        return self.lookup.get(codes.tobytes())


# -------------------------------------------------------------- matcher ----

_solve_slice_generic = _sc.solve_slice


def solve_slice(opts, blocks, fam, rhs, rng, max_cand=2_000_000, stats=None, log=None):
    """slice_cover.solve_slice with the case of no ordinary term.

    When every distinct state of the base is repeated (the (2, 2) multisets
    a, a, b, b of the stage C list), opts is empty and the slice equation
    reads "block contributions = rhs". slice_cover.solve_slice computes the
    parameter columns as K1[ords].reshape(r, -1) with r = len(opts), and
    numpy cannot reshape an empty array to (0, -1), so the generic routine
    raises ValueError before solving anything; a batch then records the
    item as undecided. The generic routine is otherwise correct for r = 0
    (its hash step returns the empty combination exactly when the projected
    rhs vanishes on a random functional, and the exact restriction decides
    it), so this wrapper delegates every base with an ordinary term to it
    and handles r = 0 directly: a translate choice Ssel (a set of at most g
    translates per block) solves the equation exactly when rhs lies in the
    span of the chosen translates, that is, when the annihilator of the
    translates kills rhs. Decided mod P1 first, then exactly in all three
    fields by Family.restrict on the projected system, as in the generic
    routine (the restriction of a pinned family by the equation 0 = P rhs
    is the family itself when P rhs = 0 and empty otherwise). Translates a
    solution does not use are pruned afterwards by SliceMatcher._join_blocks
    as for every other base. Installed into slice_cover's namespace so that
    SliceMatcher.run and SliceMatcher._complete, which look the function up
    as a module global, take this path."""
    if opts:
        return _solve_slice_generic(opts, blocks, fam, rhs, rng, max_cand, stats, log)
    if not blocks:
        raise AssertionError("slice equation with neither ordinary terms nor blocks")
    out = []
    rhs1 = np.asarray(rhs[0], dtype=np.int64) % P1
    dim = blocks[0].V1.shape[0]
    for Ssel in itertools.product(*[b.subsets for b in blocks]):
        cols = [b.V1[:, list(S)] for b, S in zip(blocks, Ssel) if S]
        V1 = np.column_stack(cols) if cols else np.zeros((dim, 0), dtype=np.int64)
        if ((_annihilator_mod(V1, P1) @ rhs1) % P1).any():
            continue
        if fam.restrict(*slice_system(opts, blocks, (), Ssel, rhs)) is not None:
            out.append(((), Ssel))
    if stats is not None:
        stats["candidates"] = stats.get("candidates", 0) + len(out)
    if log is not None and len(out) > 100_000:
        log(f"    no ordinary term: {len(out)} translate sets contain the rhs")
    return out


_sc.solve_slice = solve_slice


_FIELD_P1 = Field(P1)


def _dense_exact(popts, d0v, Kv, prhs, sides, rng, max_cand, p=P1):
    """slice_cover._dense with an exact test on every candidate of the dense
    product before it is kept: the Laplace-feature determinant test is only
    necessary, and it is identically true on combinations where a family
    direction is invisible (sum_i Kv_ij w_i = 0, for instance every state of
    a dependency's support translated by the same Pauli; with two
    parameters also when the two direction vectors are parallel), which on
    five-term dependent and repeated bases are millions of combinations and
    overflow the candidate cap. Here, per chunk of the product, u = sum d0v_i
    w_i - rhs and v_j = sum Kv_ij w_i are formed mod p for the matching
    pairs and u in span(v_1, ..., v_k) is decided exactly over F_p by
    elimination on at most two pivot coordinates (k <= 2) or by a batched
    rank test, so that only exact mod-p solutions are returned (still a
    superset of the solutions over Q(i), decided by Family.restrict). The
    cap then counts exact solutions."""
    from slice_cover import _combos, _det_mod
    k = Kv.shape[1]
    n = k + 1
    dim = prhs.shape[0]
    f = rng.integers(1, p, size=(n, dim))
    coef = np.column_stack([d0v, Kv]) % p
    T = [(((o % p) @ f.T % p)[:, :, None] * coef[i][None, None, :]) % p for i, o in enumerate(popts)]
    frhs = (f @ (prhs % p)) % p

    def side(bl, left):
        M = np.zeros((1, n, n), dtype=np.int64)
        for i in bl:
            M = (M[:, None, :, :] + T[i][None, :, :, :]).reshape(-1, n, n) % p
        if left:
            M[:, :, 0] = (M[:, :, 0] - frhs[None, :]) % p
        return M, _combos([T[i].shape[0] for i in bl])

    ML, idxL = side(sides[0], True)
    MR, idxR = side(sides[1], False)
    rows = list(range(n))
    feats = [(S, C) for kk in range(n + 1) for S in itertools.combinations(rows, kk)
             for C in itertools.combinations(rows, kk)]

    def features(M, left):
        F = np.empty((len(M), len(feats)), dtype=np.float64)
        for t, (S, C) in enumerate(feats):
            if left:
                F[:, t] = _det_mod(M[:, list(S), :][:, :, list(C)], p)
            else:
                Sc = [a for a in rows if a not in S]
                Cc = [a for a in rows if a not in C]
                sg = -1 if (sum(S) + sum(C)) % 2 else 1
                F[:, t] = (sg * _det_mod(M[:, Sc, :][:, :, Cc], p)) % p
        return F

    FL, FR = features(ML, True), features(MR, False)
    r = len(popts)
    P1opts = [np.asarray(o, dtype=np.int64) % p for o in popts]
    inv_table = _FIELD_P1.inv_table if p == P1 else Field(p).inv_table

    def exact_keep(combo_rows):
        """combo_rows: (M, r) option indices; True where u in span(v_1..v_k) mod p."""
        Mn = combo_rows.shape[0]
        u = (-(prhs % p))[None, :].repeat(Mn, axis=0) % p
        V = np.zeros((k, Mn, dim), dtype=np.int64)
        for i in range(r):
            W = P1opts[i][combo_rows[:, i]]
            u = (u + int(d0v[i]) * W) % p
            for j in range(k):
                if int(Kv[i, j]) % p:
                    V[j] = (V[j] + int(Kv[i, j]) * W) % p
        if k == 1:
            v = V[0]
            nz = v != 0
            has = nz.any(axis=1)
            c = np.argmax(nz, axis=1)
            t = (u[np.arange(Mn), c] * inv_table[v[np.arange(Mn), c]]) % p
            fit = (t[:, None] * v) % p
            ok = np.all(fit == u, axis=1)
            return np.where(has, ok, ~u.any(axis=1))
        # k == 2: pivot pair of coordinates with a nonzero 2 x 2 minor, else fall back to one vector
        v1, v2 = V[0], V[1]
        a, b = np.triu_indices(dim, 1)
        minors = (v1[:, a] * v2[:, b] - v1[:, b] * v2[:, a]) % p            # (M, 120)
        nzm = minors != 0
        rank2 = nzm.any(axis=1)
        j = np.argmax(nzm, axis=1)
        ca, cb = a[j], b[j]
        ar = np.arange(Mn)
        det = minors[ar, j]
        dinv = inv_table[det]
        # solve t1 v1 + t2 v2 = u on coordinates (ca, cb)
        u_a, u_b = u[ar, ca], u[ar, cb]
        t1 = ((u_a * v2[ar, cb] - u_b * v2[ar, ca]) % p) * dinv % p
        t2 = ((v1[ar, ca] * u_b - v1[ar, cb] * u_a) % p) * dinv % p
        fit = (t1[:, None] * v1 + t2[:, None] * v2) % p
        ok2 = np.all(fit == u, axis=1)
        # rank <= 1: the nonzero vector among v1, v2 (if any) must carry u
        w = np.where((v1 != 0).any(axis=1)[:, None], v1, v2)
        nz = w != 0
        has = nz.any(axis=1)
        c = np.argmax(nz, axis=1)
        t = (u[ar, c] * inv_table[w[ar, c]]) % p
        fit1 = (t[:, None] * w) % p
        ok1 = np.where(has, np.all(fit1 == u, axis=1), ~u.any(axis=1))
        return np.where(rank2, ok2, ok1)

    out = []
    chunk = max(1, 20_000_000 // len(FR))
    for s0 in range(0, len(FL), chunk):
        Z = FL[s0:s0 + chunk] @ FR.T
        ia, ib = np.nonzero(np.fmod(Z, p) == 0)
        if len(ia) == 0:
            continue
        combo_rows = np.zeros((len(ia), r), dtype=np.int64)
        for col, i in enumerate(sides[0]):
            combo_rows[:, i] = idxL[s0 + ia, col]
        for col, i in enumerate(sides[1]):
            combo_rows[:, i] = idxR[ib, col]
        if k <= 2:
            for t0 in range(0, len(ia), 500_000):
                keep = exact_keep(combo_rows[t0:t0 + 500_000])
                for row in combo_rows[t0:t0 + 500_000][keep]:
                    out.append(tuple(int(v) for v in row))
        else:
            # three or more parameters (the (3, 2) and (4, 1) multisets through the hidden leg):
            # no exact prefilter here; Family.restrict decides every candidate, under a wider cap
            for row in combo_rows:
                out.append(tuple(int(v) for v in row))
        if len(out) > (max_cand if k <= 2 else 10 * max_cand):
            raise AssertionError(f"{len(out)} slice candidates: structural degeneracy of the family")
    return out


_sc._dense = _dense_exact


def unique_rows(M):
    """np.unique(M, axis=0) for an integer matrix, without the structured
    (void) view numpy builds for axis=0: rows sorted lexicographically by
    column 0, then 1, ..., consecutive duplicates dropped by an elementwise
    integer comparison. Same result and order as np.unique(M, axis=0),
    including the (1, 0) result for a matrix with rows and no columns.

    The pod's D(7,2) run (batch 310, cover (1285, 1285, 5029, 13361))
    raised `TypeError: Cannot compare structured arrays unless they have a
    common dtype` from numpy's _unique1d (`mask[1:] = aux[1:] != aux[:-1]`)
    on an item that reaches the composite stage, where composite_codes and
    copy_composite_rows are the only np.unique(axis=0) calls of the slice
    matcher; the comparison of the void rows is what fails there, and the
    same item decides on the laptop (numpy 2.4.4). This routine never
    forms a void view, so it does not depend on numpy's void comparison."""
    M = np.ascontiguousarray(M, dtype=np.int64)
    if M.shape[0] <= 1 or M.shape[1] == 0:
        return M[:1]
    S = M[np.lexsort(M.T[::-1])]
    keep = np.ones(len(S), dtype=bool)
    keep[1:] = np.any(S[1:] != S[:-1], axis=1)
    return S[keep]


def composite_codes(o, W, ccode, composite):
    """slice_cover.composite_codes with unique_rows in place of
    np.unique(axis=0); otherwise verbatim (see there for the description)."""
    basis = [1 << k for k in sorted(ccode)]
    assert all(b in W for b in basis)
    span = {0}
    for b in basis:
        span |= {s ^ b for s in span}
    free = []
    for pnt in sorted(W):
        if pnt not in span:
            basis.append(pnt)
            free.append(pnt)
            span |= {s ^ pnt for s in span}
    j = len(basis)
    pairs = list(itertools.combinations(range(j), 2))
    rows = []
    for fcodes in itertools.product(range(o.absent), repeat=len(free)):
        bcode = {1 << k: c for k, c in ccode.items()}
        bcode.update(zip(free, fcodes))
        for signs in itertools.product((0, 1), repeat=len(pairs)):
            q = dict(zip(pairs, signs))
            code = {}
            for t in range(1, 1 << j):
                bits = [a for a in range(j) if t >> a & 1]
                pnt = 0
                for a in bits:
                    pnt ^= basis[a]
                c = bcode[basis[bits[0]]]
                for a in bits[1:]:
                    c = o.compose(c, bcode[basis[a]])
                s = sum(q[(a, b)] for a, b in itertools.combinations(bits, 2)) % 2
                if s:
                    c = 4 * (c // 4) + (c % 4 + 2) % 4
                code[pnt] = c
            rows.append([code.get(x, o.absent) for x in composite])
    if not composite:
        return np.zeros((1, 0), dtype=np.int64)
    return unique_rows(np.array(rows, dtype=np.int64).reshape(-1, len(composite)))


def copy_composite_rows(o, n1, composite, ccodes):
    """slice_cover.copy_composite_rows with unique_rows in place of
    np.unique(axis=0); otherwise verbatim."""
    cache = o.__dict__.setdefault("_composite_rows", {})
    key = (n1, tuple(composite), tuple(int(c) for c in ccodes))
    if key not in cache:
        present = [k for k in range(n1) if ccodes[k] != o.absent]
        ccode = {k: int(ccodes[k]) for k in present}
        rows = [composite_codes(o, W, ccode, list(composite)) for W in _sc.flats_with_presence(n1, present)]
        cache[key] = unique_rows(np.vstack(rows)) if composite else np.zeros((1, 0), dtype=np.int64)
    return cache[key]


_sc.composite_codes = composite_codes
_sc.copy_composite_rows = copy_composite_rows


class DickeSliceMatcher(SliceMatcher):
    """SliceMatcher with the per-slice rhs table of the geometry and the
    confirmation against the full Dicke target. The compiled kernel is not
    used (it is written for n2 <= 3 and a single slice state)."""

    def __init__(self, enum, verbose=False, seed=29):
        super().__init__(enum, enum.geom.n1, verbose=verbose, seed=seed, native=False)
        self.geom = enum.geom
        self.R1, self.R2, self.RC = enum.geom.rhs_tables()
        self.full2 = self.geom.table.reshape(-1) % P2

    def rhs(self, x0, x):
        return self.R1[x], self.R2[x], self.RC[x]

    def confirm(self, terms, coeffs, free):
        psi = self.geom.full
        A = np.column_stack(terms)
        c, *_ = np.linalg.lstsq(A, psi, rcond=None)
        res = float(np.linalg.norm(A @ c - psi))
        rank = int(np.linalg.matrix_rank(A, tol=1e-8))
        codes = np.array([exact_codes(t)[0] for t in terms])
        U2 = self.F2.codes_to_field(codes)
        r0 = _rank_mod(U2, P2)
        r1 = _rank_mod(np.vstack([U2, self.full2]), P2)
        return {"terms": terms, "coeffs": c, "residual": res, "rank": rank, "exact": r0 == r1,
                "independent": rank == len(terms), "nonzero": bool(np.all(np.abs(c) > 1e-9)),
                "free_parameters": free}


def genuine(h, rank):
    """A hit that is a decomposition of the target with exactly `rank`
    independent terms and no vanishing coefficient."""
    return h["residual"] < 1e-8 and h["exact"] and h["rank"] == rank and h["independent"] and h["nonzero"]


# ---------------------------------------------------- slicing witnesses ----

def slice_terms(terms, S, x0, n, n1, enum):
    """Dictionary indices of the base slices of the n-qubit term vectors along
    the qubits S (moved to the front) at x0, or None when a term vanishes."""
    perm = list(S) + [q for q in range(n) if q not in S]
    out = []
    for v in terms:
        s = v.reshape([2] * n).transpose(perm).reshape(1 << n1, -1)[x0]
        if np.linalg.norm(s) < 1e-9:
            return None
        idx = enum.index_of_vector(s)
        if idx is None:
            raise AssertionError("a slice of a stabilizer term is not in the dictionary")
        out.append(idx)
    return tuple(out)


def permute_terms(terms, S, n):
    perm = list(S) + [q for q in range(n) if q not in S]
    return [v.reshape([2] * n).transpose(perm).reshape(-1) for v in terms]


def dec_key(terms):
    return tuple(sorted(exact_codes(t)[0].tobytes() for t in terms))


# ------------------------------------------- one sliced qubit, one hidden --

def is_stabilizer_vector(v, m):
    """True when v (complex, nonzero) is a stabilizer state up to a scalar."""
    try:
        term_from_vector(v, 2, m)
        return True
    except (NotStabilizer, AssertionError, ValueError, IndexError):
        return False


def stabilizer_prefilter(R, tol=1e-7):
    """Rows of R that pass the cheap necessary conditions: support size a
    power of two, all nonzero moduli equal, phases fourth roots relative to
    the first nonzero entry. Returns a boolean mask."""
    mod = np.abs(R)
    nz = mod > tol
    cnt = nz.sum(axis=1)
    ok = (cnt > 0) & ((cnt & (cnt - 1)) == 0)
    first = np.argmax(nz, axis=1)
    ref = R[np.arange(len(R)), first]
    ref = np.where(ok, ref, 1)
    W = R / ref[:, None]
    modW = np.abs(W)
    ok &= np.all(~nz | (np.abs(modW - 1) < 1e-6), axis=1)
    ph = np.round(np.angle(W) / (np.pi / 2))
    ok &= np.all(~nz | (np.abs(W - np.exp(1j * ph * np.pi / 2)) < 1e-6), axis=1)
    return ok


def hidden_lift(base_terms, base, other, m, base_slice, target_full, present=None):
    """Rank-(r + 1) decompositions of |base_slice> (x) base + |1 - base_slice>
    (x) other whose base-slice restriction is exactly the r base terms:
    the base terms continue to the other slice as a Pauli translate times a
    fourth root (4 2^m options each) or as zero, and one hidden term lives
    on the other slice only, equal to the residual, which must be a
    stabilizer state. `present` restricts the search to the base terms in
    that set being nonzero on the other slice (None: every pattern).
    Returns (list of term lists, residual candidates, residuals that passed
    the prefilter, zero residuals)."""
    r = len(base_terms)
    d, res = dl.fit(np.column_stack(base_terms), base)
    if res > 1e-9:
        raise AssertionError("the base terms do not reproduce the base slice")
    opts, imgs = zip(*[dl.lift_options(u, dd, m) for u, dd in zip(base_terms, d)])
    if present is not None:
        # option 0 is 'absent'; keep it alone for terms outside `present`
        opts = tuple(o[1:] if i in present else o[:1] for i, o in enumerate(opts))
        offsets = [1 if i in present else 0 for i in range(r)]
    else:
        offsets = [0] * r
    sizes = [len(o) for o in opts]
    tail = opts[1]
    for A in opts[2:]:
        tail = (tail[:, None, :] + A[None, :, :]).reshape(-1, tail.shape[1])
    found = []
    n_res = n_pre = n_zero = 0
    zero_vec = np.zeros(1 << m, dtype=complex)
    for c0 in range(sizes[0]):
        R = (other - opts[0][c0])[None, :] - tail
        zero = np.all(np.abs(R) < 1e-9, axis=1)
        mask = stabilizer_prefilter(R) & ~zero
        n_res += len(R)
        n_pre += int(mask.sum())
        n_zero += int(zero.sum())
        for idx in np.flatnonzero(mask):
            v = R[idx]
            if not is_stabilizer_vector(v, m):
                continue
            combo = [c0] + dl._decode(int(idx), sizes[1:])
            terms = []
            for i, c in enumerate(combo):
                w = dl.decode_option(c + offsets[i], imgs[i])
                terms.append(np.concatenate((base_terms[i], w)) if base_slice == 0
                             else np.concatenate((w, base_terms[i])))
            terms.append(np.concatenate((zero_vec, v)) if base_slice == 0 else np.concatenate((v, zero_vec)))
            A = np.column_stack(terms)
            c, *_ = np.linalg.lstsq(A, target_full, rcond=None)
            if np.linalg.norm(A @ c - target_full) > 1e-8:
                raise AssertionError("a hidden lift failed its confirmation")
            for t in terms:
                term_from_vector(t, 2, m + 1)
            found.append(terms)
    return found, n_res, n_pre, n_zero

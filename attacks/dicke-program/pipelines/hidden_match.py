"""Deep-stage matcher with hidden terms for Dicke targets (NOTES.md, section 5
and section 6).

Setting. D(n, k) sliced along n1 = 3 qubits at the base point 000. A rank-4
decomposition has v visible terms (nonzero at 000), which form a full
v-cover of the 000-slice target, and 4 - v hidden terms (zero at 000),
each first visible at a later point. Every term is a stabilizer state, so
along the sliced qubits it lives on an affine flat F with a base point b
(the first point of F in the processing order) and a direction space
W = F + b; at b + w for w a basis vector of W its slice is a phased Pauli
translate of its slice at b (64 options), at other points of F the class
product with one free sign per basis pair (the structure lemma of
verify_challenge/slice_cover.py), and outside F it is zero.

This module processes the seven points x != 000 in a chosen order and
keeps, per state, one `Term` record per term: base point, base state (a
dictionary index and its `TermOptions`), the basis offsets chosen so far
with their codes, the pair signs fixed so far, and the offsets known to be
absent. At a point x a born term has offset o = x xor b: inside span(basis)
its code is determined up to the unfixed pair signs, outside it is absent
or a new basis vector with a free code (the new span may contain neither
an absent offset nor, for a hidden term, the base's own offset b, which
would put the term at 000). An unborn hidden term is absent or an
arbitrary dictionary state ("birth"), with a free coefficient that the
slice equation pins.

Solving one point. Coefficients form an affine family over the four
positions (the visible cover's family, extended by one free column per
hidden term). With every born coefficient pinned mod 65521 the equation is
solved by meet in the middle over the born options (no birth), by a
canonical-form lookup of the residual in the dictionary (one birth), or by
a pair kernel over the dictionary on the residual (two births, pairs of
distinct states and two copies of one state). With a parameter left in the
born coefficients the Laplace-feature product of slice_cover._dense is
used, a birth entering as a term whose options are the whole dictionary.
Every candidate is decided exactly (F_65521, C, F_2013265921) by
Family.restrict, which also pins the born coefficients.

Joint groups. Several points can be solved as one stacked equation
(options enumerated jointly per term through the same rules), which prunes
cancelling solutions of Pauli-related covers before they multiply; keys
combine three random functionals so that sides of 1e8 combinations hash
without collisions. Joint groups are used only for states without unborn
terms and with a pinned family.

Every hit is confirmed against the full target in floating point and mod
2013265921 (DickeSliceMatcher.confirm), and `dicke_cover.genuine` decides
whether it is a rank-4 decomposition.
"""

from __future__ import annotations

import itertools
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dicke_cover as dc  # noqa: E402
from slice_cover import (Family, TermOptions, P1, P2, _affine_solve_mod, _affine_solve_C,  # noqa: E402
                         _canon_rows, _dense, _independent_columns_mod, _mm, _split_sides,
                         FOURTH, apply_pauli, exact_codes, pauli_reps)


class FastTermOptions(TermOptions):
    """TermOptions with the class-product table built from a hash of the 64
    phased translates instead of code_of's allclose scan (the same object;
    about 50 times faster to construct, which matters for hidden terms,
    whose base states differ from skeleton to skeleton)."""

    def __init__(self, u, n, F1, F2):
        self.n = n
        self.reps, imgs = pauli_reps(u, n)
        self.u = u
        vecs = [ph * im for im in imgs for ph in FOURTH]
        self.vecs = np.array(vecs + [np.zeros(1 << n, dtype=complex)])
        self.absent = len(vecs)
        codes = [exact_codes(v)[0] for v in vecs]
        self.m1 = np.array([F1.codes_to_field(c) for c in codes] + [np.zeros(1 << n, dtype=np.int64)])
        self.m2 = np.array([F2.codes_to_field(c) for c in codes] + [np.zeros(1 << n, dtype=np.int64)])
        scal = np.array([exact_codes(v)[1] for v in vecs])
        mod = np.abs(scal)
        assert np.allclose(mod, mod[0])
        ph = np.round(np.angle(scal / mod) / (np.pi / 2)).astype(int) % 4
        assert np.allclose(scal / mod, FOURTH[ph])
        self.m1 = (self.m1 * F1.ipow[np.append(ph, 0)][:, None]) % F1.p
        self.m2 = (self.m2 * F2.ipow[np.append(ph, 0)][:, None]) % F2.p
        self.mod = float(mod[0])
        K = 1 << n

        def key(v):
            w = v / self.mod
            return np.rint(w.real).astype(np.int8).tobytes() + np.rint(w.imag).astype(np.int8).tobytes()

        keys = {key(v): divmod(c, 4) for c, v in enumerate(vecs)}
        if len(keys) != len(vecs):
            raise AssertionError("phased translates are not distinct")
        self.prod = np.zeros((K, K, 2), dtype=np.int64)
        for ka in range(K):
            (aa, ca) = self.reps[ka]
            base = apply_pauli(u, aa, ca, n)
            for kb in range(K):
                (ab, cb) = self.reps[kb]
                self.prod[ka, kb] = keys[key(apply_pauli(base, ab, cb, n))]
        self.prod_list = [[(int(a), int(b)) for a, b in row] for row in self.prod]

ABSENT = -1
ANY = -2                              # skeleton restriction: present at the offset, any coset
COORD = [4, 2, 1]                     # e_0, e_1, e_2 as points of F_2^3 (qubit 0 most significant)
ALL_POINTS = [4, 2, 1, 6, 5, 3, 7]    # weight 1, then weight 2, then weight 3
PLAIN_ORDER = [[4], [2], [1], [6], [5], [3], [7]]
INTERLEAVED_ORDER = [[4], [2, 6], [1, 5, 3, 7]]      # the composite point right after its two coordinates
DEFAULT_ORDER = INTERLEAVED_ORDER


def _span_map(basis):
    """offset -> tuple of basis indices summing to it, over span(basis)."""
    out = {0: ()}
    for j, b in enumerate(basis):
        for s, bits in list(out.items()):
            out[s ^ b] = bits + (j,)
    return out


EXACT = os.environ.get("HIDDEN_MATCH_EXACT", "1") != "0"


class ExactnessError(Exception):
    """A floating-point computation disagrees with the exact modular one on a
    decision that must be exact; the item is recorded as undecided."""


DISAGREEMENTS = {"deadness": 0, "complex_solve": 0}


class ExactFamily(Family):
    """Family whose decisions are modular (exact) and whose complex part is
    only computed, never used to decide (2026-10-04, review of Appendix G).

    restrict: the equations are imposed modulo 65521, then modulo
    2013265921; an exact solution over Z[i] is a solution modulo every
    prime, so a candidate is dropped only when it has no exact solution.
    The complex subfamily is then computed by least squares with the
    kernel dimension of the modular family (the exact dimension: the
    system's rank modulo 2013265921 equals its rank over Q(i), see
    has_zero_coefficient), so the complex part can neither reject a
    candidate nor change the family's dimension; a complex residual above
    the tolerance is counted in DISAGREEMENTS["complex_solve"].

    has_zero_coefficient: a coefficient is dead when it vanishes on the
    whole family modulo 2013265921. The affine family modulo that prime is
    the reduction of the exact family: its entries, and the pivots of the
    elimination, are ratios of minors of the matrix of the slices (at
    most 64 rows, entries in {0, +-1, +-i}, at most five columns), of
    modulus at most 8^5 by Hadamard's bound, far below the prime, so no
    pivot vanishes modulo the prime, the rank is the exact one, and a
    nonzero entry stays nonzero. The complex test is compared and a
    disagreement is counted in DISAGREEMENTS["deadness"] (the floating
    family can drift on repeated states whose copies share an option; the
    modular decision stands)."""

    def restrict(self, Ws, rhss):
        new = [None, None, None]
        for fld, p in ((0, P1), (1, P2)):
            (d0, K), W, rhs = self.parts[fld], Ws[fld], rhss[fld]
            sol = _affine_solve_mod(_mm(W, K, p), (rhs - _mm(W, d0[:, None], p)[:, 0]) % p, p)
            if sol is None:
                return None
            l0, N = sol
            new[fld] = ((d0 + _mm(K, l0[:, None], p)[:, 0]) % p, _mm(K, N, p))
        kdim = new[1][1].shape[1]
        (d0, K), W, rhs = self.parts[2], Ws[2], rhss[2]
        A, b = W @ K, rhs - W @ d0
        if K.shape[1] == 0:
            l0, N = np.zeros(0, dtype=complex), np.zeros((0, 0), dtype=complex)
        else:
            l0, *_ = np.linalg.lstsq(A, b, rcond=None)
            if np.linalg.norm(A @ l0 - b) > 1e-7 * max(1.0, np.linalg.norm(b)):
                DISAGREEMENTS["complex_solve"] += 1
            _, _, vh = np.linalg.svd(A)
            N = vh[K.shape[1] - kdim:].conj().T if kdim else np.zeros((K.shape[1], 0), dtype=complex)
        new[2] = (d0 + K @ l0, K @ N)
        return ExactFamily(new)

    def has_zero_coefficient(self, exempt=()):
        d2, K2 = self.parts[1]
        dead = (d2 % P2) == 0
        if K2.shape[1]:
            dead &= ~np.any(K2 % P2, axis=1)
        dC, KC = self.parts[2]
        deadC = np.abs(dC) < 1e-9
        if KC.shape[1]:
            deadC &= np.abs(KC).sum(axis=1) < 1e-9
        if len(exempt):
            dead[list(exempt)] = False
            deadC[list(exempt)] = False
        if np.any(dead != deadC):
            DISAGREEMENTS["deadness"] += 1
        return bool(np.any(dead))


class Term:
    """One term of a state; immutable, copied on every branch."""

    __slots__ = ("idx", "o", "base", "hidden", "basis", "bcodes", "signs", "absent", "codes", "span", "geo")

    def __init__(self, idx, o, base, hidden, basis=(), bcodes=(), signs=None, absent=frozenset(), codes=None,
                 geo=None):
        self.idx, self.o, self.base, self.hidden = idx, o, base, hidden
        self.basis, self.bcodes = tuple(basis), tuple(bcodes)
        self.signs = dict(signs or {})
        self.absent = frozenset(absent)
        self.codes = dict(codes or {})
        self.span = _span_map(self.basis)
        # skeleton restriction (pauli_match.py): offset -> support mask of the
        # slice there, offsets not listed are absent; None leaves every option
        self.geo = geo

    def options(self, o):
        """[(code, new_term)] at offset o (code ABSENT for absent); with a
        skeleton only the codes whose support is the skeleton's coset."""
        want = None if self.geo is None else self.geo.get(o, ABSENT)
        if o in self.span:
            if want == ABSENT:
                return []
            bits = self.span[o]
            pairs = list(itertools.combinations(bits, 2))
            free = [p for p in pairs if p not in self.signs]
            out = []
            for sg in itertools.product((0, 1), repeat=len(free)):
                signs = dict(self.signs)
                signs.update(zip(free, sg))
                c = self.bcodes[bits[0]]
                for a in bits[1:]:
                    c = self.o.compose(c, self.bcodes[a])
                if sum(signs[p] for p in pairs) % 2:
                    c = 4 * (c // 4) + (c % 4 + 2) % 4
                if want is not None and want != ANY and self.o.masks[c] != want:
                    continue
                codes = dict(self.codes)
                codes[o] = c
                out.append((c, Term(self.idx, self.o, self.base, self.hidden, self.basis, self.bcodes,
                                    signs, self.absent, codes, self.geo)))
            return out
        out = [(ABSENT, Term(self.idx, self.o, self.base, self.hidden, self.basis, self.bcodes,
                             self.signs, self.absent | {o}, self.codes, self.geo))]
        if want == ABSENT:
            return out
        new_span = set(self.span) | {s ^ o for s in self.span}
        if new_span & self.absent or (self.hidden and self.base in new_span):
            return out
        if want is not None:
            out = []
        for c in range(64):
            if want is not None and want != ANY and self.o.masks[c] != want:
                continue
            codes = dict(self.codes)
            codes[o] = c
            out.append((c, Term(self.idx, self.o, self.base, self.hidden, self.basis + (o,), self.bcodes + (c,),
                                self.signs, self.absent, codes, self.geo)))
        return out

    def joint_options(self, offsets):
        """[(codes tuple, new_term)] over several offsets at once."""
        states = [((), self)]
        for o in offsets:
            nxt = []
            for cs, t in states:
                for c, t2 in t.options(o):
                    nxt.append((cs + (c,), t2))
            states = nxt
        return states

    def vector(self, n2):
        t = np.zeros((8, 1 << n2), dtype=complex)
        t[self.base] = self.o.u
        for o, c in self.codes.items():
            t[self.base ^ o] = self.o.vecs[c]
        return t.ravel()


class Refused(Exception):
    pass


class HiddenMatcher:
    """Decompositions of the geometry's target with a given visible cover at
    000 (a tuple of dictionary indices, repeats allowed) and `hidden` hidden
    terms; the total number of terms is len(cover) + hidden."""

    def __init__(self, enum, verbose=False, seed=31, order=None, joint_threshold=400, max_cand=2_000_000):
        self.E = enum
        self.geom = enum.geom
        self.n2 = enum.n
        self.dim = 1 << self.n2
        self.F1, self.F2 = enum.F1, enum.F2
        self.rng = np.random.default_rng(seed)
        self.verbose = verbose
        self.order = order or DEFAULT_ORDER
        self.joint_threshold = joint_threshold
        self.max_cand = max_cand
        self.cache = {}
        self.R1, self.R2, self.RC = self.geom.rhs_tables()
        self.confirm_helper = dc.DickeSliceMatcher(enum, seed=seed)
        # canonical hash of the dictionary (two functionals) for residual lookups
        self.f_lookup = self.rng.integers(1, P1, size=(2, self.dim))
        Rc, has = _canon_rows(self.F1, enum.U1)
        assert has.all()
        self.U1c = Rc
        keys = self._keys2(Rc)
        self.lookup = {}
        for i, k in enumerate(keys.tolist()):
            self.lookup.setdefault(k, []).append(i)
        # support masks of the dictionary states (for skeleton-restricted births)
        nz = (np.abs(enum.C) > 1e-9)                                     # (dim, N)
        self.dict_masks = (nz.astype(np.int64) * (1 << np.arange(self.dim))[:, None]).sum(axis=0)
        self.birth_plan = None

    def log(self, msg):
        if self.verbose:
            print(msg, flush=True)

    def _keys2(self, rows):
        k = (rows @ self.f_lookup.T) % P1
        return k[:, 0] * P1 + k[:, 1]

    def options(self, idx):
        if idx not in self.cache:
            o = FastTermOptions(self.E.C[:, idx], self.n2, self.F1, self.F2)
            nz = (np.abs(o.vecs) > 1e-9)                                  # (65, dim)
            o.masks = (nz.astype(np.int64) * (1 << np.arange(self.dim))[None, :]).sum(axis=1)
            self.cache[idx] = o
        return self.cache[idx]

    def rhs(self, x):
        return self.R1[x], self.R2[x], self.RC[x]

    # ------------------------------------------------------------ families --
    def initial_family(self, cover, hidden):
        """Family over len(cover) + hidden positions: the cover's family on the
        visible positions, one free column per hidden position."""
        idx = list(cover)
        parts = []
        for U, psi, p in ((self.E.U1, self.E.psi1, P1), (self.E.U2, self.E.psi2, P2)):
            sol = _affine_solve_mod(U[idx].T, psi, p)
            if sol is None:
                return None
            parts.append(sol)
        sol = _affine_solve_C(self.E.C[:, idx], self.E.psi)
        if sol is None:
            return None
        parts.append(sol)
        v = len(idx)
        out = []
        for d0, K in parts:
            d0e = np.concatenate([d0, np.zeros(hidden, dtype=d0.dtype)])
            Ke = np.zeros((v + hidden, K.shape[1] + hidden), dtype=K.dtype)
            Ke[:v, :K.shape[1]] = K
            for j in range(hidden):
                Ke[v + j, K.shape[1] + j] = 1
            out.append((d0e, Ke))
        return ExactFamily(out) if EXACT else Family(out)

    @staticmethod
    def pinned_mod1(fam, cols):
        K1 = fam.parts[0][1]
        return not np.any(K1[list(cols)] % P1) if len(cols) else True

    # --------------------------------------------------------------- solve --
    def restrict(self, fam, cols_vecs, rhss):
        """Family restricted by sum_i d_i w_i = rhs with w_i given per position
        (None for absent) as (m1, m2, vec) rows; also the mod-P1 zero test."""
        r_all = len(fam.parts[0][0])
        Ws = []
        for fld, dt in ((0, np.int64), (1, np.int64), (2, complex)):
            W = np.zeros((rhss[fld].shape[0], r_all), dtype=dt)
            for i, w in cols_vecs.items():
                W[:, i] = w[fld]
            Ws.append(W)
        return fam.restrict(tuple(Ws), tuple(rhss))

    def solve_point_group(self, state, points, stats):
        """New states from solving the stacked equations at `points`."""
        terms, fam, unborn, born_at = state
        rhs = tuple(np.concatenate([self.rhs(x)[f] for x in points]) for f in range(3))
        born = [i for i, t in enumerate(terms) if t is not None]
        hidden_slots = [i for i, t in enumerate(terms) if t is None]
        # per born term: joint options over the group
        opts = []
        for i in born:
            t = terms[i]
            offs = [x ^ t.base for x in points]
            jo = t.joint_options(offs)
            rows1 = np.array([np.concatenate([t.o.m1[c] if c != ABSENT else np.zeros(self.dim, dtype=np.int64)
                                              for c in cs]) for cs, _ in jo], dtype=np.int64)
            rows2 = np.array([np.concatenate([t.o.m2[c] if c != ABSENT else np.zeros(self.dim, dtype=np.int64)
                                              for c in cs]) for cs, _ in jo], dtype=np.int64)
            rowsC = np.array([np.concatenate([t.o.vecs[c] if c != ABSENT else np.zeros(self.dim, dtype=complex)
                                              for c in cs]) for cs, _ in jo], dtype=complex)
            opts.append((i, jo, rows1, rows2, rowsC))
        if len(points) > 1 and unborn:
            raise AssertionError("joint groups need every hidden term born")
        pinned = self.pinned_mod1(fam, born)
        out = []
        d1 = fam.parts[0][0]
        # the raw candidate lists depend only on the point group, the born
        # terms' base states, their option codes and their pinned
        # coefficients, so states that differ elsewhere share them (memo per run)
        # the key carries the born terms' base states and base points as well: option codes are relative to
        # a term's base state, so two states with different hidden states and equal pinned coefficients
        # (two pair births from one residual, say) must not share a candidate list (2026-10-03)
        sig = (tuple(points), tuple((i, terms[i].idx, terms[i].base, tuple(c for c, _ in jo)) for i, jo, *_ in opts),
               tuple(int(d1[i]) for i in born) if pinned else None)
        plan = None
        if self.birth_plan is not None:
            here = [self.birth_plan[i] for i in hidden_slots if self.birth_plan[i][0] == points[0]]
            plan = here[0] if here else False           # False: no birth at this point
        for k in range(0, min(unborn, 2) + 1):
            if k and len(points) > 1:
                break
            if plan is False and k:
                break
            if plan and k != 1:
                continue
            key = (sig, k)
            if pinned and key in self.memo:
                cands, births = self.memo[key]
            elif k == 0:
                if pinned:
                    cands = self._mitm(opts, d1, rhs[0])
                else:
                    cands = self._dense(opts, fam, born, [], rhs[0])
                births = [()] * len(cands)
            elif k == 1:
                if pinned:
                    cands, births = self._birth1(opts, d1, rhs[0])
                else:
                    cands, births = self._birth1_pencil(opts, fam, born, rhs[0])
            else:
                if not pinned:
                    raise AssertionError("two births with an unpinned family")
                cands, births = self._birth2(opts, d1, rhs[0])
            if plan and plan[1] is not None:
                want = plan[1]
                keep = [self.dict_masks[b[0]] == want for b in births]
                cands = [c for c, kp in zip(cands, keep) if kp]
                births = [b for b, kp in zip(births, keep) if kp]
            if pinned:
                self.memo[key] = (cands, births)
            stats["memo_hits"] = len(self.memo)
            stats["candidates"] += len(cands)
            if pinned and cands:
                keep = self._exact_filter(opts, fam, cands, births, rhs[1]) if EXACT else \
                    self._numeric_filter(opts, fam, born, cands, births, rhs[2])
                cands = [c for c, kp in zip(cands, keep) if kp]
                births = [b for b, kp in zip(births, keep) if kp]
            for combo, bth in zip(cands, births):
                cols = {}
                new_terms = list(terms)
                for (i, jo, r1, r2, rC), c in zip(opts, combo):
                    cols[i] = (r1[c], r2[c], rC[c])
                    new_terms[i] = jo[c][1]
                slots = hidden_slots[:len(bth)]
                for s, v in zip(slots, bth):
                    cols[s] = (self.E.U1[v], self.E.U2[v], self.E.C[:, v])
                    geo = self.birth_plan[s][2] if self.birth_plan is not None else None
                    new_terms[s] = Term(int(v), self.options(int(v)), points[0], True, geo=geo)
                f2 = self.restrict(fam, cols, rhs)
                if f2 is None:
                    continue
                live = [i for i, t in enumerate(new_terms) if t is not None]
                if f2.has_zero_coefficient(exempt=[i for i in range(len(new_terms)) if i not in live]):
                    stats["zero_coefficient"] += 1
                    continue
                out.append((tuple(new_terms), f2, unborn - len(bth), born_at + [(points[0], int(v)) for v in bth]))
        return out

    def _exact_filter(self, opts, fam, cands, births, rhs2):
        """Exact counterpart of _numeric_filter modulo P2 = 2013265921 (pinned
        born coefficients): the residual rhs - sum d_i w_i must lie in the
        span of the birth states modulo P2. An exact solution over Z[i]
        satisfies this, so nothing is lost; the survivors go to the exact
        restriction, which decides them. Vectorized Gaussian elimination
        on the (k + 1) columns per candidate, products reduced after every
        multiplication (values below 2^31)."""
        p = P2
        d2 = fam.parts[1][0]
        Cm = np.array(cands, dtype=np.int64)
        R = np.repeat((rhs2 % p)[None, :], len(Cm), axis=0)
        for j, (i, _, _, r2, _) in enumerate(opts):
            R = (R - (int(d2[i]) % p) * (r2[Cm[:, j]] % p)) % p
        k = len(births[0]) if births else 0
        if k == 0:
            return ~R.any(axis=1)
        B = np.array([[int(v) for v in b] for b in births], dtype=np.int64)
        dim = R.shape[1]
        nrep = dim // self.dim
        U2 = self.E.U2 % p

        def reduce_by(X, V):
            """X - (X_c / V_c) V for c the first nonzero coordinate of each row of V (rows with V = 0 unchanged)."""
            nzV = V != 0
            hasV = nzV.any(axis=1)
            c = np.argmax(nzV, axis=1)
            Vc = V[np.arange(len(V)), c]
            inv = np.where(hasV, self.F2.inv(np.where(hasV, Vc, 1)), 0)
            Xc = X[np.arange(len(X)), c]
            f = (Xc * inv) % p
            return (X - f[:, None] * V) % p

        V1 = np.tile(U2[B[:, 0]], (1, nrep))
        R1 = reduce_by(R, V1)
        if k == 1:
            return ~R1.any(axis=1)
        V2 = reduce_by(np.tile(U2[B[:, 1]], (1, nrep)), V1)
        R2 = reduce_by(R1, V2)
        return ~R2.any(axis=1)

    def _numeric_filter(self, opts, fam, born, cands, births, rhsC, tol=1e-6):
        """Complex least-squares check of every candidate at once (pinned born
        coefficients): the residual rhs - sum d_i w_i must lie in the span of
        the birth states. Survivors go to the exact Family.restrict; a
        candidate rejected here would also be rejected there (the exact
        solution is a complex solution), so this only saves time."""
        dC = fam.parts[2][0]
        Cm = np.array(cands, dtype=np.int64)
        R = np.repeat(rhsC[None, :], len(Cm), axis=0)
        for j, (i, _, _, _, rC) in enumerate(opts):
            R = R - dC[i] * rC[Cm[:, j]]
        k = len(births[0]) if births else 0
        if k == 0:
            return np.linalg.norm(R, axis=1) < tol
        B = np.array([[int(v) for v in b] for b in births], dtype=np.int64)
        V = np.transpose(self.E.C[:, B], (1, 0, 2))                      # (M, dim, k)
        if k == 1:
            v = V[:, :, 0]
            mu = np.einsum("mj,mj->m", v.conj(), R) / np.einsum("mj,mj->m", v.conj(), v)
            return np.linalg.norm(R - mu[:, None] * v, axis=1) < tol
        G = np.einsum("mji,mjl->mil", V.conj(), V)                       # (M, 2, 2)
        b = np.einsum("mji,mj->mi", V.conj(), R)
        det = G[:, 0, 0] * G[:, 1, 1] - G[:, 0, 1] * G[:, 1, 0]
        ok = np.abs(det) > 1e-9
        mu = np.zeros_like(b)
        mu[ok, 0] = (b[ok, 0] * G[ok, 1, 1] - G[ok, 0, 1] * b[ok, 1]) / det[ok]
        mu[ok, 1] = (G[ok, 0, 0] * b[ok, 1] - G[ok, 1, 0] * b[ok, 0]) / det[ok]
        fit = np.einsum("mjl,ml->mj", V, mu)
        res = np.linalg.norm(R - fit, axis=1) < tol
        # dependent pairs (a, a): the 2 x 2 system is singular; keep them for the exact solve
        return res | ~ok

    # -- kernels --
    def _mitm(self, opts, d1, rhs1):
        """Combos (option index per born term) with sum d_i w_i = rhs mod P1,
        three functionals, then the whole equation mod P1."""
        dim = rhs1.shape[0]
        f = self.rng.integers(1, P1, size=(3, dim))
        hs = [((int(d1[i]) * r1) % P1 @ f.T) % P1 for i, _, r1, _, _ in opts]
        target = (f @ (rhs1 % P1)) % P1
        sizes = [len(h) for h in hs]
        sides = _split_sides(sizes)

        def side(bl):
            S = np.zeros((1, 3), dtype=np.int64)
            for i in bl:
                S = (S[:, None, :] + hs[i][None, :, :]).reshape(-1, 3) % P1
            return S[:, 0] * P1 * P1 + S[:, 1] * P1 + S[:, 2]

        L = side(sides[0])
        # need = target - L (componentwise mod P1): recompute components
        L0, L1, L2 = L // (P1 * P1), (L // P1) % P1, L % P1
        need = ((target[0] - L0) % P1) * P1 * P1 + ((target[1] - L1) % P1) * P1 + (target[2] - L2) % P1
        R = side(sides[1])
        order = np.argsort(R, kind="stable")
        Rs = R[order]
        lo = np.searchsorted(Rs, need, side="left")
        hi = np.searchsorted(Rs, need, side="right")
        hitsL = np.flatnonzero(hi > lo)
        if len(hitsL) > self.max_cand:
            raise AssertionError(f"{len(hitsL)} meet-in-the-middle candidates")
        out = []
        for a in hitsL:
            for pos in range(lo[a], hi[a]):
                out.append(self._assemble(sides, sizes, int(a), int(order[pos])))
        if not out:
            return out
        # whole equation mod P1
        Cm = np.array(out, dtype=np.int64)
        acc = np.zeros((len(Cm), dim), dtype=np.int64)
        for j, (i, _, r1, _, _) in enumerate(opts):
            acc = (acc + (int(d1[i]) * r1[Cm[:, j]]) % P1) % P1
        keep = np.all(acc == (rhs1 % P1)[None, :], axis=1)
        return [tuple(int(v) for v in c) for c, k in zip(Cm, keep) if k]

    @staticmethod
    def _assemble(sides, sizes, a, b):
        combo = [0] * len(sizes)
        for bl, idx in ((sides[0], a), (sides[1], b)):
            for i in reversed(bl):
                combo[i] = idx % sizes[i]
                idx //= sizes[i]
        return tuple(combo)

    def _residuals(self, opts, d1, rhs1):
        """All combos' residuals rhs - sum d_i w_i mod P1, as (rows, combo index array)."""
        R = (rhs1 % P1)[None, :].copy()
        for i, _, r1, _, _ in opts:
            R = (R[:, None, :] - (int(d1[i]) * r1[None, :, :]) % P1) % P1
            R = R.reshape(-1, rhs1.shape[0])
        sizes = [len(r1) for _, _, r1, _, _ in opts]
        return R, sizes

    def _decode(self, idx, sizes):
        combo = []
        for n in reversed(sizes):
            combo.append(idx % n)
            idx //= n
        return tuple(int(c) for c in reversed(combo))

    def _birth1(self, opts, d1, rhs1):
        R, sizes = self._residuals(opts, d1, rhs1)
        Rc, has = _canon_rows(self.F1, R)
        ids = np.flatnonzero(has)
        keys = self._keys2(Rc[ids])
        cands, births = [], []
        for j, k in zip(ids.tolist(), keys.tolist()):
            for v in self.lookup.get(k, ()):
                cands.append(self._decode(j, sizes))
                births.append((v,))
        return cands, births

    def _birth2(self, opts, d1, rhs1, chunk=16):
        """Pairs {a, b} of dictionary states (a = b allowed) with the residual
        in their span, per combo, by the pair kernel mod P1: u_a and u_b
        reduced modulo R are parallel iff their reductions have the same
        canonical row (first nonzero entry scaled to 1), computed on all
        coordinates, and a zero reduction marks a state parallel to R (the
        pair (a, a)). The parallel classes are exact; the pairing inside a
        class goes through a two-functional hash of the canonical rows,
        which can only merge classes (false candidates, decided by the
        exact restriction), never split one. Superset of the exact
        solutions. Until 2026-10-04 the reductions were compared on three
        random functionals, which could classify a non-parallel state as
        parallel to R and lose it as a partner (Appendix G review)."""
        R, sizes = self._residuals(opts, d1, rhs1)
        ids = np.flatnonzero(R.any(axis=1))
        N = self.E.N
        cands, births = [], []
        for s in range(0, len(ids), chunk):
            blk = ids[s:s + chunk]
            Rb = R[blk]
            c = np.argmax(Rb != 0, axis=1)
            inv = self.F1.inv(Rb[np.arange(len(blk)), c])
            fac = (self.E.U1[:, c].T * inv[:, None]) % P1                          # (B, N)
            G = (self.E.U1[None, :, :] - fac[:, :, None] * Rb[:, None, :]) % P1    # (B, N, dim)
            Gc, has = _canon_rows(self.F1, G.reshape(-1, G.shape[2]))
            par = ~has.reshape(len(blk), N)
            key = self._keys2(Gc).reshape(len(blk), N)
            key = np.where(par, -1, key)
            order = np.argsort(key, axis=1, kind="stable")
            sk = np.take_along_axis(key, order, axis=1)
            for bi in range(len(blk)):
                combo = self._decode(int(blk[bi]), sizes)
                for a in np.flatnonzero(par[bi]).tolist():
                    cands.append(combo)
                    births.append((a, a))
                row, od = sk[bi], order[bi]
                pos = np.searchsorted(row, 0)                          # skip the -1 sentinels
                eq = np.flatnonzero(row[pos + 1:] == row[pos:-1]) + pos
                start = 0
                while start < len(eq):
                    e = start
                    while e + 1 < len(eq) and eq[e + 1] == eq[e] + 1:
                        e += 1
                    run = od[eq[start]:eq[e] + 2]
                    for a, b in itertools.combinations(sorted(run.tolist()), 2):
                        cands.append(combo)
                        births.append((a, b))
                    start = e + 1
        return cands, births

    def _birth1_pencil(self, opts, fam, born, rhs1):
        """One birth with a one-parameter family on the born coefficients:
        per combo A = rhs - sum d0_i w_i and B = sum K_i w_i (mod P1), and
        the hidden state v must satisfy rank(A, B, v) <= 2. Combos with
        B = 0 (the family direction invisible at this point, e.g. every
        term translated by the same Pauli) reduce to the lookup of A; the
        others test m . f(v) = 0 with m the cross product of three random
        functionals of A and B, a dense product over the dictionary. A
        superset of the exact solutions, decided by Family.restrict (which
        also pins the parameter)."""
        d0, K1 = fam.parts[0]
        Kb = K1[born] % P1
        cols = _independent_columns_mod(Kb, P1)
        if cols.shape[1] != 1:
            raise AssertionError(f"pencil birth needs one family parameter, found {cols.shape[1]}")
        kv = cols[:, 0]
        A = (rhs1 % P1)[None, :].copy()
        B = np.zeros((1, rhs1.shape[0]), dtype=np.int64)
        for (i, _, r1, _, _), kk in zip(opts, kv):
            A = ((A[:, None, :] - (int(d0[i]) * r1[None, :, :]) % P1) % P1).reshape(-1, rhs1.shape[0])
            B = ((B[:, None, :] + (int(kk) * r1[None, :, :]) % P1) % P1).reshape(-1, rhs1.shape[0])
        sizes = [len(r1) for _, _, r1, _, _ in opts]
        cands, births = [], []
        zeroB = ~B.any(axis=1)
        # B = 0: plain lookup of A
        ids = np.flatnonzero(zeroB & A.any(axis=1))
        if len(ids):
            Rc, has = _canon_rows(self.F1, A[ids])
            for j, kkey in zip(ids[has].tolist(), self._keys2(Rc[has]).tolist()):
                for v in self.lookup.get(kkey, ()):
                    cands.append(self._decode(j, sizes))
                    births.append((v,))
        ids = np.flatnonzero(~zeroB)
        if len(ids):
            f = self.rng.integers(1, P1, size=(3, rhs1.shape[0]))
            fA, fB = (A[ids] @ f.T) % P1, (B[ids] @ f.T) % P1
            m = np.stack([(fA[:, 1] * fB[:, 2] - fA[:, 2] * fB[:, 1]) % P1,
                          (fA[:, 2] * fB[:, 0] - fA[:, 0] * fB[:, 2]) % P1,
                          (fA[:, 0] * fB[:, 1] - fA[:, 1] * fB[:, 0]) % P1], axis=1)      # (M, 3)
            FV = (self.E.U1 @ f.T) % P1                                                 # (N, 3)
            degenerate = ~m.any(axis=1)                                                  # f(A) || f(B): modular accident
            chunk = 512
            for s in range(0, len(ids), chunk):
                Z = (m[s:s + chunk].astype(np.float64) @ FV.T.astype(np.float64))        # < 3 p^2 < 2^53
                hit = np.fmod(Z, P1) == 0
                hit[degenerate[s:s + chunk]] = True
                for a, v in zip(*np.nonzero(hit)):
                    cands.append(self._decode(int(ids[s + a]), sizes))
                    births.append((int(v),))
        return cands, births

    def _dense(self, opts, fam, born, slots, rhs1):
        """slice_cover._dense with the born options and one wildcard (the
        whole dictionary) per birth slot; returns combos with the dictionary
        index appended per slot."""
        d0, K1 = fam.parts[0]
        cols = born + slots
        popts = [r1 for _, _, r1, _, _ in opts] + [self.E.U1] * len(slots)
        d0v = d0[cols] % P1
        Kv = _independent_columns_mod(K1[cols].reshape(len(cols), -1) % P1, P1)
        if Kv.shape[1] == 0:
            raise AssertionError("dense path with a pinned family")
        sizes = [len(o) for o in popts]
        sides = _split_sides(sizes)
        cands = _dense(popts, d0v, Kv, rhs1 % P1, sides, self.rng, self.max_cand)
        return [tuple(int(v) for v in c) for c in cands]

    # ----------------------------------------------------------------- run --
    def run(self, cover, hidden, order=None, skeleton=None, fam=None):
        """(hits, stats) for the visible cover at 000 with `hidden` hidden
        terms. A skeleton (pauli_match.py: per term (base, support mask,
        {offset: mask})) restricts every visible term's options to its
        cosets and every hidden term to a birth at its base point with its
        support, so only the phases are enumerated; `fam` replaces the
        cover's coefficient family (a branch with its parameter pinned)."""
        t0 = time.time()
        stats = {"cover": tuple(int(c) for c in cover), "hidden": hidden, "kappa": None, "refused": False,
                 "exact_decisions": EXACT,
                 "point_solutions": [], "candidates": 0, "zero_coefficient": 0, "births": 0,
                 "joint_groups": 0, "final_states": 0, "unborn_dropped": 0, "hits": 0, "seconds": 0.0}
        self.memo = {}
        DISAGREEMENTS["deadness"] = DISAGREEMENTS["complex_solve"] = 0
        if fam is None:
            fam = self.initial_family(cover, hidden)
        if fam is None or fam.has_zero_coefficient(exempt=list(range(len(cover), len(cover) + hidden))):
            stats["refused"] = True
            return [], stats
        stats["kappa"] = fam.kappa - hidden
        self.birth_plan = None
        if skeleton is None:
            terms = tuple(Term(int(u), self.options(int(u)), 0, False) for u in cover) + (None,) * hidden
        else:
            terms = tuple(Term(int(u), self.options(int(u)), 0, False, geo=skeleton[i][2])
                          for i, u in enumerate(cover)) + (None,) * hidden
            self.birth_plan = {len(cover) + j: skeleton[len(cover) + j] for j in range(hidden)}
        states = [(terms, fam, hidden, [])]
        order = order or self.order
        for grp in order:
            new, count = [], 0
            for st in states:
                terms_, fam_, unborn_, _ = st
                born = [i for i, t in enumerate(terms_) if t is not None]
                if len(grp) > 1 and unborn_ == 0 and self.pinned_mod1(fam_, born):
                    stats["joint_groups"] += 1
                    sols = self.solve_point_group(st, grp, stats)
                    count += len(sols)
                    new += sols
                    continue
                cur = [st]
                for x in grp:
                    nxt = []
                    for s2 in cur:
                        nxt += self.solve_point_group(s2, [x], stats)
                    cur = nxt
                    count += len(nxt)
                new += cur
            stats["point_solutions"].append(count)
            states = new
            stats["births"] = sum(len(s[3]) for s in states)
            self.log(f"  points {grp}: {count} solutions, {len(states)} states")
            if not states:
                break
        hits = []
        stats["final_states"] = len(states)
        stats["disagreements"] = dict(DISAGREEMENTS)
        for terms_, fam_, unborn_, born_at in states:
            if unborn_:
                stats["unborn_dropped"] += 1
                continue
            vecs = [t.vector(self.n2) for t in terms_]
            d = fam_.coefficients(self.rng)
            h = self.confirm_helper.confirm(vecs, list(d), fam_.kappa)
            h["born_at"] = born_at
            hits.append(h)
        hits = dc.DickeSliceMatcher._dedupe(hits)
        stats["hits"] = len(hits)
        stats["seconds"] = time.time() - t0
        return hits, stats

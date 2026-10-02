"""Two-pass matcher for Pauli-related covers (NOTES.md, section 7).

The coordinate-by-coordinate matcher of hidden_match.py enumerates, at every
point x of F_2^3, the 64 phased Pauli translates of every term and keeps
every solution of the slice equation. When the cover states are Pauli
translates of one another (the four basis states of W_4, or pairs of
translates in the 3-covers of W_4 that carry the known rank-4
decompositions of W_7), a coordinate equation has hundreds of cancelling
solutions that differ only in where and with which phase a pair of terms
cancels, and the product over the coordinates does not close within any
cap (section 6.2).

This module separates the geometry of a decomposition from its phases, and
within the geometry the presence pattern from the positions.

Presence. Every term is a stabilizer state, so along the sliced qubits it
is nonzero exactly on a flat of F_2^3: a subspace W_i for a visible term,
an affine flat F_h missing 000 for a hidden one. At a point x the set T(x)
of present terms must admit cosets (see below) whose pointwise sums can be
balanced, a table over the subsets of the terms; for the four basis
states of W_4 this is the parity condition |T(x)| odd at weight one and
even at weight two or three, which leaves 192 of the 16^4 patterns.

Positions. At every x in its flat a term's slice is supported on a coset
B + a(x) of the direction space of its base support B, with a affine on
the flat. The position pass enumerates, point by point in the interleaved
order, only the coset of every present term (2^{4 - dim B} choices at a
new basis offset, determined inside the span), and prunes with the
pointwise necessary condition: at every position y of F_2^4 the set S(y)
of terms whose coset contains y must admit fourth-root phases with
sum_{i in S(y)} c_i omega_i = rhs_x(y). With the visible coefficients
pinned this is a table over the 16 subsets. The hidden coefficient is
unknown but constrained: at every position of the hidden coset it equals
rhs - sum_{S(y)} c_i omega_i up to a fourth root, a finite universe U of
values determined by the cover, so the hidden term carries the set of
values of U still admissible (a bit mask), intersected at every position
it occupies, and dies when the set empties. A hidden term is born at the
first point of its flat as a support flat B that contains every position
the visible terms cannot balance, lies inside the positions some term or
the right hand side occupies, and leaves an admissible coefficient.

Families. When the cover's coefficient family has a parameter (the
repeated multisets (a, a, b) and the dependent 3-covers, kappa = 1), the
parameter is branched: a visible group equation sum_S c_i(lambda) omega_i
= r that depends on lambda pins it to one value, so the finite set of
such values over all groups, phases, and right hand sides (with every
coefficient nonzero) is enumerated, each value giving a pinned cover
handled as above, and one generic branch keeps lambda free, in which a
visible group is feasible only when its equation holds identically in
lambda and the hidden coefficient is unconstrained. Every decomposition
lies in exactly one branch.

The result is a list of skeletons (per term: base point, support, coset
at every offset of its flat; per hidden term: birth point and support),
complete in the sense that the skeleton of every decomposition with the
given visible cover is listed.

Phases. HiddenMatcher runs on each skeleton with every option restricted
to the skeleton's coset (4 phases at a basis offset, the pair signs of the
structure lemma at composite offsets), every birth restricted to the
skeleton's support and birth point, and the family pinned to the branch's
parameter value, so the exact solve (Family.restrict mod 65521, over C,
mod 2013265921, then the confirmation against the full target) is
unchanged and the join has no cancelling freedom left.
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
import hidden_match as hm  # noqa: E402
from hidden_match import ABSENT, ANY, INTERLEAVED_ORDER  # noqa: E402
from slice_cover import FOURTH, Family, Field, P1, P2  # noqa: E402

PHASES = [complex(w) for w in FOURTH]


def support_mask(v, tol=1e-9):
    m = 0
    for j in np.flatnonzero(np.abs(v) > tol).tolist():
        m |= 1 << j
    return m


def mask_points(m):
    return [y for y in range(16) if m >> y & 1]


def flat_direction(points):
    """Direction space (sorted nonzero vectors) of an affine flat given by
    its points, or None when the set is not a flat."""
    pts = sorted(points)
    p0 = pts[0]
    dirs = {p ^ p0 for p in pts}
    if not all((a ^ b) in dirs for a in dirs for b in dirs):
        return None
    return sorted(dirs - {0})


def all_flats(n):
    """Every affine flat of F_2^n as a frozenset of its points."""
    out = set()
    dim = 1 << n
    for k in range(n + 1):
        for gens in itertools.combinations(range(1, dim), k):
            span = {0}
            for g in gens:
                span |= {s ^ g for s in span}
            if len(span) != 1 << k:
                continue
            for a in range(dim):
                out.add(frozenset(s ^ a for s in span))
    return sorted(out, key=lambda f: (len(f), sorted(f)))


def _mask(points):
    m = 0
    for y in points:
        m |= 1 << y
    return m


FLATS4 = [_mask(f) for f in all_flats(4)]                                  # 307 support flats
SUBSPACES3 = [frozenset(f - {0}) for f in all_flats(3) if 0 in f]          # 16 flats through 000 (nonzero points)
HIDDEN_FLATS3 = [f for f in all_flats(3) if 0 not in f]                    # 35 flats missing 000


def rkey(z):
    """Hashable key of a right-hand-side value."""
    z = complex(z)
    return (round(z.real, 6), round(z.imag, 6))


ZERO = rkey(0)


def canon_value(z, tol=1e-7):
    """z rotated by a fourth root into arg in [0, pi/2), rounded; None for 0."""
    if abs(z) < tol:
        return None
    for w in PHASES:
        u = z * w
        if u.real > tol and u.imag > -tol:
            return (round(u.real, 6), round(u.imag, 6))
    raise AssertionError(z)


# -------------------------------------------------------------- symmetry --

IDENTITY = (0, 1, 2)
S3 = list(itertools.permutations(range(3)))


def perm_point(x, s):
    """The point of F_2^3 whose bit j (qubit 0 the most significant) is bit
    s[j] of x: the qubit permutation s applied to the sliced qubits."""
    bits = [(x >> 2) & 1, (x >> 1) & 1, x & 1]
    return (bits[s[0]] << 2) | (bits[s[1]] << 1) | bits[s[2]]


def _pattern_key(Ws, Fh):
    return (tuple(tuple(sorted(W)) for W in Ws), None if Fh is None else tuple(sorted(Fh)))


def orbit_representatives(pats):
    """One presence pattern per orbit of the qubit permutations of the three
    sliced qubits (which fix every Dicke slice target, the base point and
    the cover), with one permutation per distinct image: applying them to
    the representative's hits gives the hits of the whole orbit."""
    keys = {_pattern_key(*p): p for p in pats}
    seen, out = set(), []
    for Ws, Fh in pats:
        k = _pattern_key(Ws, Fh)
        if k in seen:
            continue
        images = {}
        for s in S3:
            Ws2 = tuple(frozenset(perm_point(x, s) for x in W) for W in Ws)
            Fh2 = None if Fh is None else frozenset(perm_point(x, s) for x in Fh)
            k2 = _pattern_key(Ws2, Fh2)
            if k2 not in keys:
                raise AssertionError("the presence patterns are not closed under the qubit permutations")
            images.setdefault(k2, s)
            seen.add(k2)
        out.append(((Ws, Fh), list(images.values())))
    return out


def permute_hit(h, s):
    """The hit with the sliced qubits permuted by s (term vectors reshaped
    (8, 16), row x moved to row perm_point(x, s))."""
    if s == IDENTITY:
        return h
    dst = [perm_point(x, s) for x in range(8)]
    out = dict(h)
    terms = []
    for t in h["terms"]:
        T = t.reshape(8, -1)
        T2 = np.empty_like(T)
        T2[dst] = T
        terms.append(T2.ravel())
    out["terms"] = terms
    return out


# ------------------------------------------------------------------ terms --

class GeoTerm:
    """Geometry of one term: base point, base support mask, the flat of
    offsets where it is present, the coset shift at every basis offset,
    and for a hidden term the admissible-coefficient mask over the
    universe. A shift is an element of F_2^4 modulo the direction space of
    the support (any representative)."""

    __slots__ = ("mask0", "dirs", "base", "hidden", "flat", "basis", "bshift", "shifts", "span", "reps", "cand",
                 "mtab")

    def __init__(self, mask0, base, hidden, flat, basis=(), bshift=(), shifts=None, dirs=None, reps=None, cand=None,
                 mtab=None):
        self.mask0, self.base, self.hidden, self.flat = mask0, base, hidden, flat
        self.dirs = flat_direction(mask_points(mask0)) if dirs is None else dirs
        self.basis, self.bshift = tuple(basis), tuple(bshift)
        self.shifts = dict(shifts or {})
        self.span = hm._span_map(self.basis)
        if reps is None:
            full = set(self.dirs) | {0}
            seen, reps = set(), []
            for a in range(16):
                if a in seen:
                    continue
                reps.append(a)
                seen |= {a ^ d for d in full}
        self.reps = reps
        self.cand = cand
        if mtab is None:
            pts = mask_points(mask0)
            mtab = []
            for a in range(16):
                m = 0
                for y in pts:
                    m |= 1 << (y ^ a)
                mtab.append(m)
        self.mtab = mtab

    def mask(self, shift):
        return self.mtab[shift]

    def copy(self, **kw):
        args = dict(mask0=self.mask0, base=self.base, hidden=self.hidden, flat=self.flat, basis=self.basis,
                    bshift=self.bshift, shifts=self.shifts, dirs=self.dirs, reps=self.reps, cand=self.cand,
                    mtab=self.mtab)
        args.update(kw)
        return GeoTerm(**args)

    def options(self, o):
        """[(mask or ABSENT, new_term)] at offset o, following the flat."""
        if o == 0:
            return [(self.mask0, self)]
        if o not in self.flat:
            return [(ABSENT, self)]
        if o in self.span:
            s = 0
            for j in self.span[o]:
                s ^= self.bshift[j]
            sh = dict(self.shifts)
            sh[o] = s
            return [(self.mask(s), self.copy(shifts=sh))]
        out = []
        for a in self.reps:
            sh = dict(self.shifts)
            sh[o] = a
            out.append((self.mask(a), self.copy(basis=self.basis + (o,), bshift=self.bshift + (a,), shifts=sh)))
        return out

    def skeleton(self):
        """(base, mask0, {offset: mask}) over the nonzero offsets of the flat."""
        return (self.base, self.mask0, {o: self.mask(s) for o, s in self.shifts.items()})


# --------------------------------------------------------- coefficients --

class Coefficients:
    """The pointwise feasibility data of one branch: pinned visible
    coefficients (or a generic one-parameter family) and the universe of
    hidden coefficient values."""

    def __init__(self, d0, K, generic, rhs_values=(0, 1)):
        self.d0 = [complex(z) for z in d0]
        self.K = [complex(z) for z in K] if K is not None else None
        self.generic = generic                      # True: lambda free, feasibility identically in lambda
        self.v = len(self.d0)
        self.rhs_values = [complex(r) for r in rhs_values]
        self.tab = {}                               # (rkey, S) -> feasible without the hidden term
        self.sums = {}                              # (rkey, S) -> set of canonical values of r - sum_S c_i w_i
        for r in self.rhs_values:
            for S in range(1 << self.v):
                self._fill(r, S)
        # universe of hidden values: every canonical r - sum_S c_i w_i over the pinned branch
        vals = set()
        if not generic:
            for key, s in self.sums.items():
                vals |= s
        self.universe = sorted(vals)
        self.uindex = {u: j for j, u in enumerate(self.universe)}
        self.words = max(1, (len(self.universe) + 62) // 63)
        self.full = (1 << len(self.universe)) - 1 if self.universe else 0
        self.htab = {}                              # (r, S) -> mask of universe values u with c_h = u w feasible
        if not generic:
            for key, s in self.sums.items():
                m = 0
                for u in s:
                    m |= 1 << self.uindex[u]
                self.htab[key] = m

    def _fill(self, r, S):
        key = rkey(r)
        idx = [i for i in range(self.v) if S >> i & 1]
        ok, sums = False, set()
        if not idx:
            ok = abs(r) < 1e-7
            if not ok:
                sums.add(canon_value(r))
            self.tab[(key, S)], self.sums[(key, S)] = ok, sums
            return
        for ph in itertools.product(range(4), repeat=len(idx)):
            s0 = sum(self.d0[i] * PHASES[p] for i, p in zip(idx, ph))
            if self.generic:
                sK = sum(self.K[i] * PHASES[p] for i, p in zip(idx, ph))
                if abs(sK) > 1e-7:
                    continue                         # would pin lambda: not this branch
            z = r - s0
            if abs(z) < 1e-7:
                ok = True
            elif not self.generic:
                sums.add(canon_value(z))
        self.tab[(key, S)], self.sums[(key, S)] = ok, sums

    def hidden_feasible_mask(self, r, S):
        """Universe mask of hidden values that balance position (r, S)."""
        return self.htab[(r, S)]


def parameter_values(fam, v, rhs_values=(0, 1)):
    """The finite set of parameter values a visible group can pin (kappa =
    1): for every nonempty subset S, phases and right hand side r with
    sum_S K_i w_i != 0, lambda = (r - sum_S d0_i w_i) / sum_S K_i w_i, in
    C, F_P1 and F_P2 from the same (S, w, r); values making a visible
    coefficient vanish are dropped."""
    (d1, K1), (d2, K2), (dC, KC) = fam.parts
    F1, F2 = Field(P1), Field(P2)
    out = {}
    for S in range(1, 1 << v):
        idx = [i for i in range(v) if S >> i & 1]
        for ph in itertools.product(range(4), repeat=len(idx)):
            sK = sum(KC[i, 0] * PHASES[p] for i, p in zip(idx, ph))
            if abs(sK) < 1e-7:
                continue
            for r in rhs_values:
                lamC = (r - sum(dC[i] * PHASES[p] for i, p in zip(idx, ph))) / sK
                key = (round(lamC.real, 6), round(lamC.imag, 6))
                if key in out:
                    continue
                coeffs = dC + KC[:, 0] * lamC
                if np.any(np.abs(coeffs[:v]) < 1e-7):
                    continue
                lam = []
                for (d, K), F in (((d1, K1), F1), ((d2, K2), F2)):
                    ri = complex(r)
                    if abs(ri.real - round(ri.real)) > 1e-9 or abs(ri.imag - round(ri.imag)) > 1e-9:
                        raise ValueError("parameter branching needs Gaussian-integer right-hand sides")
                    rf = (int(round(ri.real)) + int(round(ri.imag)) * int(F.i)) % F.p
                    num = (rf - sum(int(d[i]) * int(F.ipow[p]) for i, p in zip(idx, ph))) % F.p
                    den = sum(int(K[i, 0]) * int(F.ipow[p]) for i, p in zip(idx, ph)) % F.p
                    if den == 0:
                        lam = None
                        break
                    lam.append((num * int(F.inv(np.array([den]))[0])) % F.p)
                if lam is None:
                    raise AssertionError("a parameter value pinned over C is not pinned mod p")
                out[key] = (lamC, lam[0], lam[1])
    return list(out.values())


def pin_family(fam, lamC, lam1, lam2):
    """The family with its one parameter fixed."""
    (d1, K1), (d2, K2), (dC, KC) = fam.parts
    return Family([((d1 + K1[:, 0] * lam1) % P1, np.zeros((len(d1), 0), dtype=np.int64)),
                   ((d2 + K2[:, 0] * lam2) % P2, np.zeros((len(d2), 0), dtype=np.int64)),
                   (dC + KC[:, 0] * lamC, np.zeros((len(dC), 0), dtype=complex))])


# ------------------------------------------------------------- skeletons --

class Skeletons:
    """Geometric pass: the skeletons of every decomposition of the geometry's
    target with the given visible cover at 000 and `hidden` hidden terms
    (hidden <= 1), grouped by coefficient branch."""

    def __init__(self, enum, order=None, verbose=False, max_states=2_000_000, use_symmetry=True):
        self.E = enum
        self.geom = enum.geom
        self.use_symmetry = use_symmetry
        self.order = order or INTERLEAVED_ORDER
        self.points = [x for grp in self.order for x in grp]
        self.verbose = verbose
        self.max_states = max_states
        self.helper = hm.HiddenMatcher.__new__(hm.HiddenMatcher)
        self.helper.E = enum
        self.set_target(self.geom.table)

    def set_target(self, table):
        """The (8, 16) table of slice targets (complex or integer)."""
        self.R = np.asarray(table)
        self.rhs_key = [[rkey(self.R[x, y]) for y in range(16)] for x in range(8)]
        self.rhs_mask = [_mask(y for y in range(16) if abs(self.R[x, y]) > 1e-9) for x in range(8)]
        self.rhs_values = sorted({rkey(z) for z in self.R[1:].ravel()})
        self.rhs_values = [complex(a, b) for a, b in self.rhs_values]

    def log(self, msg):
        if self.verbose:
            print(msg, flush=True)

    # ------------------------------------------------------------ presence --
    def presence_table(self, gterms, co):
        """ok[x][T] for the subsets T of the visible terms: whether cosets of
        the terms in T exist whose positions are all feasible at the point
        x without the hidden term."""
        v = len(gterms)
        out = {}
        for x in range(1, 8):
            rhs = self.rhs_key[x]
            row = [False] * (1 << v)
            for T in range(1 << v):
                born = [i for i in range(v) if T >> i & 1]
                opts = [[gterms[i].mask(a) for a in gterms[i].reps] for i in born]
                for combo in itertools.product(*opts):
                    good = True
                    for y in range(16):
                        S = 0
                        for j, i in enumerate(born):
                            if combo[j] >> y & 1:
                                S |= 1 << i
                        if not co.tab[(rhs[y], S)]:
                            good = False
                            break
                    if good:
                        row[T] = True
                        break
            out[x] = row
        return out

    def presence_patterns(self, v, hidden, ptable):
        """Every (W_1..W_v, F_h) with the presence condition at every point:
        without a hidden term ok[x][T(x)]; with one, T(x) may also include
        the hidden term, in which case the only exclusion is the hidden
        term alone against a zero right hand side."""
        pats = []
        hflats = HIDDEN_FLATS3 if hidden else [None]
        zero_rhs = {x for x in range(1, 8) if not self.rhs_mask[x]}
        for Ws in itertools.product(SUBSPACES3, repeat=v):
            base_T = {x: sum(1 << i for i in range(v) if x in Ws[i]) for x in range(1, 8)}
            for Fh in hflats:
                good = True
                for x in range(1, 8):
                    T = base_T[x]
                    if Fh is not None and x in Fh:
                        if T == 0 and x in zero_rhs:
                            good = False
                            break
                        continue
                    if not ptable[x][T]:
                        good = False
                        break
                if good:
                    pats.append((Ws, Fh))
        return pats

    # ------------------------------------------------------------------ run --
    def branches(self, cover, hidden):
        """[(Family or None for the cover's own, Coefficients)]: one pinned
        branch per parameter value and a generic branch when kappa = 1, a
        single pinned branch when kappa = 0."""
        v = len(cover)
        fam = self.helper.initial_family(cover, hidden)
        if fam is None:
            return None, []
        dC, KC = fam.parts[2]
        kappa = KC.shape[1] - hidden
        if kappa == 0:
            return fam, [(None, Coefficients(dC[:v], None, False, self.rhs_values))]
        if kappa > 1:
            raise ValueError(f"the skeleton pass handles families with at most one parameter, found {kappa}")
        # the visible parameter is the column with support on the visible positions
        cols = [j for j in range(KC.shape[1]) if np.abs(KC[:v, j]).sum() > 1e-9]
        assert len(cols) == 1
        j = cols[0]
        vis = Family([(fam.parts[0][0][:v], fam.parts[0][1][:v, [j]]), (fam.parts[1][0][:v], fam.parts[1][1][:v, [j]]),
                      (dC[:v], KC[:v, [j]])])
        out = []
        for lamC, lam1, lam2 in parameter_values(vis, v, self.rhs_values):
            pf = pin_family(vis, lamC, lam1, lam2)
            full = self._extend(pf, hidden)
            out.append((full, Coefficients(pf.parts[2][0], None, False, self.rhs_values)))
        out.append((fam, Coefficients(dC[:v], KC[:v, j], True, self.rhs_values)))
        return fam, out

    @staticmethod
    def _extend(fam, hidden):
        """A visible family extended by one free column per hidden term."""
        parts = []
        for d0, K in fam.parts:
            v = len(d0)
            d0e = np.concatenate([d0, np.zeros(hidden, dtype=d0.dtype)])
            Ke = np.zeros((v + hidden, K.shape[1] + hidden), dtype=K.dtype)
            Ke[:v, :K.shape[1]] = K
            for j in range(hidden):
                Ke[v + j, K.shape[1] + j] = 1
            parts.append((d0e, Ke))
        return Family(parts)

    def run(self, cover, hidden):
        """[(family, skeletons)] per branch, and stats."""
        t0 = time.time()
        if hidden > 1:
            raise ValueError("the skeleton pass handles at most one hidden term")
        v = len(cover)
        fam, branches = self.branches(cover, hidden)
        stats = {"branches": len(branches), "presence_patterns": 0, "point_states": [0] * 7, "skeletons": 0,
                 "refused": fam is None, "seconds": 0.0}
        if fam is None:
            return [], stats
        gbase = [GeoTerm(support_mask(self.E.C[:, int(u)]), 0, False, frozenset()) for u in cover]
        out = []
        stats["orbit_representatives"] = 0
        for bfam, co in branches:
            ptable = self.presence_table(gbase, co)
            pats = self.presence_patterns(v, hidden, ptable)
            stats["presence_patterns"] += len(pats)
            pats = orbit_representatives(pats) if self.use_symmetry else [(p, [IDENTITY]) for p in pats]
            stats["orbit_representatives"] += len(pats)
            skeletons = []
            for np_, ((Ws, Fh), perms) in enumerate(pats):
                if self.verbose and np_ and np_ % 100 == 0:
                    self.log(f"    pattern {np_} of {len(pats)}: {len(skeletons)} skeletons so far, "
                             f"states per point {stats['point_states']}, {time.time() - t0:.0f}s")
                terms = tuple(g.copy(flat=W) for g, W in zip(gbase, Ws))
                if hidden:
                    birth = min(Fh, key=self.points.index)
                    terms = terms + ((birth, frozenset(x ^ birth for x in Fh)),)      # unborn marker
                states = [terms]
                for k, x in enumerate(self.points):
                    new = []
                    for st in states:
                        new += self.solve_point(st, x, co)
                        if len(new) > self.max_states:
                            raise AssertionError(f"{len(new)} geometric states at point {x}")
                    states = new
                    stats["point_states"][k] += len(states)
                    if not states:
                        break
                for st in states:
                    skeletons.append((tuple(t.skeleton() for t in st), perms))
            stats["skeletons"] += len(skeletons)
            out.append((bfam, skeletons))
            self.log(f"  branch {'generic' if co.generic else [round(abs(z), 4) for z in co.d0]}: "
                     f"{len(pats)} presence patterns, {len(skeletons)} skeletons")
        stats["seconds"] = time.time() - t0
        self.log(f"  {stats['skeletons']} skeletons, states per point {stats['point_states']}, {stats['seconds']:.1f}s")
        return out, stats

    def presence_skeletons(self, cover, hidden):
        """[(family, [(pseudo-skeleton, perms)])] per branch with only the
        presence pattern fixed: every present offset carries ANY, the
        hidden term its birth point and no support."""
        t0 = time.time()
        if hidden > 1:
            raise ValueError("at most one hidden term")
        v = len(cover)
        fam, branches = self.branches(cover, hidden)
        stats = {"branches": len(branches), "presence_patterns": 0, "orbit_representatives": 0, "skeletons": 0,
                 "refused": fam is None, "seconds": 0.0, "point_states": []}
        if fam is None:
            return [], stats
        gbase = [GeoTerm(support_mask(self.E.C[:, int(u)]), 0, False, frozenset()) for u in cover]
        out = []
        for bfam, co in branches:
            ptable = self.presence_table(gbase, co)
            pats = self.presence_patterns(v, hidden, ptable)
            stats["presence_patterns"] += len(pats)
            pats = orbit_representatives(pats) if self.use_symmetry else [(p, [IDENTITY]) for p in pats]
            stats["orbit_representatives"] += len(pats)
            sks = []
            for (Ws, Fh), perms in pats:
                sk = [(0, g.mask0, {o: ANY for o in W}) for g, W in zip(gbase, Ws)]
                if hidden:
                    birth = min(Fh, key=self.points.index)
                    sk.append((birth, None, {x ^ birth: ANY for x in Fh if x != birth}))
                sks.append((tuple(sk), perms))
            stats["skeletons"] += len(sks)
            out.append((bfam, sks))
        stats["seconds"] = time.time() - t0
        return out, stats

    # ---------------------------------------------------------------- point --
    def solve_point(self, terms, x, co):
        n = len(terms)
        born = [i for i, t in enumerate(terms) if isinstance(t, GeoTerm)]
        unborn = [i for i in range(n) if i not in born]
        rhs = self.rhs_key[x]
        per_term = [terms[i].options(x ^ terms[i].base) for i in born]
        hid = [i for i in born if terms[i].hidden]
        vis = [i for i in born if not terms[i].hidden]
        birth_here = [i for i in unborn if terms[i][0] == x]
        out = []
        rmask = self.rhs_mask[x]
        # pure-Python product: the presence pattern leaves one option for most terms
        for combo in itertools.product(*per_term):
            masks = [m if m != ABSENT else 0 for m, _ in combo]
            hmask = 0
            hpos = None
            union = rmask
            for j, i in enumerate(born):
                union |= masks[j]
                if terms[i].hidden:
                    hmask, hpos = masks[j], j
            good = True
            req = occ = 0
            cand = None if hpos is None else terms[hid[0]].cand
            for y in mask_points(union):
                S = 0
                for j, i in enumerate(born):
                    if not terms[i].hidden and masks[j] >> y & 1:
                        S |= 1 << i
                r = rhs[y]
                if hmask >> y & 1:
                    if co.generic:
                        if S == 0 and r == ZERO:
                            good = False
                            break
                    else:
                        cand &= co.htab[(r, S)]
                        if not cand:
                            good = False
                            break
                    continue
                f = co.tab[(r, S)]
                if birth_here:
                    if not f:
                        req |= 1 << y
                    if S or r != ZERO:
                        occ |= 1 << y
                elif not f:
                    good = False
                    break
            if not good:
                continue
            new = list(terms)
            for j, i in enumerate(born):
                new[i] = combo[j][1]
            if hpos is not None and not co.generic:
                new[hid[0]] = new[hid[0]].copy(cand=cand)
            if not birth_here:
                out.append(tuple(new))
                continue
            # the hidden term is born here with a support flat B, req <= B <= occ,
            # and an admissible coefficient over every position of B
            slot = birth_here[0]
            _, hflat = terms[slot]
            hsums = None if co.generic else {}
            for B in FLATS4:
                if (B & req) != req or (B & ~occ):
                    continue
                c = co.full
                if not co.generic:
                    for y in mask_points(B):
                        S = 0
                        for j, i in enumerate(born):
                            if masks[j] >> y & 1:
                                S |= 1 << i
                        c &= co.htab[(rhs[y], S)]
                        if not c:
                            break
                    if not c:
                        continue
                nb = list(new)
                nb[slot] = GeoTerm(B, x, True, hflat, cand=c)
                out.append(tuple(nb))
        return out


# ----------------------------------------------------------------- phases --

class PhaseSolver:
    """The phase pass for a branch with pinned coefficients: on a skeleton,
    every term's class options at a basis offset are the codes whose
    support is the skeleton's coset, at a composite offset the class
    product with one free sign per basis pair (the structure lemma); the
    slice equation at a point is checked position by position over the
    union of the cosets in floating point (sums of at most four Gaussian
    rationals, decided at 1e-7), and a hidden term is born at its point
    when the residual is a phased dictionary state with the skeleton's
    support. Every complete assignment is confirmed exactly by
    DickeSliceMatcher.confirm (floating point and mod 2013265921)."""

    def __init__(self, matcher, order=None):
        self.M = matcher
        self.E = matcher.E
        self.points = [x for grp in (order or INTERLEAVED_ORDER) for x in grp]
        self.RC = matcher.RC
        self.tol = 1e-7

    def term_plan(self, o, base, offsets_masks):
        """Per present offset (processing order) the basis structure:
        (offset, kind, data): kind 'b' with the code list for the coset,
        kind 'c' with (bits, pairs)."""
        plan, basis, span = [], [], {0: ()}
        by_mask = {}
        for c in range(o.absent):
            by_mask.setdefault(int(o.masks[c]), []).append(c)
        for x in self.points:
            off = x ^ base
            if off == 0 or off not in offsets_masks:
                continue
            want = offsets_masks[off]
            if off in span:
                bits = span[off]
                plan.append((off, "c", bits, list(itertools.combinations(bits, 2))))
            else:
                j = len(basis)
                basis.append(off)
                for s, bs in list(span.items()):
                    span[s ^ off] = bs + (j,)
                plan.append((off, "b", by_mask.get(want, []), j))
        pairs = list(itertools.combinations(range(len(basis)), 2))
        return plan, len(basis), pairs

    def options(self, o, plan_item, bcodes, signs, pair_index):
        """[(code, bcodes, signs)] at one plan item."""
        if plan_item[1] == "b":
            _, _, codes, j = plan_item
            return [(c, bcodes + (c,), signs) for c in codes]
        _, _, bits, pairs = plan_item
        free = [p for p in pairs if signs[pair_index[p]] is None]
        out = []
        base_code = bcodes[bits[0]]
        prod = o.prod_list
        for a in bits[1:]:
            ka, la = divmod(base_code, 4)
            kb, lb = divmod(bcodes[a], 4)
            kc, l = prod[ka][kb]
            base_code = 4 * kc + (la + lb + l) % 4
        for sg in itertools.product((0, 1), repeat=len(free)):
            s2 = list(signs)
            for p, v in zip(free, sg):
                s2[pair_index[p]] = v
            c = base_code
            if sum(s2[pair_index[p]] for p in pairs) % 2:
                c = 4 * (c // 4) + (c % 4 + 2) % 4
            out.append((c, bcodes, tuple(s2)))
        return out

    def run(self, cover, hidden, skeleton, fam):
        """Hits (confirmed dicts) for one skeleton and a pinned family."""
        v = len(cover)
        dC = fam.parts[2][0]
        opts = [self.M.options(int(u)) for u in cover]
        plans = []
        for i, u in enumerate(cover):
            base, _, om = skeleton[i]
            plans.append(self.term_plan(opts[i], base, om))
        hplan = None
        if hidden:
            hb, hB, hom = skeleton[v]
        # state: per visible term (bcodes, signs, codes dict), hidden: None or (idx, o, plan, bcodes, signs, codes, c_h)
        states = [([((), tuple([None] * len(pairs)), {}) for _, _, pairs in plans], None)]
        plan_pos = [0] * v
        for x in self.points:
            rhs = self.RC[x]
            items = []
            for i in range(v):
                plan, nb, pairs = plans[i]
                p = plan_pos[i]
                if p < len(plan) and plan[p][0] == (x ^ skeleton[i][0]):
                    items.append((i, plan[p]))
                    plan_pos[i] += 1
            new = []
            for vis, hid in states:
                # visible options
                per = []
                for i, item in items:
                    bcodes, signs, codes = vis[i]
                    pidx = {p: k for k, p in enumerate(plans[i][2])}
                    per.append([(i, c, b2, s2) for c, b2, s2 in self.options(opts[i], item, bcodes, signs, pidx)])
                # hidden options (born, present at this point?)
                hopts = None
                if hid is not None:
                    hidx, ho, hpl, hpos, hbc, hsg, hcodes, ch = hid
                    if hpos < len(hpl[0]) and hpl[0][hpos][0] == (x ^ hb):
                        pidx = {p: k for k, p in enumerate(hpl[2])}
                        hopts = [(c, b2, s2) for c, b2, s2 in self.options(ho, hpl[0][hpos], hbc, hsg, pidx)]
                sizes = [len(pp) for pp in per] + ([len(hopts)] if hopts is not None else [])
                if any(s == 0 for s in sizes):
                    continue
                # vectorised sums over the product of options
                acc = np.zeros(tuple(sizes) + (16,), dtype=complex)
                for j, pp in enumerate(per):
                    i = pp[0][0]
                    V = np.array([opts[i].vecs[c] for _, c, _, _ in pp]) * dC[i]
                    acc = acc + V.reshape([len(pp) if k == j else 1 for k in range(len(sizes))] + [16])
                if hopts is not None:
                    V = np.array([ho.vecs[c] for c, _, _ in hopts]) * ch
                    acc = acc + V.reshape([len(hopts) if k == len(per) else 1 for k in range(len(sizes))] + [16])
                res = rhs[None] - acc.reshape(-1, 16) if sizes else (rhs - acc)[None]
                births = None
                if hid is None and hidden and x == hb:
                    births = self.births(res, hB)
                    good = np.flatnonzero([b is not None for b in births])
                else:
                    good = np.flatnonzero(np.abs(res).max(axis=1) < self.tol)
                for g in good.tolist():
                    combo = np.unravel_index(g, tuple(sizes)) if sizes else ()
                    vis2 = list(vis)
                    for j, pp in enumerate(per):
                        i, c, b2, s2 = pp[combo[j]]
                        codes = dict(vis[i][2])
                        codes[x ^ skeleton[i][0]] = c
                        vis2[i] = (b2, s2, codes)
                    if hopts is not None:
                        c, b2, s2 = hopts[combo[len(per)]]
                        codes = dict(hcodes)
                        codes[x ^ hb] = c
                        hid2 = (hidx, ho, hpl, hpos + 1, b2, s2, codes, ch)
                    elif births is not None:
                        hidx2, ch2 = births[g]
                        ho2 = self.M.options(hidx2)
                        hpl2 = self.term_plan(ho2, hb, hom)
                        hid2 = (hidx2, ho2, hpl2, 0, (), tuple([None] * len(hpl2[2])), {}, ch2)
                    else:
                        hid2 = hid
                    new.append((vis2, hid2))
            states = new
            if not states:
                return []
        hits = []
        for vis, hid in states:
            if hidden and hid is None:
                continue
            vecs, coeffs = [], []
            for i in range(v):
                t = np.zeros((8, 16), dtype=complex)
                t[skeleton[i][0]] = opts[i].u
                for off, c in vis[i][2].items():
                    t[skeleton[i][0] ^ off] = opts[i].vecs[c]
                vecs.append(t.ravel())
                coeffs.append(dC[i])
            if hidden:
                hidx, ho, hpl, hpos, hbc, hsg, hcodes, ch = hid
                t = np.zeros((8, 16), dtype=complex)
                t[hb] = ho.u
                for off, c in hcodes.items():
                    t[hb ^ off] = ho.vecs[c]
                vecs.append(t.ravel())
                coeffs.append(ch)
            h = self.M.confirm_helper.confirm(vecs, list(coeffs), 0)
            h["born_at"] = [(hb, int(hid[0]))] if hidden else []
            hits.append(h)
        return hits

    def births(self, res, B):
        """Per residual row: (dictionary index, coefficient) when the row is a
        nonzero multiple of a dictionary state with support mask B, else
        None."""
        out = []
        nz = np.abs(res) > self.tol
        masks = (nz.astype(np.int64) * (1 << np.arange(16))[None, :]).sum(axis=1)
        for k in range(res.shape[0]):
            if masks[k] != B:
                out.append(None)
                continue
            row = res[k]
            first = np.flatnonzero(nz[k])[0]
            scal = row[first]
            w = row / scal
            codes = np.zeros(16, dtype=np.int8)
            for cc, val in enumerate([1, 1j, -1, -1j], start=1):
                codes[np.abs(w - val) < 1e-6] = cc
            if np.count_nonzero(codes) != nz[k].sum():
                out.append(None)
                continue
            idx = self.E.lookup.get(codes.tobytes())
            out.append(None if idx is None else (int(idx), complex(scal)))
        return out


# --------------------------------------------------------------- matcher --

class PauliMatcher:
    """Skeletons followed by the phase pass; the interface of HiddenMatcher.run."""

    def __init__(self, enum, verbose=False, seed=31, order=None, mode="skeleton"):
        self.E = enum
        self.S = Skeletons(enum, order=order, verbose=verbose)
        self.M = hm.HiddenMatcher(enum, verbose=False, seed=seed, order=order)
        self.P = PhaseSolver(self.M, order=order)
        self.verbose = verbose
        # "skeleton": the two-pass matcher; "presence": the pattern alone with the
        # exact solver on free cosets (measured 20 times slower on hidden bases, kept for comparison)
        self.mode = mode

    def run(self, cover, hidden):
        t0 = time.time()
        if self.mode == "presence":
            branches, gstats = self.S.presence_skeletons(cover, hidden)
        else:
            branches, gstats = self.S.run(cover, hidden)
        stats = {"cover": tuple(int(c) for c in cover), "hidden": hidden, "refused": gstats.get("refused", False),
                 "branches": gstats.get("branches"), "presence_patterns": gstats.get("presence_patterns"),
                 "skeletons": gstats.get("skeletons"), "geometry_seconds": gstats.get("seconds"),
                 "phase_states": 0, "hits": 0, "seconds": 0.0, "kappa": None, "generic_skeletons": 0}
        hits = []
        for bfam, skeletons in branches:
            fam = bfam if bfam is not None else self.M.initial_family(cover, hidden)
            pinned = fam.parts[2][1].shape[1] == hidden
            for sk, perms in skeletons:
                if pinned and self.mode != "presence":
                    h = self.P.run(cover, hidden, sk, fam)
                    stats["kappa"] = 0
                    stats["phase_states"] += len(h)
                else:
                    stats["generic_skeletons"] += 1
                    h, st = self.M.run(cover, hidden, skeleton=sk, fam=bfam)
                    stats["kappa"] = st["kappa"]
                    stats["phase_states"] += st["final_states"]
                for s in perms:
                    hits += [permute_hit(x, s) for x in h]
        hits = dc.DickeSliceMatcher._dedupe(hits)
        stats["hits"] = len(hits)
        stats["seconds"] = time.time() - t0
        if self.verbose:
            print(f"  {stats['skeletons']} skeletons, {stats['phase_states']} phase states, {len(hits)} hits, "
                  f"{stats['seconds']:.1f}s", flush=True)
        return hits, stats

"""Flat matcher for the hidden-term stages of the rank-5 exclusion at D(7,2)
(RANK5_DESIGN.md sections 2.4 and 8; NOTES.md 8.15).

Setting as in hidden_match.py: D(7,2) sliced along three qubits at 000, a
visible cover at 000 (a multiset of dictionary states) and h hidden terms.
Here the flats of the hidden terms are PARAMETERS of the run (the public
T^5 and N^4 pipelines do the same): `run(cover, flats)` enumerates every
decomposition whose hidden term j is nonzero exactly on the affine flat
flats[j] of F_2^3 (a flat missing 000, one of 35). Running every multiset
of flats, one per orbit of the permutations of the three sliced qubits
(they fix 000, the slice targets, and the cover), covers every
decomposition with that visible cover.

Point order. Each state chooses its next point among the unprocessed
ones: the points where no unborn hidden term and no ghost copy is present
first (solved jointly in the interleaved groups [4], [2, 6], [1, 5, 3, 7]
restricted to such points when the family is pinned), then the point
with the fewest fresh terms (a hidden term is "fresh" at the first
processed point of its flat, where it is born). Two terms are fresh at one
point only when their flats coincide on the unprocessed points, three
only when all three flats are the same flat.

Births. One fresh term: the residual after the born terms is a dictionary
state (lookup mod 65521 on two functionals, `_birth1`; the pencil path
with a one-parameter family). Two fresh terms: the residual lies in the
span of two dictionary states (the pair kernel `_birth2`, distinct states
or two copies of one state with a free split), or the residual is ZERO: a
cancelling pair, two copies of one unknown state b with coefficients c
and -c, born as a GHOST. Three fresh terms are not solved (Undecided); the
order never produces them on the bases of this run, since the matcher
chooses points with fewer fresh terms first and three fresh terms need
three equal flats.

Ghosts. A ghost is a cancelling group (pair or triple) of copies of one
unknown dictionary state b, born at a point y (a hidden first point, or
000 for the stage C classes T_3 + (b, b), (a, a, c) + (b, b), T_2 +
(b, b, b), where the copies are visible with coefficients summing to zero
at 000; `ghost=` gives their flats through 000). At every later point the
copies present contribute phased Pauli translates of b: at a point where
their sum is zero the ghost continues (the point is recorded as pending);
at the first point x where the residual R after the other terms is
nonzero, R must have at most g nonzero coordinates in the orthogonal basis
of the 16 Pauli translates of some orbit (g the copies present), which is
decided for every orbit at once from the inner products mod 65521 (a
coordinate that is zero mod 65521 but nonzero over Q(i) only enlarges the
candidate set). For every candidate orbit the copies are instantiated:
b ranges over the 16 members of the orbit, the present copies are assigned
Pauli classes relative to b (every class with a nonzero coordinate gets a
copy, a class with zero coordinate may hold two or more copies that
cancel), phases are enumerated, and the slice equation at x is imposed
exactly on the coefficient family (Family.restrict in F_65521, C,
F_2013265921); at every pending point the copies present are given equal
classes with phases whose weighted sum vanishes, again by an exact
restriction; from then on the copies are ordinary terms of the Term model.
A ghost never revealed means identical copies (a dependent term set) and
is dropped. A ghost cannot be created or revealed at a point where another
term is fresh (Undecided; avoided by the order).

Same-support restriction (filter F3 of RANK5_DESIGN.md): with
`same_support=True` the two hidden terms are required to have equal
supports at every point (equal flats and equal cosets), the class to
which the depth theorem reduces the low-depth H3 bases; it is a filter on
the candidates of every point, so it only removes solutions.

Every candidate is decided exactly as in hidden_match.py, every hit is
confirmed against D(7,2) in floating point and mod 2013265921, and
dicke_cover.genuine(h, 5) decides whether it is a rank-5 decomposition.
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
from hidden_match import ABSENT, ANY, INTERLEAVED_ORDER, ALL_POINTS, Term  # noqa: E402
from slice_cover import P1, P2, _canon_rows, patterns  # noqa: E402

N2, DIM = 4, 16
ORDER_INDEX = {x: k for k, x in enumerate(ALL_POINTS)}
STATE_CAP = 200_000


class Undecided(Exception):
    """A configuration the matcher does not solve (recorded as undecided)."""


class Ghost:
    """A cancelling group of copies of one unknown state."""

    __slots__ = ("slots", "base", "flats", "pending")

    def __init__(self, slots, base, flats, pending=()):
        self.slots = tuple(slots)                  # family slots of the copies
        self.base = base                           # the point where the copies cancel first (000 or a hidden point)
        self.flats = tuple(frozenset(f) for f in flats)   # points where each copy is present (base included)
        self.pending = tuple(pending)              # later points where the copies present cancelled

    def present(self, x):
        return [j for j, f in enumerate(self.flats) if x in f]

    def with_pending(self, x):
        return Ghost(self.slots, self.base, self.flats, self.pending + (x,))


class State:
    __slots__ = ("terms", "fam", "ghost", "done")

    def __init__(self, terms, fam, ghost, done):
        self.terms, self.fam, self.ghost, self.done = tuple(terms), fam, ghost, frozenset(done)


def pauli_orbits(E):
    """Orbit id per dictionary state and the (n_orbits, 16) member table of
    the Pauli orbits (images under the single-qubit X and Z), by union-find."""
    N, C = E.N, E.C
    idx = np.arange(DIM)
    parent = np.arange(N)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for q in range(N2):
        bit = 1 << (N2 - 1 - q)
        for M in (C[idx ^ bit, :], C * ((-1.0) ** ((idx >> (N2 - 1 - q)) & 1))[:, None]):
            codes, _ = patterns(M)
            for i in range(N):
                j = E.lookup[codes[i].tobytes()]
                ra, rb = find(i), find(j)
                if ra != rb:
                    parent[ra] = rb
    roots = np.array([find(i) for i in range(N)])
    uniq, orb = np.unique(roots, return_inverse=True)
    members = [[] for _ in uniq]
    for i, o in enumerate(orb):
        members[o].append(i)
    assert {len(m) for m in members} == {DIM}
    return orb, np.array(members, dtype=np.int64)


def flat_offsets(flat, base):
    return [x ^ base for x in flat if x != base]


class FlatMatcher(hm.HiddenMatcher):

    def __init__(self, enum, verbose=False, seed=31, state_cap=STATE_CAP):
        super().__init__(enum, verbose=verbose, seed=seed)
        self.state_cap = state_cap
        t0 = time.time()
        self.orbit_of, self.members = pauli_orbits(enum)
        self.n_orb = self.members.shape[0]
        perm = self.members.reshape(-1)
        codes = np.asarray(enum.codes)
        conj = np.where(codes > 0, ((-(codes - 1)) % 4) + 1, 0).astype(np.int8)
        U1c = self.F1.codes_to_field(conj)
        supp = (codes > 0).sum(axis=1)
        inv = self.F1.inv(supp)
        # rows ordered by orbit member, scaled by 1/<t, t> so that the matmul gives the coordinates
        self.U1c_perm = ((U1c * inv[:, None]) % P1)[perm].astype(np.float64)    # (N, 16)
        self.member_class = {}                                                   # cached per base state
        self.log(f"  orbits: {self.n_orb} Pauli orbits of {DIM}, {time.time() - t0:.1f}s")

    # ------------------------------------------------------------ helpers --
    def geo_of(self, flat, base):
        return {o: ANY for o in flat_offsets(flat, base)}

    def class_members(self, b):
        """For base state b: the orbit index of b and, per option class k
        (0..15), the member index (0..15) of i^l Q_k b within the orbit."""
        if b not in self.member_class:
            o = self.options(b)
            a = int(self.orbit_of[b])
            mem = {int(m): j for j, m in enumerate(self.members[a])}
            cls = []
            for k in range(DIM):
                idx = self.E.index_of_vector(o.vecs[4 * k])
                cls.append(mem[int(idx)])
            self.member_class[b] = (a, cls)
        return self.member_class[b]

    def restrict_linear(self, fam, coeffs, rhs=0):
        """The family restricted by sum_slot coeffs[slot] c_slot = rhs (integers)."""
        r_all = len(fam.parts[0][0])
        Ws, rhss = [], []
        for fld, dt in ((0, np.int64), (1, np.int64), (2, complex)):
            W = np.zeros((1, r_all), dtype=dt)
            for s, v in coeffs.items():
                W[0, s] = v
            Ws.append(W)
            rhss.append(np.array([rhs], dtype=dt))
        return fam.restrict(tuple(Ws), tuple(rhss))

    def apply_code(self, term, o, code):
        """The term with the given code at offset o, or None when the structure
        lemma does not allow it."""
        for c, t2 in term.options(o):
            if c == code:
                return t2
        return None

    # -------------------------------------------------------------- order --
    def next_group(self, st, flats):
        gslots = set(st.ghost.slots) if st.ghost is not None else set()
        unb = [i for i in range(len(flats)) if st.terms[i + self.v] is None and (i + self.v) not in gslots]
        remaining = [x for x in ALL_POINTS if x not in st.done]
        cost = {}
        for x in remaining:
            k = sum(1 for i in unb if x in flats[i])
            g = len(st.ghost.present(x)) if st.ghost is not None else 0
            cost[x] = (k, g)
        free = [x for x in remaining if cost[x] == (0, 0)]
        if free:
            born = [i for i, t in enumerate(st.terms) if t is not None]
            pinned = self.pinned_mod1(st.fam, born)
            for grp in INTERLEAVED_ORDER:
                sub = [x for x in grp if x in free]
                if sub:
                    return (sub if pinned else sub[:1]), (0, 0)
        x = min(remaining, key=lambda p: (sum(cost[p]), ORDER_INDEX[p]))
        return [x], cost[x]


    # ------------------------------------------------------------- chunking --
    CHUNK_LIMIT = 1_500_000

    def chunked(self, fn, opts, *args):
        """fn(opts, *args) -> (cands, births) computed in chunks over the
        options of the largest term when the number of combos would exceed
        CHUNK_LIMIT rows (65^4 residual rows at a point of four free visible
        terms are 2.3 GB otherwise); results are remapped to the full combo."""
        sizes = [len(r1) for _, _, r1, _, _ in opts]
        total = int(np.prod(sizes)) if sizes else 1
        if total <= self.CHUNK_LIMIT or not opts:
            return fn(opts, *args)
        j = int(np.argmax(sizes))
        cands, births = [], []
        for c0 in range(sizes[j]):
            i, jo, r1, r2, rC = opts[j]
            sub = list(opts)
            sub[j] = (i, jo[c0:c0 + 1], r1[c0:c0 + 1], r2[c0:c0 + 1], rC[c0:c0 + 1])
            cs, bs = self.chunked(fn, sub, *args)
            for c, b in zip(cs, bs):
                c = list(c)
                c[j] = c0
                cands.append(tuple(c))
                births.append(b)
        return cands, births

    def residual_rows(self, opts, d1, rhs1):
        """(combo, residual row) pairs in chunks: a generator over blocks
        (combos list, R array) with at most CHUNK_LIMIT rows each."""
        sizes = [len(r1) for _, _, r1, _, _ in opts]
        total = int(np.prod(sizes)) if sizes else 1
        if total <= self.CHUNK_LIMIT or not opts:
            R, sz = self._residuals(opts, d1, rhs1)
            yield [self._decode(j, sz) for j in range(len(R))], R
            return
        j = int(np.argmax(sizes))
        for c0 in range(sizes[j]):
            i, jo, r1, r2, rC = opts[j]
            sub = list(opts)
            sub[j] = (i, jo[c0:c0 + 1], r1[c0:c0 + 1], r2[c0:c0 + 1], rC[c0:c0 + 1])
            for combos, R in self.residual_rows(sub, d1, rhs1):
                out = []
                for c in combos:
                    c = list(c)
                    c[j] = c0
                    out.append(tuple(c))
                yield out, R

    # -------------------------------------------------------------- solve --
    def born_opts(self, st, points):
        opts = []
        for i, t in enumerate(st.terms):
            if t is None:
                continue
            offs = [x ^ t.base for x in points]
            jo = t.joint_options(offs)
            if not jo:
                return None
            rows1 = np.array([np.concatenate([t.o.m1[c] if c != ABSENT else np.zeros(DIM, dtype=np.int64) for c in cs])
                              for cs, _ in jo], dtype=np.int64)
            rows2 = np.array([np.concatenate([t.o.m2[c] if c != ABSENT else np.zeros(DIM, dtype=np.int64) for c in cs])
                              for cs, _ in jo], dtype=np.int64)
            rowsC = np.array([np.concatenate([t.o.vecs[c] if c != ABSENT else np.zeros(DIM, dtype=complex) for c in cs])
                              for cs, _ in jo], dtype=complex)
            opts.append((i, jo, rows1, rows2, rowsC))
        return opts

    def same_support_ok(self, terms, points):
        """With the same-support restriction: the two hidden terms have equal
        supports at every point of the group (both absent or equal masks)."""
        a, b = terms[self.v], terms[self.v + 1]
        if a is None or b is None:
            return True
        for x in points:
            ca, cb = a.codes.get(x ^ a.base), b.codes.get(x ^ b.base)
            ma = -1 if ca is None else int(a.o.masks[ca])
            mb = -1 if cb is None else int(b.o.masks[cb])
            if ma != mb:
                return False
        return True

    def solve_group(self, st, points, flats, stats):
        """New states from the stacked equations at `points` (one point when
        a birth or a ghost is involved)."""
        terms, fam, ghost = st.terms, st.fam, st.ghost
        rhs = tuple(np.concatenate([self.rhs(x)[f] for x in points]) for f in range(3))
        opts = self.born_opts(st, points)
        if opts is None:
            return []
        born = [i for i, t in enumerate(terms) if t is not None]
        x0 = points[0]
        gslots = set(ghost.slots) if ghost is not None else set()
        fresh = [i + self.v for i in range(len(flats))
                 if terms[i + self.v] is None and x0 in flats[i] and (i + self.v) not in gslots]
        gp = ghost.present(x0) if ghost is not None else []
        k, g = len(fresh), len(gp)
        if len(points) > 1:
            assert k == 0 and g == 0
        pinned = self.pinned_mod1(fam, born)
        d1 = fam.parts[0][0]
        done = st.done | set(points)
        out = []
        if g == 0:
            if k == 3:
                raise Undecided(f"three fresh hidden terms at point {x0}")
            # the memo key carries the born terms' base states and base points: option codes are relative
            # to a term's base state, so two states with different hidden states and equal coefficients
            # must not share a candidate list
            sig = (tuple(points), tuple((i, terms[i].idx, terms[i].base, tuple(c for c, _ in jo)) for i, jo, *_ in opts),
                   tuple(int(d1[i]) for i in born) if pinned else None, k)
            if pinned and sig in self.memo:
                cands, births = self.memo[sig]
            elif k == 0:
                cands = self._mitm(opts, d1, rhs[0]) if pinned else self._dense(opts, fam, born, [], rhs[0])
                births = [()] * len(cands)
            elif k == 1:
                cands, births = (self.chunked(self._birth1, opts, d1, rhs[0]) if pinned
                                 else self.chunked(self._birth1_pencil, opts, fam, born, rhs[0]))
            else:
                if not pinned:
                    cands, births = self.chunked(self._birth2_pencil, opts, fam, born, rhs[0])
                else:
                    cands, births = self.chunked(self._birth2, opts, d1, rhs[0])
            if pinned:
                self.memo[sig] = (cands, births)
            stats["candidates"] += len(cands)
            if self.same_support and k == 2:
                keep = [self.dict_masks[b[0]] == self.dict_masks[b[1]] for b in births]
                cands = [c for c, kp in zip(cands, keep) if kp]
                births = [b for b, kp in zip(births, keep) if kp]
            if pinned and cands:
                keep = self._numeric_filter(opts, fam, born, cands, births, rhs[2])
                cands = [c for c, kp in zip(cands, keep) if kp]
                births = [b for b, kp in zip(births, keep) if kp]
            for combo, bth in zip(cands, births):
                cols, new_terms = {}, list(terms)
                for (i, jo, r1, r2, rC), c in zip(opts, combo):
                    cols[i] = (r1[c], r2[c], rC[c])
                    new_terms[i] = jo[c][1]
                for s, v in zip(fresh, bth):
                    cols[s] = (self.E.U1[v], self.E.U2[v], self.E.C[:, v])
                    new_terms[s] = Term(int(v), self.options(int(v)), x0, True, geo=self.geo_of(flats[s - self.v], x0))
                f2 = self.restrict(fam, cols, rhs)
                if f2 is None:
                    continue
                live = [i for i, t in enumerate(new_terms) if t is not None]
                exempt = [i for i in range(len(new_terms)) if i not in live]
                if ghost is not None:
                    exempt += list(ghost.slots)
                if f2.has_zero_coefficient(exempt=exempt):
                    stats["zero_coefficient"] += 1
                    continue
                if self.same_support and not self.same_support_ok(new_terms, points):
                    continue
                out.append(State(new_terms, f2, ghost, done))
            if k == 2:
                # the cancelling pair: zero residual, two copies of an unknown state born as a ghost
                if not pinned:
                    raise Undecided(f"two fresh hidden terms with an unpinned family at point {x0} (ghost)")
                for combos, R in self.residual_rows(opts, d1, rhs[0]):
                    for j in np.flatnonzero(~R.any(axis=1)).tolist():
                        combo = combos[j]
                        cols, new_terms = {}, list(terms)
                        for (i, jo, r1, r2, rC), c in zip(opts, combo):
                            cols[i] = (r1[c], r2[c], rC[c])
                            new_terms[i] = jo[c][1]
                        f2 = self.restrict(fam, cols, rhs)
                        if f2 is None:
                            continue
                        f2 = self.restrict_linear(f2, {fresh[0]: 1, fresh[1]: 1}, 0)
                        if f2 is None:
                            continue
                        gh = Ghost(fresh, x0, [flats[fresh[0] - self.v], flats[fresh[1] - self.v]])
                        stats["ghost_created"] += 1
                        out.append(State(new_terms, f2, gh, done))
            return out
        # a ghost has copies present at x0
        if k:
            raise Undecided(f"a fresh hidden term and {g} ghost copies at point {x0}")
        if not pinned:
            raise Undecided(f"ghost revelation with an unpinned family at point {x0}")
        for combos, R in self.residual_rows(opts, d1, rhs[0]):
            zero = ~R.any(axis=1)
            if g >= 2:
                for j in np.flatnonzero(zero).tolist():
                    combo = combos[j]
                    cols, new_terms = {}, list(terms)
                    for (i, jo, r1, r2, rC), c in zip(opts, combo):
                        cols[i] = (r1[c], r2[c], rC[c])
                        new_terms[i] = jo[c][1]
                    f2 = self.restrict(fam, cols, rhs)
                    if f2 is None:
                        continue
                    out.append(State(new_terms, f2, ghost.with_pending(x0), done))
            ids = np.flatnonzero(~zero)
            stats["ghost_tests"] += len(ids)
            chunk = 256
            for s in range(0, len(ids), chunk):
                blk = ids[s:s + chunk]
                Z = R[blk].astype(np.float64) @ self.U1c_perm.T                 # exact: < 16 p^2 < 2^53
                nz = np.fmod(Z, P1) != 0
                cnt = nz.reshape(len(blk), self.n_orb, DIM).sum(axis=2)
                ok = (cnt >= 1) & (cnt <= g)
                for bi, a in zip(*np.nonzero(ok)):
                    combo = combos[int(blk[bi])]
                    seen = tuple(np.flatnonzero(nz[bi, a * DIM:(a + 1) * DIM]).tolist())
                    out += self.reveal(st, points, opts, combo, int(a), seen, gp, rhs, done, stats)
        return out

    def pair_kernel(self, R, U, chunk=64):
        """Per row of R (nonzero rows of any dimension over F_P1) the pairs {a,
        b} of rows of U (a = b allowed) with R in their span: U reduced modulo
        R, projective keys on three random functionals, equal keys are the
        candidates, a zero key a state parallel to R (the pair (a, a)). A
        superset of the exact solutions. Returns [(row index, (a, b))]."""
        dim = R.shape[1]
        f = self.rng.integers(1, P1, size=(3, dim))
        FU = (U @ f.T) % P1
        out = []
        ids = np.flatnonzero(R.any(axis=1))
        for s in range(0, len(ids), chunk):
            blk = ids[s:s + chunk]
            Rb = R[blk]
            c = np.argmax(Rb != 0, axis=1)
            inv = self.F1.inv(Rb[np.arange(len(blk)), c])
            fac = (U[:, c].T * inv[:, None]) % P1                       # (B, N)
            fR = (Rb @ f.T) % P1
            G = (FU[None, :, :] - fac[:, :, None] * fR[:, None, :]) % P1
            nz = G != 0
            par = ~nz.any(axis=2)
            lead = np.take_along_axis(G, np.argmax(nz, axis=2)[:, :, None], axis=2)[:, :, 0]
            sc = np.where(par, 0, self.F1.inv(lead))
            G = (G * sc[:, :, None]) % P1
            key = np.where(par, -1, G[:, :, 0] + P1 * G[:, :, 1] + P1 * P1 * G[:, :, 2])
            order = np.argsort(key, axis=1, kind="stable")
            sk = np.take_along_axis(key, order, axis=1)
            for bi in range(len(blk)):
                j = int(blk[bi])
                for a in np.flatnonzero(par[bi]).tolist():
                    out.append((j, (a, a)))
                row, od = sk[bi], order[bi]
                pos = np.searchsorted(row, 0)
                eq = np.flatnonzero(row[pos + 1:] == row[pos:-1]) + pos
                start = 0
                while start < len(eq):
                    e = start
                    while e + 1 < len(eq) and eq[e + 1] == eq[e] + 1:
                        e += 1
                    run = od[eq[start]:eq[e] + 2]
                    for a, b in itertools.combinations(sorted(run.tolist()), 2):
                        out.append((j, (a, b)))
                    start = e + 1
        return out

    def _birth2_pencil(self, opts, fam, born, rhs1):
        """Two births with a one-parameter family: per combo A = rhs - sum d0_i
        w_i, B = sum K_i w_i; combos with B = 0 take the pair kernel on A;
        otherwise A + lambda B in span(v, w) for some lambda iff A lies in
        span(v, w, B), decided by the pair kernel in the quotient by B. A
        superset of the exact solutions (Family.restrict pins lambda)."""
        from slice_cover import _independent_columns_mod, _reduce
        d0, K1 = fam.parts[0]
        Kb = K1[born] % P1
        cols = _independent_columns_mod(Kb, P1)
        if cols.shape[1] != 1:
            raise Undecided(f"pencil pair birth needs one family parameter, found {cols.shape[1]}")
        kv = cols[:, 0]
        A = (rhs1 % P1)[None, :].copy()
        B = np.zeros((1, rhs1.shape[0]), dtype=np.int64)
        for (i, _, r1, _, _), kk in zip(opts, kv):
            A = ((A[:, None, :] - (int(d0[i]) * r1[None, :, :]) % P1) % P1).reshape(-1, rhs1.shape[0])
            B = ((B[:, None, :] + (int(kk) * r1[None, :, :]) % P1) % P1).reshape(-1, rhs1.shape[0])
        sizes = [len(r1) for _, _, r1, _, _ in opts]
        cands, births = [], []
        zeroB = ~B.any(axis=1)
        ids = np.flatnonzero(zeroB & A.any(axis=1))
        if len(ids):
            for j, pair in self.pair_kernel(A[ids], self.E.U1):
                cands.append(self._decode(int(ids[j]), sizes))
                births.append(pair)
        for j in np.flatnonzero(~zeroB).tolist():
            Bj = B[j]
            Aq, _ = _reduce(self.F1, A[[j]], Bj)
            if not Aq.any():
                continue                                            # A parallel to B: no pair is born (the pair would be zero)
            Uq, _ = _reduce(self.F1, self.E.U1, Bj)
            for _, pair in self.pair_kernel(Aq, Uq):
                cands.append(self._decode(j, sizes))
                births.append(pair)
        return cands, births

    # ------------------------------------------------------------- reveal --
    def reveal(self, st, points, opts, combo, orbit, seen, gp, rhs, done, stats):
        """States in which the ghost's copies present at points[0] are
        instantiated as translates of a member b of the orbit, consistent
        with the seen classes, every pending point, and the exact equations."""
        terms, fam, ghost = st.terms, st.fam, st.ghost
        x0 = points[0]
        out = []
        cols0, base_terms = {}, list(terms)
        for (i, jo, r1, r2, rC), c in zip(opts, combo):
            cols0[i] = (r1[c], r2[c], rC[c])
            base_terms[i] = jo[c][1]
        g = len(gp)
        slots = [ghost.slots[j] for j in gp]
        seen_set = set(seen)
        for b in self.members[orbit].tolist():
            b = int(b)
            o = self.options(b)
            _, cls = self.class_members(b)                   # option class k -> orbit member index
            by_member = {}
            for kcl in range(DIM):
                by_member.setdefault(cls[kcl], []).append(kcl)
            # class assignments of the present copies: image covers the seen members; other members used need >= 2 copies
            for assign in itertools.product(range(DIM), repeat=g):
                img = set(assign)
                if not seen_set <= img:
                    continue
                if any(assign.count(m) < 2 for m in img - seen_set):
                    continue
                classes = [by_member[m] for m in assign]           # option classes (lists of k) per copy
                for ks in itertools.product(*classes):
                    for phases in itertools.product(range(4), repeat=g):
                        codes = [4 * kk + l for kk, l in zip(ks, phases)]
                        if self.same_support and len({int(o.masks[c]) for c in codes}) != 1:
                            continue
                        cols = dict(cols0)
                        for s, c in zip(slots, codes):
                            cols[s] = (o.m1[c], o.m2[c], o.vecs[c])
                        f2 = self.restrict(fam, cols, rhs)
                        if f2 is None:
                            continue
                        # instantiate every copy (present or not) with base state b at the ghost's base
                        new_terms = list(base_terms)
                        hidden = ghost.base != 0
                        for j, s in enumerate(ghost.slots):
                            new_terms[s] = Term(b, o, ghost.base, hidden, geo=self.geo_of(ghost.flats[j], ghost.base))
                        branches = [(new_terms, f2)]
                        # pending points: the copies present there carry equal classes with cancelling weighted phases
                        for z in ghost.pending:
                            pres = ghost.present(z)
                            nxt = []
                            for nt, ff in branches:
                                per = []
                                for j in pres:
                                    s = ghost.slots[j]
                                    per.append([(c, t2) for c, t2 in nt[s].options(z ^ ghost.base) if c != ABSENT])
                                for choice in itertools.product(*per):
                                    if len({c // 4 for c, _ in choice}) != 1:
                                        continue
                                    if self.same_support and len({int(o.masks[c]) for c, _ in choice}) != 1:
                                        continue
                                    cz = {ghost.slots[j]: (o.m1[c], o.m2[c], o.vecs[c]) for j, (c, _) in zip(pres, choice)}
                                    zero = tuple(np.zeros(DIM, dtype=dt) for dt in (np.int64, np.int64, complex))
                                    f3 = self.restrict(ff, cz, zero)
                                    if f3 is None:
                                        continue
                                    nt2 = list(nt)
                                    for j, (c, t2) in zip(pres, choice):
                                        nt2[ghost.slots[j]] = t2
                                    nxt.append((nt2, f3))
                            branches = nxt
                            if not branches:
                                break
                        for nt, ff in branches:
                            ok = True
                            for j, c in zip(gp, codes):
                                s = ghost.slots[j]
                                t2 = self.apply_code(nt[s], x0 ^ ghost.base, c)
                                if t2 is None:
                                    ok = False
                                    break
                                nt[s] = t2
                            if not ok:
                                continue
                            exempt = [i for i, t in enumerate(nt) if t is None]
                            if ff.has_zero_coefficient(exempt=exempt):
                                stats["zero_coefficient"] += 1
                                continue
                            stats["ghost_revealed"] += 1
                            out.append(State(nt, ff, None, done))
        return out

    # ---------------------------------------------------------------- run --
    def run(self, cover, flats=(), ghost=None, same_support=False, fam=None):
        """(hits, stats) for the visible cover at 000, hidden terms on the
        given flats (each a sequence of points missing 000), and optionally
        a ghost group at 000: ghost = [F_1, F_2(, F_3)] subspaces through 000
        (point sets containing 0), the flats of a cancelling pair or triple of
        copies of one unknown state visible at 000."""
        t0 = time.time()
        flats = [frozenset(f) for f in flats]
        hidden = len(flats)
        gh_flats = [frozenset(f) for f in ghost] if ghost else []
        n_ghost = len(gh_flats)
        self.v = len(cover)
        self.same_support = same_support
        stats = {"cover": tuple(int(c) for c in cover), "flats": [sorted(f) for f in flats],
                 "ghost": [sorted(f) for f in gh_flats], "same_support": same_support, "kappa": None,
                 "refused": False, "point_solutions": [], "candidates": 0, "zero_coefficient": 0,
                 "ghost_created": 0, "ghost_revealed": 0, "ghost_unrevealed": 0, "ghost_tests": 0,
                 "final_states": 0, "unborn_dropped": 0, "max_states": 0, "hits": 0, "seconds": 0.0}
        for f in flats:
            assert 0 not in f and f
        for f in gh_flats:
            assert 0 in f
        self.memo = {}
        if fam is None:
            fam = self.initial_family(cover, hidden + n_ghost)
        if fam is not None and n_ghost:
            slots = list(range(self.v + hidden, self.v + hidden + n_ghost))
            fam = self.restrict_linear(fam, {s: 1 for s in slots}, 0)
        if fam is None or fam.has_zero_coefficient(exempt=list(range(self.v, self.v + hidden + n_ghost))):
            stats["refused"] = True
            return [], stats
        stats["kappa"] = fam.kappa - hidden - max(0, n_ghost - 1)
        terms = tuple(Term(int(u), self.options(int(u)), 0, False) for u in cover) + (None,) * (hidden + n_ghost)
        gh = Ghost(range(self.v + hidden, self.v + hidden + n_ghost), 0, gh_flats) if n_ghost else None
        states = [State(terms, fam, gh, ())]
        finished = []
        step = 0
        while states:
            new = []
            count = 0
            for st in states:
                if len(st.done) == 7:
                    finished.append(st)
                    continue
                grp, _ = self.next_group(st, flats)
                sols = self.solve_group(st, grp, flats, stats)
                count += len(sols)
                new += sols
            states = new
            stats["point_solutions"].append(count)
            stats["max_states"] = max(stats["max_states"], len(states))
            if len(states) > self.state_cap:
                raise Undecided(f"{len(states)} states after step {step}")
            self.log(f"  step {step}: {count} solutions, {len(states)} states")
            step += 1
        hits = []
        stats["final_states"] = len(finished)
        for st in finished:
            if st.ghost is not None:
                stats["ghost_unrevealed"] += 1
                continue
            if any(t is None for t in st.terms):
                stats["unborn_dropped"] += 1
                continue
            vecs = [t.vector(N2) for t in st.terms]
            d = st.fam.coefficients(self.rng)
            h = self.confirm_helper.confirm(vecs, list(d), st.fam.kappa)
            h["born_at"] = [(t.base, int(t.idx)) for t in st.terms[self.v:]]
            hits.append(h)
        hits = dc.DickeSliceMatcher._dedupe(hits)
        stats["hits"] = len(hits)
        stats["seconds"] = time.time() - t0
        return hits, stats


def set_target(M, target7):
    """Point the matcher (and its enumerator and confirmation) at a planted
    7-qubit target instead of D(7,2); used by the controls."""
    from types import SimpleNamespace
    from slice_cover import Field
    F1, F2 = Field(P1), Field(P2)

    def to_field(vec, F):
        re, im = np.rint(vec.real).astype(np.int64), np.rint(vec.imag).astype(np.int64)
        return (re + im * F.i) % F.p

    T = np.asarray(target7).reshape(8, DIM)
    M.E.psi = T[0].astype(complex).copy()
    M.E.psi1, M.E.psi2 = to_field(T[0], F1), to_field(T[0], F2)
    M.R1, M.R2, M.RC = to_field(T, F1), to_field(T, F2), T.astype(complex)
    M.confirm_helper.geom = SimpleNamespace(full=np.asarray(target7).astype(complex))
    M.confirm_helper.full2 = to_field(np.asarray(target7), F2)

"""Stage A matcher for the rank-5 exclusion: five visible terms at 000 with
pinned coefficients (an independent full 5-cover of D(4,2)), the join of the
coordinate points done once and vectorised (NOTES.md 8.15).

The hidden matcher solves the first coordinate point, then the group
{2, 6} jointly per surviving state; on a cover with hundreds of first-point
solutions (Pauli-related states) that is hundreds of joint solves of 128^5
option combinations, 10 to 50 s per cover, and such covers are a quarter of
the census. Here the structure of the all-visible case is used instead:

1. Every term is present or absent at a coordinate point with 64 free
   codes when present (a new basis offset of its flat, whatever happened at
   the other coordinates), and the three coordinate points carry the same
   target W_4, so the single-point solution set S (code tuples over the
   five terms) is the same at 4, 2, and 1 and is computed once (meet in
   the middle mod 65521, the whole equation mod 65521, then over C and
   mod 2013265921).
2. At the composite point 6 = 4 + 2 a term present at both coordinates is
   the class product of its two codes up to one sign, a term present at
   exactly one is absent, and a term absent at both is absent or a new
   basis vector with 64 codes ("free"). For the pairs (a, b) in S x S
   without a free term the equation at 6 is a sum over the present terms
   with one sign each, decided for all pairs and all 32 sign patterns at
   once mod 65521 (exact necessary condition; the survivors are
   re-decided over C and mod 2013265921). Pairs with a free term go
   through the Term model of hidden_match.py.
3. Every survivor (a, b, signs) is completed by a third element c of S at
   point 1 and the points 5, 3, 7 are solved jointly by the hidden
   matcher's own machinery (per term two signs at 5 and 3, the sign at 7
   determined, free terms included), so the completion is exactly the
   enumeration of hidden_match.py restricted to the states that survive
   the coordinate join.

Hits are confirmed as in hidden_match.py (DickeSliceMatcher.confirm) and
dicke_cover.genuine(h, 5) decides rank-5 decompositions. Controls:
abc_controls.py --matcher a5 (planted), the agreement with the hidden
matcher on census covers (measure5), and witness_control.py.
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
from hidden_match import ABSENT, Term  # noqa: E402
from slice_cover import P1, P2  # noqa: E402

DIM = 16
FREE = -2
NONE = -1
SIGN_SETS = [[i for i in range(5) if (f >> i) & 1] for f in range(32)]


class A5Matcher:
    """Decompositions of the geometry's target with a given independent
    5-cover at 000 and no hidden term (the interface of HiddenMatcher.run)."""

    def __init__(self, HM):
        self.HM = HM
        self.tables = {}

    def table6(self, o):
        """Per base state: code at a composite offset from the codes at its two
        coordinate offsets (65 x 65 int16: the class product with sign 0,
        NONE when exactly one is absent, FREE when both are)."""
        key = id(o)
        if key not in self.tables:
            T = np.full((65, 65), NONE, dtype=np.int16)
            T[64, 64] = FREE
            for ca in range(64):
                for cb in range(64):
                    T[ca, cb] = o.compose(ca, cb)
            self.tables[key] = T
        return self.tables[key]

    def run(self, cover, hidden=0, **kw):
        HM = self.HM
        t0 = time.time()
        assert hidden == 0
        stats = {"cover": tuple(int(c) for c in cover), "hidden": 0, "kappa": None, "refused": False,
                 "point_solutions": [], "candidates": 0, "zero_coefficient": 0, "births": 0, "joint_groups": 0,
                 "final_states": 0, "unborn_dropped": 0, "hits": 0, "seconds": 0.0, "pairs": 0, "free_pairs": 0,
                 "pair_survivors": 0, "triples": 0}
        HM.memo = {}
        HM.birth_plan = None
        fam = HM.initial_family(cover, 0)
        if fam is None or fam.has_zero_coefficient():
            stats["refused"] = True
            return [], stats
        stats["kappa"] = fam.kappa
        if fam.kappa != 0:
            raise AssertionError("A5Matcher needs a pinned family (independent cover)")
        opts = [HM.options(int(u)) for u in cover]
        terms0 = tuple(Term(int(u), o, 0, False) for u, o in zip(cover, opts))
        # 1. the single-point solution set S at point 4 (states with codes at 4)
        S_states = HM.solve_point_group((terms0, fam, 0, []), [4], stats)
        m = len(S_states)
        stats["point_solutions"].append(m)
        if m == 0:
            stats["seconds"] = time.time() - t0
            return [], stats
        codes = np.array([[t.codes.get(4, ABSENT) for t in st[0]] for st in S_states], dtype=np.int64)
        codes = np.where(codes == ABSENT, 64, codes)                          # 64 = absent option
        d1 = fam.parts[0][0]
        dC = fam.parts[2][0]
        d2 = fam.parts[1][0]
        rhs1_6, rhs2_6, rhsC_6 = HM.rhs(6)
        # 2. pairs (a at 4, b at 2) at point 6
        C6 = np.stack([self.table6(o)[codes[:, None, i], codes[None, :, i]] for i, o in enumerate(opts)], axis=-1)
        C6 = C6.reshape(m * m, 5)                                             # (pairs, 5)
        stats["pairs"] = m * m
        free = (C6 == FREE).any(axis=1)
        fast = np.flatnonzero(~free)
        survivors = []                                                        # (a, b, flips, [free codes])
        chunk = 4096
        for s0 in range(0, len(fast), chunk):
            idx = fast[s0:s0 + chunk]
            cc = C6[idx]                                                      # (P, 5)
            present = cc >= 0
            V = np.zeros((len(idx), 5, DIM), dtype=np.int64)
            for i, o in enumerate(opts):
                rows = np.where(present[:, i], cc[:, i], 64)
                V[:, i] = (int(d1[i]) * o.m1[rows]) % P1
            base = (V.sum(axis=1) - rhs1_6) % P1                              # (P, 16)
            for F in SIGN_SETS:
                if F:
                    res = (base - 2 * V[:, F].sum(axis=1)) % P1
                    ok = ~res.any(axis=1) & present[:, F].all(axis=1)
                else:
                    ok = ~base.any(axis=1)
                for j in np.flatnonzero(ok).tolist():
                    survivors.append((int(idx[j]) // m, int(idx[j]) % m, tuple(F), None))
        # pairs with a free term: the Term model at point 6
        slow_states = []
        for j in np.flatnonzero(free).tolist():
            stats["free_pairs"] += 1
            a, b = j // m, j % m
            st = self.pair_state(S_states, a, b)
            if st is None:
                continue
            slow_states += HM.solve_point_group(st, [6], stats)
        # instantiate the fast survivors: codes at 2 and the signed code at 6
        states6 = list(slow_states)
        for a, b, F, _ in survivors:
            st = self.pair_state(S_states, a, b)
            if st is None:
                continue
            terms, f, _, _ = st
            new = list(terms)
            ok = True
            cols = {}
            for i, t in enumerate(terms):
                c = int(C6[a * m + b, i])
                if c == NONE:
                    t2 = HM_apply(t, 6, ABSENT)
                else:
                    if i in F:
                        c = 4 * (c // 4) + (c % 4 + 2) % 4
                    t2 = HM_apply(t, 6, c)
                if t2 is None:
                    ok = False
                    break
                new[i] = t2
                cols[i] = (t2.o.m1[c] if c != NONE else np.zeros(DIM, dtype=np.int64),
                           t2.o.m2[c] if c != NONE else np.zeros(DIM, dtype=np.int64),
                           t2.o.vecs[c] if c != NONE else np.zeros(DIM, dtype=complex))
            if not ok:
                continue
            f2 = HM.restrict(f, cols, (rhs1_6, rhs2_6, rhsC_6))           # exact over the three fields
            if f2 is None:
                continue
            states6.append((tuple(new), f2, 0, []))
        stats["pair_survivors"] = len(states6)
        stats["point_solutions"].append(len(states6))
        # 3. the third coordinate (S again) and the points 5, 3, 7 jointly
        final = []
        for terms, f, _, _ in states6:
            for c in range(m):
                st = self.extend_state((terms, f), S_states[c], 1)
                if st is None:
                    continue
                stats["triples"] += 1
                final += HM.solve_point_group(st, [5, 3, 7], stats)
        stats["point_solutions"].append(len(final))
        hits = []
        stats["final_states"] = len(final)
        for terms, f, _, _ in final:
            vecs = [t.vector(4) for t in terms]
            d = f.coefficients(HM.rng)
            hits.append(HM.confirm_helper.confirm(vecs, list(d), f.kappa))
        hits = dc.DickeSliceMatcher._dedupe(hits)
        stats["hits"] = len(hits)
        stats["seconds"] = time.time() - t0
        return hits, stats

    def pair_state(self, S_states, a, b):
        """The state with the codes of S_states[a] at offset 4 and those of
        S_states[b] at offset 2 (every code at a new basis offset is
        admissible, absent included)."""
        terms_a, fam_a, _, _ = S_states[a]
        return self.extend_state((terms_a, fam_a), S_states[b], 2)

    def extend_state(self, st, src, offset):
        terms, fam = st
        new = []
        for t, s in zip(terms, src[0]):
            c = s.codes.get(4, ABSENT)
            t2 = HM_apply(t, offset, c)
            if t2 is None:
                return None
            new.append(t2)
        return (tuple(new), fam, 0, [])


def HM_apply(term, o, code):
    for c, t2 in term.options(o):
        if c == code:
            return t2
    return None

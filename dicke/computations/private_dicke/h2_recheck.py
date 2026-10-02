"""Re-decision of the six stage H2 items of the D(7,2) rank-4 exclusion for
hidden pairs in one Pauli orbit (H2_SOUNDNESS.md).

    python h2_recheck.py [--item K] [--control] [--out DIR]

Setting (NOTES.md sections 5 and 6, Note 05b). A rank-4 decomposition
D(7,2) = d_1 V_1 + d_2 V_2 + c_1 s_1 + c_2 s_2 with two terms visible at 000
(their base slices a full 2-cover (u_1, u_2) of D(4,2), one of six) and two
hidden terms s_1, s_2 (zero on the 000 slice). The hidden matcher births a
hidden term at the first processed point where the residual is nonzero,
so a pair whose first common point x has c_1 s_1(x) + c_2 s_2(x) = 0 is
not born there. Cancellation at a common point forces s_1(x) and s_2(x) to
be parallel, hence every slice of s_1 and of s_2 to be a phased Pauli
translate of one four-qubit state u_a: both hidden terms live in one
Pauli orbit a. This module decides, for each 2-cover and every orbit a,
whether such a decomposition exists, with no reference to birth order.

Method. The 16 Pauli translates of u_a (up to phase) are orthogonal, so a
vector of the form c_1 s_1(z) + c_2 s_2(z) has at most two nonzero
coordinates in that basis. Stage 1 enumerates the visible terms point by
point (the Term model of hidden_match.py, which is the slice structure
lemma: flats through 000, phased Pauli translates at basis offsets, class
products with free signs elsewhere) and keeps, per state, the set of
orbits a for which the residual rhs(z) - d_1 V_1(z) - d_2 V_2(z) has at
most two nonzero coordinates at every processed point. The per-point
tables are exact: all vectors are Gaussian half-integers, so a nonzero
inner product has modulus at least 1/2 and the float test at 1e-6 is a
proof. Stage 2 takes every surviving (visible pair, orbit) and decides
exactly whether the 7-qubit residual is c_1 s_1 + c_2 s_2 with s_1, s_2
stabilizer states on flats missing 000 whose slices are translates of u_a:
the flats are enumerated (35 each), the translate classes are read off the
residual's coordinates (two orders at a two-coordinate point, 16 choices
at a zero-residual common point), the phases are enumerated (fourth roots,
the first fixed), every candidate term is checked to be a stabilizer state
(to_witness.term_from_vector), and the coefficients are solved exactly
over the 128 entries. A solution would be a rank-4 decomposition and is
reported as such.

--control plants decompositions of the cancelling kind (two hidden terms
in one orbit, equal slices at their common first point, coefficients c and
-c, on the flat shapes line/point, plane/point, line/line, plane/plane) on
each cover and checks that stage 1 keeps the planted orbit and stage 2
recovers the planted pair; it also runs hidden_match.HiddenMatcher on the
planted target and records whether it reports a hit, which documents the
gap.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import os
import platform
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402
import slice_cover as sc  # noqa: E402
from to_witness import term_from_vector, NotStabilizer  # noqa: E402

ORDER = [4, 2, 6, 1, 5, 3, 7]
COVERS = [[167, 1285], [167, 21746], [1285, 21746], [3744, 10472], [3745, 10503], [3808, 10469]]
N1, N2 = 3, 4
DIM = 1 << N2
FOURTH = np.array([1, 1j, -1, -1j])
STATE_CAP = 3_000_000


def log(msg):
    print(msg, flush=True)


def arg(name, default, cast=str):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


# ------------------------------------------------------------ flats ----

def flats_missing_zero(n1=3):
    """Every affine flat of F_2^n1 not containing 0, as a sorted tuple of points."""
    pts = range(1 << n1)
    out = set()
    for k in range(0, n1):
        for basis in itertools.combinations(range(1, 1 << n1), k):
            span = {0}
            for b in basis:
                span |= {s ^ b for s in span}
            if len(span) != 1 << k:
                continue
            for p in pts:
                flat = tuple(sorted(p ^ s for s in span))
                if 0 not in flat:
                    out.add(flat)
    return sorted(out, key=lambda f: (len(f), f))


FLATS = flats_missing_zero()
assert len(FLATS) == 35


# ----------------------------------------------------- Pauli orbits ----

def pauli_orbits(E):
    """orbit id per dictionary state and the (n_orbits, 16) member table,
    from the images under the single-qubit X and Z Paulis (union-find)."""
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
        imgs = [C[idx ^ bit, :], C * ((-1.0) ** ((idx >> (N2 - 1 - q)) & 1))[:, None]]
        for M in imgs:
            codes, _ = sc.patterns(M)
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
    sizes = {len(m) for m in members}
    assert sizes == {DIM}, f"orbit sizes {sizes}"
    members = np.array(members, dtype=np.int64)
    # the translates are orthogonal (distinct Pauli classes)
    for m in members[:50]:
        G = C[:, m].conj().T @ C[:, m]
        assert np.allclose(G - np.diag(np.diag(G)), 0)
    return orb, members


# --------------------------------------------------------- tables ----

def feasibility_table(E, members, rhs, O1, O2, d1, d2, tol=1e-6, chunk=256):
    """For every visible code pair (o1, o2) in 65 x 65: the number of nonzero
    coordinates of rhs - d1 O1[o1] - d2 O2[o2] in the translate basis of
    every orbit, as (n_orbits, 4225) int8, plus the zero-residual mask."""
    R = rhs[None, None, :] - d1 * O1[:, None, :] - d2 * O2[None, :, :]
    R = R.reshape(-1, DIM)                                            # (4225, 16)
    zero = ~(np.abs(R) > tol).any(axis=1)
    n_orb = members.shape[0]
    perm = members.reshape(-1)
    Cc = E.C[:, perm].conj().T                                        # (N, 16), rows ordered by orbit
    out = np.zeros((n_orb, R.shape[0]), dtype=np.int8)
    for s in range(0, R.shape[0], chunk):
        G = Cc @ R[s:s + chunk].T                                     # (N, chunk)
        nz = (np.abs(G) > tol).reshape(n_orb, DIM, -1)
        out[:, s:s + chunk] = nz.sum(axis=1)
    return out, zero


def to_masks(feas):
    """Column bitmasks (Python ints over the orbits) of a boolean (n_orbits, cols) array."""
    packed = np.packbits(feas, axis=0, bitorder="little")            # (ceil(n/8), cols)
    return [int.from_bytes(packed[:, c].tobytes(), "little") for c in range(feas.shape[1])]


# --------------------------------------------------------- stage 1 ----

def stage1(HM, cover, d, rhs_of_point, members, verbose=True):
    """Visible states surviving every point with a nonempty orbit set."""
    u1, u2 = cover
    O1, O2 = HM.options(u1).vecs, HM.options(u2).vecs
    n_orb = members.shape[0]
    full = (1 << n_orb) - 1
    masks, table_info = {}, {}
    cache = {}
    for x in ORDER:
        key = rhs_of_point[x].tobytes()
        if key not in cache:
            t0 = time.time()
            nnz, zero = feasibility_table(HM.E, members, rhs_of_point[x], O1, O2, d[0], d[1])
            feas = nnz <= 2
            cache[key] = (to_masks(feas), {"zero_residual_pairs": int(zero.sum()),
                                           "pairs_feasible_some_orbit": int(feas.any(axis=0).sum()),
                                           "orbit_pair_incidences": int(feas.sum()),
                                           "seconds": round(time.time() - t0, 2)})
        masks[x] = cache[key][0]
        table_info[x] = cache[key][1]
    T1 = hm.Term(int(u1), HM.options(int(u1)), 0, False)
    T2 = hm.Term(int(u2), HM.options(int(u2)), 0, False)
    states = [(T1, T2, full)]
    counts = []
    for x in ORDER:
        mx = masks[x]
        new = []
        for t1, t2, m in states:
            o1 = t1.options(x)
            o2 = t2.options(x)
            for c1, n1 in o1:
                r1 = 65 * (c1 if c1 != hm.ABSENT else 64)
                for c2, n2 in o2:
                    mm = m & mx[r1 + (c2 if c2 != hm.ABSENT else 64)]
                    if mm:
                        new.append((n1, n2, mm))
        states = new
        counts.append(len(states))
        if verbose:
            log(f"    point {x}: {len(states)} states")
        if len(states) > STATE_CAP:
            raise RuntimeError(f"state cap exceeded at point {x}: {len(states)}")
        if not states:
            break
    return states, counts, table_info


# --------------------------------------------------------- stage 2 ----

def is_stabilizer(v):
    try:
        term_from_vector(v, 2, N1 + N2)
        return True
    except (NotStabilizer, AssertionError, ValueError, IndexError):
        return False


def stabilizer_completions(points, classes, T):
    """Vectors h on the 7 qubits with slice omega_z T[classes[z]] at every
    point z of `points` (omega the fourth roots, the first fixed to 1) that
    are stabilizer states; T is the (16, 16) translate table of the orbit."""
    out = []
    for phases in itertools.product(range(4), repeat=len(points) - 1):
        h = np.zeros((1 << N1, DIM), dtype=complex)
        for j, z in enumerate(points):
            ph = 1 if j == 0 else FOURTH[phases[j - 1]]
            h[z] = ph * T[classes[z]]
        v = h.reshape(-1)
        if is_stabilizer(v):
            out.append(v)
    return out


def stage2(E, members, R7, orbits, stats):
    """Exact decision: R7 (128 entries) = c_1 s_1 + c_2 s_2 with s_i stabilizer
    states on flats missing 000 whose slices are translates of u_a, for
    every orbit a in `orbits`. Returns the list of solutions found."""
    sols = []
    R = R7.reshape(1 << N1, DIM)
    for a in orbits:
        T = E.C[:, members[a]].T                                       # (16, 16) translates
        norms = (np.abs(T) ** 2).sum(axis=1)
        rho = (T.conj() @ R.T).T / norms[None, :]                      # (8, 16) coordinates
        K = {z: tuple(np.flatnonzero(np.abs(rho[z]) > 1e-6).tolist()) for z in range(1, 1 << N1)}
        assert not (np.abs(rho[0]) > 1e-6).any()
        for F1 in FLATS:
            for F2 in FLATS:
                S1, S2 = set(F1), set(F2)
                ok = True
                for z in range(1, 1 << N1):
                    k = len(K[z])
                    if z in S1 and z in S2:
                        ok &= k <= 2
                    elif z in S1 or z in S2:
                        ok &= k == 1
                    else:
                        ok &= k == 0
                    if not ok:
                        break
                if not ok:
                    continue
                stats["flat_pairs"] += 1
                # class assignments
                choices = []
                for z in sorted(S1 | S2):
                    if z in S1 and z in S2:
                        if len(K[z]) == 2:
                            choices.append([(K[z][0], K[z][1]), (K[z][1], K[z][0])])
                        elif len(K[z]) == 1:
                            choices.append([(K[z][0], K[z][0])])
                        else:
                            choices.append([(k, k) for k in range(DIM)])
                    elif z in S1:
                        choices.append([(K[z][0], None)])
                    else:
                        choices.append([(None, K[z][0])])
                zs = sorted(S1 | S2)
                for assign in itertools.product(*choices):
                    stats["assignments"] += 1
                    k1 = {z: a1 for z, (a1, _) in zip(zs, assign) if a1 is not None}
                    k2 = {z: a2 for z, (_, a2) in zip(zs, assign) if a2 is not None}
                    H1 = stabilizer_completions(sorted(k1), k1, T)
                    if not H1:
                        continue
                    H2 = stabilizer_completions(sorted(k2), k2, T)
                    for h1 in H1:
                        for h2 in H2:
                            A = np.column_stack([h1, h2])
                            c, *_ = np.linalg.lstsq(A, R7, rcond=None)
                            if np.linalg.norm(A @ c - R7) < 1e-8 and np.all(np.abs(c) > 1e-9) \
                                    and np.linalg.matrix_rank(A, tol=1e-8) == 2:
                                sols.append({"orbit": int(a), "F1": list(F1), "F2": list(F2),
                                             "c": [complex(c[0]), complex(c[1])],
                                             "h1": sc.exact_codes(h1)[0].tolist(), "h2": sc.exact_codes(h2)[0].tolist()})
    return sols


# --------------------------------------------------------- driver ----

def term_codes(t):
    return {"base_state": int(t.idx), "basis": [int(b) for b in t.basis], "codes": {int(k): int(v) for k, v in t.codes.items()}}


def run_item(E, HM, k, cover, rhs_of_point, members, full7, verbose=True):
    t0 = time.time()
    fam = HM.initial_family(cover, 0)
    assert fam.kappa == 0
    d = fam.parts[2][0]
    log(f"item {k}: cover {cover}, coefficients {np.round(d, 6).tolist()}")
    states, counts, table_info = stage1(HM, cover, d, rhs_of_point, members, verbose)
    t1 = time.time()
    stats = {"flat_pairs": 0, "assignments": 0}
    survivors, sols = [], []
    n_orb = members.shape[0]
    for T1, T2, m in states:
        orbits = [a for a in range(n_orb) if (m >> a) & 1]
        V = d[0] * T1.vector(N2) + d[1] * T2.vector(N2)
        R7 = full7 - V
        assert np.linalg.norm(R7.reshape(1 << N1, DIM)[0]) < 1e-9
        survivors.append({"visible": [term_codes(T1), term_codes(T2)], "orbits": orbits})
        sols += stage2(E, members, R7, orbits, stats)
    t2 = time.time()
    rec = {"item": k, "cover": [int(u) for u in cover], "coefficients": [[c.real, c.imag] for c in d],
           "order": ORDER, "tables": {str(x): v for x, v in table_info.items()},
           "stage1_states_per_point": counts, "stage1_survivors": len(states),
           "survivor_orbit_incidences": int(sum(len(s["orbits"]) for s in survivors)),
           "survivors": survivors, "stage2": stats, "solutions": sols, "decompositions": len(sols),
           "seconds_stage1": round(t1 - t0, 2), "seconds_stage2": round(t2 - t1, 2)}
    log(f"  survivors {len(states)} (orbit incidences {rec['survivor_orbit_incidences']}), "
        f"stage 2 flat pairs {stats['flat_pairs']}, assignments {stats['assignments']}, "
        f"solutions {len(sols)}, {t1 - t0:.1f} s + {t2 - t1:.1f} s")
    return rec


# -------------------------------------------------------- control ----

def random_visible(HM, rng, idx):
    """A random stabilizer term with base slice idx at 000 (random flat
    through 000, random codes), as a Term."""
    t = hm.Term(int(idx), HM.options(int(idx)), 0, False)
    for x in ORDER:
        opts = t.options(x)
        present = [op for op in opts if op[0] != hm.ABSENT]
        if x in t.span:
            t = present[rng.integers(len(present))][1]
        else:
            t = opts[rng.integers(len(opts))][1]
    return t


def random_hidden_on_flat(HM, rng, idx, flat, first_code=None):
    """A random stabilizer term on the flat (sorted points; the first is the
    base) with base slice the dictionary state idx."""
    base = flat[0]
    t = hm.Term(int(idx), HM.options(int(idx)), base, True)
    for z in flat[1:]:
        o = z ^ base
        opts = [op for op in t.options(o) if op[0] != hm.ABSENT]
        if not opts:
            return None
        t = opts[rng.integers(len(opts))][1]
    return t


def plant(E, HM, rng, cover, shape):
    """Planted target of the cancelling kind on the cover: visible terms with
    coefficients d, hidden pair s_1, s_2 in one orbit with s_1(x) = s_2(x) at
    their common first point x and coefficients c, -c."""
    fam = HM.initial_family(cover, 0)
    d = fam.parts[2][0]
    while True:
        V1 = random_visible(HM, rng, cover[0])
        V2 = random_visible(HM, rng, cover[1])
        a = int(rng.integers(E.N))
        line_shapes = {"line/point": ((4, 2), (4,)), "plane/point": ((4, 2, 1, 7), (4,)),
                       "line/line": ((4, 2), (4, 2)), "plane/plane": ((4, 2, 1, 7), (4, 2, 1, 7)),
                       "line/line2": ((4, 2), (4, 1))}
        F1, F2 = line_shapes[shape]
        s1 = random_hidden_on_flat(HM, rng, a, F1)
        s2 = random_hidden_on_flat(HM, rng, a, F2)
        if s1 is None or s2 is None:
            continue
        v1, v2 = s1.vector(N2), s2.vector(N2)
        if np.linalg.norm(v1 - v2) < 1e-9:
            continue
        c = complex(rng.integers(1, 3)) + 1j * complex(rng.integers(0, 2))
        terms = [V1.vector(N2), V2.vector(N2), v1, v2]
        for v in terms:
            term_from_vector(v, 2, N1 + N2)
        if np.linalg.matrix_rank(np.column_stack(terms), tol=1e-8) < 4:
            continue
        target = d[0] * terms[0] + d[1] * terms[1] + c * v1 - c * v2
        return target, d, [c, -c], (V1, V2, s1, s2), a


class PlantedGeom:
    def __init__(self, target):
        self.n, self.k, self.n1, self.n2 = 7, 2, N1, N2
        self.P = 1 << N1
        self.full = target
        self.table = target.reshape(self.P, -1)

    def rhs_tables(self):
        raise AssertionError("planted tables are complex; HiddenMatcher needs integer slices")


def control(E, HM, members, orb, rng, out_dir, cap=240.0):
    """Plant cancelling pairs and run stage 1 and 2 on the planted slices, then
    the hidden matcher on the same target (records whether it hits)."""
    import signal

    class Timeout(Exception):
        pass

    def on_alarm(signum, frame):
        raise Timeout()

    signal.signal(signal.SIGALRM, on_alarm)
    recs = []
    which = [int(v) for v in arg("--covers", "0,1,2,3,4,5").split(",")]
    shapes = arg("--shapes", "line/point,plane/point,line/line2,plane/plane").split(",")
    for k in which:
        cover = COVERS[k]
        for shape in shapes:
            target, d, c, terms, a = plant(E, HM, rng, cover, shape)
            rhs_of_point = {x: target.reshape(1 << N1, DIM)[x] for x in range(1 << N1)}
            # the planted slices are Gaussian integers (coefficients +-1, +-1/2, c in Z[i])
            t0 = time.time()
            states, counts, _ = stage1(HM, cover, d, rhs_of_point, members, verbose=False)
            carrying = [(T1, T2, m) for T1, T2, m in states if (m >> int(orb[a])) & 1]
            found_orbit = bool(carrying)
            pv1, pv2 = terms[0].vector(N2), terms[1].vector(N2)
            # stage 2 on the planted visible state only (the other states that
            # carry the orbit are counted; the real items never reach stage 2)
            on_planted = [(T1, T2, m) for T1, T2, m in carrying
                          if np.allclose(T1.vector(N2), pv1) and np.allclose(T2.vector(N2), pv2)]
            stats = {"flat_pairs": 0, "assignments": 0}
            sols = []
            for T1, T2, m in on_planted:
                V = d[0] * T1.vector(N2) + d[1] * T2.vector(N2)
                sols += stage2(E, members, target - V, [int(orb[a])], stats)
            planted_key = sorted(sc.exact_codes(v)[0].tobytes() for v in (terms[2].vector(N2), terms[3].vector(N2)))
            recovered = False
            for s in sols:
                key = sorted((bytes(np.array(s["h1"], dtype=np.int8)), bytes(np.array(s["h2"], dtype=np.int8))))
                if key == planted_key:
                    recovered = True
            t1 = time.time()
            # the hidden matcher on the planted target (scaled to Gaussian
            # integers): patch the base slice and the slice tables as
            # step_o_planted.py does
            geom = HM.geom
            saved = (geom.full, E.psi, E.psi1, E.psi2, HM.R1, HM.R2, HM.RC, HM.confirm_helper.full2)
            scale = 2 if np.any(np.abs(d * 2 - np.rint(d * 2)) < 1e-9) and np.any(np.abs(d - np.rint(d)) > 1e-9) else 1
            tgt = scale * target
            T8 = tgt.reshape(1 << N1, DIM)
            tab, tabi = np.rint(T8.real).astype(np.int64), np.rint(T8.imag).astype(np.int64)
            assert np.allclose(T8, tab + 1j * tabi)
            F1, F2 = HM.F1, HM.F2
            R1 = (tab + F1.i * tabi) % sc.P1
            R2 = (tab + F2.i * tabi) % sc.P2
            geom.full = tgt
            E.psi, E.psi1, E.psi2 = T8[0].astype(complex), R1[0].copy(), R2[0].copy()
            HM.R1, HM.R2, HM.RC = R1, R2, T8.astype(complex)
            HM.confirm_helper.full2 = R2.reshape(-1)
            hits, st, timed_out = [], None, False
            signal.alarm(int(cap))
            try:
                hits, st = HM.run(list(cover), 2)
            except Timeout:
                timed_out = True
            finally:
                signal.alarm(0)
                (geom.full, E.psi, E.psi1, E.psi2, HM.R1, HM.R2, HM.RC, HM.confirm_helper.full2) = saved
            hm_hits = len(hits)
            hm_genuine = sum(1 for h in hits if dc.genuine(h, 4))
            hm_planted = any(dc.dec_key(h["terms"]) == dc.dec_key([t.vector(N2) for t in terms]) for h in hits)
            hm_hit_keys = [sorted(sc.exact_codes(v)[0].tobytes().hex()[:16] for v in h["terms"]) for h in hits]
            rec = {"cover": cover, "shape": shape, "orbit": int(orb[a]), "state": a,
                   "states_carrying_planted_orbit": len(carrying), "planted_visible_state_survives": bool(on_planted),
                   "stage2": stats,
                   "flats": [sorted(int(terms[2].base ^ o) for o in terms[2].span),
                             sorted(int(terms[3].base ^ o) for o in terms[3].span)],
                   "stage1_states": counts, "planted_orbit_survives": found_orbit,
                   "stage2_solutions": len(sols), "planted_pair_recovered": recovered,
                   "seconds_recheck": round(t1 - t0, 1),
                   "hidden_matcher": {"hits": hm_hits, "genuine": hm_genuine, "planted_found": hm_planted,
                                      "timed_out": timed_out, "seconds": round(time.time() - t1, 1),
                                      "point_solutions": st["point_solutions"] if st else None,
                                      "unborn_dropped": st["unborn_dropped"] if st else None,
                                      "hit_kinds": [{"rank": h["rank"], "independent": h["independent"],
                                                     "residual": h["residual"]} for h in hits]}}
            log(f"control {cover} {shape}: orbit survives {found_orbit} ({len(carrying)} states, planted visible "
                f"state {bool(on_planted)}), stage 2 solutions {len(sols)}, "
                f"planted recovered {recovered} ({t1 - t0:.1f} s); hidden matcher hits {hm_hits} "
                f"(genuine {hm_genuine}, planted {hm_planted}, timed out {timed_out}, "
                f"{time.time() - t1:.1f} s, points {st['point_solutions'] if st else None})")
            recs.append(rec)
    with open(os.path.join(out_dir, "control_planted.json"), "w") as f:
        json.dump(recs, f, indent=1, default=str)
    return recs


# ----------------------------------------------------------- main ----

def git_commit():
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=HERE, text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def main():
    try:
        os.nice(19)
    except OSError:
        pass
    out_dir = arg("--out", os.path.join(HERE, "results", "D72_h2_recheck"))
    os.makedirs(out_dir, exist_ok=True)
    t0 = time.time()
    geom = dc.Geometry(7, 2, N1)
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(N2))
    HM = hm.HiddenMatcher(E)
    orb, members = pauli_orbits(E)
    log(f"setup {time.time() - t0:.1f} s: {E.N} states, {members.shape[0]} Pauli orbits")
    if "--control" in sys.argv:
        rng = np.random.default_rng(arg("--seed", 7, int))
        control(E, HM, members, orb, rng, out_dir, cap=arg("--cap", 240.0, float))
        return
    rhs_of_point = {x: geom.table[x].astype(complex) for x in range(1 << N1)}
    full7 = geom.full.astype(complex)
    items = [arg("--item", 0, int)] if "--item" in sys.argv else range(len(COVERS))
    for k in items:
        rec = run_item(E, HM, k, COVERS[k], rhs_of_point, members, full7)
        rec.update({"which": "D72", "target": "D(7,2)", "n1": N1, "N": E.N, "pauli_orbits": int(members.shape[0]),
                    "git_commit": git_commit(), "python": platform.python_version(), "numpy": np.__version__,
                    "machine": platform.machine(), "hostname": platform.node(),
                    "generated": time.strftime("%Y-%m-%dT%H:%M:%S%z")})
        body = json.dumps(rec, sort_keys=True, default=str)
        rec["sha256"] = hashlib.sha256(body.encode()).hexdigest()
        with open(os.path.join(out_dir, f"item_{k}.json"), "w") as f:
            json.dump(rec, f, indent=1, default=str)
        log(f"  wrote item_{k}.json ({rec['sha256'][:12]})")


if __name__ == "__main__":
    main()

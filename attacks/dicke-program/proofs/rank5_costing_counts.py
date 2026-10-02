"""Exact pi-adic depth of the D(4,2) base covers of the D(7,2) census.

Reads the read-only census and degenerate lists of the private-dicke pipeline
(stabrank worktree), computes for every independent full r-cover of
delta_{4,2} over the four-qubit dictionary the exact coefficients over Q(i)
and their pi-adic valuations (pi = 1 + i, v_pi(z) = v_2(|z|^2)), the depth
D = -min v_pi(c_j), and the support structure of the level-0 terms. Also
enumerates full 5-covers on a few late pivots (an r = 5 extension of the
r = 4 pivot/partner loop of DickeCoverEnumerator.covers) and full 4-covers on
a few further pivots, within a fixed time budget. Every count is exact for
the covers listed; the fractions are estimates for the full census.

One process, nice 19, under 2 GB, a few minutes.
"""
from __future__ import annotations

import itertools
import json
import os
import sys
import time
from collections import Counter
from fractions import Fraction

import numpy as np

WT = "/Users/vincent.russo/Projects/genesis/stabrank/.claude/worktrees/agent-a24cea6592be30d0a"
PD = os.path.join(WT, "research", "private_dicke")
sys.path.insert(0, WT)
sys.path.insert(0, os.path.join(WT, "verify_challenge"))
sys.path.insert(0, PD)

import dicke_cover as dc  # noqa: E402
from slice_cover import _reduce, _canon_rows, _groups_by_key  # noqa: E402

T0 = time.time()
BUDGET4 = float(os.environ.get("BUDGET4", "150"))
BUDGET5 = float(os.environ.get("BUDGET5", "360"))


def log(s):
    print(f"[{time.time() - T0:6.1f}s] {s}", flush=True)


# ---------------------------------------------------------------- setup ----
geom = dc.Geometry(7, 2, 3)
E = dc.DickeCoverEnumerator(geom, 0)
z = np.load(os.path.join(PD, "data", "dict_qubit_4.npz"))
RE, IM = z["re"].astype(np.int64), z["im"].astype(np.int64)          # (N, 16), primitive entries
assert RE.shape[0] == E.N
assert set(np.unique(RE)) <= {-1, 0, 1} and set(np.unique(IM)) <= {-1, 0, 1}
assert not np.any((RE != 0) & (IM != 0))
SUPP = (RE != 0) | (IM != 0)                                         # (N, 16) supports
DELTA = geom.table[0].astype(np.int64)                               # delta_{4,2} on 16 points
assert DELTA.sum() == 6
log(f"dictionary {E.N} states, {len(E.reps)} pivot orbits")


def v2(n):
    n = int(n)
    assert n != 0
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def exact_valuations(cover):
    """Valuations v_pi(c_j) of the unique coefficients of an independent full
    cover, by Cramer over the Gram system with exact integer verification;
    falls back to Fractions if the float route does not verify."""
    idx = list(cover)
    r = len(idx)
    S = RE[idx].T + 1j * IM[idx].T                                  # (16, r) complex, exact small ints
    G = S.conj().T @ S
    b = S.conj().T @ DELTA
    detG = np.linalg.det(G)
    dG = int(round(detG.real))
    assert abs(detG.imag) < 1e-6 and abs(detG.real - dG) < 1e-6 and dG > 0, (cover, detG)
    c = np.linalg.solve(G, b)
    zc = np.rint(dG * c)
    zre, zim = zc.real.astype(np.int64), zc.imag.astype(np.int64)
    # exact check: S z == dG * delta, in integer arithmetic (S = RE + i IM)
    lhs_re = RE[idx].T @ zre - IM[idx].T @ zim
    lhs_im = RE[idx].T @ zim + IM[idx].T @ zre
    ok = np.array_equal(lhs_re, dG * DELTA) and not lhs_im.any()
    if not ok:
        return exact_valuations_fraction(cover)
    vals = [v2(int(zre[j]) ** 2 + int(zim[j]) ** 2) - 2 * v2(dG) for j in range(r)]
    return vals


def exact_valuations_fraction(cover):
    idx = list(cover)
    r = len(idx)
    rows, rhs = [], []
    for x in range(16):
        P = [int(RE[k, x]) for k in idx]
        Q = [int(IM[k, x]) for k in idx]
        rows.append([Fraction(v) for v in P] + [Fraction(-v) for v in Q])
        rhs.append(Fraction(int(DELTA[x])))
        rows.append([Fraction(v) for v in Q] + [Fraction(v) for v in P])
        rhs.append(Fraction(0))
    # Gaussian elimination, least squares not needed: system is consistent
    m, n = len(rows), 2 * r
    A = [row + [rhs[i]] for i, row in enumerate(rows)]
    piv_cols = []
    ri = 0
    for col in range(n):
        p = next((i for i in range(ri, m) if A[i][col] != 0), None)
        if p is None:
            continue
        A[ri], A[p] = A[p], A[ri]
        pv = A[ri][col]
        A[ri] = [a / pv for a in A[ri]]
        for i in range(m):
            if i != ri and A[i][col] != 0:
                f = A[i][col]
                A[i] = [a - f * bb for a, bb in zip(A[i], A[ri])]
        piv_cols.append(col)
        ri += 1
    assert len(piv_cols) == n, "dependent cover passed to the exact solver"
    sol = [A[i][n] for i in range(n)]
    vals = []
    for j in range(r):
        a, bq = sol[j], sol[r + j]
        nrm = a * a + bq * bq
        assert nrm != 0
        vals.append(v2(nrm.numerator) - v2(nrm.denominator))
    return vals


def pair_stats(cover, vals):
    """For a level-0 same-support pair: (support size, equal modulus?, Pauli-related?).
    Equal modulus: N(z_1) = N(z_2) for the exact coefficients. Pauli-related:
    the pointwise ratio of the two states on the common support is a fourth
    root of unity times a character (-1)^{z.x}, i.e. one is a Pauli translate
    of the other."""
    D = -min(vals)
    I0 = [k for k, v in zip(cover, vals) if v == -D]
    a, b = I0
    sup = SUPP[a]
    pts = np.flatnonzero(sup)
    sa = RE[a, pts] + 1j * IM[a, pts]
    sb = RE[b, pts] + 1j * IM[b, pts]
    ratio = sb / sa
    ratio = ratio / ratio[0]
    pauli = bool(np.all(np.abs(ratio.imag) < 1e-9))
    if pauli:
        l = (ratio.real < 0).astype(int)
        x0 = pts[0]
        V = [int(x) ^ int(x0) for x in pts]                      # direction space of the flat
        L = {v: int(l[t]) for t, v in enumerate(V)}
        pauli = all(L[v1 ^ v2] == (L[v1] + L[v2]) % 2 for v1 in V for v2 in V)
    return int(sup.sum()), pauli


def exact_coefficients_norm(cover):
    """N(z_j) for the scaled exact coefficients z_j = det(G) c_j (Gaussian integers)."""
    idx = list(cover)
    S = RE[idx].T + 1j * IM[idx].T
    G = S.conj().T @ S
    b = S.conj().T @ DELTA
    dG = int(round(np.linalg.det(G).real))
    zc = np.rint(dG * np.linalg.solve(G, b))
    return [int(zc[j].real) ** 2 + int(zc[j].imag) ** 2 for j in range(len(idx))]


def level0_structure(cover, vals):
    """Size of I_0 among the base terms and the support pattern of its members:
    'pair-same' (two terms, equal supports), 'triple-I', 'triple-II',
    'triple-repeat' (three with a repeated support), or 'k-terms'."""
    D = -min(vals)
    I0 = [k for k, v in zip(cover, vals) if v == -D]
    sup = [SUPP[k] for k in I0]
    # relation (0): even cover by the level-0 supports (automatic for D >= 1)
    even = not (np.sum(sup, axis=0) % 2).any() if D >= 1 else None
    if len(I0) == 2:
        pat = "pair-same" if np.array_equal(sup[0], sup[1]) else "pair-distinct"
    elif len(I0) == 3:
        distinct = len({s.tobytes() for s in sup}) == 3
        if not distinct:
            pat = "triple-repeat"
        else:
            contains = any(np.all(sup[a] | sup[b] == sup[a]) and np.all(sup[a] | sup[c] == sup[a])
                           for a, b, c in itertools.permutations(range(3)))
            pat = "triple-I" if contains else "triple-II"
    else:
        pat = f"{len(I0)}-terms"
    return D, len(I0), pat, even


def analyse(name, covers):
    depth = Counter()
    struct = Counter()
    pairs = Counter()
    bad_even = 0
    for cv in covers:
        vals = exact_valuations(cv)
        D, k0, pat, even = level0_structure(cv, vals)
        depth[D] += 1
        if D >= 2:
            struct[(k0, pat)] += 1
            if pat == "pair-same":
                size, pauli = pair_stats(cv, vals)
                nrm = exact_coefficients_norm(cv)
                I0 = [t for t, v in enumerate(vals) if v == -D]
                eqmod = nrm[I0[0]] == nrm[I0[1]]
                pairs[(size, eqmod, pauli)] += 1
        if even is False:
            bad_even += 1
    n = len(covers)
    surv = sum(v for d, v in depth.items() if d >= 2)
    log(f"{name}: {n} covers; depth histogram {dict(sorted(depth.items()))}; "
        f"depth >= 2: {surv} ({100.0 * surv / max(n, 1):.2f}%); level-0 structure of survivors "
        f"{dict(sorted(struct.items()))}; relation-(0) violations {bad_even}")
    log(f"  same-support level-0 pairs by (support size, equal modulus, Pauli-related): "
        f"{dict(sorted(pairs.items()))}")
    return {"n": n, "depth": {str(k): v for k, v in sorted(depth.items())}, "survivors": surv,
            "structure": {f"{k0}:{pat}": v for (k0, pat), v in sorted(struct.items())},
            "pairs": {f"{sz}:{'eq' if e else 'ne'}:{'pauli' if pl else 'nonpauli'}": v
                      for (sz, e, pl), v in sorted(pairs.items())}}


# --------------------------------------------------------- r = 5 covers ----
def covers5(E, pivot, deadline):
    """Full 5-covers containing the pivot with the other members in orbits at
    or above it: the r = 4 loop of DickeCoverEnumerator.covers with one more
    reduction level (pivot, partner, third member, pair kernel)."""
    F = E.F1
    i = int(pivot)
    members, partners = E.pivot_plan(i)
    member_mask = np.zeros(E.N, dtype=bool)
    member_mask[members] = True
    Qi, _ = _reduce(F, E.Q1, E.Q1[i])
    ar = np.arange(E.N)
    cands = []
    ntrip = 0
    for j in partners:
        j = int(j)
        if not np.any(Qi[j]):
            continue
        R, _ = _reduce(F, Qi, Qi[j])
        keep_m = member_mask & (ar > j)
        keep_m[i] = False
        ms = np.flatnonzero(keep_m)
        for m in ms:
            m = int(m)
            if not np.any(R[m]):
                continue
            keep = member_mask & (ar > m)
            keep[i] = False
            ids = np.flatnonzero(keep)
            if len(ids) < 2:
                continue
            R2, _ = _reduce(F, R[np.concatenate(([m], ids))], R[m])
            R2 = R2[1:]
            Rc, has = _canon_rows(F, R2)
            ids2, Rc = ids[has], Rc[has]
            if len(ids2) < 2:
                continue
            key = (Rc @ E.rng.integers(1, F.p, size=Rc.shape[1])) % F.p
            for g in _groups_by_key(key):
                for a, b in itertools.combinations(sorted(ids2[g].tolist()), 2):
                    cands.append(tuple(sorted((i, j, m, a, b))))
            ntrip += 1
        if time.time() > deadline:
            return None, ntrip, len(cands)
    found = E.decide_batch(cands)
    return sorted(found), ntrip, len(cands)


# ------------------------------------------------------------------ run ----
out = {}
cen3 = json.load(open(os.path.join(PD, "data", "census_D72_3.json")))
deg = json.load(open(os.path.join(PD, "data", "degenerate_D72.json")))
covers2 = [tuple(c) for c in cen3["covers2"]]
covers3 = [tuple(c) for c in cen3["covers"]]
assert len(covers2) == 6 and len(covers3) == 3317

out["covers2"] = analyse("full 2-covers (complete, stage H2 bases)", covers2)
for cv in covers2:
    vals = exact_valuations(cv)
    log(f"  2-cover {cv}: valuations {vals}, supports sizes {[int(SUPP[k].sum()) for k in cv]}")
out["covers3"] = analyse("independent full 3-covers (complete, stage H3 bases)", covers3)

covers4 = []
for fn in ["census_D72_4_0_1.json", "census_D72_4_240_241.json", "census_D72_4_340_341.json"]:
    rec = json.load(open(os.path.join(PD, "data", fn)))
    covers4 += [tuple(c) for c in rec["covers"]]
log(f"stored 4-cover census files: {len(covers4)} covers (pivots 0, 1, 240, 340)")
out["covers4_stored"] = analyse("independent full 4-covers, stored pivots 0, 1, 240, 340", covers4)

# further 4-cover pivots within the budget
extra4, piv4 = [], []
t = time.time()
for p in range(2, len(E.reps)):
    if time.time() - t > BUDGET4:
        break
    got, nc = E.covers(4, pivots=[int(E.reps[p])])
    got = [c for c in got if E.rank_mod2(c, False) == 4]
    extra4 += got
    piv4.append(p)
if piv4:
    log(f"extra 4-cover pivots {piv4[0]}..{piv4[-1]}: {len(extra4)} independent covers in {time.time() - t:.0f}s")
    out["covers4_extra"] = analyse(f"independent full 4-covers, pivots {piv4[0]}..{piv4[-1]}", extra4)
    out["covers4_extra"]["pivots"] = [piv4[0], piv4[-1]]
    out["covers4_all"] = analyse("independent full 4-covers, all enumerated here", covers4 + extra4)

# 5-covers on late pivots within the budget
all5, piv5 = [], []
t = time.time()
deadline = t + BUDGET5
for p in range(len(E.reps) - 1, -1, -1):
    if time.time() > deadline:
        break
    tp = time.time()
    got, ntrip, ncand = covers5(E, E.reps[p], deadline)
    if got is None:
        log(f"  pivot {p}: budget exhausted mid-pivot after {ntrip} triples, {ncand} candidates; dropped")
        break
    indep = [c for c in got if E.rank_mod2(c, False) == 5]
    dep = len(got) - len(indep)
    all5 += indep
    piv5.append(p)
    if got or ntrip:
        log(f"  pivot {p} (state {int(E.reps[p])}): {len(indep)} independent + {dep} dependent full 5-covers, "
            f"{ntrip} triples, {ncand} candidates, {time.time() - tp:.1f}s")
log(f"5-cover pivots {piv5[-1]}..{piv5[0]}: {len(all5)} independent covers in {time.time() - t:.0f}s")
out["covers5"] = analyse(f"independent full 5-covers, pivots {piv5[-1]}..{piv5[0]}", all5)
out["covers5"]["pivots"] = [piv5[-1], piv5[0]]

probe = [int(x) for x in os.environ.get("PROBE5", "").split(",") if x]
PROBE_S = float(os.environ.get("PROBE_S", "120"))
probe5 = []
for p in probe:
    tp = time.time()
    got, ntrip, ncand = covers5(E, E.reps[p], tp + PROBE_S)
    if got is None:
        log(f"  probe pivot {p}: budget exhausted after {ntrip} triples, {ncand} candidates; dropped")
        continue
    indep = [c for c in got if E.rank_mod2(c, False) == 5]
    log(f"  probe pivot {p} (state {int(E.reps[p])}): {len(indep)} independent + {len(got) - len(indep)} dependent "
        f"full 5-covers, {ntrip} triples, {ncand} candidates, {time.time() - tp:.1f}s")
    probe5.append((p, indep))
for p, indep in probe5:
    if indep:
        out[f"covers5_pivot{p}"] = analyse(f"independent full 5-covers, pivot {p}", indep)

# cross-check on pivot 340 against NOTES 8.12 (48 4-covers; 1,103 5-covers)
c4_340 = [tuple(c) for c in json.load(open(os.path.join(PD, "data", "census_D72_4_340_341.json")))["covers"]]
out["check_340"] = {"covers4_stored": len(c4_340)}
log(f"pivot 340 stored 4-covers: {len(c4_340)}")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rank5_costing_counts.json"), "w") as f:
    json.dump(out, f, indent=1)
log("done")

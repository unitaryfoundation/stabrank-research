#!/usr/bin/env python3
"""Round 29 route 50: the edge scheme of S1545, re-implemented, with explicit decompositions that
are verified exactly (every term a stabilizer state up to a scalar, terms summing to c)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_50_lib as lib
from r26_04_amax import is_stabilizer

BETA = [(a, b) for a in range(-2, 3) for b in range(-2, 3)]
MU = [(1, 0), (0, 1), (-1, 0), (0, -1)]
mul = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
Z = (0, 0)


def pc(p, q):
    if p == Z or q == Z:
        return int(p != Z or q != Z)
    return 1 if any(mul(q, u) == p for u in MU) else 2


_memo = {}


def scost(vals, d):
    """min cost of d 1_parent + c on the strand below (levels vals = ((h,n),...)); returns (cost, plan)."""
    key = (vals, d)
    if key in _memo:
        return _memo[key]
    (h, n), rest = vals[0], vals[1:]
    best = (99, None)
    for b in BETA:
        c0 = pc(d, b)
        if not rest:
            c = c0 + pc(sub(h, b), sub(n, b))
            if c < best[0]:
                best = (c, (b, None))
            continue
        for gi, (g, o) in enumerate(((h, n), (n, h))):
            c = c0 + int(o != b) + scost(rest, sub(g, b))[0]
            if c < best[0]:
                best = (c, (b, gi))
    _memo[key] = best
    return best


def root_best(f1, f2, gam, lev1, lev2):
    best = (99, None)
    for B in BETA:
        A = (gam[0] + B[0], gam[1] + B[1])
        AB = (A[0] + B[0], A[1] + B[1])
        c = int(A != Z) + int(B != Z) + scost(lev1, sub(f1, AB))[0] + scost(lev2, sub(f2, AB))[0]
        if c < best[0]:
            best = (c, B)
    return best


def bounds(cr, ci, sa, L):
    """vectorised total cost via a table over (level tuple, d)."""
    N = len(cr)
    gam = (cr[:, 2], ci[:, 2])
    tot = np.full(N, 99, dtype=np.int64)
    lv, f, uidx = [], [], []
    for a in (0, 1):
        A = np.stack([cr[:, sa[a][1:]], ci[:, sa[a][1:]]], axis=2).reshape(N, -1)
        uniq, inv = np.unique(A, axis=0, return_inverse=True)
        lv.append([tuple((tuple(r[4 * i:4 * i + 2]), tuple(r[4 * i + 2:4 * i + 4])) for i in range(L))
                   for r in uniq.tolist()])
        uidx.append(inv.reshape(-1))
        f.append((cr[:, sa[a][0]], ci[:, sa[a][0]]))
    for B in BETA:
        Ar, Ai = gam[0] + B[0], gam[1] + B[1]
        c = ((Ar != 0) | (Ai != 0)).astype(np.int64) + int(B != Z)
        for a in (0, 1):
            dr, di = f[a][0] - Ar - B[0], f[a][1] - Ai - B[1]
            keys = np.stack([uidx[a], dr, di], 1)
            uk, ik = np.unique(keys, axis=0, return_inverse=True)
            vals = np.array([scost(lv[a][u], (r, i))[0] for u, r, i in uk.tolist()], dtype=np.int64)
            c = c + vals[ik.reshape(-1)]
        tot = np.minimum(tot, c)
    return tot


def term(parts):
    """parts: list of (value, point set); the function sum value*1_set (sets disjoint)."""
    t = {}
    for val, S in parts:
        if val != Z:
            for p in S:
                t[p] = val
    return t


def glue(p, P, q, T):
    k = pc(p, q)
    return [] if k == 0 else [term([(p, P), (q, T)])] if k == 1 else [term([(p, P)]), term([(q, T)])]


def strand_terms(vals, d, parent, cellsets):
    """cellsets = [(H^k, N^k), ...] point sets from this level on."""
    cost, (b, gi) = scost(vals, d)
    (h, n), (H, Nn) = vals[0], cellsets[0]
    out = glue(d, parent, b, H | Nn)
    if gi is None:
        return out + glue(sub(h, b), H, sub(n, b), Nn)
    (g, o), (G, O) = ((h, n), (H, Nn)) if gi == 0 else ((n, h), (Nn, H))
    out += [term([(sub(o, b), O)])] if o != b else []
    return out + strand_terms(vals[1:], sub(g, b), G, cellsets[1:])


def is_stab_fn(t):
    sup = sorted(t)
    if not sup:
        return False
    z0 = t[sup[0]]
    zval = {}
    for p in sup:
        u = next((j for j, u in enumerate(MU) if mul(z0, u) == t[p]), None)
        if u is None:
            return False
        zval[p] = u
    return is_stabilizer(sup, zval)


def check_sample(ch, atoms, cr, ci, sa, L, ub, ns, M, rng):
    st = ch["states"]
    G0 = atoms[0] | atoms[1] | atoms[2]
    picks = rng.sample(range(len(cr)), min(ns, len(cr)))
    hi = np.nonzero(ub >= M)[0].tolist()
    picks += rng.sample(hi, min(ns, len(hi)))
    bad = 0
    for j in picks:
        c = [(int(cr[j, a]), int(ci[j, a])) for a in range(len(atoms))]
        lev = [tuple((c[sa[a][1 + 2 * i]], c[sa[a][2 + 2 * i]]) for i in range(L)) for a in (0, 1)]
        cost, B = root_best(c[0], c[1], c[2], lev[0], lev[1])
        A = (c[2][0] + B[0], c[2][1] + B[1])
        terms = [term([(A, G0)])] if A != Z else []
        if B != Z:
            terms.append({p: mul(B, lib.GV[int(st[0][p])]) for p in G0})
        AB = (A[0] + B[0], A[1] + B[1])
        for a in (0, 1):
            cs = [(atoms[sa[a][1 + 2 * i]], atoms[sa[a][2 + 2 * i]]) for i in range(L)]
            terms += strand_terms(lev[a], sub(c[a], AB), atoms[a], cs)
        tot = {}
        for t in terms:
            for p, z in t.items():
                tot[p] = (tot.get(p, Z)[0] + z[0], tot.get(p, Z)[1] + z[1])
        ok = len(terms) == cost == ub[j] and all(is_stab_fn(t) for t in terms)
        ok = ok and all(tot.get(p, Z) == c[i] for i, Aset in enumerate(atoms) for p in Aset)
        ok = ok and all(z == Z for p, z in tot.items() if not any(p in Aset for Aset in atoms))
        bad += not ok
    print("  explicit decompositions checked: %d (%d with UB>=M), failures %d"
          % (len(picks), min(ns, len(hi)), bad), flush=True)

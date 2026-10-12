#!/usr/bin/env python3
"""Round 29 route 31: explicit decompositions of route 23's fan 0/1 vectors with CROSS-LEAF merging.
Scheme of Lemma 2.1 (23-zero-one-shallow.md): block constants beta_b, edge groups, root/inner
corrections, leaf residuals c 1_Y; each indicator piece expanded in all its 1- or 2-term forms
(flat; two flats; quadric pair 1/2 1_T + 1/2 (2 1_Y - 1_T)); then terms are merged greedily
(two terms whose sum is 0 or a multiple of one stabilizer state become one).  Every reported
decomposition is re-verified exactly (sum = t, each term a stabilizer multiple).
Usage: uv run --with numpy python scripts/r29_31_ub.py file.json [maxconf]
"""
import sys, os, json, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_23_dp as dpm
from r29_31_lib import vec, flat_basis, is_stab_multiple, indicator, flats_inside

CACHE = {}


def stab(w):
    k = np.round(w * 4).tobytes()
    if k not in CACHE:
        CACHE[k] = is_stab_multiple(w)
    return CACHE[k]


def forms(c, Y, T, N):
    Y = sorted(Y)
    if not Y or c == 0:
        return [[]]
    out = []
    if flat_basis(Y) is not None:
        return [[c * indicator(Y, N)]]
    if len(Y) % 2 == 0 and len(Y) <= 16:
        seen = set()
        for F in flats_inside(Y, len(Y) // 2):
            G = frozenset(Y) - F
            if flat_basis(sorted(G)) is not None and G not in seen:
                seen.add(F)
                out.append([c * indicator(F, N), c * indicator(G, N)])
    if T is not None and set(Y) <= set(T) and flat_basis(sorted(T)) is not None:
        s = 2 * indicator(Y, N) - indicator(T, N)
        if stab(s):
            out.append([c / 2 * indicator(T, N), c / 2 * s])
    if not out:
        raise ValueError("no 2-term form for a piece of size %d" % len(Y))
    return out


def merge(terms, rng=None):
    terms = [t for t in terms if np.abs(t).max() > 1e-9]
    changed = True
    while changed:
        changed = False
        idx = list(itertools.combinations(range(len(terms)), 2))
        if rng:
            rng.shuffle(idx)
        for i, j in idx:
            s = terms[i] + terms[j]
            if np.abs(s).max() < 1e-9 or stab(s):
                terms = [t for k, t in enumerate(terms) if k not in (i, j)]
                if np.abs(s).max() > 1e-9:
                    terms.append(s)
                changed = True
                break
    return terms


def scheme(t, states, m, blocks):
    """yields lists of alternative-form lists (one per piece), over all beta assignments."""
    blist, blev, par, kids = blocks
    N = len(t)
    nb = len(blist)
    leafq = {}
    for v in states:
        sup = frozenset(int(p) for p in np.nonzero(np.array(v) >= 0)[0])
        for i, b in enumerate(blist):
            if sup == frozenset(b):
                leafq[i] = sorted(sup)
    inner = {i: set() for i in range(nb)}
    for c in par:
        inner[par[c][0]] |= set(par[c][1])
    for beta in itertools.product((0, 1), repeat=nb):
        pieces = []
        for i in range(nb):
            T = sorted(blist[i])
            if i in par:
                p, lo = par[i]
                g = int(t[lo[0]])
                e = (g - beta[p]) * indicator(lo, N) + beta[i] * indicator(T, N)
                pieces.append([[e]] if np.abs(e).max() > 0 else [[]])
            else:
                pieces.append([[beta[i] * indicator(T, N)]] if beta[i] else [[]])
            if i in kids:
                Nc = [x for x in T if x not in inner[i]]
                n = int(t[Nc[0]]) if Nc else beta[i]
                pieces.append(forms(n - beta[i], Nc, leafq.get(i, T), N))
            else:
                r = {x: int(t[x]) - beta[i] for x in T}
                vals = set(r.values()) - {0}
                assert len(vals) <= 1, "leaf residual with two values"
                c = vals.pop() if vals else 0
                pieces.append(forms(c, [x for x in T if r[x]], T, N))
        yield beta, pieces

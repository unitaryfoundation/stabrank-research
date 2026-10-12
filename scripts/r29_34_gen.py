#!/usr/bin/env python3
"""Round 29 route 34: Theorem 2.1 scheme (S1220) for fan chains of any L, rebuilt from the pieces.
Blocks: root = support of piece 1 at level 0; every piece with support on two levels k, k+1 is a
protrusion B_F (F at level k, T at level k+1).  Spine block p: beta_p = n_p (value on N_p = T_p
minus its child flats).  Non-leaf block b: edge (g_b - n_p) 1_F + n_b 1_T (one term).  Leaf: as in
r29_34_m10 (constant: one edge term; half-block: edge, 1/2 1_T, 1/2 s), parallel half/half pairs
fused.  Prints max terms per span against M - #spine.  Exact (Fractions).
Usage: uv run --with numpy python scripts/r29_34_gen.py file.json r [all|notexcl] [maxvec]
"""
import sys, os, json
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_34_lib import vadd, ind, is_stab_mult
from r29_34_m6 import dirs

H = Fraction(1, 2)


def structure(states, m):
    npts = len(states[0])
    levels = {}
    for j, s in enumerate(states):
        for x in range(npts):
            if s[x] >= 0:
                levels.setdefault(j, {}).setdefault(x >> m, set()).add(x)
    root = frozenset(levels[1][0])
    prot = [(k, frozenset(d[k]), frozenset(d[k + 1])) for j, d in levels.items()
            if len(d) == 2 for k in [min(d)]]
    blocks = [(0, root)] + [(k + 1, T) for k, F, T in prot]
    parent = []
    for k, F, T in prot:
        p = next(i for i, (kb, Tb) in enumerate(blocks) if kb == k and F <= Tb)
        parent.append(p)
    kids = {i: [q for q, p in enumerate(parent) if p == i] for i in range(len(blocks))}
    return blocks, prot, parent, kids


def scheme(supp, st, m):
    blocks, prot, parent, kids = st
    S = set(supp)
    val = lambda P: 1 if min(P) in S else 0
    n = {}
    for i, (k, T) in enumerate(blocks):
        N = T - frozenset().union(*[prot[q][1] for q in kids[i]]) if kids[i] else T
        n[i] = val(N) if N else 0
    terms, edges, halves = [], {}, {}
    if n[0]:
        terms.append(ind(blocks[0][1]))
    for q, (k, F, T) in enumerate(prot):
        b, p = q + 1, parent[q]
        e = ind(F, (val(F) - n[p], 0)) if val(F) != n[p] else {}
        Y = frozenset(x for x in T if x in S)
        if kids[b] or Y == T or not Y:                 # spine block or constant leaf
            z = n[b] if kids[b] else (1 if Y else 0)
            w = vadd(e, ind(T, (z, 0)))
            if w:
                terms.append(w)
        else:
            edges[q], halves[q] = e, ind(T, (H, 0))
            terms.append(vadd(ind(Y), ind(T, (-H, 0))))
    hq, used = sorted(halves), set()
    for q in hq:
        if q in used:
            continue
        r = next((r for r in hq if r != q and r not in used and dirs(prot[r][1]) == dirs(prot[q][1])), None)
        g = [q] if r is None else [q, r]
        used |= set(g)
        for part in (edges, halves):
            w = vadd(*[part[i] for i in g])
            if w:
                terms.append(w)
    nspine = sum(1 for i in range(len(blocks)) if kids[i])
    return terms, nspine


if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    mode = sys.argv[2] if len(sys.argv) > 2 else "all"
    maxvec = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
    for inst in data:
        m, M, states = inst["m"], inst["M"], inst["states"]
        st = structure(states, m)
        vs = [v for v in inst["vectors"] if mode == "all" or v["ub"] >= M][:maxvec]
        hist, bad, worst, nsp = {}, 0, 0, None
        for v in vs:
            terms, nsp = scheme(v["support"], st, m)
            ok = vadd(ind(v["support"]), *[{x: (-c[0], -c[1]) for x, c in w.items()}
                                          for w in terms]) == {}
            ok = ok and all(is_stab_mult(w) for w in terms)
            bad += not ok
            worst = max(worst, len(terms))
            key = (v["emin"], v["ub"] >= M, len(terms))
            hist[key] = hist.get(key, 0) + 1
        nl = sum(1 for i in st[3] if not st[3][i])
        print("trial %d M=%d blocks=%d leaves=%d spine=%s: %d vectors, failures %d, max terms %d"
              " (M - spine = %s); (emin, notexcl, terms) -> %s" % (
                  inst["trial"], M, len(st[0]), nl, nsp, len(vs), bad, worst,
                  None if nsp is None else M - nsp, sorted(hist.items())), flush=True)

#!/usr/bin/env python3
"""Round 29 route 34: Theorem 2.1 scheme (route 31, card S1220) built from scratch for L = 1 fans
(root + 2s leaves), on every dumped 0/1 vector; exact verification (Fractions for the halves).
Root: beta_0 = n_0.  Leaf j: constant -> edge (g_j - n_0) 1_{F_j}|0> + z_j 1_{T_j}|1>;
half-block -> edge (g_j - n_0) 1_{F_j}|0>, residual 1_Y = 1/2 1_T + 1/2 (2 1_Y - 1_T).
Parallel pairs (equal direction spaces of F_j): fuse edges of half/half pairs, and fuse the halves.
Usage: uv run --with numpy python scripts/r29_34_m10.py attacks/round29-depth/data/r29_31_M10.json
"""
import sys, os, json
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_34_lib import vadd, ind, is_stab_mult
from r29_34_m6 import dirs

H = (Fraction(1, 2), Fraction(0))


def scheme(supp, states, m):
    S = set(supp)
    npts = len(states[0])
    lev = lambda j, k: frozenset(x for x in range(npts) if states[j][x] >= 0 and x >> m == k)
    Bs = [j for j in range(len(states)) if lev(j, 0) and lev(j, 1)]
    T0 = lev(1, 0)
    Fj = [lev(j, 0) for j in Bs]
    Tj = [lev(j, 1) for j in Bs]
    N0 = T0 - frozenset().union(*Fj)
    n0 = 1 if N0 and min(N0) in S else 0
    terms, edges, halves, info = [], {}, {}, []
    if n0:
        terms.append(ind(T0))
    for j in range(len(Bs)):
        g = 1 if min(Fj[j]) in S else 0
        Y = frozenset(x for x in Tj[j] if x in S)
        e = ind(Fj[j], (g - n0, 0)) if g != n0 else {}
        if Y == Tj[j] or not Y:                       # constant leaf
            z = 1 if Y else 0
            w = vadd(e, ind(Tj[j], (z, 0)))
            if w:
                terms.append(w)
            info.append("c")
        else:                                         # half-block leaf
            edges[j] = e
            halves[j] = ind(Tj[j], H)
            terms.append(vadd(ind(Y), ind(Tj[j], (-H[0], 0))))   # 1/2 s_j = 1_Y - 1/2 1_T
            info.append("h")
    hj = sorted(halves)
    used = set()
    for j in hj:                                      # parallel pairing among half-block leaves
        if j in used:
            continue
        k = next((k for k in hj if k != j and k not in used and dirs(Fj[k]) == dirs(Fj[j])), None)
        group = [j] if k is None else [j, k]
        used |= set(group)
        for part in (edges, halves):
            w = vadd(*[part[i] for i in group])
            if w:
                terms.append(w)
    return terms, "".join(info), len(used & set(hj))


if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    for inst in data:
        m, M, states = inst["m"], inst["M"], inst["states"]
        hist, bad = {}, 0
        for v in inst["vectors"]:
            terms, pat, _ = scheme(v["support"], states, m)
            ok = vadd(ind(v["support"]), *[{x: (-c[0], -c[1]) for x, c in w.items()}
                                          for w in terms]) == {}
            ok = ok and all(is_stab_mult(w) for w in terms)
            bad += not ok
            key = ("notexcl" if v["ub"] >= M else "excl", v["emin"], len(terms))
            hist[key] = hist.get(key, 0) + 1
        print("trial %d M=%d: %d vectors, failures %d, (class, emin, terms) -> count %s" % (
            inst["trial"], M, len(inst["vectors"]), bad, sorted(hist.items())), flush=True)

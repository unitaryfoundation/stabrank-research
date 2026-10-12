#!/usr/bin/env python3
"""Round 29 route 31: the PAIRED edge scheme for fan 0/1 vectors (31-fan-rank.md Theorem 2.1).
Spine constants beta_p = n_p (t on N_p); leaf constants beta = z for constant leaves, 0 for
half-block leaves; terms = root constant, edge groups (g - beta_par) 1_F + beta 1_T, leaf residual
1_Y = 1/2 1_T + 1/2 (2 1_Y - 1_T) (mode q) or, in mode l, also the line splittings of frames.
Then greedy merging (sum of two terms 0 or a stabilizer multiple), several random orders.
Exact check of every output.  Prints per span: histogram of term counts, M, #spine blocks.
Usage: uv run --with numpy python -W ignore scripts/r29_31_pair.py file.json mode [orders]
"""
import sys, os, json, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_23_dp as dpm
from r29_31_ub import merge, forms
from r29_31_lib import is_stab_multiple, indicator


def pieces_of(t, blocks, N):
    blist, blev, par, kids = blocks
    inner = {i: set() for i in range(len(blist))}
    for c in par:
        inner[par[c][0]] |= set(par[c][1])
    beta = {}
    for i in range(len(blist)):
        T = sorted(blist[i])
        if i in kids:
            Nc = [x for x in T if x not in inner[i]]
            beta[i] = int(round(t[Nc[0]].real)) if Nc else 0
        else:
            vals = {int(round(t[x].real)) for x in T}
            beta[i] = vals.pop() if len(vals) == 1 else 0
    fixed, alts = [], []
    for i in range(len(blist)):
        T = sorted(blist[i])
        if i in par:
            p, lo = par[i]
            g = int(round(t[lo[0]].real))
            fixed.append((g - beta[p]) * indicator(lo, N) + beta[i] * indicator(T, N))
        elif beta[i]:
            fixed.append(beta[i] * indicator(T, N))
        if i not in kids:
            Y = [x for x in T if int(round(t[x].real)) - beta[i] != 0]
            if Y:
                c = int(round(t[Y[0]].real)) - beta[i]
                alts.append(forms(c, Y, T, N))
    return fixed, alts, sum(1 for i in range(len(blist)) if i in kids)


if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    mode = sys.argv[2]
    orders = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    rng = random.Random(5)
    for inst in data:
        m, M = inst["m"], inst["M"]
        sts = [np.array(s) for s in inst["states"]]
        blocks = dpm.tree(sts, m)
        N = len(sts[0])
        hist, spine = {}, None
        deep_only = len(sys.argv) > 4 and sys.argv[4] == "deep"
        for v in inst["vectors"]:
            if deep_only and v["ub"] < M:
                continue
            t = np.zeros(N, complex)
            t[v["support"]] = 1
            fixed, alts, spine = pieces_of(t, blocks, N)
            if mode == "q":
                alts = [[f[-1]] for f in alts]          # quadric form only (last option)
            best = None
            for ch in itertools.product(*alts):
                terms = fixed + [w for f in ch for w in f]
                for o in range(orders):
                    red = merge(list(terms), rng if o else None)
                    if best is None or len(red) < len(best):
                        best = red
            assert np.abs(sum(best) - t).max() < 1e-9
            assert all(is_stab_multiple(w) for w in best)
            key = (v["emin"], v["ub"] >= M, len(best))
            hist[key] = hist.get(key, 0) + 1
        if not hist:
            print("trial %d M=%d: no vectors selected" % (inst["trial"], M), flush=True)
            continue
        print("trial %d M=%d spine=%d: (emin, notExcl, terms)->count %s; max terms %d" % (
            inst["trial"], M, spine, sorted(hist.items()), max([k[2] for k in hist] + [0])), flush=True)

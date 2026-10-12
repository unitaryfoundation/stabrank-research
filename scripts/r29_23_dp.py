#!/usr/bin/env python3
"""Round 29 route 23: optimal 'edge scheme' bound (Lemma 2.1 of 23-zero-one-shallow.md) by a DP over
the block tree, for every 0/1 vector of a chain span; combined with route 16's bound UB16.
DP: each block b gets a constant beta_b in {0,1}; cost = [beta_root != 0] + sum over non-root b of
[(g_b - beta_parent, beta_b) != 0] + leaf residual chi_block(t|b - beta_b) + non-leaf correction
chi_block((n_b - beta_b) 1_{N_b}).  Prints the vectors with min(UB16, DP) >= M (not excluded).
Usage: uv run --with numpy python scripts/r29_23_dp.py m L strands s trials seed step
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_16_zo as zo
import r29_23_fan as fan


def tree(states, m):
    (blist, blev, own), msg = zo.blocks_of(states, m)
    where = {p: i for i, b in enumerate(blist) for p in b}
    par, kids = {}, {}
    for s in states:
        sup = np.nonzero(s >= 0)[0].tolist()
        ls = sorted({p >> m for p in sup})
        if len(ls) == 2:
            up = [p for p in sup if p >> m == ls[1]]
            lo = [p for p in sup if p >> m == ls[0]]
            par[where[up[0]]] = (where[lo[0]], lo)
            kids.setdefault(where[lo[0]], []).append(where[up[0]])
    return blist, blev, par, kids


def dp_bound(t, atom, blist, blev, par, kids, bc):
    def chi(i, vals):                       # vals: point -> value on block i
        cells, cands = bc[i]
        rep = {atom[p]: vals.get(p, 0) for p in blist[i]}
        return zo.block_rank([rep[c] for c in cells], cands, len(cells) + 1)

    def Ncell(i):
        inner = set()
        for c in kids.get(i, []):
            inner |= set(par[c][1])
        return [p for p in blist[i] if p not in inner]

    memo = {}

    def cost(i, bpar):                      # i non-root
        if (i, bpar) in memo:
            return memo[(i, bpar)]
        g = int(t[par[i][1][0]])
        best = 10 ** 6
        for beta in (0, 1):
            c = int((g - bpar, beta) != (0, 0))
            if i not in kids:
                c += chi(i, {p: int(t[p]) - beta for p in blist[i]})
            else:
                N = Ncell(i)
                nb = int(t[N[0]]) if N else beta
                if nb != beta:
                    c += chi(i, {p: nb - beta for p in N})
                c += sum(cost(k, beta) for k in kids[i])
            best = min(best, c)
        memo[(i, bpar)] = best
        return best
    total = 0
    for i, b in enumerate(blist):
        if blev[i] == 0:
            N = Ncell(i)
            nb = int(t[N[0]]) if N else 0
            best = 10 ** 6
            for beta in (0, 1):
                c = int(beta != 0) + (chi(i, {p: nb - beta for p in N}) if nb != beta else 0)
                c += sum(cost(k, beta) for k in kids.get(i, []))
                best = min(best, c)
            total += best
    return total


def run(states, m, tag):
    rec = []
    orig = zo.emin_list
    zo.emin_list = lambda res, xs: (lambda o: (rec.append((o[0], xs[0])), o)[1])(orig(res, xs))
    try:
        rows = zo.analyse(states, m, tag)
    finally:
        zo.emin_list = orig
    from r26_04_amax import atoms_of
    atom, _ = atoms_of(states)
    blist, blev, par, kids = tree(states, m)
    bc = [zo.block_candidates(b, atom) for b in blist]
    M = len(states)
    good = [r for r in rec if r[0] is not None]
    worst, notex = 0, []
    for (e, x), row in zip(good, rows):
        t = np.zeros(len(states[0]), dtype=np.int64)
        t[list(x)] = 1
        d = dp_bound(t, atom, blist, blev, par, kids, bc)
        u = min(d, row[1]) if row[1] is not None else d
        worst = max(worst, u)
        if u >= M:
            notex.append(e)
    print("  DP: max min(UB16,DP)=%d M=%d not excluded=%d depths %s" %
          (worst, M, len(notex), sorted(set(notex))), flush=True)


if __name__ == "__main__":
    m, L, strands, s, trials, seed = (int(a) for a in sys.argv[1:7])
    step = sys.argv[7] if len(sys.argv) > 7 else "h"
    rng = random.Random(seed)
    for tr in range(trials):
        ch = fan.build(m, L, strands, s, rng, step)
        if ch is not None:
            run(ch["states"], m, "fan m=%d L=%d s=%d trial %d" % (m, L, s, tr))

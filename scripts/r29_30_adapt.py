#!/usr/bin/env python3
"""Round 29 route 30: rebuild a Chain (r29_30_lib) from the piece list of route 23's builders
(r29_23_quarter.build, r29_23_fan.build) and run the exact checks of r29_30_run on it.
Usage: uv run --with numpy python scripts/r29_30_adapt.py quarter m L strands trials seed [emin]
       uv run --with numpy python scripts/r29_30_adapt.py fan m L strands s trials seed step [emin]"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r29_30_lib import Chain
import r29_30_run as run


def to_chain(states, m):
    pcs = []
    for s in states:
        sup = np.nonzero(s >= 0)[0].tolist()
        pcs.append({p: (1 if s[p] == 0 else -1) for p in sup})
    lev = lambda p: p >> m
    base = lambda p: p & ((1 << m) - 1)
    L = max(lev(p) for d in pcs for p in d)
    ch = Chain(m, L)
    assert ch.n == m + max(1, L.bit_length())
    one = [d for d in pcs if len({lev(p) for p in d}) == 1]
    two = [d for d in pcs if len({lev(p) for p in d}) == 2]
    roots = [d for d in one if lev(next(iter(d))) == 0 and set(d.values()) == {1}]
    for u0 in roots:
        T = frozenset(base(p) for p in u0)
        w = [d for d in one if d is not u0 and frozenset(base(p) for p in d) == T
             and lev(next(iter(d))) == 0][0]
        ch.add(0, T, 1, {base(p): v for p, v in w.items()})
    for k in range(L):
        for d in two:
            lo = [p for p in d if lev(p) == k]
            if min(lev(p) for p in d) != k:
                continue
            up = [p for p in d if lev(p) == k + 1]
            F = frozenset(base(p) for p in lo)
            T = frozenset(base(p) for p in up)
            eps = d[up[0]]
            par = [i for i, b in enumerate(ch.B) if b['k'] == k and F <= b['T']]
            assert len(par) == 1, "(iii) fails"
            assert ch.B[par[0]]['eps'] == d[lo[0]]
            w = [e for e in one if lev(next(iter(e))) == k + 1 and
                 frozenset(base(p) for p in e) == T]
            assert len(w) == 1, "(i) fails"
            ch.add(k + 1, T, eps, {base(p): v for p, v in w[0].items()}, par[0], F)
    ch.check()
    assert len(ch.pieces()) == len(states)
    return ch


if __name__ == "__main__":
    a = sys.argv
    if a[1] == 'quarter':
        import r29_23_quarter as q
        m, L, strands, trials, seed = (int(x) for x in a[2:7])
        rng = random.Random(seed)
        gen = lambda: q.build(m, L, strands, rng, False)
        emin_flag = len(a) > 7 and a[7] == 'emin'
    else:
        import r29_23_fan as f
        m, L, strands, s, trials, seed = (int(x) for x in a[2:8])
        rng = random.Random(seed)
        gen = lambda: f.build(m, L, strands, s, rng, a[8])
        emin_flag = len(a) > 9 and a[9] == 'emin'
    for tr in range(trials):
        res = gen()
        if res is None:
            print("trial %d rejected" % tr); continue
        ch = to_chain(res['states'], m)
        print("trial %d:" % tr, end=" ")
        run.report(ch, emin_flag)

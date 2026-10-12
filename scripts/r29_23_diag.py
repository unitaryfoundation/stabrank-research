#!/usr/bin/env python3
"""Round 29 route 23: diagnostics for fan chains (r29_23_fan.build): for the full-depth 0/1 vectors
print per non-root block the pattern of t (values on child cells / on Z,N for leaves) and UB16.
Usage: uv run --with numpy python scripts/r29_23_diag.py m L strands s seed trial step [maxprint]
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_23_fan as fan
import r29_16_zo as zo

m, L, strands, s, seed, trial = (int(a) for a in sys.argv[1:7])
step = sys.argv[7]
maxprint = int(sys.argv[8]) if len(sys.argv) > 8 else 6
rng = random.Random(seed)
for tr in range(trial + 1):
    ch = fan.build(m, L, strands, s, rng, step)
st = ch["states"]
rec = []
orig = zo.emin_list
zo.emin_list = lambda res, xs: (lambda o: (rec.append((o[0], xs[0])), o)[1])(orig(res, xs))
rows = zo.analyse(st, m, "diag")
(blist, blev, own), msg = zo.blocks_of(st, m)
where = {p: i for i, b in enumerate(blist) for p in b}
cells = {}                      # block -> list of (name, points)
for s_ in st:
    sup = np.nonzero(s_ >= 0)[0].tolist()
    ls = sorted({p >> m for p in sup})
    if len(ls) == 2:
        lo = [p for p in sup if p >> m == ls[0]]
        cells.setdefault(where[lo[0]], []).append(lo)
signs = {}
for i, b in enumerate(blist):
    if blev[i] == L:
        us = [s_ for s_ in st if set(np.nonzero(s_ >= 0)[0].tolist()) == set(b)]
        signs[i] = sorted(set(int(us[0][p]) for p in b)) if us else None
good = [r for r in rec if r[0] is not None]
cnt = 0
for (e, x), row in zip(good, rows):
    if e < 2 * L + 2 or cnt >= maxprint:
        continue
    cnt += 1
    t = np.zeros(len(st[0]), dtype=int)
    t[list(x)] = 1
    out = []
    for i, b in enumerate(blist):
        if i in cells:
            g = [int(t[c[0]]) for c in cells[i]]
            inner = set().union(*map(set, cells[i]))
            N = [p for p in b if p not in inner]
            out.append("L%d:g=%s,nu=%s" % (blev[i], "".join(map(str, g)), t[N[0]] if N else "-"))
        else:
            vals = sorted({(int(t[p]), int(st[[k for k, s_ in enumerate(st)
                                                if s_[p] >= 0 and set(np.nonzero(s_ >= 0)[0].tolist()) == set(b)][0]][p]))
                           for p in b})
            out.append("leaf:%s" % vals)
    print("e=%d UB=%s  %s" % (e, row[1], " | ".join(out)))
print("full-depth vectors:", sum(1 for r in good if r[0] >= 2 * L + 2))

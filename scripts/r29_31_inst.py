#!/usr/bin/env python3
"""Round 29 route 31: dump route 23's fan instances (r29_23_dp construction, unchanged) and their
full-depth 0/1 vectors not excluded by min(UB16, DP).  Writes JSON to attacks/round29-depth/data/.
States: exponent vectors (value i^v, -1 = zero) on 2^(m+r) points, index = x | (level << m).
Usage: uv run --with numpy python scripts/r29_31_inst.py m L strands s trials seed step out.json
"""
import sys, os, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_16_zo as zo
import r29_23_fan as fan
import r29_23_dp as dpm
from r26_04_amax import atoms_of


def collect(states, m, tag):
    rec = []
    orig = zo.emin_list
    zo.emin_list = lambda res, xs: (lambda o: (rec.append((o[0], xs[0])), o)[1])(orig(res, xs))
    try:
        rows = zo.analyse(states, m, tag)
    finally:
        zo.emin_list = orig
    atom, _ = atoms_of(states)
    blist, blev, par, kids = dpm.tree(states, m)
    bc = [zo.block_candidates(b, atom) for b in blist]
    M = len(states)
    good = [r for r in rec if r[0] is not None]
    out = []
    for (e, x), row in zip(good, rows):
        t = np.zeros(len(states[0]), dtype=np.int64)
        t[list(x)] = 1
        d = dpm.dp_bound(t, atom, blist, blev, par, kids, bc)
        u = min(d, row[1]) if row[1] is not None else d
        out.append(dict(support=sorted(int(p) for p in x), emin=int(e), ub=int(u)))
    return out


if __name__ == "__main__":
    m, L, strands, s, trials, seed = (int(a) for a in sys.argv[1:7])
    step, outp = sys.argv[7], sys.argv[8]
    rng = random.Random(seed)
    res = []
    for tr in range(trials):
        ch = fan.build(m, L, strands, s, rng, step)
        if ch is None:
            continue
        st = ch["states"]
        vecs = collect(st, m, "fan trial %d" % tr)
        M = len(st)
        deep = [v for v in vecs if v["ub"] >= M]
        print("trial", tr, "M", M, "vectors", len(vecs), "not excluded", len(deep),
              "emins", sorted(set(v["emin"] for v in deep)), flush=True)
        res.append(dict(trial=tr, m=m, M=M, states=[[int(c) for c in v] for v in st],
                        vectors=vecs))
    with open(outp, "w") as f:
        json.dump(res, f)
    print("wrote", outp)

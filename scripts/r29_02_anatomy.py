#!/usr/bin/env python3
"""Round 29 route 02: anatomy of the rays of one sign chain (which levels a ray touches, how many
points per level, and which named sets it lives on).
Usage: python3 scripts/r29_02_anatomy.py L seed trial maxflats m same|free bias fc
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_02_chain import build_chain_rec
from r29_02_rays import sigma_amax_rays

L, seed, trial, maxflats, m = (int(a) for a in sys.argv[1:6])
same_T, bias, fc = sys.argv[6] == "same", float(sys.argv[7]), int(sys.argv[8])
rng = random.Random(seed)
for tr in range(trial + 1):
    ch = build_chain_rec(L, rng, m=m, maxflats=maxflats, same_T=same_T, bias=bias,
                         force_codim=(fc if fc else None))
res = sigma_amax_rays(ch["states"], return_sigma=True)
atom = res["atom"]
print("structure", ch["info"])
print("|Sigma|=%d exps=%s" % (res["nsigma"], res["exps"]))
Z = [set(lv[1]) for lv in ch["levels"]]
G = [set(lv[2]) for lv in ch["levels"]]
prof = {}
for col in res["sigma"]:
    pts = [x for x in range(len(atom)) if col[atom[x]] != (0, 0)]
    lev = {}
    for x in pts:
        k = x >> m
        lev.setdefault(k, []).append(x)
    desc = []
    for k in sorted(lev):
        P = set(lev[k])
        tag = "G" if P == G[k] else ("Z" if P == Z[k] else ("inZ" if P <= Z[k] else ("inG" if P <= G[k] else "?")))
        vals = sorted({col[atom[x]] for x in P})
        desc.append("L%d:%d%s%s" % (k, len(P), tag, "" if len(vals) == 1 else "*"))
    key = " ".join(desc)
    prof[key] = prof.get(key, 0) + 1
for k, v in sorted(prof.items()):
    print("%3d  %s" % (v, k))
print("(tag: G = all of G_k, Z = all of Z_k, inZ/inG = inside; * = non-constant phase)")

import sys, time, itertools, numpy as np
sys.path.insert(0,'.')
from stabchain import *
D3 = Dict(3)
g2, g3 = g_vec(2), g_vec(3)
tp = tensor(g2, g3); tpr = apply_1q(apply_C(tp, 5), 2, H_)
a2 = slice_vec(slice_vec(tpr, 5, 0), 2, 0)
t = tensor(g2, g2); a = slice_vec(apply_C(t, 4), 4, 0)
LIM = 3
for name, vec in (("a2 (excess 0)", a2), ("a (excess 1)", a)):
    t0=time.time(); ff = enumerate_decs4_fast(D3, vec, i1_range=range(0, LIM)); tf = time.time()-t0
    sub = (c for c in itertools.combinations(range(1080), 2) if c[0] < LIM)
    t0=time.time(); fs = enumerate_decs(D3, vec, 4, subsets=sub); ts = time.time()-t0
    print(f"{name}: fast {len(ff)} in {tf:.1f}s, slow {len(fs)} in {ts:.1f}s, equal sets: {set(ff)==set(fs)}", flush=True)
    if set(ff) != set(fs):
        print("  only fast:", len(set(ff)-set(fs)), "only slow:", len(set(fs)-set(ff)), list(set(fs)-set(ff))[:3], list(set(ff)-set(fs))[:3])

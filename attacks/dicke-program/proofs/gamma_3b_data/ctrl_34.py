"""Control: the (3,4) exclusion by the same code. Base slice g_2 (x) g_2 (chi = 3): all
three terms visible; enumerate its three-term decompositions (enumerate_rank3_all) and
lift to g_2 (x) g_3 (expect 2 decompositions, 0 lifts, as slicelift.py)."""
import time, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g3b
from rank3 import Rank3, support_size
t0 = time.time()
phi, n = g3b.target("gg_2_2")
R = Rank3(n, g3b.get_dict(n))
assert not R.rank_le_2(phi)
decs = g3b.enumerate_rank3_all(R, phi)
print(f"g_2 (x) g_2: {len(decs)} distinct three-term decompositions ({time.time()-t0:.1f}s)")
for key, terms in decs.items():
    print("  supports", [np.flatnonzero(np.abs(t) > 1e-9).tolist() for t in terms])
psi, n1 = g3b.target("gg_2_3")
s0, s1 = g3b.slices_top(psi, n1)
assert np.max(np.abs(s0 - phi)) < 1e-12
sols, checked = g3b.lift_decompositions(R, decs, s1)
print(f"lifts to g_2 (x) g_3: {checked} patterns, {len(sols)} solutions -> chi(g_2 (x) g_3) >= 4: {len(sols)==0} ({time.time()-t0:.1f}s)")

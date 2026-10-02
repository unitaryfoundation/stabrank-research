"""Control of the degenerate path: a planted 4-qubit base whose planted terms have a
Lagrangian item with chi(Pi phi) = 2; that item must list the planted decomposition."""
import sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g3b
from rank3 import Rank3, support_size
seed0 = int(sys.argv[1]) if len(sys.argv) > 1 else 1
nbase = 4
D = g3b.get_dict(nbase); R = Rank3(nbase, D)
pool = np.array([1, -1, 1j, 2, 0.5, 1 + 1j, -0.5, 3])
t0 = time.time()
for seed in range(seed0, seed0 + 400):
    rng = np.random.default_rng(seed)
    us, cs = [], []
    for j in range(4):
        u, L = g3b.random_lifted_state(R, rng); us.append(u); cs.append(pool[int(rng.integers(len(pool)))])
    if np.linalg.matrix_rank(np.array(us).T, tol=1e-7) < 4:
        continue
    phi = sum(c * u for c, u in zip(cs, us))
    its = g3b.items(nbase)
    cand = []
    for u in us:
        for it in g3b.lagrangian_items(R, u):
            cls, v = g3b.precheck_item(R, phi, *it)
            if cls == 2:
                cand.append(it)
    if not cand:
        continue
    if R.is_stab(phi) or R.rank_le_2(phi) or R.search(phi, verbose=False, stop_at_first=True):
        continue
    break
terms = [c * u for c, u in zip(cs, us)]
key = g3b.deckey(terms)
print(f"seed {seed}: base |supp| {support_size(phi)}, rank 4, {len(cand)} degenerate planted items ({time.time()-t0:.0f}s)", flush=True)
for it in cand[:2]:
    rec, found = g3b.rank4_item(R, phi, *it)
    print(f"  item {it} class {rec['v_class']}: {len(found)} decompositions, planted {'found' if key in found else 'MISSING'}, "
          f"{rec['seconds']}s, counts {rec['counts']}", flush=True)
    assert key in found
print("degenerate path control passed")

"""ILP lower bounds from code-qubit tests.  Model S_1^a x S_3^b, pattern costs n_S >= 0 integer, S in {0,1,*}^b.
For every nonempty subset J of S_3 blocks and tests beta in {0,1,-}^J (test beta_j kills one code value on block j):
   sum_{S surviving} n_S >= F(a+|J|, b-|J|).      usage: ilp.py   (uses the table F below, fills in ILP bounds bottom-up)"""
import itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
F = {(0, 0): 1, (1, 0): 2, (2, 0): 2, (3, 0): 3, (4, 0): 4, (5, 0): 6, (6, 0): 6,            # chi(T^a), exact (repo)
     (0, 1): 3, (1, 1): 4, (2, 1): 6, (3, 1): 6, (0, 2): 6, (1, 2): 9}                        # exact in the model (this round / round 16)
def ilp(a, b, F):
    pats = list(itertools.product(range(3), repeat=b)); rows = []; lo = []
    for r in range(1, b + 1):
        for J in itertools.combinations(range(b), r):
            if (a + r, b - r) not in F: continue
            for kill in itertools.product(range(3), repeat=r):
                rows.append([1.0 if all(S[j] != kv for j, kv in zip(J, kill)) else 0.0 for S in pats]); lo.append(F[(a + r, b - r)])
    res = milp(np.ones(len(pats)), constraints=LinearConstraint(np.array(rows), lb=np.array(lo)), integrality=np.ones(len(pats)), bounds=Bounds(0, np.inf), options={'time_limit': 40})
    lb = int(np.ceil(res.mip_dual_bound - 1e-6)) if hasattr(res, 'mip_dual_bound') and res.mip_dual_bound is not None else int(round(res.fun))
    return lb, None
for (a, b) in [(2, 2), (0, 3), (1, 3), (0, 4)]:
    v, x = ilp(a, b, F); print(flush=True, end=''); print(f'ILP bound f({a},{b}) >= {v}'); F.setdefault((a, b), v)
for hyp in (10, 11, 12):
    G = dict(F); G[(2, 2)] = hyp; v13, _ = ilp(1, 3, G); G[(1, 3)] = max(v13, G.get((1, 3), 0)); v04, _ = ilp(0, 4, G)
    print(f'if f(2,2) = {hyp}: f(1,3) >= {v13}, f(0,4) >= {v04}')

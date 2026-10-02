"""Controls of the two degenerate sub-cases with constructed survivors, 4-qubit base,
item Q = (a, b) with sign eps fixed in advance.
  Part 3 (|S| = 3, rho = 2): phi = c1 t1 + c2 t2 + c3 t3 + c4 Q t2 with Pi t1 = 0,
  so Pi (Q t2) = eps Pi t2.
  Part 2 (|S| = 2, rho = 2): phi = c1 t1 + c2 t2 + c3 t3 + c4 t4 with Pi t1 = Pi t2 = 0.
Part 1 is skipped (G3B_SKIP_PART1) so that the sub-case under test must find the
planted decomposition itself."""
import sys, os, time
import numpy as np
os.environ["G3B_SKIP_PART1"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g3b
from rank3 import Rank3, support_size, TOL
which = sys.argv[1]
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
n = 4
D = g3b.get_dict(n); R = Rank3(n, D)
a, b, eps = 1, 0, -1                      # Q = X_0, Pi = (1 - X_0)/2 kills X_0-eigenvalue +1 states
rng = np.random.default_rng(seed)
pool = np.array([1, -1, 1j, 2, 0.5, 1 + 1j, -0.5, 3])
def rand_state():
    return g3b.decode_state(D, int(rng.integers(D.size)))
def killed_state():
    while True:
        t = rand_state()
        if np.max(np.abs(R.P.sigma(a, b, t) - t)) < 1e-9:        # Q t = +t, Pi^{-} t = 0
            return t
t0 = time.time()
for attempt in range(500):
    t1 = killed_state()
    if which == "part3":
        t2 = rand_state(); t3 = rand_state()
        if np.max(np.abs(R.P.sigma(a, b, t2) - t2)) < 1e-9 or np.max(np.abs(R.P.sigma(a, b, t2) + t2)) < 1e-9:
            continue
        t4 = R.P.sigma(a, b, t2)
    else:
        t2 = killed_state(); t3 = rand_state(); t4 = rand_state()
    ts = [t1, t2, t3, t4]
    cs = [pool[int(rng.integers(len(pool)))] for _ in range(4)]
    if np.linalg.matrix_rank(np.array(ts).T, tol=1e-7) < 4:
        continue
    phi = sum(c * t for c, t in zip(cs, ts))
    cls, v = g3b.precheck_item(R, phi, a, b, eps)
    if cls != 2:
        continue
    if R.is_stab(phi) or R.rank_le_2(phi) or R.search(phi, verbose=False, stop_at_first=True):
        continue
    break
else:
    raise SystemExit("no configuration found")
terms = [c * t for c, t in zip(cs, ts)]
key = g3b.deckey(terms)
print(f"{which} seed {seed}: configuration after {attempt + 1} draws, |supp phi| {support_size(phi)}, chi(phi) = 4, "
      f"chi(Pi phi) = {cls} ({time.time() - t0:.0f}s)", flush=True)
rec, found = g3b.rank4_item(R, phi, a, b, eps)
print(f"  item {(a, b, eps)}: {len(found)} decompositions, planted {'found' if key in found else 'MISSING'}, "
      f"{rec['seconds']}s, counts {rec['counts']}", flush=True)
assert key in found
print(f"{which} control passed")

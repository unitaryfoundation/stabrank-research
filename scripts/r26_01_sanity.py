"""r26_01_sanity.py -- sanity checks of r26_01_stab (counts and known ranks)."""
import sys, time
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, rank_le3

for n in range(1, 5):
    t0 = time.time()
    S = enum_stab(n)
    print("n", n, "stabilizer rays", len(S), "time %.1f" % (time.time() - t0), flush=True)

S3 = enum_stab(3)
W3 = np.zeros(8, complex); W3[[1, 2, 4]] = 1
print("W3 witnesses (W3 = delta + pair, rank 2):", rank_le3(W3, S3, stop_first=False)[:3])
u = np.zeros(8, complex); u[[0, 1, 2, 4]] = 1
print("u=1_{|y|<=1} witnesses:", [w for w in rank_le3(u, S3, stop_first=False) if len(w) <= 2][:3])
rng = np.random.default_rng(5)
g = rng.integers(-3, 4, 8) + 1j * rng.integers(-3, 4, 8)
print("random 3-qubit vector, witnesses (expect []):", rank_le3(g, S3))
S4 = enum_stab(4)
idx = rng.choice(len(S4), 3, replace=False)
c = [1 + 2j, -3, 2 - 1j]
t = sum(ci * S4[i] for ci, i in zip(c, idx))
t0 = time.time()
print("planted 4-qubit rank-3 vector from", sorted(idx), "witness:", rank_le3(t, S4), "time %.1f" % (time.time() - t0))
g = rng.integers(-3, 4, 16) + 1j * rng.integers(-3, 4, 16)
t0 = time.time()
print("random 4-qubit vector, s1 over first 200 states:", rank_le3(g, S4, s1_indices=range(200)),
      "time %.1f" % (time.time() - t0))

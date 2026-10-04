import numpy as np, random
from blockfam import Family, canon_key
from search7 import batch_keys
F = Family([3, 2, 1])
M = F.V[np.random.default_rng(0).choice(len(F.V), 300)]
ph = np.exp(1j * np.random.default_rng(1).uniform(0, 6.28, 300))
M2 = M * ph[:, None]
k1 = [canon_key(v) for v in M2]; k2 = batch_keys(M2)
assert k1 == k2
# non-ray rows -> None
bad = M[0].copy(); bad[np.flatnonzero(np.abs(bad) > 0)[0]] *= 2
assert batch_keys(np.stack([bad, np.zeros_like(bad), M[1]]))[:2] == [None, None]
print("batch_keys agrees with canon_key on 300 scaled rows; non-rays -> None")

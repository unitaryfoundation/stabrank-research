"""Completeness test: random 5-qubit vectors of rank <= 3 (sums of three random
stabilizer states, with coefficients that force cancellation) must all be found."""
import sys, time
import numpy as np
from stabdict import StabDict, bits
from rank3 import Rank3, support_size, TOL

n = int(sys.argv[1]); trials = int(sys.argv[2]); seed = int(sys.argv[3])
rng = np.random.default_rng(seed)
D = StabDict(n); R = Rank3(n, D)
N = 1 << n

def random_stab():
    # random affine flat via random basis, random phases
    d = rng.integers(0, n + 1)
    while True:
        W = rng.integers(0, 2, size=(d, n))
        if d == 0 or np.linalg.matrix_rank(W) == d:  # rank over R suffices as a filter
            break
    Y = bits(d)
    pts = (Y @ W) % 2
    x0 = rng.integers(0, 2, size=n)
    idx = ((pts + x0) % 2) @ (1 << np.arange(n))
    if len(np.unique(idx)) != (1 << d):
        return random_stab()
    l = rng.integers(0, 4, size=d)
    Q = np.triu(rng.integers(0, 2, size=(d, d)), 1)
    f = (Y @ l + 2 * np.einsum('yj,jk,yk->y', Y, Q, Y)) % 4
    v = np.zeros(N, complex); v[idx] = (1j) ** f
    return v

fails = 0; t0 = time.time()
for tr in range(trials):
    k = 3 if tr % 3 else 2
    terms = [random_stab() for _ in range(k)]
    if np.linalg.matrix_rank(np.array(terms)) < k:
        continue
    mode = tr % 4
    if mode == 0:
        c = rng.integers(1, 4, size=k) + 1j * rng.integers(-2, 3, size=k)
    elif mode == 1:
        c = rng.choice([1, -1, 1j, -1j], size=k)
    elif mode == 2:
        c = rng.choice([0.5, -0.5, 1, -1], size=k)
    else:
        c = rng.choice([1, -1], size=k) * 2.0 ** rng.integers(-2, 2, size=k)
    psi = sum(ci * ti for ci, ti in zip(c, terms))
    if not (np.abs(psi) > TOL).any():
        continue
    assert R.stab_or_zero(np.array(terms)).all()
    res = R.search(psi, verbose=False, stop_at_first=True)
    ok = len(res) > 0
    if not ok:
        fails += 1
        print(f"trial {tr}: NOT FOUND (k={k}, mode={mode}, supp={support_size(psi)})")
        np.save(f"fail_{seed}_{tr}.npy", np.array(terms + [c]))
print(f"n={n}: {trials} trials, {fails} failures, {time.time() - t0:.0f}s")

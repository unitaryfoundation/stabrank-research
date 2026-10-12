#!/usr/bin/env python3
"""Round 29 route 25: S0374 / S0377 on random 2-dim spans of 3-qubit stabilizer states.
uv run --with numpy python scripts/r29_25_rigid.py NPAIRS SEED
For each random pair: ray count of the span (own enumeration, 1080 rays).  Non-rigid: the S0374
identity for a random psi, normalised g1 = g2 + g3.  Rigid: Sigma(V (x) V) on 6 qubits by
sigma_and_amax (library r26_04_amax) must be the 4 product rays, so Sym^2 V has only 2 rays (S0377)."""
import os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_25_lib import all_states, to_complex  # noqa: E402
from r26_04_amax import sigma_and_amax, tensor  # noqa: E402

npairs, seed = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
codes = all_states(3)
S = to_complex(codes)
t0, hist, ok374, rig, rig_ok = time.time(), {}, 0, 0, 0
for trial in range(npairs):
    i, j = rng.choice(len(S), 2, replace=False)
    Q, _ = np.linalg.qr(np.vstack([S[i], S[j]]).T)
    res = np.linalg.norm(S - (S @ Q.conj()) @ Q.T, axis=1)
    rays = np.nonzero(res < 1e-9)[0]
    hist[len(rays)] = hist.get(len(rays), 0) + 1
    if len(rays) >= 3:
        k = next(r for r in rays if r not in (i, j))
        g1, g2, g3 = S[k], S[i], S[j]
        a, b = np.linalg.lstsq(np.vstack([g2, g3]).T, g1, rcond=None)[0]
        g2, g3 = a * g2, b * g3
        assert np.allclose(g1, g2 + g3)
        v1, v2 = rng.normal(size=2) + 1j * rng.normal(size=2)
        psi = v1 * g2 + v2 * g3
        rhs = v1 * v2 * np.kron(g1, g1) + (v1 ** 2 - v1 * v2) * np.kron(g2, g2) + (v2 ** 2 - v1 * v2) * np.kron(g3, g3)
        ok374 += np.allclose(np.kron(psi, psi), rhs)
    elif rig < 25:
        rig += 1
        cs = [tensor(codes[p].astype(np.int64), codes[q].astype(np.int64), 3) for p in (i, j) for q in (i, j)]
        r = sigma_and_amax(cs)
        rig_ok += (r["nsigma"] == 4)
print("pairs:", npairs, "ray-count histogram of the spans:", dict(sorted(hist.items())))
print("non-rigid spans: S0374 identity holds in %d of %d" % (ok374, sum(v for c, v in hist.items() if c >= 3)))
print("rigid spans tested on 6 qubits: %d, with |Sigma(V x V)| = 4 (product rays only): %d" % (rig, rig_ok))
print("done %.0fs" % (time.time() - t0))

"""R16 self-test: the fast correlation transform against brute force, and
is_stabilizer on a random sample of dictionary atoms.

usage: uv run --with numpy python scripts/r16_test.py m nsample
"""
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dicke_common import is_stabilizer
from r16_common import Dict2, dicke_onb


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    ns = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    t0 = time.time()
    D = Dict2(m)
    print(f"m={m} dictionary: {D.counts}  total atoms={D.total}  ({time.time()-t0:.1f}s)",
          flush=True)
    rng = np.random.default_rng(0)
    v = rng.standard_normal(1 << m) + 1j * rng.standard_normal(1 << m)
    t0 = time.time()
    C = D.corr(v)
    print(f"corr of one vector: {time.time()-t0:.2f}s", flush=True)
    err = 0.0
    for _ in range(ns):
        b1 = int(rng.choice(D.bsizes))
        nk, nB = D.counts[b1]
        ki = int(rng.integers(nk))
        bi = int(rng.integers(nB))
        a = D.atom(b1, ki, bi)
        exact = np.vdot(a, v) / np.linalg.norm(a)
        err = max(err, abs(exact - C[b1][ki, bi]))
        assert abs(np.linalg.norm(a) - D.atom_norm(b1, ki)) < 1e-8, (b1, ki)
    print(f"max |fast - brute| over {ns} random atoms = {err:.3e}", flush=True)
    bad = []
    for _ in range(ns):
        b1 = int(rng.choice(D.bsizes))
        nk, nB = D.counts[b1]
        ki = int(rng.integers(nk))
        bi = int(rng.integers(nB))
        a = D.atom(b1, ki, bi)
        if not is_stabilizer(a, m):
            bad.append((b1, ki, bi))
    print(f"non-stabilizer atoms in {ns} samples: {len(bad)} {bad[:5]}", flush=True)
    T = dicke_onb(m)
    print(f"Sym_m dim {T.shape[0]}", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()

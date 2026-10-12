#!/usr/bin/env python3
"""Round 29 route 17: sampled realisations of deep real patterns on F_2^4 (S0545, F_2^4 part).
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_17_f24.py SAMPLES CAP SEED
For each deep P (r29_17_eps.py) with a coordinate triple (a,b,c) on which P is injective: random
quadratics q_a,q_b,q_c on F_2^4 (q(0)=0); keep triples whose image lies in and covers proj(P);
the other two coordinates are then forced pointwise and must be quadratic.  Every hit (up to CAP
per P) is evaluated exactly by sigma_and_amax.  A sample, not an enumeration."""
import itertools, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_17_eps import deep_sets  # noqa: E402
from r26_04_amax import sigma_and_amax  # noqa: E402

ns, cap, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
t0 = time.time()
rng = np.random.default_rng(seed)
mons = [[1] * 16] + [[x >> i & 1 for x in range(16)] for i in range(4)] + \
       [[(x >> i & 1) * (x >> j & 1) for x in range(16)] for i, j in itertools.combinations(range(4), 2)]
quads = set()
for c in range(1 << 11):
    quads.add(sum((sum(mons[m][x] for m in range(11) if c >> m & 1) % 2) << x for x in range(16)))
isq = np.zeros(1 << 16, dtype=bool)
isq[list(quads)] = True
Q = np.array([[t >> x & 1 for x in range(16)] for t in sorted(quads) if not t & 1], dtype=np.int64)
W = 1 << np.arange(16)
deep, _, _ = deep_sets()
hist, nhit, nP = {}, {6: 0, 7: 0, 8: 0}, 0
for P in deep:
    tri = next((t for t in itertools.combinations(range(5), 3)
                if len({tuple(p >> j & 1 for j in t) for p in P}) == len(P)), None)
    if tri is None:
        continue
    nP += 1
    rest = [j for j in range(5) if j not in tri]
    proj = {sum((p >> tri[i] & 1) << i for i in range(3)): p for p in P}
    look = np.full((8, 2), -1, dtype=np.int64)
    for k, p in proj.items():
        look[k] = [p >> rest[0] & 1, p >> rest[1] & 1]
    T = rng.integers(0, len(Q), size=(ns, 3))
    idx = Q[T[:, 0]] + 2 * Q[T[:, 1]] + 4 * Q[T[:, 2]]  # (ns, 16)
    ok = (look[idx, 0] >= 0).all(axis=1)
    for k in proj:
        ok &= (idx == k).any(axis=1)
    qd, qe = look[idx, 0] @ W, look[idx, 1] @ W
    ok &= isq[np.clip(qd, 0, 65535)] & isq[np.clip(qe, 0, 65535)]
    for h in np.nonzero(ok)[0][:cap]:
        cols = {tri[0]: Q[T[h, 0]], tri[1]: Q[T[h, 1]], tri[2]: Q[T[h, 2]],
                rest[0]: look[idx[h], 0], rest[1]: look[idx[h], 1]}
        st = [np.zeros(16, dtype=np.int64)] + [2 * cols[j] for j in range(5)]
        try:
            r = sigma_and_amax(st)
        except ValueError:
            continue
        nhit[len(P)] += 1
        key = (len(P), r["amax"], tuple(r["exps"]))
        hist[key] = hist.get(key, 0) + 1
print("deep P with an injective 3-projection:", nP, "; evaluated hits by |P|:", nhit)
for k in sorted(hist):
    print("   |P|=%d a_max=%s exps=%s : %d" % (k + (hist[k],)))
print("max a_max:", max(k[1] for k in hist) if hist else None, "done %.0fs" % (time.time() - t0))

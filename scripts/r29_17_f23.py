#!/usr/bin/env python3
"""Round 29 route 17: every real single-flat M=6 family on F_2^3 (S0545, F_2^3 part).
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_17_f23.py
Families {1, (-1)^{q_1..q_5}}, q_l distinct nonconstant quadratics with q(0)=0 (= quadratics
mod constants; WLOG 1 in the family by dividing by the first phase, a monomial Clifford).
Realised pattern set P = image of x -> (q_1(x),...,q_5(x)); deep = eps(P) >= 6 by the own
recount of r29_17_eps.py; every deep family is evaluated exactly (sigma_and_amax)."""
import itertools, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_17_eps import deep_sets, eps2, ROW, L  # noqa: E402
from r26_04_amax import sigma_and_amax  # noqa: E402

t0 = time.time()
Q = [t for t in range(1, 256) if not t & 1 and bin(t).count("1") % 2 == 0]
assert len(Q) == 63
QB = np.array([[t >> x & 1 for x in range(8)] for t in Q], dtype=np.int64)  # (63, 8)
deep, _, _ = deep_sets()
deepmask = np.array(sorted({sum(1 << p for p in P) for P in deep}), dtype=np.int64)
F = np.fromiter(itertools.chain.from_iterable(itertools.combinations(range(63), 5)),
                dtype=np.int16).reshape(-1, 5)
print("families:", len(F), "deep pattern sets:", len(deepmask), "(%.0fs)" % (time.time() - t0))
hits, sizes_all = [], {}
for c0 in range(0, len(F), 500000):
    ch = F[c0:c0 + 500000].astype(np.int64)
    pat = sum(QB[ch[:, l]] << l for l in range(5))  # (B, 8) patterns in 0..31
    mask = np.bitwise_or.reduce(np.left_shift(1, pat), axis=1)
    hits += [tuple(r) for r in ch[np.isin(mask, deepmask)]]
    # independent of the deep list: eps of every rank-6 realised P, by |P|
    for k in (6, 7, 8):
        sel = np.array([bin(m).count("1") == k for m in mask])
        if sel.any():
            Ps = np.array([[p for p in range(32) if m >> p & 1] for m in np.unique(mask[sel])])
            e = eps2(ROW[Ps])
            for m, ee in zip(np.unique(mask[sel]), e):
                sizes_all[int(m)] = int(ee)
print("families with a deep image:", len(hits), "(%.0fs)" % (time.time() - t0))
ok = sum(1 for e in sizes_all.values() if e < L)
mx = max(e for e in sizes_all.values() if e < L)
print("distinct realised P of size 6..8: %d, rank 6: %d, max eps over them: %d" % (len(sizes_all), ok, 2 * mx))
hist = {}
for fam in hits:
    st = [np.zeros(8, dtype=np.int64)] + [2 * QB[l] for l in fam]
    r = sigma_and_amax(st)
    P = {sum(int(QB[fam[l], x]) << l for l in range(5)) for x in range(8)}
    key = (len(P), r["amax"], tuple(r["exps"]), r["nsigma"])
    hist[key] = hist.get(key, 0) + 1
for k in sorted(hist):
    print("   |P|=%d a_max=%s exps=%s |Sigma|=%d : %d families" % (k + (hist[k],)))
print("max a_max over deep families:", max(k[1] for k in hist), "done %.0fs" % (time.time() - t0))

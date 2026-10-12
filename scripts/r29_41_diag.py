"""Route 41: timing / group-size diagnostic for r29_41_rank3 (a few representatives only)."""
import sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_41_stab import stab_states
from r29_41_rank3 import make_target, canon

n, K = int(sys.argv[1]), int(sys.argv[2])
t = make_target(n, "mod", 0)
t0 = time.time()
S = stab_states(n)
print("states", len(S), "time", round(time.time() - t0, 2), flush=True)
rng = np.random.default_rng(1)
hv = rng.integers(-2**62, 2**62, size=2 * (1 << n) + 1, dtype=np.int64)
picks = rng.choice(len(S), K, replace=False) if len(sys.argv) < 4 else range(int(sys.argv[3]), int(sys.argv[3]) + K)
for a in picks:
    t1 = time.time()
    s1 = S[a]
    p, q = next(((p, q) for p in range(1 << n) for q in range(p + 1, 1 << n)
                 if abs(s1[p] * t[q] - s1[q] * t[p]) > 0.5))
    d = s1[p] * t[q] - s1[q] * t[p]
    A = S[:, p] * t[q] - S[:, q] * t[p]
    B = s1[p] * S[:, q] - s1[q] * S[:, p]
    R = d * S - A[:, None] * s1[None, :] - B[:, None] * t[None, :]
    M, nz = canon(R)
    h = M @ hv
    vals, cnt = np.unique(h[nz], return_counts=True)
    big = np.sort(cnt)[-5:]
    pairs = int((cnt * (cnt - 1) // 2).sum())
    hn = h.copy(); hn[~nz] = 0
    good = 0
    for hv_ in vals[cnt >= 2]:
        grp = np.nonzero((hn == hv_) & nz)[0]
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                C3 = np.stack([s1, S[grp[i]], S[grp[j]]], axis=1)
                if np.linalg.matrix_rank(C3, tol=1e-8) == 3:
                    x = np.linalg.lstsq(C3, t, rcond=None)[0]
                    good += np.allclose(C3 @ x, t, atol=1e-8)
    print("  genuine triples through this s1:", good)
    print(f"rep {a}: groups>=2: {(cnt >= 2).sum()}, largest {big}, pairs {pairs}, "
          f"time {time.time() - t1:.3f}s", flush=True)

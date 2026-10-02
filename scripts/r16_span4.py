"""R16: same annealed search as r16_span3 but for a chosen sub-list of Dicke layers.

Motivation: P_eps = (I +- Z^{otimes m})/2 maps stabilizer states to stabilizer states or 0,
so if {s_i} spans Sym_m then {P_eps s_i} spans the parity part Sym_m^eps.  Hence
    max(S^ev, S^od) <= S(m) <= S^ev(m) + S^od(m),
and each parity sub-problem has a target of dimension only floor(m/2)+1 resp.
ceil(m/2), which is a much easier search.

usage: uv run --with numpy python scripts/r16_span4.py m layers seconds seed out.npz [seed.npz]
   layers: 'all' | 'even' | 'odd' | comma-separated list of k
"""
import math
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_common import Dict2, weights
from r16_span import complete, prune


def target(m, spec):
    w = weights(m)
    if spec == "all":
        ks = list(range(m + 1))
    elif spec == "even":
        ks = [k for k in range(m + 1) if k % 2 == 0]
    elif spec == "odd":
        ks = [k for k in range(m + 1) if k % 2 == 1]
    else:
        ks = [int(t) for t in spec.split(",")]
    T = np.zeros((len(ks), 1 << m), dtype=np.complex128)
    for j, k in enumerate(ks):
        T[j, w == k] = 1.0
        T[j] /= np.linalg.norm(T[j])
    return T, ks


def main():
    m = int(sys.argv[1])
    spec = sys.argv[2]
    budget = float(sys.argv[3])
    seed = int(sys.argv[4])
    out = sys.argv[5]
    seedfile = sys.argv[6] if len(sys.argv) > 6 else None
    t0 = time.time()
    D = Dict2(m)
    T, ks = target(m, spec)
    print(f"m={m} layers={spec} ({ks}) dim {T.shape[0]}  dict total {D.total}", flush=True)
    rng = np.random.default_rng(seed)
    if seedfile:
        z = np.load(seedfile, allow_pickle=True)
        cur = [tuple(int(t) for t in a) for a in z["ids"]]
        curv = [D.atom(*a) for a in cur]
    else:
        cur, curv = complete(D, T, [], [], rng, jitter=0.2)
    cur, curv = prune(D, T, cur, curv)
    best, bestv = list(cur), list(curv)
    np.savez(out, ids=np.array(best), vecs=np.array(bestv))
    print(f"start {len(cur)}", flush=True)
    it, since = 0, 0
    while time.time() - t0 < budget:
        it += 1
        kmax = max(3, min(8, len(cur) // 2))
        if rng.random() < 0.1:
            kmax = max(3, len(cur) // 2)
        k = min(int(rng.integers(2, kmax + 1)), len(cur) - 1)
        drop = set(rng.choice(len(cur), size=k, replace=False).tolist())
        keep = [cur[i] for i in range(len(cur)) if i not in drop]
        keepv = [curv[i] for i in range(len(cur)) if i not in drop]
        S, V = complete(D, T, keep, keepv, rng,
                        jitter=0.0 if it % 4 == 0 else float(rng.uniform(0.05, 0.8)),
                        cap=k + 12)
        since += 1
        if S is None:
            continue
        S, V = prune(D, T, S, V)
        if len(S) <= len(cur) or (len(S) == len(cur) + 1 and rng.random() < 0.03):
            cur, curv = S, V
        if len(S) < len(best):
            best, bestv = list(S), list(V)
            since = 0
            np.savez(out, ids=np.array(best), vecs=np.array(bestv))
            print(f"  it {it}: BEST {len(best)} ({time.time()-t0:.0f}s)", flush=True)
        if since > 200:
            cur, curv = list(best), list(bestv)
            since = 0
        if it % 300 == 0:
            print(f"  it {it} cur {len(cur)} best {len(best)} ({time.time()-t0:.0f}s)", flush=True)
    print(f"RESULT m={m} layers={spec}: {len(best)} states", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()

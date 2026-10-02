"""R16: annealed search for a small stabilizer set spanning a chosen SUBSPACE of Sym_m.

Both $Z^{\\otimes m}$ and $X^{\\otimes m}$ are Pauli operators preserving $\\mathrm{Sym}_m$
($Z^{\\otimes m}D_k=(-1)^kD_k$, $X^{\\otimes m}D_k=D_{m-k}$), and for even $m$ they commute.
The projectors $\\tfrac12(I\\pm P)$ onto their eigenspaces map stabilizer states to stabilizer
states or $0$, so for even $m$
    S(m) <= sum over the four joint eigenspaces of S(that eigenspace),
and each joint eigenspace of Sym_m has dimension about (m+1)/4 -- far easier to span.

target specs
   all                      : Sym_m
   even / odd               : Z-parity eigenspaces
   zx:<eps>,<s>             : {D_k + s D_{m-k} : k = eps mod 2}, s = +1/-1  (m even)
   k1,k2,...                : span of those Dicke layers

usage: uv run --with numpy python scripts/r16_span5.py m spec seconds seed out.npz [seed.npz]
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
    D = [(w == k).astype(np.complex128) for k in range(m + 1)]
    rows = []
    if spec == "all":
        rows = D
    elif spec in ("even", "odd"):
        e = 0 if spec == "even" else 1
        rows = [D[k] for k in range(m + 1) if k % 2 == e]
    elif spec.startswith("zx:"):
        e, s = spec[3:].split(",")
        e, s = int(e), int(s)
        for k in range(m + 1):
            if k % 2 != e or 2 * k > m:
                continue
            if 2 * k == m:
                if s > 0:
                    rows.append(D[k])
            else:
                rows.append(D[k] + s * D[m - k])
    else:
        rows = [D[int(t)] for t in spec.split(",")]
    T = np.array(rows)
    T = T / np.linalg.norm(T, axis=1)[:, None]
    # orthonormalise (rows are already orthogonal for these specs)
    U, sv, Vh = np.linalg.svd(T, full_matrices=False)
    return Vh[sv > 1e-9]


def main():
    m = int(sys.argv[1])
    spec = sys.argv[2]
    budget = float(sys.argv[3])
    seed = int(sys.argv[4])
    out = sys.argv[5]
    seedfile = sys.argv[6] if len(sys.argv) > 6 else None
    t0 = time.time()
    D = Dict2(m)
    T = target(m, spec)
    print(f"m={m} spec={spec} target dim {T.shape[0]}  dict total {D.total}", flush=True)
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
    print(f"RESULT m={m} spec={spec}: {len(best)} states", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()

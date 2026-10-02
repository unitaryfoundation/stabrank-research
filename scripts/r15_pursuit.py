"""R15 (round 7): matching pursuit with greedy stabilizer projection for general targets.

Reuses R11's certified nearest-stabilizer primitive (`bip_pursuit.greedy_stab`: every candidate is a
stabilizer state by construction, since "all |<P>| in {0,1}" IS the stabilizer test).

targets
  dicke:n:k          D^n_k
  layers:n:k1,k2     sum of the given weight layers of F_2^n
  tile:v:FILE        indicator of the weight-k points listed (one bitmask per line)

usage: uv run --with numpy python -u scripts/r15_pursuit.py dicke:8:3 4 --restarts 12 --iters 3000
"""
import argparse, sys, time
import numpy as np
from bip_pursuit import run, is_stab


def make_target(spec):
    parts = spec.split(":")
    if parts[0] == "dicke":
        n, k = int(parts[1]), int(parts[2])
        w = np.array([bin(x).count("1") for x in range(1 << n)])
        v = np.zeros(1 << n, dtype=np.complex128)
        v[w == k] = 1.0
        return v, n
    if parts[0] == "layers":
        n = int(parts[1])
        ks = [int(t) for t in parts[2].split(",")]
        w = np.array([bin(x).count("1") for x in range(1 << n)])
        v = np.zeros(1 << n, dtype=np.complex128)
        for k in ks:
            v[w == k] = 1.0
        return v, n
    if parts[0] == "tile":
        v_ = int(parts[1])
        pts = [int(t.strip()) for t in open(parts[2]) if t.strip()]
        v = np.zeros(1 << v_, dtype=np.complex128)
        for p in pts:
            v[p] = 1.0
        return v, v_
    raise SystemExit("bad target spec")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("r", type=int)
    ap.add_argument("--iters", type=int, default=3000)
    ap.add_argument("--restarts", type=int, default=10)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--ncand", type=int, default=6)
    ap.add_argument("--save", default="")
    a = ap.parse_args()
    psi, n = make_target(a.target)
    nrm2 = float(np.linalg.norm(psi) ** 2)
    print(f"target {a.target}: n={n} qubits, |supp|={int((np.abs(psi)>0).sum())}, "
          f"|psi|^2={nrm2:.1f}, r={a.r}; pauli table {4**n} entries", flush=True)
    gbest = 1e9
    for s in range(a.restarts):
        rng = np.random.default_rng(a.seed + 7919 * s)
        val, S = run(psi, n, a.r, a.iters, rng, tag=f"[r{s}]", ncand=a.ncand)
        print(f"restart {s}: residual^2 = {val:.10f} (rel {val/nrm2:.6f})", flush=True)
        if val < gbest:
            gbest = val
        if gbest < 1e-18:
            ok = all(is_stab(S[i], n) for i in range(S.shape[0]))
            print(f"EXACT decomposition found at r={a.r}; all terms stabilizer: {ok}", flush=True)
            if a.save:
                np.save(a.save, S)
            break
    print(f"BEST residual^2 = {gbest:.10f} for {a.target} at r={a.r}", flush=True)
    print("DONE", flush=True)

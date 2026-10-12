#!/usr/bin/env python3
"""Round 29 route 11: atom closure bound for sign chains (Theorem B3.1 of 11-enlargement.md).
For a list of stabilizer states (r26_04 encoding) compute the atoms, and classify each non-flat
atom N with C = aff(N):
  free   : C is a union of atoms, all flat except N  (1_N = 1_C - sum of flat atoms, cost 0)
  quadric: 1_N restricted to C has degree <= 2; ladder cost r_N + 1, 2 r_N = rank of its polar
  other  : neither (no bound claimed)
Bound: L_V subset L_S(V') with dim V' <= #atoms + sum over quadric atoms of (r_N + 1).
Usage: uv run --with numpy python scripts/r29_11_atoms.py two Lmax trials seed
       uv run --with numpy python scripts/r29_11_atoms.py chain L trials seed [m] [maxflats]
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_03_halving import build, span_dirs, is_flat
from r29_11_twostrand import atoms
from r28_02_chain import build_chain


def f2rank(rows):
    lead, r = {}, 0
    for v in rows:
        while v:
            hb = v.bit_length() - 1
            if hb in lead:
                v ^= lead[hb]
            else:
                lead[hb] = v; r += 1
                break
    return r


def classify(states):
    cls = atoms(states)
    where = {x: sig for sig, pts in cls.items() for x in pts}
    flat = {sig: is_flat(pts) for sig, pts in cls.items()}
    out = dict(M=len(states), atoms=len(cls), nonflat=0, free=0, quadric=0, other=0, extra=0)
    for sig, pts in cls.items():
        if flat[sig]:
            continue
        out["nonflat"] += 1
        p0, B = min(pts), span_dirs(pts)
        k = len(B)
        C = []
        for y in range(1 << k):
            x = p0
            for j in range(k):
                if (y >> j) & 1:
                    x ^= B[j]
            C.append(x)
        inC = [where.get(x) for x in C]
        sigs = set(inC)
        union = None not in sigs and all(set(cls[s]) <= set(C) for s in sigs)
        if union and all(flat[s] for s in sigs if s != sig):
            out["free"] += 1
            continue
        f = [1 if s == sig else 0 for s in inC]
        for j in range(k):  # Moebius transform -> ANF
            for y in range(1 << k):
                if (y >> j) & 1:
                    f[y] ^= f[y ^ (1 << j)]
        deg = max(bin(y).count("1") for y in range(1 << k) if f[y])
        if deg <= 2:
            rows = [sum(f[(1 << i) | (1 << j)] << j for j in range(k) if j != i) for i in range(k)]
            out["quadric"] += 1
            out["extra"] += f2rank(rows) // 2 + 1
        else:
            out["other"] += 1
    out["dimV'"] = out["atoms"] + out["extra"] if out["other"] == 0 else None
    return out


if __name__ == "__main__":
    mode, a, trials, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed)
    if mode == "two":
        for L in range(2, a + 1):
            for _ in range(trials):
                ch = None
                while ch is None:
                    ch = build(L + 3, L, rng, False)
                print("two-strand L=%d n=%d" % (L, ch["n"]), classify(ch["states"]), flush=True)
    else:
        m = int(sys.argv[5]) if len(sys.argv) > 5 else 4
        mf = int(sys.argv[6]) if len(sys.argv) > 6 else 3
        done = 0
        while done < trials:
            ch = build_chain(a, rng, m, mf)
            if ch is None:
                continue
            done += 1
            print("chain L=%d m=%d n=%d" % (a, m, ch["n"]), classify(ch["states"]), flush=True)

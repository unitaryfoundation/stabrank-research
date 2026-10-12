#!/usr/bin/env python3
"""Round 29 route 23: 'quarter chains' (attacks/round29-depth/23-zero-one-shallow.md Section 1).
Same-mode sign chains as in r29_03_halving.build, but the step at every level k >= 1 is a QUARTER
step: on T (a flat) u' = e on Z = {l_a = s_a, l_b = s_b} (a codim-2 subflat) and -e on N = T \\ Z
(non-flat); the child flat is Z (one flat, no branching).  Level 0: q0 = l0 l1 + l2 (Z_0 = two flats,
N_0 non-flat).  strands = 2: both level-0 flats protrude (two-strand); strands = 1: only F_1 does.
Then runs r29_16_zo.analyse: exact a_max, all 0/1 vectors of V, exact e^min(V,t), block bound UB(t).
Usage: uv run --with numpy python scripts/r29_23_quarter.py m L strands trials seed [zero|rand]
"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r28_02_chain import partition_flats
from r29_03_halving import span_dirs, is_flat

par = lambda a, x: bin(a & x).count("1") & 1


def quarter(T, rng, m):
    """random codim-2 subflat Z of the flat T (as the zero set of two independent affine forms)."""
    dirs = span_dirs(T)
    if len(dirs) < 2:
        return None
    for _ in range(2000):
        a, b = rng.randrange(1, 1 << m), rng.randrange(1, 1 << m)
        va = [par(a, d) for d in dirs]
        vb = [par(b, d) for d in dirs]
        if any(va) and any(vb) and va != vb:
            sa, sb = rng.randrange(2), rng.randrange(2)
            Z = frozenset(x for x in T if par(a, x) == sa and par(b, x) == sb)
            if 4 * len(Z) == len(T):
                return Z
    return None


def build(m, L, strands, rng, zero):
    r = max(1, math.ceil(math.log2(L + 1)))
    n = m + r
    N = 1 << n
    enc = lambda x, k: x | (k << m)

    def piece(pts):
        s = np.full(N, -1, dtype=np.int64)
        for (x, k), c in pts.items():
            s[enc(x, k)] = c
        return s
    st = []
    while True:
        A = [rng.randrange(1, 1 << m) for _ in range(3)]
        b = rng.randrange(1 << m)
        q0 = {x: (par(A[0], x ^ b) * par(A[1], x ^ b) + par(A[2], x ^ b)) & 1 for x in range(1 << m)}
        Z0 = [x for x in range(1 << m) if q0[x] == 0]
        Fs = partition_flats(Z0, rng, m)
        if len(Fs) == 2 and not is_flat(Z0) and not is_flat([x for x in q0 if q0[x]]):
            break
    st.append(piece({(x, 0): 2 * q0[x] for x in range(1 << m)}))
    st.append(piece({(x, 0): 0 for x in range(1 << m)}))
    Fs, eps = [frozenset(F) for F in Fs[:strands]], [1] * strands
    for k in range(L):
        Ts, es_, used = [], [], set()
        for F, sg in zip(Fs, eps):
            for _ in range(500):
                c = 0 if zero else rng.randrange(1 << m)
                Fp = frozenset(x ^ c for x in F)
                if not (Fp & used):
                    break
            else:
                return None
            used |= Fp
            e = rng.choice((1, -1))
            st.append(piece({**{(x, k): (0 if sg == 1 else 2) for x in F},
                             **{(x, k + 1): (0 if e == 1 else 2) for x in Fp}}))
            Ts.append(Fp); es_.append(e)
        Fs, eps = [], []
        for T, e in zip(Ts, es_):
            Z = quarter(T, rng, m)
            if Z is None:
                return None
            st.append(piece({(x, k + 1): (0 if (e == 1) == (x in Z) else 2) for x in T}))
            Fs.append(Z); eps.append(e)
    return dict(states=st, n=n, m=m)


if __name__ == "__main__":
    m, L, strands, trials, seed = (int(a) for a in sys.argv[1:6])
    zero = len(sys.argv) > 6 and sys.argv[6] == "zero"
    import r29_16_zo as zo
    rng = random.Random(seed)
    for tr in range(trials):
        ch = build(m, L, strands, rng, zero)
        if ch is None:
            print("trial %d rejected" % tr, flush=True)
            continue
        zo.analyse(ch["states"], m, "quarter m=%d L=%d strands=%d trial %d" % (m, L, strands, tr))

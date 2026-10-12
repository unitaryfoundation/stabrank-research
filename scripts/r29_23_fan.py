#!/usr/bin/env python3
"""Round 29 route 23: fan chains with DOUBLY NON-FLAT leaves (23-zero-one-shallow.md Section 2).
Level 0 as in r29_23_quarter (q0 = l0 l1 + l2; 'strands' of the two Z_0 flats protrude); levels
1..L-1 quarter steps; at level L-1 (level 0 if L = 1) every child flat is split into s cosets, each
protruding to its own leaf; on a leaf T, u' = e (-1)^(l1 l2 + l3) (both level sets non-flat).
Then: route 16 analysis (exact a_max, all 0/1 vectors, e^min(V,t), block UB) and the edge check.
Usage: uv run --with numpy python scripts/r29_23_fan.py m L strands s trials seed
"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r28_02_chain import partition_flats
from r29_03_halving import span_dirs, is_flat
from r29_23_quarter import quarter, par


def split(F, s, rng, m):
    """split the flat F into s (power of 2) cosets of a subspace."""
    out = [frozenset(F)]
    while len(out) < s:
        new = []
        for G in out:
            dirs = span_dirs(G)
            while True:
                a = rng.randrange(1, 1 << m)
                if any(par(a, d) for d in dirs):
                    break
            new += [frozenset(x for x in G if par(a, x) == v) for v in (0, 1)]
        out = new
    return out


def leafq(T, rng, m):
    dirs = span_dirs(T)
    if len(dirs) < 3:
        return None
    while True:
        A = [rng.randrange(1, 1 << m) for _ in range(3)]
        rows = [[par(a, d) for d in dirs] for a in A]
        # forms independent on dir(T): test rank over F2 of the 3 x dim matrix
        r = [int("".join(map(str, row)), 2) for row in rows]
        basis = []
        for v in r:
            for bv in basis:
                v = min(v, v ^ bv)
            if v:
                basis.append(v)
        if len(basis) == 3:
            return {x: (par(A[0], x) * par(A[1], x) + par(A[2], x)) & 1 for x in T}


def half(T, rng, m):
    dirs = span_dirs(T)
    if not dirs:
        return None
    while True:
        a = rng.randrange(1, 1 << m)
        if any(par(a, d) for d in dirs):
            v = rng.randrange(2)
            return frozenset(x for x in T if par(a, x) == v)


def build(m, L, strands, s, rng, step="q"):
    r = max(1, math.ceil(math.log2(L + 1)))
    N = 1 << (m + r)
    enc = lambda x, k: x | (k << m)

    def piece(pts):
        v = np.full(N, -1, dtype=np.int64)
        for (x, k), c in pts.items():
            v[enc(x, k)] = c
        return v
    while True:
        A = [rng.randrange(1, 1 << m) for _ in range(3)]
        b = rng.randrange(1 << m)
        q0 = {x: (par(A[0], x ^ b) * par(A[1], x ^ b) + par(A[2], x ^ b)) & 1 for x in range(1 << m)}
        Z0 = [x for x in range(1 << m) if q0[x] == 0]
        Fs = partition_flats(Z0, rng, m)
        if len(Fs) == 2 and not is_flat(Z0) and not is_flat([x for x in q0 if q0[x]]):
            break
    st = [piece({(x, 0): 2 * q0[x] for x in range(1 << m)}), piece({(x, 0): 0 for x in range(1 << m)})]
    Fs, eps = [frozenset(F) for F in Fs[:strands]], [1] * strands
    for k in range(L):
        if k == L - 1:
            Fs2, eps2 = [], []
            for F, e in zip(Fs, eps):
                for G in split(F, s, rng, m):
                    Fs2.append(G); eps2.append(e)
            Fs, eps = Fs2, eps2
        Ts, es_, used = [], [], set()
        for F, sg in zip(Fs, eps):
            for _ in range(500):
                c = rng.randrange(1 << m)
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
            if k == L - 1:
                qv = leafq(T, rng, m)
                if qv is None:
                    return None
                st.append(piece({(x, k + 1): (0 if (e == 1) == (qv[x] == 0) else 2) for x in T}))
            else:
                Z = (quarter if step == "q" else half)(T, rng, m)
                if Z is None:
                    return None
                st.append(piece({(x, k + 1): (0 if (e == 1) == (x in Z) else 2) for x in T}))
                Fs.append(Z); eps.append(e)
    return dict(states=st, m=m)


if __name__ == "__main__":
    m, L, strands, s, trials, seed = (int(a) for a in sys.argv[1:7])
    step = sys.argv[7] if len(sys.argv) > 7 else "q"
    import r29_16_zo as zo
    import r29_23_edge as ed
    rng = random.Random(seed)
    for tr in range(trials):
        ch = build(m, L, strands, s, rng, step)
        if ch is None:
            print("trial %d rejected" % tr); continue
        zo.analyse(ch["states"], m, "fan m=%d L=%d strands=%d s=%d trial %d" % (m, L, strands, s, tr))
        ed.check(ch["states"], m)

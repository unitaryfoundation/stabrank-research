#!/usr/bin/env python3
"""Round 29 route 03: affine halving sign chains (03-catch-up.md Section 3).
Level 0: G_0 = F_2^m, pieces 1 and (-1)^{q_0} with q_0 = x0 x1 + x2 after a random affine change of
coordinates, so Z_0 = two non-parallel (m-2)-flats and N_0 = {q_0 = 1} is NOT a flat.
Level k >= 1: G_k = T_1 u T_2 (two flats, signs e_1, e_2); on T_a an affine q_a with (-1)^{q_a} = e_a
on a random hyperplane H_a of T_a and -e_a off it; Z_k = H_1 u H_2; B pieces translate H_a by c_a
(random, images disjoint; c = 0 allowed with option zero) to level k+1 with random sign.
Rejects instances where some G_k (k>=1) or Z_L is a flat.  Exact a_max by restricted support
enumeration; prints e_min of every level target t_k.
Usage: python3 scripts/r29_03_halving.py m L trials seed [zero|rand] [depths]
"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import atoms_of, smith_exponents, gmul
import r28_02_exact_support as es
from r28_02_chain import partition_flats


def span_dirs(F):
    p0 = min(F)
    lead = {}
    for x in F:
        d = x ^ p0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                break
    return list(lead.values())


def is_flat(S):
    S = set(S)
    if not S or len(S) & (len(S) - 1):
        return False
    return (1 << len(span_dirs(S))) == len(S)


def build(m, L, rng, zero):
    r = max(1, math.ceil(math.log2(L + 1)))
    n = m + r
    N = 1 << n
    enc = lambda x, k: x | (k << m)
    st, info, tsets = [], [], []

    def piece(pts_k):  # dict (x,k) -> code
        s = np.full(N, -1, dtype=np.int64)
        for (x, k), c in pts_k.items():
            s[enc(x, k)] = c
        return s
    # level 0
    while True:
        A = [rng.randrange(1, 1 << m) for _ in range(3)]
        b = rng.randrange(1 << m)
        lin = lambda a, x: bin(a & x).count("1") & 1
        q0 = {x: (lin(A[0], x ^ b) * lin(A[1], x ^ b) + lin(A[2], x ^ b)) & 1 for x in range(1 << m)}
        Z0 = [x for x in range(1 << m) if q0[x] == 0]
        Fs = partition_flats(Z0, rng, m)
        if len(Fs) == 2 and not is_flat(Z0) and not is_flat([x for x in q0 if q0[x]]):
            break
    st.append(piece({(x, 0): 2 * q0[x] for x in range(1 << m)}))
    st.append(piece({(x, 0): 0 for x in range(1 << m)}))
    tsets.append({x: 1 for x in Z0})
    info.append((0, 1 << m, len(Z0)))
    eps_F = [1, 1]
    for k in range(L):
        # translate F_j to level k+1
        Ts, es_ = [], []
        used = set()
        for F, sg in zip(Fs, eps_F):
            for _ in range(500):
                c = 0 if zero else rng.randrange(1 << m)
                Fp = frozenset(x ^ c for x in F)
                if not (Fp & used):
                    break
            else:
                return None
            used |= Fp
            e = rng.choice((1, -1))
            st.append(piece({**{(x, k): (0 if sg == 1 else 2) for x in F}, **{(x, k + 1): (0 if e == 1 else 2) for x in Fp}}))
            Ts.append(Fp); es_.append(e)
        if is_flat(set().union(*Ts)):
            return None
        Fs, eps_F, Z = [], [], {}
        for T, e in zip(Ts, es_):
            dirs = span_dirs(T)
            if not dirs:
                return None
            while True:
                a = rng.randrange(1, 1 << m)
                if any(bin(a & d).count("1") & 1 for d in dirs):
                    break
            side = rng.randrange(2)
            H = frozenset(x for x in T if (bin(a & x).count("1") & 1) == side)
            st.append(piece({(x, k + 1): (0 if (e == 1) == (x in H) else 2) for x in T}))
            Fs.append(H); eps_F.append(e)
            Z.update({x: e for x in H})
        tsets.append(Z)
        info.append((k + 1, sum(len(T) for T in Ts), len(Z)))
    if any(is_flat(list(Z)) for Z in tsets):
        return None
    return dict(states=st, n=n, m=m, info=info, tsets=tsets)


def analyse(ch, depths=True):
    states, n, m = ch["states"], ch["n"], ch["m"]
    cap = {}
    orig = es.smith_exponents
    es.smith_exponents = lambda cols: (cap.setdefault("s", cols), orig(cols))[1]
    try:
        res = es.sigma_amax_support(states, restrict=True)
    finally:
        es.smith_exponents = orig
    out = dict(M=len(states), amax=res["amax"], nsigma=res["nsigma"], exps=res["exps"][-3:], exps_B=res["exps_B"][-2:])
    if depths:
        atom, sig = atoms_of(states)
        K = len(sig)
        rays = cap["s"]
        base = sum(smith_exponents(rays))
        dl = []
        for k, Z in enumerate(ch["tsets"]):
            xa = [(0, 0)] * K
            for x, e in Z.items():
                xa[atom[x | (k << m)]] = (e, 0)
            d = None
            for a in range(0, 2 * len(ch["tsets"]) + 3):
                if sum(smith_exponents(rays + [xa])) == base:
                    d = a
                    break
                xa = [gmul((1, 1), z) for z in xa]
            dl.append(d)
        out["e_min(t_k)"] = dl
    return out


if __name__ == "__main__":
    m, L, trials, seed = (int(a) for a in sys.argv[1:5])
    zero = len(sys.argv) > 5 and sys.argv[5] == "zero"
    depths = len(sys.argv) > 6 and sys.argv[6] == "depths"
    rng = random.Random(seed)
    hist = {}
    for tr in range(trials):
        ch = build(m, L, rng, zero)
        if ch is None:
            print("trial %d: rejected" % tr, flush=True)
            continue
        try:
            out = analyse(ch, depths)
        except ValueError as e:
            print("trial %d: %s" % (tr, e), flush=True)
            continue
        hist[out["amax"]] = hist.get(out["amax"], 0) + 1
        print("trial %d: levels (k,|G_k|,|Z_k|) %s n=%d %s" % (tr, ch["info"], ch["n"], out), flush=True)
    print("histogram a_max:", hist, "presented depth", 2 * (L + 1))

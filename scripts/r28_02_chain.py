#!/usr/bin/env python3
"""Round 28 route 02: generalised quadric chains of multiplicity 3 (see 02-bounds.md Section 2.3).
Levels k = 0..L live on F_2^m x {k} (k in binary on r = ceil(log2(L+1)) extra qubits).
Level k carries a point set G_k subset F_2^m with a sign pattern eps_k (eps_0 = +1 on G_0 = F_2^m).
  * G_k is partitioned into flats T_a; pieces u'_a = (-1)^{q_a} 1_{T_a x k} (random quadratic q_a);
    at level 0 also the pieces eps_0 1_{T_a x 0}.
  * Z_k = {x in G_k : eps_k(x) = (-1)^{q_a(x)}}; if k = L the target is 2 c_L eps_L 1_{Z_L}, stop.
  * Z_k is partitioned into flats F_j on which eps_k is constant; random translates F_j + c_j,
    pairwise disjoint, random signs e_j; pieces B_j = eps_k(F_j) 1_{F_j x k} + e_j 1_{(F_j+c_j) x (k+1)}.
    G_{k+1} = union (F_j + c_j), eps_{k+1} = e_j there.
Coefficients: c_k = (-1)^k 2^{k-L-1} on level-k u' pieces and on B^{k-1}; presented depth 2(L+1).
Every point lies in at most 3 supports.  Exact a_max via r26_04_amax when M <= Mcap.
Usage: python3 scripts/r28_02_chain.py L trials seed [Mcap] [maxflats] [m] [same|free] [bias]
"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import sigma_and_amax
from r28_02_exact_support import sigma_amax_support

M_BITS = 4


def grow_flat(p, allowed, rng, dirs):
    """largest random flat through p inside the set `allowed` (greedy over shuffled directions)."""
    F = {p}
    ds = list(dirs)
    rng.shuffle(ds)
    for d in ds:
        if all((x ^ d) in allowed for x in F):
            F |= {x ^ d for x in F}
    return frozenset(F)


def partition_flats(S, rng, m, const=None):
    """partition the set S (subset of F_2^m) into flats; if const is a dict, flats must be
    monochromatic for const."""
    dirs = list(range(1, 1 << m))
    rem = set(S)
    parts = []
    while rem:
        p = rng.choice(sorted(rem))
        allowed = {x for x in rem if const is None or const[x] == const[p]}
        F = grow_flat(p, allowed, rng, dirs)
        parts.append(F)
        rem -= F
    return parts


def rand_quadratic(F, rng, m):
    """random Clifford sign (-1)^q on the flat F (as dict point -> 0/1)."""
    pts = sorted(F)
    p0 = pts[0]
    # basis of the direction space
    basis = []
    lead = {}
    for x in pts:
        d = x ^ p0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                basis.append(d)
                break
    k = len(basis)
    a = [rng.randrange(2) for _ in range(k)]
    b = {(i, j): rng.randrange(2) for i in range(k) for j in range(i + 1, k)}
    c0 = rng.randrange(2)
    q = {}
    for y in range(1 << k):
        x = p0
        for j in range(k):
            if (y >> j) & 1:
                x ^= basis[j]
        val = c0 + sum(a[j] for j in range(k) if (y >> j) & 1)
        val += sum(b[(i, j)] for (i, j) in b if (y >> i) & 1 and (y >> j) & 1)
        q[x] = val % 2
    return q


def matching_quadratic(F, eps, rng, m, codim):
    """q on the flat F with (-1)^q = eps except on a random subflat of the given codimension
    (needs eps constant on F; codim 1 gives an affine q, codim 2 a product of two affine forms)."""
    pts = sorted(F)
    p0 = pts[0]
    basis = []
    lead = {}
    for x in pts:
        d = x ^ p0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                basis.append(d)
                break
    k = len(basis)
    if k < codim:
        return None
    # random linear forms on the coordinates y (k of them): choose `codim` independent forms
    while True:
        forms = [rng.randrange(1, 1 << k) for _ in range(codim)]
        if codim == 1 or (codim == 2 and forms[0] != forms[1]):
            break
    shift = [rng.randrange(2) for _ in range(codim)]
    base = 0 if eps[p0] == 1 else 1
    q = {}
    for y in range(1 << k):
        x = p0
        for j in range(k):
            if (y >> j) & 1:
                x ^= basis[j]
        flip = all(((bin(y & f).count("1") + sft) % 2 == 1) for f, sft in zip(forms, shift))
        q[x] = (base + (1 if flip else 0)) % 2
    return q


def build_chain(L, rng, m=M_BITS, maxflats=3, same_T=False, bias=0.0, codim=2):
    r = max(1, math.ceil(math.log2(L + 1))) if L > 0 else 1
    n = m + r
    N = 1 << n

    def enc(x, k):
        return x | (k << m)

    states, coeffs, info = [], [], []
    G = set(range(1 << m))
    eps = {x: 1 for x in G}
    prev_parts = None
    for k in range(L + 1):
        c_k = ((-1) ** k) * 2.0 ** (k - L - 1)
        T = prev_parts if (same_T and prev_parts is not None) else partition_flats(G, rng, m)
        if len(T) > maxflats:
            return None
        Zk = set()
        for F in T:
            q = None
            if rng.random() < bias and len({eps[x] for x in F}) == 1:
                q = matching_quadratic(F, eps, rng, m, rng.choice((1, codim)))
            if q is None:
                q = rand_quadratic(F, rng, m)
            s = np.full(N, -1, dtype=np.int64)
            for x in F:
                s[enc(x, k)] = 2 * q[x]
            states.append(s); coeffs.append(c_k)
            if k == 0:
                s0 = np.full(N, -1, dtype=np.int64)
                for x in F:
                    s0[enc(x, k)] = 0
                states.append(s0); coeffs.append(c_k)
            Zk |= {x for x in F if eps[x] == 1 - 2 * q[x]}
        info.append(("T", k, sorted(len(F) for F in T), len(Zk)))
        if k == L:
            target_support = sorted(enc(x, k) for x in Zk)
            break
        if not Zk:
            return None
        Fs = partition_flats(Zk, rng, m, const=eps)
        if len(Fs) > maxflats:
            return None
        # random disjoint translates
        used = set()
        newG, neweps = set(), {}
        c_next = -2 * c_k
        shifts = []
        for F in Fs:
            ok = False
            cands = list(range(1 << m))
            rng.shuffle(cands)
            for c in cands:
                Fp = {x ^ c for x in F}
                if not (Fp & used):
                    ok = True
                    break
            if not ok:
                return None
            used |= Fp
            shifts.append(c)
            e = rng.choice((1, -1))
            s = np.full(N, -1, dtype=np.int64)
            sgn = eps[next(iter(F))]
            for x in F:
                s[enc(x, k)] = 0 if sgn == 1 else 2
                s[enc(x ^ c, k + 1)] = 0 if e == 1 else 2
            states.append(s); coeffs.append(c_next)
            newG |= Fp
            for x in Fp:
                neweps[x] = e
        info.append(("F", k, sorted(len(F) for F in Fs)))
        G, eps = newG, neweps
        prev_parts = [frozenset(x ^ c for x in F) for F, c in zip(Fs, shifts)]
    return dict(states=states, coeffs=coeffs, info=info, n=n, target_support=target_support)


def check_target(ch):
    vals = {0: 1, 1: 1j, 2: -1, 3: -1j}
    t = 0
    for s, c in zip(ch["states"], ch["coeffs"]):
        t = t + c * np.array([vals[int(k)] if k >= 0 else 0 for k in s])
    integral = np.allclose(t, np.round(t.real)) and np.allclose(t.imag, 0)
    return integral, int((np.abs(t) > 1e-9).sum())


if __name__ == "__main__":
    L, trials, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    Mcap = int(sys.argv[4]) if len(sys.argv) > 4 else 11
    maxflats = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    m = int(sys.argv[6]) if len(sys.argv) > 6 else M_BITS
    same_T = (len(sys.argv) > 7 and sys.argv[7] == "same")
    bias = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0
    rng = random.Random(seed)
    hist = {}
    for tr in range(trials):
        ch = build_chain(L, rng, m=m, maxflats=maxflats, same_T=same_T, bias=bias)
        if ch is None:
            continue
        M = len(ch["states"])
        if M > Mcap:
            continue
        mult = int(sum((s >= 0).astype(int) for s in ch["states"]).max())
        integral, supp = check_target(ch)
        try:
            res = sigma_and_amax(ch["states"]) if M <= 9 else sigma_amax_support(ch["states"], restrict=True)
        except ValueError:
            continue
        key = (M, res["amax"])
        hist[key] = hist.get(key, 0) + 1
        print("trial %d: M=%d a_max=%s |Sigma|=%d structure %s" % (tr, M, res["amax"], res["nsigma"], ch["info"]), flush=True)
        if res["amax"] is not None and res["amax"] >= 2 * (L + 1) - 2:
            print("trial %d: levels %d M=%d mult=%d target integral=%s |supp t|=%d |Sigma|=%d a_max=%s exps=%s exps_B=%s" %
                  (tr, L + 1, M, mult, integral, supp, res["nsigma"], res["amax"], res["exps"], res["exps_B"]), flush=True)
            print("   structure", ch["info"], flush=True)
    print("histogram (M, a_max):", dict(sorted(hist.items(), key=lambda kv: (kv[0][0], -1 if kv[0][1] is None else kv[0][1]))))

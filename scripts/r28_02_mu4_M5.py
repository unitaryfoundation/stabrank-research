#!/usr/bin/env python3
"""Round 28 route 02, part 3: single-flat mu_4 families of M = 5 phases.  Dual enumeration of deep
vectors z in (R/varpi^5)^5 (R = Z[i]_(1+i)) with a unit coordinate; P_z = {p in Z4^4 : z_1 +
sum_j i^{p_j} z_j = 0 mod varpi^5} is the largest pattern set with epsilon(P) >= 5 for that z.
Every realised pattern set P with epsilon(P) >= 5 is a subset of some P_z (02-bounds.md Lemma 3.1).
Stage 1: all distinct P_z of rank 5 (coordinates j >= 2 taken modulo mu_4 = translating P).
Stage 2: for each maximal P_z and each affine subspace Sbar of F_2^4, the part P_{z,Sbar} of P_z
         reducing into Sbar; a realised P with P mod 2 = Sbar is a subset of it that reduces ONTO
         Sbar.  Classified: injective reduction (then P = P_{z,Sbar}, |P| = |Sbar|, and Lemma 3.2(b)
         reduces a_max(V) to the span V_Y on <= 4 qubits, computed exactly here) or not.
Usage: python3 -u scripts/r28_02_mu4_M5.py
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import smith_exponents, gval, I4, sigma_and_amax

# ---- R / varpi^5 as 32 elements a + b i, 0 <= a < 8, 0 <= b < 4
def red(a, b):
    b0 = b % 4
    a0 = (a - (b - b0)) % 8
    return a0, b0

ELEMS = [(a, b) for a in range(8) for b in range(4)]
IDX = {e: k for k, e in enumerate(ELEMS)}
ADD = np.zeros((32, 32), dtype=np.int64)
for x, (a, b) in enumerate(ELEMS):
    for y, (c, d) in enumerate(ELEMS):
        ADD[x, y] = IDX[red(a + c, b + d)]
MULI = np.array([IDX[red(-b, a)] for (a, b) in ELEMS], dtype=np.int64)
POW = np.zeros((4, 32), dtype=np.int64)
POW[0] = np.arange(32)
for k in range(1, 4):
    POW[k] = MULI[POW[k - 1]]
VAL = [min(gval((a, b)), 5) for (a, b) in ELEMS]
ZERO = IDX[(0, 0)]
assert VAL[ZERO] == 5 and sum(1 for v in VAL if v == 0) == 16
reps = []
seen = set()
for x in range(32):
    if x in seen:
        continue
    orb = {x, MULI[x], MULI[MULI[x]], MULI[MULI[MULI[x]]]}
    seen |= orb
    reps.append(x)
assert len(reps) == 10
PATS = np.array(list(itertools.product(range(4), repeat=4)), dtype=np.int64)


def pattern_set(z):
    s = np.full(256, z[0], dtype=np.int64)
    for j in range(4):
        s = ADD[s, POW[PATS[:, j], z[j + 1]]]
    return s == ZERO


def rank_of(P):
    cols = [[(1, 0)] * len(P)] + [[I4[p[j]] for p in P] for j in range(4)]
    return len(smith_exponents(cols))


def canon(P):
    best = None
    for perm in itertools.permutations(range(4)):
        Q = [tuple(p[perm[j]] for j in range(4)) for p in P]
        for q0 in Q:
            T = tuple(sorted(tuple((q[j] - q0[j]) % 4 for j in range(4)) for q in Q))
            if best is None or T < best:
                best = T
    return best


def affine_subspaces(r=4):
    """all affine subspaces of F_2^r as frozensets of int vectors."""
    out = set()
    vecs = list(range(1 << r))
    for k in range(0, r + 1):
        for gens in itertools.combinations(vecs[1:], k):
            span = {0}
            for g in gens:
                span |= {x ^ g for x in span}
            if len(span) != 1 << k:
                continue
            for b in vecs:
                out.add(frozenset(x ^ b for x in span))
    return out


AFF = affine_subspaces()


def red2(p):
    return sum(((p[j] % 2) << j) for j in range(4))


def is_clifford_Z4(fun, Y):
    """fun: dict y (int in F_2^dy) -> Z4 value on the whole space Y = F_2^dy. Clifford exponent iff
    second differences are even and third differences vanish; test by brute force."""
    dy = (len(Y) - 1).bit_length()
    for a in range(1 << dy):
        for b in range(1 << dy):
            for x in range(1 << dy):
                # third difference
                d3 = (fun[x ^ a ^ b] - fun[x ^ a] - fun[x ^ b] + fun[x]) % 4
                if d3 % 2:
                    return False
    for a in range(1 << dy):
        for b in range(1 << dy):
            for c in range(1 << dy):
                for x in range(1 << dy):
                    v = (fun[x ^ a ^ b ^ c] - fun[x ^ a ^ b] - fun[x ^ a ^ c] - fun[x ^ b ^ c]
                         + fun[x ^ a] + fun[x ^ b] + fun[x ^ c] - fun[x]) % 4
                    if v:
                        return False
    return True


def amax_of_injective(P):
    """P with injective reduction onto an affine Sbar: realise on Y = Sbar (as F_2^dy) and compute."""
    S = sorted({red2(p) for p in P})
    s0 = S[0]
    D = sorted({s ^ s0 for s in S})
    # basis of the linear space D
    basis = []
    lead = {}
    for d in D:
        w = d
        while w:
            hb = w.bit_length() - 1
            if hb in lead:
                w ^= lead[hb]
            else:
                lead[hb] = w
                basis.append(d)
                break
    dy = len(basis)
    coord = {}
    for y in range(1 << dy):
        s = s0
        for j in range(dy):
            if (y >> j) & 1:
                s ^= basis[j]
        coord[s] = y
    bys = {red2(p): p for p in P}
    states = []
    funs = [{coord[s]: 0 for s in S}] + [{coord[s]: bys[s][j] for s in S} for j in range(4)]
    for f in funs:
        if not is_clifford_Z4(f, list(range(1 << dy))):
            return None, dy
        arr = np.array([f[y] % 4 for y in range(1 << dy)], dtype=np.int64)
        states.append(arr)
    try:
        r = sigma_and_amax(states)
    except ValueError:
        return "dependent", dy
    return r, dy


if __name__ == "__main__":
    maximal = {}
    count = 0
    for z1 in range(32):
        for zs in itertools.product(reps, repeat=4):
            z = (z1,) + zs
            if min(VAL[x] for x in z) > 0:
                continue
            count += 1
            mask = pattern_set(z)
            if mask.sum() < 5:
                continue
            P = [tuple(int(c) for c in PATS[k]) for k in np.nonzero(mask)[0]]
            if rank_of(P) < 5:
                continue
            key = canon(P)
            if key not in maximal:
                maximal[key] = (z, len(P))
    print("deep vectors z with a unit coordinate (coords 2..5 mod mu_4):", count, flush=True)
    sizes = {}
    for key, (z, L) in maximal.items():
        sizes[L] = sizes.get(L, 0) + 1
    print("distinct maximal pattern sets P_z of rank 5 (up to translation/permutation):", len(maximal))
    print("  by size:", dict(sorted(sizes.items())), flush=True)
    # Stage 2
    inj_cases = {}
    noninj = {}
    for key, (z, L) in maximal.items():
        P = list(key)
        for Sbar in AFF:
            Q = [p for p in P if red2(p) in Sbar]
            if len(Q) < 5 or {red2(p) for p in Q} != set(Sbar):
                continue
            if rank_of(Q) < 5:
                continue
            k2 = canon(Q)
            inj = len({red2(p) for p in Q}) == len(Q)
            if inj:
                if k2 not in inj_cases:
                    inj_cases[k2] = amax_of_injective(Q)
            else:
                noninj[k2] = (len(Q), len(Sbar))
    print("injective-reduction candidates (P = P_{z,Sbar}, |P| = |Sbar|):", len(inj_cases))
    tally = {}
    for k2, (r, dy) in inj_cases.items():
        if r is None:
            lab = "not Clifford on Y"
        elif r == "dependent":
            lab = "dependent"
        else:
            lab = "a_max(V_Y)=%d |Sigma|=%d" % (r["amax"], r["nsigma"])
        tally[(len(k2), dy, lab)] = tally.get((len(k2), dy, lab), 0) + 1
    for k in sorted(tally):
        print("   |P|=%d dim Y=%d %s : %d" % (k[0], k[1], k[2], tally[k]))
    print("non-injective maximal parts P_{z,Sbar} (|P|, |Sbar|) -> count:")
    t2 = {}
    for k2, v in noninj.items():
        t2[v] = t2.get(v, 0) + 1
    for k in sorted(t2):
        print("   ", k, t2[k])
    print("LIST of non-injective parts (up to symmetry), with mod-2 fibre sizes:")
    for k2, v in sorted(noninj.items(), key=lambda kv: kv[1]):
        fib = {}
        for p in k2:
            fib[red2(p)] = fib.get(red2(p), 0) + 1
        print("  |P|=%d |Sbar|=%d fibres=%s P=%s" % (v[0], v[1], sorted(fib.values()), ["".join(map(str, p)) for p in k2]))

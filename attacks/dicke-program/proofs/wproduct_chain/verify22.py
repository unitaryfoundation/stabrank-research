"""Independent enumeration of the minimal four-term decompositions of
g_2 (x) g_2 by a slice along a rotated qubit whose slice has rank 3,
with the three-case analysis (A: three visible terms plus one invisible,
B: four visible independent, C: four visible spanning three dimensions).
"""
import sys, os, time, json, numpy as np, itertools
from fractions import Fraction
from math import lcm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SR = os.path.join(HERE, '..', 'structured_rank', 'results')
from stabchain import *

log = open(os.path.join(HERE, 'results', 'verify22.log'), 'a')
def say(*a):
    print(*a, file=log, flush=True); print(*a, flush=True)

t0 = time.time()
D3 = Dict(3); say("S_3", D3.S.shape[0])
g2 = g_vec(2)
t = tensor(g2, g2)                 # 4 qubits
tr = apply_C(t, 4)                 # H S^dagger on qubit 4
a, b = slice_vec(tr, 4, 0), slice_vec(tr, 4, 1)

def scale_int(coeffs):
    """Common denominator: returns (Dn, [Gaussian-integer pairs])."""
    den = 1
    for c in coeffs:
        den = lcm(den, c.r.denominator, c.i.denominator)
    C = [(int(c.r * den), int(c.i * den)) for c in coeffs]
    return den, C

def cmul(C, V):
    """(C_re + i C_im) * V for V shape (..., N, 2)."""
    cr, ci = C
    re = cr * V[..., 0] - ci * V[..., 1]
    im = cr * V[..., 1] + ci * V[..., 0]
    return np.stack([re, im], axis=-1)

def term_key(u, v):
    """Key of the 4-qubit term |0> u + |1> v (qubit 4 is the top bit)."""
    s = np.concatenate([u, v], axis=0)
    sn, ok = normalize(s[None]); assert ok[0]
    return keys_of(sn)[0]

# ranks and optimal triples
assert not enumerate_decs(D3, a, 1) and not enumerate_decs(D3, a, 2)
T3 = enumerate_decs(D3, a, 3)
say("base a: rank 3, optimal decompositions:", len(T3), f"[{time.time()-t0:.0f}s]")
opts = {}
def options(i):
    if i not in opts:
        o = paulis_images(D3.S[i], 3); assert o.shape[0] == 33; opts[i] = o
    return opts[i]
Db = None
found = {}   # frozenset of term keys -> case
def record(terms, case):
    k = frozenset(terms); assert len(k) == 4
    found.setdefault(k, case)

# ---- Case A: three visible (optimal triple), one invisible term
for key, c in T3.items():
    den, C = scale_int(c)
    O = [options(i) for i in key]
    tot = cmul(C[0], O[0])[:, None, None] + cmul(C[1], O[1])[None, :, None] + cmul(C[2], O[2])[None, None, :]
    r = den * b[None, None, None] - tot            # (33,33,33,8,2)
    r = r.reshape(-1, 8, 2)
    rn, ok = normalize(r)
    idx = np.nonzero(ok)[0]
    for i in idx:
        j = D3.index.get(keys_of(rn[i:i+1])[0], -1)
        if j < 0: continue
        p = np.unravel_index(i, (33, 33, 33))
        terms = [term_key(D3.S[key[m]], O[m][p[m]]) for m in range(3)]
        terms.append(term_key(np.zeros_like(a), D3.S[j]))
        record(terms, 'A')
nA = len(found); say("case A:", nA, f"[{time.time()-t0:.0f}s]")

# ---- Case C: four visible spanning three dimensions
multisets = {}
for key, c in T3.items():
    cols = [[QI(int(x), int(y)) for x, y in D3.S[i]] for i in key]
    for j in range(D3.S.shape[0]):
        tgt = [QI(int(x), int(y)) for x, y in D3.S[j]]
        lam, ind = solve_exact(cols, tgt)
        if lam is None: continue
        ms = tuple(sorted(key + (j,)))
        if ms in multisets: continue
        # kernel: lam_1 u1 + lam_2 u2 + lam_3 u3 - u4 = 0 ; particular c0 = (c,0)
        multisets[ms] = (key, j, c, lam)
say("case C multisets:", len(multisets), sorted(multisets.keys()))
nC = 0
for ms, (key, j, c, lam) in multisets.items():
    order = list(key) + [j]
    c0 = list(c) + [QI(0)]
    kv = list(lam) + [QI(-1)]
    den, C0 = scale_int(c0)
    denk, K = scale_int(kv)
    O = [options(i) for i in order]
    for p0 in range(33):
        A = cmul(C0[0], O[0][p0])[None, None, None] + cmul(C0[1], O[1])[:, None, None] + cmul(C0[2], O[2])[None, :, None] + cmul(C0[3], O[3])[None, None, :]
        B = cmul(K[0], O[0][p0])[None, None, None] + cmul(K[1], O[1])[:, None, None] + cmul(K[2], O[2])[None, :, None] + cmul(K[3], O[3])[None, None, :]
        A = A.reshape(-1, 8, 2); B = B.reshape(-1, 8, 2)
        R = den * b[None] - A
        Bnz = (B[..., 0] != 0) | (B[..., 1] != 0)
        hasB = Bnz.any(axis=1)
        x0 = np.argmax(Bnz, axis=1)
        ar = np.arange(B.shape[0])
        Bx0 = B[ar, x0]; Rx0 = R[ar, x0]
        # R_x * B_x0 == R_x0 * B_x for all x  (complex cross products)
        lhs_re = R[..., 0] * Bx0[:, None, 0] - R[..., 1] * Bx0[:, None, 1]
        lhs_im = R[..., 0] * Bx0[:, None, 1] + R[..., 1] * Bx0[:, None, 0]
        rhs_re = Rx0[:, None, 0] * B[..., 0] - Rx0[:, None, 1] * B[..., 1]
        rhs_im = Rx0[:, None, 0] * B[..., 1] + Rx0[:, None, 1] * B[..., 0]
        okp = hasB & (lhs_re == rhs_re).all(axis=1) & (lhs_im == rhs_im).all(axis=1)
        # nonzero coefficients: C0_j * Bx0 + Rx0 * K_j != 0 for all j
        for m in range(4):
            cr = C0[m][0] * Bx0[:, 0] - C0[m][1] * Bx0[:, 1] + Rx0[:, 0] * K[m][0] - Rx0[:, 1] * K[m][1]
            ci = C0[m][0] * Bx0[:, 1] + C0[m][1] * Bx0[:, 0] + Rx0[:, 0] * K[m][1] + Rx0[:, 1] * K[m][0]
            okp &= (cr != 0) | (ci != 0)
        for i in np.nonzero(okp)[0]:
            p = (p0,) + tuple(np.unravel_index(i, (33, 33, 33)))
            terms = [term_key(D3.S[order[m]], O[m][p[m]]) for m in range(4)]
            if len(set(terms)) < 4:
                continue
            record(terms, 'C'); nC += 1
say("case C solutions (with repeats across multisets):", nC, "distinct so far:", len(found), f"[{time.time()-t0:.0f}s]")

# ---- Case B: four visible independent terms (excess one on the base)
T4 = enumerate_decs4_fast(D3, a, log=log)
say("case B bases (independent four-term decompositions of a):", len(T4), f"[{time.time()-t0:.0f}s]")
nB = 0
for key, c in T4.items():
    den, C = scale_int(c)
    O = [options(i) for i in key]
    L = (cmul(C[0], O[0])[:, None] + cmul(C[1], O[1])[None, :]).reshape(-1, 8, 2)
    Rr = (den * b[None, None] - cmul(C[2], O[2])[:, None] - cmul(C[3], O[3])[None, :]).reshape(-1, 8, 2)
    lk = {}
    for i, kb in enumerate(keys_of(L.astype(np.int64))):
        lk.setdefault(kb, []).append(i)
    for i2, kb in enumerate(keys_of(Rr.astype(np.int64))):
        for i1 in lk.get(kb, ()):
            p = np.unravel_index(i1, (33, 33)) + np.unravel_index(i2, (33, 33))
            terms = [term_key(D3.S[key[m]], O[m][p[m]]) for m in range(4)]
            record(terms, 'B'); nB += 1
say("case B solutions:", nB, "distinct total:", len(found), f"[{time.time()-t0:.0f}s]")
from collections import Counter
say("by case:", Counter(found.values()))

# ---- map back by C^dagger on qubit 4 and compare with the stored list
def back(key16):
    v = np.frombuffer(key16, dtype=np.int16).reshape(16, 2).astype(np.int64)
    w = apply_Cdg(v, 4)
    wn, ok = normalize(w[None]); assert ok[0]
    return keys_of(wn)[0]
mine = set(frozenset(back(k) for k in ks) for ks in found)
assert len(mine) == len(found)
stored = json.load(open(os.path.join(SR, 'alldec4_gg_2_2.json')))
theirs = set()
for dec in stored['decompositions']:
    ks = []
    for term in dec:
        v = np.stack([np.array(term['re']), np.array(term['im'])], axis=-1).astype(np.int64)
        vn, ok = normalize(v[None]); assert ok[0]
        ks.append(keys_of(vn)[0])
    theirs.add(frozenset(ks))
say("mine:", len(mine), "stored:", len(theirs), "common:", len(mine & theirs),
    "only mine:", len(mine - theirs), "only stored:", len(theirs - mine))
# verify a sample: every one of mine is a genuine decomposition of t with 4 independent terms
tq = [QI(int(x), int(y)) for x, y in t]
bad = 0
for ks in list(mine):
    cols = [[QI(int(x), int(y)) for x, y in np.frombuffer(k, dtype=np.int16).reshape(16, 2)] for k in ks]
    c, ind = solve_exact(cols, tq)
    if c is None or not ind or any(x.iszero() for x in c): bad += 1
say("genuine check failures:", bad)
rec = {"target": "g_2 (x) g_2, qubits 1,2 and 3,4, qubit 1 least significant",
       "rotation": "H S^dagger on qubit 4, slice along qubit 4",
       "base_rank": 3, "optimal_triples": len(T3), "caseA": nA, "caseC_multisets": len(multisets),
       "caseB_bases": len(T4), "distinct": len(mine), "common_with_alldec4": len(mine & theirs),
       "only_mine": len(mine - theirs), "only_stored": len(theirs - mine),
       "decompositions": sorted(sorted(np.frombuffer(k, dtype=np.int16).tolist() for k in ks) for ks in mine),
       "seconds": round(time.time() - t0, 1)}
rec["sha256"] = sha(rec)
json.dump(rec, open(os.path.join(HERE, 'results', 'verify22_record.json'), 'w'))
say("record sha256", rec["sha256"], f"[{time.time()-t0:.0f}s]")

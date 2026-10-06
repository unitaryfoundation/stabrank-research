"""Complete list of the four-term decompositions of g_2 (x) g_3 by two
all-visible slice-and-lift steps from a three-qubit base of rank 4.

Rotation: H S^dagger on qubit 5 (slice 0 = contraction with <+i|) and
H on qubit 2 (slice 0 = contraction with <+|).  Qubit 1 is the least
significant bit; qubits 1,2 carry g_2 and qubits 3,4,5 carry g_3.
"""
import sys, os, time, json, numpy as np, itertools
from math import lcm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SR = os.path.join(HERE, '..', 'structured_rank', 'results')
from stabchain import *

log = open(os.path.join(HERE, 'results', 'chain23.log'), 'a')
def say(*a):
    print(*a, file=log, flush=True); print(*a, flush=True)
t0 = time.time()
D3 = Dict(3)
g2, g3 = g_vec(2), g_vec(3)
tp = tensor(g2, g3)
tpr = apply_1q(apply_C(tp, 5), 2, H_)
a1, b1 = slice_vec(tpr, 5, 0), slice_vec(tpr, 5, 1)     # 4 qubits
a2, b2 = slice_vec(a1, 2, 0), slice_vec(a1, 2, 1)       # 3 qubits
say("a2 =", [tuple(int(z) for z in x) for x in a2])

def scale_int(coeffs):
    den = 1
    for c in coeffs:
        den = lcm(den, c.r.denominator, c.i.denominator)
    return den, [(int(c.r * den), int(c.i * den)) for c in coeffs]
def cmul(C, V):
    cr, ci = C
    return np.stack([cr * V[..., 0] - ci * V[..., 1], cr * V[..., 1] + ci * V[..., 0]], axis=-1)
def unslice(u, v, q):
    """n-qubit vector with slice u at bit q-1 = 0 and v at 1."""
    m = int(np.log2(u.shape[0])); n = m + 1
    out = np.zeros((2 ** n, 2), dtype=np.int64)
    for x in range(2 ** n):
        bit = (x >> (q - 1)) & 1
        lo = x & ((1 << (q - 1)) - 1); hi = x >> q
        xp = lo | (hi << (q - 1))
        out[x] = (v if bit else u)[xp]
    return out
def is_stab(v):
    """Exact canonical-form test: affine support, unit entries relative
    to the first, Z_4-quadratic phase in affine coordinates."""
    n = int(np.log2(v.shape[0]))
    supp = [x for x in range(2 ** n) if v[x][0] or v[x][1]]
    if not supp: return False
    x0 = supp[0]; sset = set(supp)
    f = complex(int(v[x0][0]), int(v[x0][1]))
    ph = {}
    for x in supp:
        z = complex(int(v[x][0]), int(v[x][1])) / f
        k = {1: 0, 1j: 1, -1: 2, -1j: 3}.get(z)
        if k is None: return False
        ph[x] = k
    # affine: closed under x + y + x0
    dirs = [x ^ x0 for x in supp]
    dset = set(dirs)
    if len(supp) & (len(supp) - 1): return False
    for d in dirs:
        for e in dirs:
            if (d ^ e) not in dset: return False
    # basis of the direction space
    basis = []
    span = {0}
    for d in dirs:
        if d not in span:
            basis.append(d); span = span | {s ^ d for s in span}
    dd = len(basis)
    l = [ph[x0 ^ bvec] for bvec in basis]
    q = {}
    for i in range(dd):
        for j in range(i + 1, dd):
            val = (ph[x0 ^ basis[i] ^ basis[j]] - l[i] - l[j]) % 4
            if val not in (0, 2): return False
            q[(i, j)] = val // 2
    for y in range(2 ** dd):
        x = x0; r = 0
        for i in range(dd):
            if (y >> i) & 1:
                x ^= basis[i]; r += l[i]
        for (i, j), qq in q.items():
            if (y >> i) & 1 and (y >> j) & 1: r += 2 * qq
        if ph[x] != r % 4: return False
    return True

for k in (1, 2, 3):
    assert not enumerate_decs(D3, a2, k), k
say("three-qubit base a2 has rank 4", f"[{time.time()-t0:.0f}s]")
T4 = enumerate_decs4_fast(D3, a2, log=log)
say("optimal decompositions of a2:", len(T4), f"[{time.time()-t0:.0f}s]")

def lift_all(bases, bvec, m, q, nopt):
    """All-visible lift of base decompositions (list of (terms, coeffs))
    on m qubits to m+1 qubits with slice q; returns list of (terms, coeffs)."""
    cache = {}
    def options(u):
        kb = u.astype(np.int16).tobytes()
        if kb not in cache:
            o = paulis_images(u, m); assert o.shape[0] == nopt, o.shape; cache[kb] = o
        return cache[kb]
    out = []
    seen = set()
    for terms, c in bases:
        den, C = scale_int(c)
        O = [options(u) for u in terms]
        L = (cmul(C[0], O[0])[:, None] + cmul(C[1], O[1])[None, :]).reshape(-1, 2 ** m, 2)
        R = (den * bvec[None, None] - cmul(C[2], O[2])[:, None] - cmul(C[3], O[3])[None, :]).reshape(-1, 2 ** m, 2)
        lk = {}
        for i, kb in enumerate(keys_of(L)):
            lk.setdefault(kb, []).append(i)
        for i2, kb in enumerate(keys_of(R)):
            for i1 in lk.get(kb, ()):
                p = np.unravel_index(i1, (nopt, nopt)) + np.unravel_index(i2, (nopt, nopt))
                new = [unslice(terms[j], O[j][p[j]], q) for j in range(4)]
                key = frozenset(keys_of(np.array(new)))
                if key in seen: continue
                seen.add(key)
                out.append((new, c))
    return out

bases3 = [([D3.S[i] for i in key], c) for key, c in T4.items()]
L1 = lift_all(bases3, b2, 3, 2, 33)
say("four-qubit list (optimal decompositions of a1):", len(L1), f"[{time.time()-t0:.0f}s]")
L2 = lift_all(L1, b1, 4, 5, 65)
say("five-qubit list (four-term decompositions of the rotated g_2 (x) g_3):", len(L2), f"[{time.time()-t0:.0f}s]")

# map back and verify
tq = [QI(int(x), int(y)) for x, y in tp]
mine = set(); bad = 0
for terms, c in L2:
    back = []
    for s in terms:
        w = apply_1q(apply_1q(apply_1q(s, 2, H_), 5, H_), 5, S_)
        wn, ok = normalize(w[None]); assert ok[0]
        assert is_stab(wn[0]); back.append(wn[0])
    cols = [[QI(int(x), int(y)) for x, y in w] for w in back]
    cc, ind = solve_exact(cols, tq)
    if cc is None or not ind or any(x.iszero() for x in cc): bad += 1
    mine.add(frozenset(keys_of(np.array(back))))
say("distinct decompositions of g_2 (x) g_3:", len(mine), "genuine-check failures:", bad, f"[{time.time()-t0:.0f}s]")
stored = json.load(open(os.path.join(SR, 'oneup_gg_2_3.json')))
theirs = set()
for dec in stored['decompositions']:
    ks = []
    for term in dec['terms']:
        v = np.stack([np.array(term[0]), np.array(term[1])], axis=-1).astype(np.int64)
        vn, ok = normalize(v[None]); assert ok[0]; ks.append(keys_of(vn)[0])
    theirs.add(frozenset(ks))
say("mine:", len(mine), "stored:", len(theirs), "common:", len(mine & theirs),
    "only mine:", len(mine - theirs), "only stored:", len(theirs - mine))
rec = {"target": "g_2 (x) g_3, qubits 1,2 and 3,4,5, qubit 1 least significant",
       "rotation": "H S^dagger on qubit 5 and H on qubit 2; slices along qubit 5 then qubit 2",
       "base3_rank": 4, "base3_optimal": len(T4), "base4_optimal": len(L1), "five_qubit": len(L2),
       "distinct": len(mine), "common_with_oneup": len(mine & theirs), "only_mine": len(mine - theirs),
       "only_stored": len(theirs - mine),
       "decompositions": sorted(sorted(np.frombuffer(k, dtype=np.int16).tolist() for k in ks) for ks in mine),
       "seconds": round(time.time() - t0, 1)}
rec["sha256"] = sha(rec)
json.dump(rec, open(os.path.join(HERE, 'results', 'chain23_record.json'), 'w'))
say("record sha256", rec["sha256"])

#!/usr/bin/env python3
"""Round 29 route 25: S0941 on F_2^4, own complete enumeration (no GL(4,2) reduction).
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_25_f24.py NSAMPLE SEED
A quadratic map Phi : F_2^4 -> F_2^5 with Phi(0) = 0 is determined freely by its values s_i = Phi(e_i),
p_ij = Phi(e_i + e_j); Phi(e_i+e_j+e_k) = s_i^s_j^s_k^p_ij^p_ik^p_jk, Phi(1111) = XOR of the six p_ij.
For every deep class representative P: all maps with image exactly P (staged join).  Comparison with
rounds 28/29: route counts are c(P) = sum_k #{Phi : column a = rep_k of GL-orbit k}, a = first
coordinate of the first injective 3-projection; GL(4,2) acts on maps with image P, so
#{Phi : column a in orbit k} = |orbit k| * c_k.  a_max on a random stratified sample."""
import itertools, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_25_deep import deep_sets, canon  # noqa: E402
from r29_25_lib import all_states, to_complex  # noqa: E402
from r26_04_amax import sigma_and_amax  # noqa: E402

nsample, seed = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
bit = lambda x, j: x >> j & 1
mons = [[bit(x, j) for x in range(16)] for j in range(4)] + \
       [[bit(x, j) & bit(x, l) for x in range(16)] for j, l in itertools.combinations(range(4), 2)]
quads = sorted({sum((sum(mons[m][x] for m in range(10) if c >> m & 1) % 2) << x for x in range(16)) for c in range(1 << 10)})
gens = [[x ^ (bit(x, j) << i) for x in range(16)] for i, j in itertools.permutations(range(4), 2)]
orbit = np.full(1 << 16, -1, dtype=np.int64)
osize = []
for q in quads:
    if orbit[q] >= 0:
        continue
    orb, todo = {q}, [q]
    while todo:
        u = todo.pop()
        for g in gens:
            v = sum(bit(u, g[x]) << x for x in range(16))
            if v not in orb:
                orb.add(v)
                todo.append(v)
    orbit[list(orb)] = len(osize)
    osize.append(len(orb))
print("quadratics with q(0)=0: %d; GL(4,2)-orbit sizes %s, zeros %s" % (len(quads), osize,
      [16 - bin(quads[int(np.nonzero(orbit[quads] == k)[0][0])]).count("1") for k in range(len(osize))]))
deep, _, _ = deep_sets()
reps = sorted({canon(P) for P in deep})
PTS = [0, 1, 2, 4, 8, 3, 5, 9, 6, 10, 12, 7, 11, 13, 14, 15]  # order of the columns of the map table


def maps_onto(P):
    """all (16 x) tables of maps F_2^4 -> P with image exactly P; columns in PTS order."""
    P = np.array(P, dtype=np.int64)
    inP = np.zeros(32, dtype=bool)
    inP[P] = True
    full = sum(1 << int(p) for p in P)
    A = np.array(list(itertools.product(P, repeat=6)), dtype=np.int64)  # s0 s1 s2 p01 p02 p12
    A = A[inP[np.bitwise_xor.reduce(A, axis=1)]]
    B = np.array(list(itertools.product(P, repeat=3)), dtype=np.int64)  # s3 p03 p13
    for c0 in range(0, len(A), 2048):
        a = np.repeat(A[c0:c0 + 2048], len(B), 0)
        bb = np.tile(B, (len(A[c0:c0 + 2048]), 1))
        s0, s1, s2, p01, p02, p12 = a.T
        s3, p03, p13 = bb.T
        keep = inP[s0 ^ s1 ^ s3 ^ p01 ^ p03 ^ p13]
        a, bb = a[keep], bb[keep]
        for p23 in P:
            s0, s1, s2, p01, p02, p12 = a.T
            s3, p03, p13 = bb.T
            w023 = s0 ^ s2 ^ s3 ^ p02 ^ p03 ^ p23
            w123 = s1 ^ s2 ^ s3 ^ p12 ^ p13 ^ p23
            w012, w013 = s0 ^ s1 ^ s2 ^ p01 ^ p02 ^ p12, s0 ^ s1 ^ s3 ^ p01 ^ p03 ^ p13
            wall = p01 ^ p02 ^ p03 ^ p12 ^ p13 ^ p23
            p23v = np.full(len(a), p23)
            T = np.stack([np.zeros(len(a), dtype=np.int64), s0, s1, s2, s3, p01, p02, p03, p12, p13, p23v,
                          w012, w013, w023, w123, wall], 1)
            ok = inP[w023] & inP[w123] & inP[wall]
            T = T[ok]
            m = np.bitwise_or.reduce(np.int64(1) << T, axis=1)
            yield T[m == full]


ROUTE = {}  # route counts per class: round 28 (four orbits) + round 29 route 17 (two missed orbits)
for path in ("attacks/round28-amax/logs/r28_01_realM6_thin_n4.log", "attacks/round29-depth/logs/r29_17_gl4.log"):
    for line in open(path):
        if line.lstrip().startswith("class ["):
            key = tuple(sorted(int(s, 2) for s in line.split("[")[1].split("]")[0].replace("'", "").split(", ")))
            ROUTE[key] = ROUTE.get(key, 0) + next(int(tk) for tk in line.split("]")[1].split() if tk.isdigit())
S = to_complex(all_states(4))
grand, mism, samples = 0, 0, []
for P in reps:
    inj = next((t for t in itertools.combinations(range(5), 3)
                if len({sum((p >> t[i] & 1) << i for i in range(3)) for p in P}) == len(P)), None)
    a = inj[0] if inj else 0
    Nk = np.zeros(len(osize), dtype=np.int64)
    picks = {}
    for T in maps_onto(P):
        col = np.zeros(len(T), dtype=np.int64)
        for c, x in enumerate(PTS):
            col |= ((T[:, c] >> a) & 1) << x
        ok = orbit[col]
        assert (ok >= 0).all()
        Nk += np.bincount(ok, minlength=len(osize))
        for k in np.unique(ok):
            rows = np.nonzero(ok == k)[0]
            picks.setdefault(int(k), []).extend(T[rng.choice(rows, min(2, len(rows)), replace=False)])
    ck = [Nk[k] / osize[k] for k in range(len(osize))]
    tot = int(Nk.sum())
    grand += tot
    rc = ROUTE.get(tuple(sorted(P)))
    mism += (inj is not None) and (rc != sum(ck))
    print("class %s |P|=%d inj %s: maps %d; c_k %s; sum c_k %s; route %s (%.0fs)" % (
        [format(p, "05b") for p in P], len(P), inj, tot, [round(c, 3) for c in ck], round(sum(ck), 3), rc,
        time.time() - t0), flush=True)
    for k, rows in picks.items():
        for i in rng.choice(len(rows), min(nsample, len(rows)), replace=False):
            samples.append((len(P), k, rows[i]))
print("all maps onto deep sets (reps): %d; classes with a count mismatch vs rounds 28+29: %d" % (grand, mism))
supp = [sum(1 << x for x in range(16) if abs(r[x]) > 0.5) for r in S]


def f2rank(masks):
    basis = {}
    for m in masks:
        while m:
            h = m.bit_length() - 1
            if h not in basis:
                basis[h] = m
                break
            m ^= basis[h]
    return len(basis)


hist, agree = {}, 0
for size, k, row in samples:
    phi = [0] * 16
    for c, x in enumerate(PTS):
        phi[x] = int(row[c])
    qs = [[phi[x] >> j & 1 for x in range(16)] for j in range(5)]
    codes = [np.zeros(16, dtype=np.int64)] + [np.array([2 * v for v in q], dtype=np.int64) for q in qs]
    r = sigma_and_amax(codes)
    Bm = np.array([[(-1.0) ** v for v in q] for q in [[0] * 16] + qs])
    _, sv, vh = np.linalg.svd(Bm)
    W = vh[6:].conj().T
    inV = np.nonzero(np.linalg.norm(S @ W.conj(), axis=1) < 1e-9)[0]
    rho2 = f2rank([supp[i] for i in inV])
    agree += (len(inV) == r["nsigma"]) and ((rho2 == 6) == (r["amax"] == 0))
    key = (size, r["amax"])
    hist[key] = hist.get(key, 0) + 1
print("a_max sample: %d families (<= %d per class and GL-orbit of column a); (|P|, a_max) histogram %s; "
      "own |Sigma| and rho_2 criterion agree with sigma_and_amax in %d; max a_max %s; done %.0fs"
      % (len(samples), nsample, dict(sorted(hist.items())), agree, max(k[1] for k in hist), time.time() - t0))

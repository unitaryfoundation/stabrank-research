"""Independent re-verification of the structured_rank records (no import of sr.py).
Run: nice -n 19 python vet_lists.py > results/vet_lists.log (laptop, 20 s).

1. Re-hash every record (sha256 of the compact sorted JSON without the sha256 field).
2. Analysis records: orbit sizes sum to the counts, divide the group order, drops and
   largest c distributions, dims.
3. Lists at (3,3), (3,4), (4,4): every term a stabilizer state (canonical-form test),
   exact Gaussian-rational identity with the compressed target, decompression lands on
   psi_{a,b}, distinctness, closure under S_a x S_b generators, the diagonal Clifford
   symmetries, complex conjugation, and the side swap; orbit recount by union-find.
4. Lift record: shards, counts, provenance.
"""
import json, hashlib, sys, os, itertools, math, time
from fractions import Fraction
from collections import Counter
import numpy as np

R = "/Users/vincent.russo/Projects/genesis/dicke/proofs/structured_rank/results"


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def pc(x):
    return bin(x).count("1")


print("== 1. hashes")
for f in sorted(os.listdir(R)):
    if not f.endswith(".json"):
        continue
    d = json.load(open(os.path.join(R, f)))
    stored = d.pop("sha256", None)
    rec = sha(d)
    print(f"  {f:45s} stored {str(stored)[:16]} recomputed {rec[:16]} {'OK' if stored == rec else 'MISMATCH'}")

print("== 2. analysis records")
for f, a, b in [("analysis_psi33.json", 3, 3), ("analysis_psi34.json", 3, 4), ("analysis_psi44.json", 4, 4)]:
    d = json.load(open(os.path.join(R, f)))
    G = math.factorial(a) * math.factorial(b)
    sizes = [r["size"] for r in d["rows"]]
    print(f"  {f}: count {d['count']} orbits {d['orbits']} rows {len(d['rows'])} sum sizes {sum(sizes)} "
          f"min/max size {min(sizes)}/{max(sizes)} all divide {G}: {all(G % s == 0 for s in sizes)} "
          f"regular orbits {sum(1 for s in sizes if s == G)} all_terms_in_D {d['all_terms_in_D']}")
    drops = Counter()
    cs = Counter()
    dims = Counter()
    killed_lt_drop = 0
    for r in d["rows"]:
        dr = r["drops"]
        drops[(dr["drop_L"], dr["drop_R"])] += r["size"]
        cs[dr["largest_c"]] += r["size"]
        dims[max(r["dims"])] += r["size"]
        if dr["killed_L"] < dr["drop_L"] or dr["killed_R"] < dr["drop_R"]:
            killed_lt_drop += r["size"]
        # check largest_c = max(drop_L/b, drop_R/a)
        assert Fraction(dr["largest_c"]) == max(Fraction(dr["drop_L"], b), Fraction(dr["drop_R"], a)), r
    print(f"    drops {dict(drops)}; largest c {dict(cs)}; max term dim {dict(dims)}; "
          f"decs with drop > killed: {killed_lt_drop}")

print("== 4. lift record")
d = json.load(open(os.path.join(R, "avlift_oneup_gg_3_4.json")))
s0 = json.load(open(os.path.join(R, "avlift_oneup_gg_3_4_shard_0_of_2.json")))
s1 = json.load(open(os.path.join(R, "avlift_oneup_gg_3_4_shard_1_of_2.json")))
base = json.load(open(os.path.join(R, "avlift_oneup_gg_3_3.json")))
print(f"  target {d['target']} slice_bit {d['slice_bit']} base {d['base_file']} base_count {d['base_count']} "
      f"count {d['count']} decs {len(d['decompositions'])} patterns {d['lift_patterns']}")
print(f"  shards cover {s0['shard_base_count']} + {s1['shard_base_count']} = {s0['shard_base_count'] + s1['shard_base_count']}; "
      f"shard counts {s0['count']}, {s1['count']}; pattern sum {s0['lift_patterns'] + s1['lift_patterns']}; "
      f"shard hashes listed: {d['shards'] == [s0['sha256'], s1['sha256']]}; base sha matches list: {d['base_sha256'] == base['sha256']}; "
      f"base_complete {d['base_complete']}; base list count {base['count']} decs {len(base['decompositions'])}")
print(f"  257^4 x 39453 = {257**4 * 39453:.3e}")
d = json.load(open(os.path.join(R, "avlift_oneup_gg_2_4.json")))
s0 = json.load(open(os.path.join(R, "avlift_oneup_gg_2_4_shard_0_of_2.json")))
s1 = json.load(open(os.path.join(R, "avlift_oneup_gg_2_4_shard_1_of_2.json")))
base = json.load(open(os.path.join(R, "oneup_gg_2_3.json")))
print(f"  target {d['target']} slice_bit {d['slice_bit']} base {d['base_file']} base_count {d['base_count']} "
      f"count {d['count']} decs {len(d['decompositions'])} patterns {d['lift_patterns']}")
print(f"  shards cover {s0['shard_base_count']} + {s1['shard_base_count']} = {s0['shard_base_count'] + s1['shard_base_count']}; "
      f"shard counts {s0['count']}, {s1['count']}; pattern sum {s0['lift_patterns'] + s1['lift_patterns']}; "
      f"shard hashes listed: {d['shards'] == [s0['sha256'], s1['sha256']]}; base sha matches list: {d['base_sha256'] == base['sha256']}; "
      f"base_complete {d['base_complete']}; base list count {base['distinct']} decs {len(base['decompositions'])}")
print(f"  129^4 x 11208 = {129**4 * 11208}")

# ------------------------------------------------------------------ 3. the lists
CODE = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (-1, 0): 3, (0, -1): 4}  # 0, 1, i, -1, -i


def load_codes(fn, m):
    rec = json.load(open(os.path.join(R, fn)))
    decs = rec["decompositions"]
    n = len(decs)
    N = 1 << m
    r = len(decs[0]["terms"])
    codes = np.zeros((n, r, N), dtype=np.int8)
    coef = []
    for k, dd in enumerate(decs):
        for j, (re_, im_) in enumerate(dd["terms"]):
            re_ = np.array(re_, dtype=np.int64)
            im_ = np.array(im_, dtype=np.int64)
            assert np.all(np.abs(re_) <= 1) and np.all(np.abs(im_) <= 1) and np.all(re_ * im_ == 0)
            c = np.zeros(N, dtype=np.int8)
            c[(re_ == 1)] = 1
            c[(im_ == 1)] = 2
            c[(re_ == -1)] = 3
            c[(im_ == -1)] = 4
            codes[k, j] = c
        coef.append([(Fraction(x), Fraction(y)) for x, y in dd["coefficients"]])
    del rec, decs
    return codes, coef


def phase_mult(codes, mvec):
    """multiply entry x by i^{mvec[x]} (mvec int array of shape (N,))."""
    out = codes.copy()
    nz = out != 0
    out[nz] = (((out[nz].astype(np.int64) - 1) + np.broadcast_to(mvec, out.shape)[nz]) % 4 + 1).astype(np.int8)
    return out


def normalize(codes):
    """divide every term by its first nonzero entry."""
    out = codes.copy()
    n, r, N = out.shape
    flat = out.reshape(n * r, N)
    first = np.argmax(flat != 0, axis=1)
    p = flat[np.arange(n * r), first].astype(np.int64) - 1
    nz = flat != 0
    shift = np.broadcast_to(p[:, None], flat.shape)
    flat[nz] = (((flat[nz].astype(np.int64) - 1) - shift[nz]) % 4 + 1).astype(np.int8)
    return out


def keys(codes):
    codes = normalize(codes)
    out = []
    for dec in codes:
        out.append(b"|".join(sorted(t.tobytes() for t in dec)))
    return out


def is_stab(c):
    """canonical-form test on one int8 code vector."""
    supp = np.flatnonzero(c)
    if len(supp) == 0:
        return False
    k = len(supp).bit_length() - 1
    if (1 << k) != len(supp):
        return False
    x0 = int(supp[0])
    dirs = [int(x) ^ x0 for x in supp]
    # basis by elimination
    basis = []
    piv = []
    for dd in dirs:
        v = dd
        for bv, pv in zip(basis, piv):
            if (v >> pv) & 1:
                v ^= bv
        if v:
            basis.append(v)
            piv.append(v.bit_length() - 1)
    if len(basis) != k:
        return False
    # span equals dirs
    span = {0}
    for bv in basis:
        span |= {s ^ bv for s in span}
    if span != set(dirs):
        return False
    ph = {int(x): int(c[x]) - 1 for x in supp}
    r0 = ph[x0]
    l = [(ph[x0 ^ bv] - r0) % 4 for bv in basis]
    q = {}
    for i in range(k):
        for j in range(i + 1, k):
            dlt = (ph[x0 ^ basis[i] ^ basis[j]] - ph[x0 ^ basis[i]] - ph[x0 ^ basis[j]] + r0) % 4
            if dlt % 2:
                return False
            q[(i, j)] = dlt // 2
    for y in range(1 << k):
        x = x0
        val = 0
        ys = [(y >> i) & 1 for i in range(k)]
        for i in range(k):
            if ys[i]:
                x ^= basis[i]
                val += l[i]
        for (i, j), qq in q.items():
            val += 2 * qq * ys[i] * ys[j]
        if (ph[x] - r0) % 4 != val % 4:
            return False
    return True


def check_list(fn, a, b):
    t0 = time.time()
    m = a + b - 2
    N = 1 << m
    codes, coef = load_codes(fn, m)
    n, r, _ = codes.shape
    print(f"  {fn}: {n} decompositions, {r} terms, {m} compressed qubits (load {time.time() - t0:.0f} s)")
    # target gg_{a-1}_{b-1}: g_{a-1} on low a-1 bits, g_{b-1} on high b-1 bits
    lo = (1 << (a - 1)) - 1
    tgt = np.array([1 if pc(y & lo) <= 1 and pc(y >> (a - 1)) <= 1 else 0 for y in range(N)], dtype=np.int64)
    # exact identity: scale by common denominator
    VAL_RE = np.array([0, 1, 0, -1, 0], dtype=np.int64)
    VAL_IM = np.array([0, 0, 1, 0, -1], dtype=np.int64)
    bad = 0
    for k in range(n):
        den = 1
        for x, y in coef[k]:
            den = den * x.denominator // math.gcd(den, x.denominator)
            den = den * y.denominator // math.gcd(den, y.denominator)
        sre = np.zeros(N, dtype=np.int64)
        sim = np.zeros(N, dtype=np.int64)
        for j in range(r):
            p = int(coef[k][j][0] * den)
            q = int(coef[k][j][1] * den)
            re_ = VAL_RE[codes[k, j]]
            im_ = VAL_IM[codes[k, j]]
            sre += p * re_ - q * im_
            sim += p * im_ + q * re_
        if not (np.array_equal(sre, den * tgt) and not sim.any()):
            bad += 1
    print(f"    exact identity sum c_j t_j = g_{a-1} x g_{b-1}: failures {bad}")
    # stabilizer test
    bad = 0
    dims = Counter()
    for k in range(n):
        for j in range(r):
            c = codes[k, j]
            if not is_stab(c):
                bad += 1
            dims[int(np.count_nonzero(c)).bit_length() - 1] += 1
    print(f"    canonical-form stabilizer test: failures {bad}; term dimension histogram {dict(sorted(dims.items()))}")
    # linear independence of the terms (rank over C via float)
    VAL = np.array([0, 1, 1j, -1, -1j])
    dep = 0
    for k in range(n):
        M = VAL[codes[k]].T
        if np.linalg.matrix_rank(M) < r:
            dep += 1
    print(f"    linearly dependent term sets: {dep}")
    # decompression to psi_{a,b}: y -> x with parity bit 0 of each block
    def unc(y):
        yl = y & lo
        yr = y >> (a - 1)
        xl = (yl << 1) | ((pc(yl) + 1) & 1)
        xr = (yr << 1) | ((pc(yr) + 1) & 1)
        return xl | (xr << a)
    U = np.array([unc(y) for y in range(N)])
    nn = a + b
    NN = 1 << nn
    psi = np.zeros(NN, dtype=np.int64)
    for x in range(NN):
        if pc(x & ((1 << a) - 1)) == 1 and pc(x >> a) == 1:
            psi[x] = 1
    assert len(set(U.tolist())) == N and all(pc(x & ((1 << a) - 1)) % 2 == 1 and pc(x >> a) % 2 == 1 for x in U)
    big = np.zeros((n, r, NN), dtype=np.int8)
    big[:, :, U] = codes
    # check decompressed identity for a sample and the target map
    tb = np.zeros(NN, dtype=np.int64)
    tb[U] = tgt
    print(f"    decompressed target equals psi_{{{a},{b}}}: {np.array_equal(tb, psi)}")
    # keys and distinctness
    K = keys(big)
    idx = {kk: i for i, kk in enumerate(K)}
    print(f"    distinct decompositions (as sets of rays): {len(idx)}")
    # symmetry generators
    xs = np.arange(NN)
    bitpos = lambda x, i: (x >> i) & 1

    def perm_bits(i, j):
        bi = (xs >> i) & 1
        bj = (xs >> j) & 1
        return xs ^ ((bi ^ bj) << i) ^ ((bi ^ bj) << j)

    gens = []
    for i in range(a - 1):
        gens.append(("L(%d %d)" % (i, i + 1), perm_bits(i, i + 1)))
    for j in range(b - 1):
        gens.append(("R(%d %d)" % (j, j + 1), perm_bits(a + j, a + j + 1)))
    parent = list(range(n))

    def find(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    closed = True
    for name, perm in gens:
        img = big[:, :, np.argsort(perm)] if False else big[:, :, perm]  # (P v)(x) = v(perm(x)); a transposition is an involution
        Ki = keys(img)
        miss = 0
        fixed = 0
        for i, kk in enumerate(Ki):
            jdx = idx.get(kk)
            if jdx is None:
                miss += 1
            else:
                if jdx == i:
                    fixed += 1
                ra, rb = find(i), find(jdx)
                if ra != rb:
                    parent[ra] = rb
        closed &= miss == 0
        print(f"    generator {name}: images missing from the list {miss}, fixed decompositions {fixed}")
    orbits = Counter(find(i) for i in range(n))
    sizes = Counter(orbits.values())
    print(f"    S_{a} x S_{b} orbits by union-find: {len(orbits)}; size histogram {dict(sorted(sizes.items()))}; "
          f"closed under the group: {closed}")
    # diagonal Cliffords and conjugation
    wt = np.array([pc(x) for x in range(NN)])
    wL = np.array([pc(x & ((1 << a) - 1)) for x in range(NN)])
    wR = np.array([pc(x >> a) for x in range(NN)])
    extra = {
        "S^n (i^|x|)": phase_mult(big, wt % 4),
        "S_L (i^|x_L|)": phase_mult(big, wL % 4),
        "K_n ((-1)^C(|x|,2))": phase_mult(big, 2 * ((wt * (wt - 1) // 2) % 2)),
        "K_L": phase_mult(big, 2 * ((wL * (wL - 1) // 2) % 2)),
        "prod CZ_LR ((-1)^{|x_L||x_R|})": phase_mult(big, 2 * ((wL * wR) % 2)),
        "conjugation": phase_mult(big, np.zeros(NN, dtype=np.int64)),
    }
    conj = big.copy()
    nz = conj != 0
    conj[nz] = ((-(conj[nz].astype(np.int64) - 1)) % 4 + 1).astype(np.int8)
    extra["conjugation"] = conj
    if a == b:
        swap = np.array([((x & ((1 << a) - 1)) << a) | (x >> a) for x in range(NN)])
        extra["side swap"] = big[:, :, swap]
    for name, img in extra.items():
        Ki = keys(img)
        miss = sum(1 for kk in Ki if kk not in idx)
        fixed = sum(1 for i, kk in enumerate(Ki) if idx.get(kk) == i)
        print(f"    symmetry {name}: images missing {miss}, fixed decompositions {fixed}")
    print(f"    done in {time.time() - t0:.0f} s")


print("== 3. lists")
check_list("list_gg_2_2_rank3.json", 3, 3)
check_list("oneup_gg_2_3.json", 3, 4)
check_list("avlift_oneup_gg_3_3.json", 4, 4)

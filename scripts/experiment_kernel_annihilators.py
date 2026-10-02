"""Experiment for Problem 12.3 (writeup/paper): low-rank annihilators of random stabilizer families and the
2-adic structure of their overlap with |T>^n.

For a random family S of s stabilizer states on n qubits (n = 4, 5), find
  r = 1: stabilizer states w with <w, s_j> = 0 for all j;
  r = 2: pairs (w1, w2) whose overlap vectors v_i = (<w_i, s_j>)_j are proportional, W = l2 w1 - l1 w2 (l_i = first
         nonzero entry of v_i) is then orthogonal to S;
  r = 3: triples with v3 in span(v1, v2) (sampled pairs), kernel vector by 2x2 minors.
For each witness W compute EXACTLY in Z[zeta_8] (all overlaps scaled by 2^n):
  <W, T^n>, its pi-adic valuation (pi = 1 - zeta_8, v_pi(2) = 4), the valuations of the kernel coefficients d_i and
  of <w_i, T^n>, the "no-cancellation" prediction min_i v(d_i <w_i,T>), and whether v(<W,T>) is a function of the
  modulus pattern (the exponents m with |overlap|^2 = 2^-m) of the data.

Run: uv run --with numpy python scripts/experiment_kernel_annihilators.py [n_max]
"""
import itertools, math, sys, time
from collections import defaultdict, Counter
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_certificate_barrier import stabilizer_states, T_state

rng = np.random.default_rng(2026)


# ------------------------------------------------------------------ Z[zeta_8] exact arithmetic
# element = tuple of 4 Python ints (a0,a1,a2,a3) = sum a_i zeta^i, zeta^4 = -1
def zmul(x, y):
    r = [0, 0, 0, 0, 0, 0, 0]
    for i in range(4):
        if x[i]:
            for j in range(4):
                r[i + j] += x[i] * y[j]
    return (r[0] - r[4], r[1] - r[5], r[2] - r[6], r[3])


def zadd(x, y):
    return tuple(a + b for a, b in zip(x, y))


def zneg(x):
    return tuple(-a for a in x)


def zscale(x, c):
    return tuple(a * c for a in x)


def zpow_zeta(p):
    """zeta^p as element."""
    p %= 8
    e = [0, 0, 0, 0]
    if p < 4:
        e[p] = 1
    else:
        e[p - 4] = -1
    return tuple(e)


SQRT2 = (0, 1, 0, -1)  # zeta - zeta^3


def zconj_k(x, k):
    """Galois conjugate zeta -> zeta^k, k odd."""
    r = (0, 0, 0, 0)
    for i in range(4):
        if x[i]:
            r = zadd(r, zscale(zpow_zeta(i * k), x[i]))
    return r


def znorm(x):
    """Field norm to Z."""
    r = (1, 0, 0, 0)
    for k in (1, 3, 5, 7):
        r = zmul(r, zconj_k(x, k))
    assert r[1] == 0 and r[2] == 0 and r[3] == 0, r
    return r[0]


def zval(x):
    """pi-adic valuation, pi = 1 - zeta_8; v_pi(x) = v_2(Norm(x)). inf for 0."""
    if x == (0, 0, 0, 0):
        return math.inf
    N = abs(znorm(x))
    v = 0
    while N % 2 == 0:
        N //= 2; v += 1
    return v


def two_power_elem(m, n):
    """Exact element 2^n * 2^{-m/2} * (as Z[zeta_8]) for integers m <= 2n."""
    e = 2 * n - m  # 2^{e/2}
    assert e >= 0
    x = (2 ** (e // 2), 0, 0, 0)
    if e % 2:
        x = zmul(x, SQRT2)
    return x


def code_overlap(z, n):
    """Round a numerical stabilizer overlap to exact (m, p): z = 2^{-m/2} zeta^p, or None if zero.
    Returns exact scaled element 2^n * z."""
    a2 = abs(z) ** 2
    if a2 < 2 ** (-n) * 0.25:
        return None, (0, 0, 0, 0)
    m = int(round(-math.log2(a2)))
    assert abs(a2 - 2 ** (-m)) < 1e-3 * 2 ** (-m), (z, m)
    p = int(round(np.angle(z) / (math.pi / 4))) % 8
    assert abs(z - 2 ** (-m / 2) * np.exp(1j * math.pi * p / 4)) < 1e-3 * 2 ** (-m / 2)
    return (m, p), zmul(two_power_elem(m, n), zpow_zeta(p))


def exact_T_overlap(vec, n):
    """Exact 2^n <w, T^n> for a stabilizer state given as dense vector: w(x) = i^{e(x)} / 2^{d/2} on support."""
    D = 2 ** n
    nz = np.nonzero(np.abs(vec) > 1e-6)[0]
    d = int(round(math.log2(len(nz))))
    tot = (0, 0, 0, 0)
    for x in nz:
        e = int(round(np.angle(vec[x]) / (math.pi / 2))) % 4
        w = bin(int(x)).count('1')
        tot = zadd(tot, zpow_zeta(-2 * e + w))  # conj(i^e) * omega^{|x|}
    # 2^n * 2^{-d/2} * 2^{-n/2} = 2^{(n-d)/2}
    return zmul(two_power_elem(n + d, n), tot)


# ------------------------------------------------------------------ main experiment
def run(n, s_values, trials, pair_samples):
    D = 2 ** n
    t0 = time.time()
    Stab = stabilizer_states(n)
    N = Stab.shape[0]
    T = T_state(n).astype(np.complex128)
    print(f"\n================ n = {n}: {N} stabilizer states [{time.time() - t0:.0f}s]")
    # exact and numeric overlaps with T
    tov_num = (Stab.conj() @ T.astype(np.complex64)).astype(np.complex128)
    stats = defaultdict(Counter)
    summary = []
    for s in s_values:
        cnt = Counter()
        pattern_maps = {2: defaultdict(set), 3: defaultdict(set)}
        pattern_counts = {2: Counter(), 3: Counter()}
        nocancel = Counter()
        fam_with = Counter()
        for trial in range(trials):
            idx = rng.choice(N, size=s, replace=False)
            fam = Stab[idx].astype(np.complex128)
            V = (Stab.conj() @ fam.T.astype(np.complex64)).astype(np.complex128)  # (N, s) overlaps <w, s_j>
            A = np.abs(V) > 1e-6
            zero_rows = ~A.any(axis=1)
            # r = 1
            r1 = np.nonzero(zero_rows)[0]
            r1T = [w for w in r1 if abs(tov_num[w]) > 1e-9]
            cnt['r1_annihilators'] += len(r1)
            cnt['r1_witnesses'] += len(r1T)
            fam_with['r1'] += int(len(r1T) > 0)
            # exact codes for nonzero rows: (m, p) per entry
            # normalise by first nonzero entry -> key
            first = np.argmax(A, axis=1)
            nzrows = np.nonzero(~zero_rows)[0]
            lam = V[nzrows, first[nzrows]]
            R = V[nzrows] / lam[:, None]
            An = A[nzrows]
            with np.errstate(divide='ignore'):
                m2 = np.where(An, np.round(-2 * np.log2(np.abs(R) + (~An))), -1).astype(np.int8)
            pp = np.where(An, np.round(np.angle(R) / (math.pi / 4)).astype(np.int64) % 8, 0).astype(np.int8)
            K = np.concatenate([m2, pp], axis=1)
            uniq, inv, counts = np.unique(K, axis=0, return_inverse=True, return_counts=True)
            inv = inv.ravel()
            keys = {}
            for g in np.nonzero(counts >= 2)[0]:
                members = nzrows[np.nonzero(inv == g)[0]]
                keys[int(g)] = list(members)
            keyinfo = {int(g): uniq[g] for g in keys}
            # r = 2: groups of proportional rows
            found2 = 0
            wit2 = 0
            for key, ws in keys.items():
                if len(ws) < 2:
                    continue
                for w1, w2 in itertools.combinations(ws, 2):
                    found2 += 1
                    j0 = first[w1]
                    (c1, l1) = code_overlap(V[w1, j0], n)
                    (c2, l2) = code_overlap(V[w2, j0], n)
                    d = (l2, zneg(l1))
                    t1 = exact_T_overlap(Stab[w1], n); t2 = exact_T_overlap(Stab[w2], n)
                    WT = zadd(zmul(d[0], t1), zmul(d[1], t2))
                    v = zval(WT)
                    if v < math.inf:
                        wit2 += 1
                    pred = min(zval(d[0]) + zval(t1), zval(d[1]) + zval(t2))
                    nocancel[('r2', 'match' if pred == v else ('cancel' if v > pred else 'ERR'))] += 1
                    pat = (c1[0], c2[0], zval(t1), zval(t2))
                    pattern_maps[2][pat].add(v); pattern_counts[2][pat] += 1
                    if found2 > 2000:
                        break
                if found2 > 2000:
                    break
            cnt['r2_pairs'] += found2
            cnt['r2_witnesses'] += wit2
            fam_with['r2'] += int(wit2 > 0)
            # r = 3: sample pairs of independent nonzero rows, find rows in their span
            found3 = 0; wit3 = 0
            cand = nzrows
            for _ in range(pair_samples):
                w1, w2 = rng.choice(cand, size=2, replace=False)
                v1, v2 = V[w1], V[w2]
                M = np.stack([v1, v2], axis=1)  # (s, 2)
                if np.linalg.matrix_rank(M, tol=1e-8) < 2:
                    continue
                # least squares for all rows: coefficients X (2, N) with M X ~ V^T
                X, res, rk, sv = np.linalg.lstsq(M, V.T, rcond=None)
                resid = np.linalg.norm(M @ X - V.T, axis=0)
                inspan = np.nonzero(resid < 1e-7)[0]
                for w3 in inspan:
                    if w3 in (w1, w2) or zero_rows[w3]:
                        continue
                    # skip if proportional to v1 or v2 (rank-2 case already covered)
                    if np.linalg.matrix_rank(np.stack([v1, V[w3]], axis=1), tol=1e-8) < 2 or \
                       np.linalg.matrix_rank(np.stack([v2, V[w3]], axis=1), tol=1e-8) < 2:
                        continue
                    # exact kernel vector via a 2x2 minor: pick coords j1, j2 with det[v1,v2] != 0
                    found3 += 1
                    ok = False
                    for j1, j2 in itertools.combinations(range(s), 2):
                        det12 = v1[j1] * v2[j2] - v1[j2] * v2[j1]
                        if abs(det12) > 1e-9:
                            ok = True
                            break
                    assert ok
                    E = {}
                    for (a, w) in ((1, w1), (2, w2), (3, w3)):
                        for j in (j1, j2):
                            E[(a, j)] = code_overlap(V[w, j], n)[1]
                    def det(a, b):
                        return zadd(zmul(E[(a, j1)], E[(b, j2)]), zneg(zmul(E[(a, j2)], E[(b, j1)])))
                    d = (det(2, 3), zneg(det(1, 3)), det(1, 2))
                    ts = [exact_T_overlap(Stab[w], n) for w in (w1, w2, w3)]
                    WT = (0, 0, 0, 0)
                    for di, ti in zip(d, ts):
                        WT = zadd(WT, zmul(di, ti))
                    v = zval(WT)
                    # sanity: d annihilates S numerically
                    dn = np.array([complex(sum(c * np.exp(1j * math.pi * i / 4) for i, c in enumerate(di))) for di in d])
                    Wvec = np.conj(dn[0]) * Stab[w1] + np.conj(dn[1]) * Stab[w2] + np.conj(dn[2]) * Stab[w3]
                    assert np.max(np.abs(fam.conj() @ Wvec)) < 1e-6 * max(1, np.linalg.norm(Wvec)), "not annihilating"
                    if np.linalg.norm(Wvec) < 1e-6:
                        cnt['r3_trivial'] += 1
                        found3 -= 1
                        continue
                    if v < math.inf:
                        wit3 += 1
                    pred = min(zval(di) + zval(ti) for di, ti in zip(d, ts))
                    nocancel[('r3', 'match' if pred == v else ('cancel' if v > pred else 'ERR'))] += 1
                    pat = tuple(sorted(zval(ti) for ti in ts)) + tuple(sorted(zval(di) for di in d))
                    pattern_maps[3][pat].add(v); pattern_counts[3][pat] += 1
                    if found3 >= 300:
                        break
                if found3 >= 300:
                    break
            cnt['r3_triples'] += found3
            cnt['r3_witnesses'] += wit3
            fam_with['r3'] += int(wit3 > 0)
        # report
        det2 = sum(1 for v in pattern_maps[2].values() if len(v) == 1); tot2 = len(pattern_maps[2])
        det3 = sum(1 for v in pattern_maps[3].values() if len(v) == 1); tot3 = len(pattern_maps[3])
        multi2 = sum(1 for v in pattern_counts[2].values() if v >= 5); det2m = sum(1 for k, v in pattern_counts[2].items() if v >= 5 and len(pattern_maps[2][k]) == 1)
        multi3 = sum(1 for v in pattern_counts[3].values() if v >= 5); det3m = sum(1 for k, v in pattern_counts[3].items() if v >= 5 and len(pattern_maps[3][k]) == 1)
        print(f"  s = {s:2d} ({trials} families): r=1 annihilators {cnt['r1_annihilators']} (T-witnesses {cnt['r1_witnesses']}, "
              f"families with one: {fam_with['r1']}/{trials}); r=2 pairs {cnt['r2_pairs']} (T-witnesses {cnt['r2_witnesses']}, "
              f"families: {fam_with['r2']}/{trials}); r=3 triples {cnt['r3_triples']} (T-witnesses {cnt['r3_witnesses']}, "
              f"families: {fam_with['r3']}/{trials})")
        print(f"        no-cancellation rule: r=2 {dict((k[1], v) for k, v in nocancel.items() if k[0] == 'r2')}, "
              f"r=3 {dict((k[1], v) for k, v in nocancel.items() if k[0] == 'r3')}")
        print(f"        r=3 trivial (W=0) dependencies skipped: {cnt['r3_trivial']}")
        print(f"        valuation determined by pattern: r=2 {det2}/{tot2} patterns (among patterns seen >=5 times: {det2m}/{multi2}), r=3 {det3}/{tot3} (>=5 times: {det3m}/{multi3})")
        print(f"        [{time.time() - t0:.0f}s]")


if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    run(4, [6, 8, 10, 12], trials=20, pair_samples=400)
    if nmax >= 5:
        run(5, [10, 14, 18], trials=6, pair_samples=60)

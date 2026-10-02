"""Round 15: why cat_6?  S_m-symmetric stabilizer states and the weight-bit obstruction.

1. classify   brute force: all functions F : {0..m} -> {0, 1, i, -1, -i} (first nonzero value 1) such that
              psi(x) = F(|x|) is a stabilizer state.  Expectation for m >= 3: 18 rays, all 4-periodic on the interior
              {1..m-1} up to the endpoint terms delta_0, delta_m.
2. span       is cat_m (F(w) = [w even] i^(w/2)) / T^m (F(w) = omega^w) in the span of the symmetric stabilizer states,
              and what is the least number of them (chi_sym)?
usage (from stabrank/): uv run python ../attacks/round15-symmetric/symstab.py [mmax]
"""
import sys, itertools, time, numpy as np
from math import comb
t0 = time.time(); w8 = np.exp(1j * np.pi / 4)
MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
VALS = [0, 1, 1j, -1, -1j]


def is_stabilizer(psi, m):
    """psi: vector with entries in {0, +-1, +-i}.  Affine support of size 2^j + Z4-valued quadratic phase."""
    sup = np.flatnonzero(np.abs(psi) > 0.5); n = len(sup)
    if n == 0 or n & (n - 1): return False
    v = int(sup[0]); L = sup ^ v; Lset = set(L.tolist())
    basis = []; span = {0}                                     # greedy basis of L (if L is a subspace)
    for a in L.tolist():
        if a not in span:
            basis.append(a); span |= {s ^ a for s in span}
    if span != Lset: return False
    j = len(basis); ph = lambda x: int(np.round(np.angle(psi[x] / psi[v]) / (np.pi / 2))) % 4
    c = [ph(v ^ b) for b in basis]
    d = {}
    for p in range(j):
        for q in range(p + 1, j):
            e = (ph(v ^ basis[p] ^ basis[q]) - c[p] - c[q]) % 4
            if e % 2: return False
            d[p, q] = e // 2
    for y in range(1 << j):
        x = v; e = 0; bits = [p for p in range(j) if (y >> p) & 1]
        for p in bits: x ^= basis[p]; e += c[p]
        for p, q in itertools.combinations(bits, 2): e += 2 * d[p, q]
        if ph(x) != e % 4: return False
    return True


def classify(m):
    wt = np.array([bin(x).count('1') for x in range(1 << m)]); sizes = [comb(m, k) for k in range(m + 1)]; out = []
    for F in itertools.product(range(5), repeat=m + 1):
        nz = [k for k in range(m + 1) if F[k]]
        if not nz or F[nz[0]] != 1: continue
        n = sum(sizes[k] for k in nz)
        if n & (n - 1): continue
        f = np.array([VALS[a] for a in F]); psi = f[wt]
        if is_stabilizer(psi, m): out.append(f)
    return out


def describe(f, m):
    nz = [k for k in range(m + 1) if f[k] != 0]
    return 'support w in ' + ('{' + ','.join(map(str, nz)) + '}') + '  values ' + ' '.join({0: '0', 1: '1', 1j: 'i', -1: '-1', -1j: '-i'}[complex(np.round(v))] for v in f)


def min_rank(D, target, weights, kmax=8):
    """least k such that target is in the span of k dictionary functions (weighted inner product irrelevant for span)."""
    A = np.array(D).T
    if np.linalg.norm(A @ np.linalg.lstsq(A, target, rcond=None)[0] - target) > 1e-9: return None, None
    for k in range(1, kmax + 1):
        for idx in itertools.combinations(range(len(D)), k):
            B = A[:, idx]; c = np.linalg.lstsq(B, target, rcond=None)[0]
            if np.linalg.norm(B @ c - target) < 1e-9: return k, idx
    return '>%d' % kmax, None


print('== 1. classification of S_m-symmetric stabilizer states (brute force over weight functions)')
DICT = {}
for m in range(2, MMAX + 1):
    D = classify(m); DICT[m] = D
    # 4-periodicity on the interior: f(w+4) = f(w) for 1 <= w, w+4 <= m-1
    per = all(abs(f[w + 4] - f[w]) < 1e-9 for f in D for w in range(1, m - 4))
    print(f'm={m}: {len(D)} symmetric stabilizer rays; all 4-periodic on the interior: {per}   ({time.time()-t0:.0f}s)', flush=True)
    if m in (3, 6):
        for f in D: print('     ', describe(f, m))

print('\n== 2. span and symmetric rank')
for m in range(2, MMAX + 1):
    k = np.arange(m + 1); cat = np.where(k % 2 == 0, 1j ** (k // 2), 0); T = w8 ** k
    rc, ic = min_rank(DICT[m], cat, None); rt, it = min_rank(DICT[m], T, None)
    dim = np.linalg.matrix_rank(np.array(DICT[m]).T)
    print(f'm={m}: dim span = {dim} of {m+1};  chi_sym(cat_{m}) = {rc};  chi_sym(T^{m}) = {rt}', flush=True)
    if m == 6 and ic: print('      cat_6 =', ' + '.join('[' + describe(DICT[m][i], m).split('values ')[1] + ']' for i in ic))

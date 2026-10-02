"""Exact rank in the block-symmetric model: least k such that the target is in the span of k strictly H-invariant stabilizer
states, H = S_{a_1} x ... x S_{a_r}.  Everything lives on the weight grid (dimension prod (a_j + 1)).

Pruning (projection lemma inside the model): if psi = sum_{t<=k} c_t s_t and q is an H-invariant signed Pauli with q s_1 = s_1,
then (I - q)/2 kills s_1 and maps every other s_t to an H-invariant stabilizer state or 0, so rank_H((I-q)/2 psi) <= k-1.
H-invariant Paulis are P_1^{(x)a_1} (x) ... (x) P_r^{(x)a_r}, P_j in {I,X,Y,Z}; they act on grid functions by
Z: F(w) -> (-1)^w F(w),  X: F(w) -> F(a-w),  Y: F(w) -> i^a (-1)^(a-w) F(a-w).
So only dictionary elements all of whose invariant stabiliser elements are cheap can occur; then k-2 elements are fixed
(combinations) and the last two are found as collinear residuals.  All hits verified by least squares.

usage (from stabrank/): uv run python ../attacks/round15-symmetric/youngsearch.py TARGET K a_1 a_2 ...     TARGET = cat | T
"""
import sys, os, time, itertools, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import youngdict
t0 = time.time(); w8 = np.exp(1j * np.pi / 4)
TARGET, K = sys.argv[1], int(sys.argv[2]); blocks = [int(a) for a in sys.argv[3:]]
MAXCOMB = float(os.environ.get('MAXCOMB', 3e7))
r = len(blocks); shape = tuple(a + 1 for a in blocks); d = int(np.prod(shape)); m = sum(blocks)
f = os.path.join(HERE, 'dict_' + '_'.join(map(str, blocks)) + '.npy')
D = np.load(f) if os.path.exists(f) else youngdict.build(blocks)
V = D.reshape(len(D), d).astype(complex); N = len(V)
Wsum = np.indices(shape).sum(axis=0)
target = (np.where(Wsum % 2 == 0, 1j ** (Wsum // 2), 0) if TARGET == 'cat' else w8 ** Wsum).ravel().astype(complex)


def ray_key(v):
    nz = np.flatnonzero(np.abs(v) > 1e-9)
    if len(nz) == 0: return b'0'
    v = v / v[nz[0]]; return (np.round(v, 6) + (0.0 + 0.0j)).tobytes()


DKEY = {ray_key(v): i for i, v in enumerate(V)}

# ---- H-invariant signed Paulis as d x d matrices on grid functions
def block_mats(a):
    w = np.arange(a + 1); I = np.eye(a + 1, dtype=complex); Z = np.diag((-1.0 + 0j) ** w)
    X = np.zeros((a + 1, a + 1), complex); X[a - w, w] = 1
    Y = np.zeros((a + 1, a + 1), complex); Y[a - w, w] = (1j ** a) * (-1.0) ** w          # Y^{(x)a}|x> = i^a (-1)^|x| |xbar>
    return {'I': I, 'X': X, 'Y': Y, 'Z': Z}
BM = [block_mats(a) for a in blocks]; QS = []
for letters in itertools.product('IXYZ', repeat=r):
    if all(l == 'I' for l in letters): continue
    Mx = np.ones((1, 1), complex)
    for j, l in enumerate(letters): Mx = np.kron(Mx, BM[j][l])
    for sg in (1, -1): QS.append((('+' if sg > 0 else '-') + ''.join(letters), sg * Mx))
PROJ = [(nm, (np.eye(d) - Q) / 2) for nm, Q in QS]                                         # kills the states fixed by q
STABS = [[qi for qi, (nm, Q) in enumerate(QS) if np.linalg.norm(Q @ v - v) < 1e-9] for v in V]
STABMAT = np.zeros((N, len(QS)), dtype=bool)
for i, st in enumerate(STABS): STABMAT[i, st] = True
print(f'H = {"x".join("S%d" % a for a in blocks)}, target {TARGET}_{m}, k = {K}: dictionary {N}, grid dim {d}, {len(QS)} invariant signed Paulis; '
      f'dictionary elements without invariant stabiliser: {sum(1 for s in STABS if not s)}   ({time.time()-t0:.0f}s)', flush=True)

MEMO = {}; STATS = {'calls': 0}


def residual_basis(vecs):
    """orthonormal basis (rows) of span(vecs)."""
    if not len(vecs): return np.zeros((0, d), complex)
    q, rr = np.linalg.qr(np.array(vecs).T); keep = np.abs(np.diag(rr)) > 1e-10
    return q[:, keep].T


def verify(psi, idx):
    A = V[list(idx)].T; c = np.linalg.lstsq(A, psi, rcond=None)[0]
    return np.linalg.norm(A @ c - psi) < 1e-9 * max(1, np.linalg.norm(psi))


def collide(psi, fixed, pool):
    """is psi in span(V[fixed] + at most two of V[pool])?  returns the index tuple or None."""
    B = residual_basis([psi] + [V[i] for i in fixed])
    R = V[pool] - (V[pool] @ B.conj().T) @ B; nr = np.linalg.norm(R, axis=1)
    for z in np.flatnonzero(nr < 1e-8):
        if verify(psi, list(fixed) + [pool[z]]): return tuple(fixed) + (pool[z],)
    g = np.flatnonzero(nr >= 1e-8)
    if len(g) < 2: return None
    Rn = R[g] / nr[g][:, None]; k1 = np.abs(Rn @ RV); o = np.argsort(k1)
    for e in np.flatnonzero(np.diff(k1[o]) < 1e-8):
        ff = e + 1
        while ff < len(o) and k1[o[ff]] - k1[o[e]] < 1e-8:
            a, b = o[e], o[ff]
            if abs(abs(Rn[a] @ Rn[b].conj()) - 1) < 1e-8:
                idx = list(fixed) + [pool[g[a]], pool[g[b]]]
                if verify(psi, idx): return tuple(idx)
            ff += 1
    return None


RV = np.random.default_rng(3).normal(size=d) + 1j * np.random.default_rng(4).normal(size=d)


def rank_le(psi, k, top=False):
    """True / False / None (undecided: search space above MAXCOMB).  Solutions stored in MEMO."""
    if np.linalg.norm(psi) < 1e-10: return True
    if k <= 0: return False
    key = (ray_key(psi), k)
    if key in MEMO: return MEMO[key][0]
    STATS['calls'] += 1
    if STATS['calls'] % 100000 == 0: print(f'    ... {STATS["calls"]} subproblems ({time.time()-t0:.0f}s)', flush=True)
    if k == 1:
        res = ray_key(psi) in DKEY; MEMO[key] = (res, (DKEY.get(ray_key(psi)),)); return res
    lower = rank_le(psi, k - 1)
    if lower: MEMO[key] = (True, MEMO[(ray_key(psi), k - 1)][1]); return True
    if k == 2:
        sol = collide(psi, (), np.arange(N)); MEMO[key] = (sol is not None, sol); return sol is not None
    cheap = np.array([rank_le(P @ psi, k - 1) is not False for nm, P in PROJ])            # undecided counts as cheap (sound)
    pool = np.flatnonzero(~(STABMAT[:, ~cheap].any(axis=1)))                           # all invariant stabiliser elements cheap
    if top:
        print(f'  cheap invariant Paulis: {[QS[qi][0] for qi in np.flatnonzero(cheap)]}', flush=True)
        print(f'  vocabulary after the cheap filter: {len(pool)} of {N}   ({time.time()-t0:.0f}s)', flush=True)
    if len(pool) == 0: MEMO[key] = (False, None); return False
    if len(pool) <= 4 * d:
        A = V[pool].T
        if np.linalg.norm(A @ np.linalg.lstsq(A, psi, rcond=None)[0] - psi) > 1e-9 * np.linalg.norm(psi): MEMO[key] = (False, None); return False
    from math import comb
    ncomb = comb(len(pool), k - 2)
    if top: print(f'  combinations to fix: C({len(pool)},{k-2}) = {ncomb:.3g}', flush=True)
    if ncomb > MAXCOMB: MEMO[key] = (None, None); return None
    for cnt, fixed in enumerate(itertools.combinations(pool.tolist(), k - 2)):
        rest = pool[pool > fixed[-1]]
        if len(rest) == 0: continue
        sol = collide(psi, fixed, rest)
        if sol is not None: MEMO[key] = (True, sol); return True
        if top and cnt % 200000 == 0 and cnt: print(f'    {cnt:.3g} / {ncomb:.3g}   ({time.time()-t0:.0f}s)', flush=True)
    MEMO[key] = (False, None); return False


res = rank_le(target, K, top=True)
print(f'RESULT: rank_H({TARGET}_{m}) <= {K} with H = {"x".join("S%d" % a for a in blocks)}: {res}   [{STATS["calls"]} subproblems, {time.time()-t0:.0f}s]')
if res:
    sol = MEMO[(ray_key(target), K)][1]
    while sol is None or any(s is None for s in sol): break
    print('  solution (dictionary indices):', sol)
    for i in sol: print('   ', np.array2string(D[i].reshape(shape), precision=0, suppress_small=True).replace('\n', ' '))

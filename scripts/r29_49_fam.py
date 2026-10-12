"""r29_49_fam.py -- referee route 49: S1045 checks.  (i) classes of b in {0,1}^16 under G;
(ii) chi(t_b) = 3 classes (a 3-term decomposition of a lifts to b), all classes;
(iii) for sampled classes: all 4-term decompositions of t_b = [a | b] (A1, A2, A3 with own
code), all rank-attaining spans, Sigma(V), Smith exponents over R (own DVR code),
e_min(V, t_b) = sum exps(L_S) - sum exps(L_S + R t_b).
Usage: python3 -u r29_49_fam.py PREP.npz BASE.pkl NPROC NSAMPLE SEED [MASK ...]"""
import sys
import time
import pickle
from multiprocessing import Pool
import numpy as np
from r29_49_lib import Q1, J1, modvals, vpi, gsub, gmul, ginv, ZERO, CODEG, ray_index
from r29_49_lift import lift, attach
from r29_49_base2 import case_a1, case_a2, orbit_set
from r29_49_chain import span_key

D = {}


def b_classes(G):
    seen = np.zeros(1 << 16, bool)
    reps = []
    pw = 1 << np.arange(16)
    for m in range(1 << 16):
        if seen[m]:
            continue
        reps.append(m)
        bits = (m >> np.arange(16)) & 1
        for g in G:
            seen[int((bits * pw[g]).sum())] = True
    return reps


def bvec(m):
    return np.array([(m >> x) & 1 for x in range(16)], np.int64)


def smith_exps(rows):
    """Smith exponents over R = Z[i]_(1+i) of the R-module spanned by rows (lists of
    Gaussian rationals), by DVR elimination with minimal-valuation pivots."""
    M = [list(r) for r in rows]
    cols = list(range(len(M[0]))) if M else []
    out = []
    while M:
        best = None
        for i, r in enumerate(M):
            for j in cols:
                if r[j] != ZERO:
                    v = vpi(r[j])
                    if best is None or v < best[0]:
                        best = (v, i, j)
        if best is None:
            break
        v, i, j = best
        out.append(v)
        piv = M.pop(i)
        iv = ginv(piv[j])
        for r in M:
            if r[j] != ZERO:
                f = gmul(r[j], iv)
                for k in cols:
                    if piv[k] != ZERO:
                        r[k] = gsub(r[k], gmul(f, piv[k]))
        cols.remove(j)
    return sorted(out)


def rref(V):
    M, piv = V.copy() % Q1, []
    r = 0
    for c in range(M.shape[1]):
        k = next((i for i in range(r, len(M)) if M[i, c]), None)
        if k is None:
            continue
        M[[r, k]] = M[[k, r]]
        M[r] = M[r] * pow(int(M[r, c]), -1, Q1) % Q1
        for i in range(len(M)):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % Q1
        piv.append(c)
        r += 1
    return M[:r], piv


def inside(B, piv, X):
    for i, c in enumerate(piv):
        X = (X - X[:, c:c + 1] * B[i][None, :]) % Q1
    return ~X.any(axis=1)


def sigma(pieces):
    """all 5-qubit stabilizer rays in span(pieces) (mod Q1 tests, exact by S1044)."""
    rays, RV = D['rays'], D['RV']
    B, piv = rref(modvals(pieces, Q1, J1))
    B0, p0 = rref(modvals(pieces[:, :16], Q1, J1))
    out = []
    for u in np.nonzero(inside(B0, p0, RV))[0]:
        cand = np.array([np.concatenate([rays[u], v]) for v in D['orb'][u]])
        out += list(cand[inside(B, piv, modvals(cand, Q1, J1))])
    cand = np.concatenate([np.full((len(rays), 16), -1, np.int8), rays], axis=1)
    out += list(cand[inside(B, piv, modvals(cand, Q1, J1))])
    return out


def gv(codes):
    return [ZERO if c < 0 else CODEG[c] for c in codes]


def per_b(m):
    t0 = time.time()
    b = bvec(m)
    B = (b, np.zeros(16, np.int64))
    rays = D['rays']
    decs = []
    for q, c in D['W'].items():
        decs += case_a1(q, c, rays, D['idx'], b.astype(complex))
        assert not case_a2(q, c, rays, b.astype(complex)), 'A2 nonempty: handle'
    for q, c in D['U'].items():
        sols, _ = lift(c, rays[list(q)], B)
        decs += [attach(c, rays[list(q)], vs, 0) for vs in sols]
    t = [ZERO if x == 0 else CODEG[0] for x in np.concatenate([D['a'], b])]
    spans = {}
    for c, p in decs:
        k = span_key(p)
        if k not in spans:
            S = sigma(p)
            e1 = smith_exps([gv(s) for s in S])
            e2 = smith_exps([gv(s) for s in S] + [t])
            spans[k] = (len(S), max(e1), sum(e1) - sum(e2))
    sp = list(spans.values())
    res = (m, len(decs), len(sp), min(s[2] for s in sp) if sp else None,
           max(s[2] for s in sp) if sp else None, max(s[1] for s in sp) if sp else None)
    print('b=%d: decompositions %d spans %d e_min(t) %s max_V e_min(V,t) %s max a_max %s (%.0f s)'
          % (res + (time.time() - t0,)), flush=True)
    return res


def init(dd):
    D.update(dd)


def main():
    prep = np.load(sys.argv[1])
    base = pickle.load(open(sys.argv[2], 'rb'))
    nproc, nsample, seed = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    extra = [int(x) for x in sys.argv[6:]]
    rays = prep['rays']
    dd = {'rays': rays, 'a': prep['a'], 'idx': ray_index(rays), 'RV': modvals(rays, Q1, J1),
          'W': base['W'][1], 'U': base['U'][1]}
    reps = b_classes(prep['G'])
    print('classes of b under G:', len(reps), flush=True)
    chi3 = []
    for m in reps:
        B = (bvec(m), np.zeros(16, np.int64))
        if any(lift(c, rays[list(q)], B)[0] for q, c in dd['W'].items()):
            chi3.append(m)
    print('classes with chi(t_b) = 3 (an optimal decomposition of a lifts):', len(chi3), flush=True)
    dd['orb'] = [orbit_set(r) for r in rays]
    init(dd)
    rest = [m for m in reps if m not in set(chi3)]
    rng = np.random.default_rng(seed)
    sample = extra + [int(x) for x in rng.choice(rest, nsample, replace=False)]
    with Pool(nproc, initializer=init, initargs=(dd,)) as pool:
        res = pool.map(per_b, sample, chunksize=1)
    print('SUMMARY (b, decompositions, spans, e_min(t), max_V e_min(V,t), max a_max):')
    for r in res:
        print(' ', r)
    print('all chi = 4:', all(r[1] > 0 for r in res), ' e_min(t) values:', sorted({r[3] for r in res}),
          ' max depth over spans:', sorted({r[4] for r in res}), ' max a_max:', max(r[5] for r in res))


if __name__ == '__main__':
    main()

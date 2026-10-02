"""Lift search.  Assume a K-term model decomposition of cat_10 with n_{-q} = K - 6.  Then P_q(decomposition) is an OPTIMAL 6-term
decomposition of P_q cat_10 inside class q (rho_q = 6), each of whose terms is either an original class-q term or P_q s' for a term s'
of one of the four classes != +-q; the remaining K-6 terms are in class -q.  Enumerate: optimal decompositions (from rs, all hits)
x lifts x (K-6 terms of class -q by rank search).
usage: lift.py G q K hits.log"""
import sys, os, itertools, time, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from export import load
from ranksearch import rank_le, verify
g, q, K, hl = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
S, meta, orbs, tgt, QS, cls = load(g); d = len(orbs); mq = ('-' if q[0] == '+' else '+') + q[1]
P = (np.eye(d) + QS[q]) / 2; psiq = P @ tgt; t0 = time.time()
def key(v):
    nz = np.flatnonzero(np.abs(v) > 1e-9); return (np.round(v / v[nz[0]], 6) + (0.0 + 0.0j)).tobytes(), v[nz[0]]
DK = {key(v)[0]: i for i, v in enumerate(S)}
pre = {int(i): [] for i in cls[q]}
for nm, ii in cls.items():
    if nm[1] == q[1]: continue
    for j in ii:
        v = S[j] @ P.T; kk, mu = key(v); i = DK[kk]; sc = key(S[i])[1]          # P s_j = (mu/sc) * S[i]
        assert np.allclose(v, mu / sc * S[i]); pre[i].append((int(j), mu / sc))
print(f'{g} q={q} K={K}: preimage counts per class-q state: min {min(len(v) for v in pre.values())} max {max(len(v) for v in pre.values())}', flush=True)
Am = S[cls[mq]]; Vh = np.linalg.svd(Am, full_matrices=False)[2]; sv = np.linalg.svd(Am, compute_uv=False); Bz = Vh[:(sv > 1e-9).sum()]; Am2 = Am @ Bz.conj().T
decs = [[int(cls[q][int(t)]) for t in l.split()[1:]] for l in open(hl) if l.startswith('CAND')]
print(f' optimal decompositions of P_q cat: {len(decs)}', flush=True); nl = 0; sols = []
for di, dec in enumerate(decs):
    ok, c = verify(psiq, S, dec); assert ok and np.abs(c).min() > 1e-9
    opts = [[(i, ci)] + [(j, ci / mu) for j, mu in pre[i]] for i, ci in zip(dec, c)]
    print(f'  dec {di} {dec}: lifts {np.prod([len(o) for o in opts]):.3g}', flush=True)
    for ch in itertools.product(*opts):
        nl += 1
        idx = [j for j, _ in ch]
        if len(set(idx)) < 6: continue
        R = tgt - sum(cj * S[j] for j, cj in ch); assert np.linalg.norm(P @ R) < 1e-9
        R2 = Bz.conj() @ R; assert np.linalg.norm(Bz.T @ R2 - R) < 1e-9
        sol = rank_le(R2, Am2, 0, None) if np.linalg.norm(R2) < 1e-9 else None
        for k in range(1, K - 6 + 1):
            if sol is not None: break
            sol = rank_le(R2, Am2, k)
        if sol is not None:
            full = idx + [int(cls[mq][s]) for s in sol]; okf, cf = verify(tgt, S, full)
            print(f'   HIT: {full} verified {okf} coeffs {np.round(cf, 6).tolist()}', flush=True); sols.append(full)
            if len(sols) >= 5: break
        if nl % 20000 == 0: print(f'    {nl} lifts ({time.time()-t0:.0f}s)', flush=True)
    if len(sols) >= 5: break
print(f'RESULT {g} q={q} K={K}: {len(decs)} optimal decs, {nl} lifts tested, solutions {len(sols)}  ({time.time()-t0:.0f}s)')

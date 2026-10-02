"""Item 1, recursive form: for slices where the kept slice factorises as phi (x) T^{n-2} (the -XX and ZZ pair slices),
take the decompositions of A from decompositions of T^{n-2} instead of sampling A directly.
usage: recursive_stage1.py n name eps r n_dec chains iters pf"""
import sys, time, os, numpy as np
T0=float(os.environ.get('T0',0.1)); T1=float(os.environ.get('T1',1e-3))
from multiprocessing import Pool
from fibre_sa import *
from validate import decompose

def factor(A, m):
    """(q, phi, rest) with A = phi on qubit q tensor rest, or None."""
    for q in range(m):
        M = np.moveaxis(A.reshape([2] * m), q, 0).reshape(2, -1)
        if np.linalg.matrix_rank(M, 1e-9) == 1:
            u, s, vh = np.linalg.svd(M)
            return q, u[:, 0] * s[0], vh[0]
    return None

def work(a):
    from stabrank.stabrank_core import fibre_anneal as cpp_anneal
    n, name, eps, r, ds, chains, iters, pf = a
    psi = t_state(n); A, B, U, beta = slices(psi, name, eps); m = n - 1
    q, phi, rest = factor(A, m)
    assert is_stabilizer(phi)
    dec = decompose(rest, m - 1, r_small(n), ds)
    if dec is None: return None
    ts = []
    for t in dec[0]:
        full = np.tensordot(phi / np.linalg.norm(phi), t.reshape([2] * (m - 1)), axes=0)      # phi on axis 0
        ts.append(np.moveaxis(full, 0, q).reshape(-1))
    M = np.array(ts).T; d = np.linalg.lstsq(M, A, rcond=None)[0]
    assert np.linalg.norm(M @ d - A) < 1e-9
    key = tuple(sorted(tuple(np.round(t / t[np.argmax(np.abs(t) > 1e-9)], 4)) for t in ts))
    k = r - len(ts); hits = []; best = 1.0
    for c in range(chains):
        resid, idx, fe, killed, it = cpp_anneal(B, ts, d.astype(complex), k, m, iterations=iters, fibre_move_prob=pf, seed=ds * 977 + c, initial_temperature=T0, final_temperature=T1)
        best = min(best, resid)
        if resid < 1e-8:
            terms = [unslice(t, f, U, beta) for t, f in zip(ts, fe)] + [unslice(np.zeros_like(u), u, U, beta) for u in killed]
            terms = [t / np.linalg.norm(t) for t in terms]
            if verify(psi, terms)[0]: hits.append((np.array(terms), sum(1 for i in idx if i > 0)))
    return key, hits, best

def r_small(n):
    return {4: 2, 5: 3, 6: 4, 7: 6, 8: 6}[n]          # chi(T^{n-2})

if __name__ == '__main__':
    n = int(sys.argv[1]); name = sys.argv[2]; eps, r, n_dec, chains, iters = map(int, sys.argv[3:8]); pf = float(sys.argv[8])
    t0 = time.time()
    with Pool(10) as pool: res = [x for x in pool.map(work, [(n, name, eps, r, 9000 + i, chains, iters, pf) for i in range(n_dec)]) if x]
    byk = {}
    for key, hits, best in res:
        e = byk.setdefault(key, [[], 1.0]); e[0] += hits; e[1] = min(e[1], best)
    hits = [h for v in byk.values() for h in v[0]]
    print(f"T^{n} {'+' if eps == 1 else '-'}{name} rank {r}, A = phi (x) T^{n-2} with p={r_small(n)}, k={r - r_small(n)}: {len(byk)} distinct decompositions of T^{n-2}, "
          f"{sum(1 for v in byk.values() if v[0])} lift; {len(hits)} verified hits, mixed-term counts {sorted(set(h[1] for h in hits))}; "
          f"best miss {min([v[1] for v in byk.values() if not v[0]] or [0]):.3f}; {time.time() - t0:.0f}s", flush=True)
    if hits: np.save(f"../attacks/round11-fibre-sa/hits_rec_T{n}_{'p' if eps == 1 else 'm'}{name}_r{r}.npy", np.array([h[0] for h in hits]))

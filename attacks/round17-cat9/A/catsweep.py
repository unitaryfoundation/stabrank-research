"""Slice-picture rank search for cat_{n+1} (parity picture g_n) with the C++ fibre annealer.
usage: catsweep.py n r name eps n_seeds max_decs chains iters [mode]
  stage 1: kept slice A is factorised automatically; each factor (a Clifford image of a cat) is decomposed at its known
  rank c = (1,1,2,2,3,3,6,6)[q] by the C++ SA with n_seeds seeds; product decompositions are combined (max_decs, random combos).
  mode=direct: decompose A itself at rank P (env P).
env: NPROC (<=3), T0, T1, PF, TAG"""
import sys, os, time, random, numpy as np
from multiprocessing import Pool
from common import *
T0 = float(os.environ.get('T0', 0.05)); T1 = float(os.environ.get('T1', 0.002)); PF = float(os.environ.get('PF', 0.5))
NPROC = min(3, int(os.environ.get('NPROC', 3))); TAG = os.environ.get('TAG', '')
CR = [1, 1, 2, 2, 3, 3, 6, 6]   # CR[q] = chi(cat_{q+1}), factor on q qubits

def target(n):
    v = g(n); return v / np.linalg.norm(v)

def samp(a):
    vec, q, p, seed = a
    ts = sa_decompose(vec, q, p, seed)
    return None if ts is None else (keyof(ts), ts)

def lift(a):
    from stabrank.stabrank_core import fibre_anneal
    n, name, eps, ts, d, k, iters, seed = a
    psi = target(n); A, B, U, beta = slices(psi, name, eps)
    resid, idx, fe, killed, it = fibre_anneal(B, list(ts), d.astype(complex), k, n - 1, iterations=iters, fibre_move_prob=PF, seed=seed,
                                              initial_temperature=T0, final_temperature=T1)
    hit = None
    if resid < 1e-8:
        terms = [unslice(t, f, U, beta) for t, f in zip(ts, fe)] + [unslice(np.zeros_like(u), u, U, beta) for u in killed]
        terms = [t / np.linalg.norm(t) for t in terms if np.linalg.norm(t) > 1e-12]
        if verify(psi, terms)[0]: hit = np.array(terms)
    return hit, resid, sum(1 for f in fe if np.linalg.norm(f) > 1e-9)

if __name__ == '__main__':
    n, r = int(sys.argv[1]), int(sys.argv[2]); name = sys.argv[3]; eps, ns, maxd, chains, iters = map(int, sys.argv[4:9])
    mode = sys.argv[9] if len(sys.argv) > 9 else 'prod'
    t0 = time.time(); psi = target(n); A, B, U, beta = slices(psi, name, eps); m = n - 1
    tag = f"g_{n} r={r} {'+' if eps == 1 else '-'}{name} {mode} {TAG}"
    with Pool(NPROC) as pool:
        if mode == 'direct':
            P = int(os.environ['P']); facs = [(list(range(m)), A)]; ranks = [P]
        else:
            facs = factorize(A, m); ranks = [CR[len(qs)] for qs, _ in facs]
        p = int(np.prod(ranks)); k = r - p
        print(f"[{tag}] |A|={np.linalg.norm(A):.4f} factors {[qs for qs, _ in facs]} ranks {ranks} p={p} k={k}", flush=True)
        pools = []
        for (qs, vec), rk in zip(facs, ranks):
            ds = {}
            for s in pool.imap_unordered(samp, [(vec, len(qs), rk, 500 + i) for i in range(ns if rk > 1 else 1)]):
                if s: ds.setdefault(s[0], s[1])
            pools.append(list(ds.values())); print(f"[{tag}]  factor {qs}: {len(ds)} distinct rank-{rk} decompositions ({time.time()-t0:.0f}s)", flush=True)
        if any(len(x) == 0 for x in pools): print('stage 1 failed'); sys.exit()
        rnd = random.Random(1); combos = set()
        total = int(np.prod([len(x) for x in pools]))
        while len(combos) < min(maxd, total): combos.add(tuple(rnd.randrange(len(x)) for x in pools))
        decs = []
        for cb in sorted(combos):
            import itertools as itl
            ts = [assemble(facs, ch, m) for ch in itl.product(*[pools[i][c] for i, c in enumerate(cb)])]
            ts = [t / np.linalg.norm(t) for t in ts]
            M = np.array(ts).T; d = np.linalg.lstsq(M, A, rcond=None)[0]
            assert np.linalg.norm(M @ d - A) < 1e-9 and all(is_stabilizer(t) for t in ts)
            decs.append((np.array(ts), d))
        print(f"[{tag}] {len(decs)} decompositions of A, lifting with {chains} chains x {iters} moves", flush=True)
        jobs = [(n, name, eps, ts, d, k, iters, 100 * j + c) for j, (ts, d) in enumerate(decs) for c in range(chains)]
        hits = []; res = []; lifted = set()
        for i, (h, x, nm) in enumerate(pool.imap(lift, jobs)):
            res.append(x)
            if h is not None: hits.append(h); lifted.add(i // chains)
            if (i + 1) % max(1, len(jobs) // 10) == 0:
                print(f"[{tag}]  {i+1}/{len(jobs)} chains, hits {len(hits)}, min resid {min(res):.4f} ({time.time()-t0:.0f}s)", flush=True)
    miss = sorted(x for x in res if x > 1e-8)
    print(f"[{tag}] RESULT {len(lifted)}/{len(decs)} decs lift, {len(hits)} verified hits in {len(res)} chains; floor {np.round(miss[:5], 4)}; {time.time()-t0:.0f}s", flush=True)
    if hits: np.save(os.path.join(HERE, f"HITS_g{n}_r{r}_{'p' if eps == 1 else 'm'}{name}_{mode}{TAG}.npy"), np.array(hits, dtype=object) if len({h.shape for h in hits}) > 1 else np.array(hits))

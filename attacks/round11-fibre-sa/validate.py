"""Validate the fibre annealer on T^n: usage  validate.py n r [n_decomps] [n_seeds] [iters]

For every signed-Pauli class (Q, eps) of T^n: find the smallest p <= r-1 for which the
plain SA decomposes the kept slice A into p stabilizer states, then fibre-anneal with
k = r - p residual states over several decompositions of A and several seeds.
"""
import sys, time, json
import numpy as np
from multiprocessing import Pool
from fibre_sa import *
from stabrank.stabrank_core import run_sa_pauli_expansion


def decompose(A, m, p, seed):
    """One exact decomposition of A into p independent stabilizer states, or None."""
    An = A / np.linalg.norm(A)
    if p == 1:
        return ([An], np.array([np.linalg.norm(A)], dtype=complex)) if is_stabilizer(An) else None
    _, basis, _, err, _, _ = run_sa_pauli_expansion(
        target=An, n_orig=m, p_prime=2, k_subset_size=p, initial_basis=[],
        initial_temperature=0.3, cooling_rate=0.99, num_iterations_at_temp=600, min_temperature=1e-4,
        random_replace_prob=0.03, two_func_perturb_prob=0.15, clifford_ratio=0.4,
        early_exit_threshold=1e-10, seed=seed, num_chains=1)
    if err > 1e-8:
        return None
    ts = [np.array(b) / np.linalg.norm(b) for b in basis]
    M = np.array(ts).T
    d = np.linalg.lstsq(M, A, rcond=None)[0]
    if np.linalg.norm(M @ d - A) > 1e-9 or np.min(np.abs(d)) < 1e-7 or np.linalg.matrix_rank(M, 1e-7) < p:
        return None
    if not all(is_stabilizer(t) for t in ts):
        return None
    return ts, d


def run_class(args):
    n, r, name, eps, n_dec, n_seeds, iters = args
    import contextlib, os
    psi = t_state(n)
    A, B, U, beta = slices(psi, name, eps)
    m = n - 1
    tools = Tools(m)
    t0 = time.time()
    out = dict(cls=f"{'+' if eps == 1 else '-'}{name}", p=None, runs=0, hits=0, best=None, types=[], its=[])
    with open(os.devnull, 'w') as dn, contextlib.redirect_stderr(dn):
        decs, p = [], None
        for p_try in range(1, r):
            for s in range(3):
                dec = decompose(A, m, p_try, 7000 + 31 * s)
                if dec:
                    break
            if dec:
                p = p_try
                break
        if p is None:
            out['time'] = time.time() - t0
            return out
        out['p'] = p
        seen = set()
        for s in range(6 * n_dec):
            dec = decompose(A, m, p, 100 + s)
            if dec is None:
                continue
            key = tuple(sorted(tuple(np.round(t / t[np.argmax(np.abs(t) > 1e-9)], 4)) for t in dec[0]))
            if key in seen:
                continue
            seen.add(key)
            decs.append(dec)
            if len(decs) >= n_dec:
                break
    out['n_dec'] = len(decs)
    k = r - p
    best = np.inf
    for di, (ts, d) in enumerate(decs):
        fibres = [tools.fibre(t) for t in ts]
        for s in range(n_seeds):
            rng = np.random.default_rng(1000 * di + s)
            res = fibre_anneal(B, ts, d, k, tools, rng, iters=iters, fibres=fibres)
            out['runs'] += 1
            best = min(best, res['cost'])
            if res['cost'] < 1e-16:
                terms = assemble(ts, d, res, U, beta)
                ok, err, c = verify(psi, terms)
                if ok:
                    out['hits'] += 1
                    out['its'].append(res['its'])
                    out['types'].append(int(np.sum(res['idx'] > 0)))     # number of mixed terms
    out['best'] = float(np.sqrt(best))
    out['time'] = time.time() - t0
    return out


if __name__ == '__main__':
    n, r = int(sys.argv[1]), int(sys.argv[2])
    n_dec = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    n_seeds = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    iters = int(sys.argv[5]) if len(sys.argv) > 5 else 40000
    jobs = [(n, r, name, eps, n_dec, n_seeds, iters) for name, eps in t_classes(n)]
    print(f"T^{n}, target rank {r}: {len(jobs)} classes, {n_dec} decompositions of A x {n_seeds} seeds, {iters} iterations", flush=True)
    print(f"{'class':>9} {'p':>2} {'k':>2} {'decs':>4} {'hits/runs':>10} {'mixed terms in hits':>22} {'median its':>10} {'best resid':>10} {'sec':>6}", flush=True)
    t0 = time.time()
    results = []
    with Pool(10) as pool:
        for o in pool.imap_unordered(run_class, jobs):
            results.append(o)
            if o['p'] is None:
                print(f"{o['cls']:>9}  chi(A) > {r - 1}: not cheap for rank {r}  ({o['time']:.0f}s)", flush=True)
                continue
            mixed = ','.join(f"{v}x{o['types'].count(v)}" for v in sorted(set(o['types']))) or '-'
            med = int(np.median(o['its'])) if o['its'] else 0
            print(f"{o['cls']:>9} {o['p']:>2} {r - o['p']:>2} {o['n_dec']:>4} {o['hits']:>4}/{o['runs']:<5} {mixed:>22} {med:>10} {o['best']:>10.2e} {o['time']:>6.0f}", flush=True)
    print(f"total {time.time() - t0:.0f}s; classes with hits: {sum(1 for o in results if o['hits'])}", flush=True)
    json.dump(results, open(f"validate_T{n}_r{r}.json", 'w'))

"""Rank-r search for a k=2 code state (in particular the products cat_a x cat_b, c = 0) with the C++ fibre annealer.
usage: prod_search.py a b c r mode [args]
  mode = plain  chains iters                 : no slicing, r free stabilizer states (heat-bath engine, p = 0)
         slice  name eps p n_samples max_decs chains iters : slice (Q, eps), decompose the kept slice into p states
                                               with the C++ SA, lift with k = r - p killed states"""
import sys, os, time, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'round11-fibre-sa'))
from codestates import code_state
from fibre_sa import slices, unslice, verify, is_stabilizer
T0 = float(os.environ.get('T0', 0.05)); T1 = float(os.environ.get('T1', 0.002)); PF = float(os.environ.get('PF', 0.5))
HERE = os.path.dirname(os.path.abspath(__file__))
def plain(args):
    from stabrank.stabrank_core import fibre_anneal
    abc, r, iters, seed = args; psi = code_state(*abc); n = sum(abc) - 2
    resid, _, _, us, it = fibre_anneal(psi, [], np.zeros(0, complex), r, n, iterations=iters, fibre_move_prob=0.0, seed=seed, initial_temperature=T0, final_temperature=T1)
    ok = resid < 1e-8 and verify(psi, [np.array(u) for u in us])[0]
    return (np.array(us) if ok else None), resid
def sample(args):
    from stabrank.stabrank_core import run_sa_pauli_expansion
    abc, name, eps, p, seed = args; psi = code_state(*abc); n = sum(abc) - 2
    A, B, U, beta = slices(psi, name, eps); An = A / np.linalg.norm(A)
    if p == 1: ts = [An] if is_stabilizer(An) else None
    else:
        _, basis, _, err, _, _ = run_sa_pauli_expansion(target=An, n_orig=n - 1, p_prime=2, k_subset_size=p, initial_basis=[], initial_temperature=0.3,
            cooling_rate=0.99, num_iterations_at_temp=600, min_temperature=1e-4, random_replace_prob=0.03, two_func_perturb_prob=0.15,
            clifford_ratio=0.4, early_exit_threshold=1e-10, seed=seed, num_chains=1)
        ts = [np.array(t) / np.linalg.norm(t) for t in basis] if err < 1e-8 else None
    if ts is None: return None
    M = np.array(ts).T; d = np.linalg.lstsq(M, A, rcond=None)[0]
    if np.linalg.norm(M @ d - A) > 1e-9 or np.min(np.abs(d)) < 1e-7 or np.linalg.matrix_rank(M, 1e-7) < p: return None
    key = tuple(sorted(tuple(np.round(t / t[np.argmax(np.abs(t) > 1e-9)], 4)) for t in ts))
    return key, np.array(ts), d
def lift(args):
    from stabrank.stabrank_core import fibre_anneal
    abc, name, eps, ts, d, k, iters, seed = args; psi = code_state(*abc); n = sum(abc) - 2
    A, B, U, beta = slices(psi, name, eps)
    resid, idx, fe, killed, it = fibre_anneal(B, list(ts), d.astype(complex), k, n - 1, iterations=iters, fibre_move_prob=PF, seed=seed, initial_temperature=T0, final_temperature=T1)
    if resid < 1e-8:
        terms = [unslice(t, f, U, beta) for t, f in zip(ts, fe)] + [unslice(np.zeros_like(u), u, U, beta) for u in killed]
        terms = [t / np.linalg.norm(t) for t in terms]
        if verify(psi, terms)[0]: return np.array(terms), resid
    return None, resid
if __name__ == '__main__':
    abc = tuple(map(int, sys.argv[1:4])); r = int(sys.argv[4]); mode = sys.argv[5]; t0 = time.time(); tag = f"{abc} rank {r} {mode}"
    with Pool(10) as pool:
        if mode == 'plain':
            chains, iters = map(int, sys.argv[6:8]); res = pool.map(plain, [(abc, r, iters, s) for s in range(chains)])
        else:
            name = sys.argv[6]; eps, p, ns, maxd, chains, iters = map(int, sys.argv[7:13]); tag += f" {'+' if eps == 1 else '-'}{name} p={p} k={r-p}"
            decs = {}
            for s in pool.imap_unordered(sample, [(abc, name, eps, p, 900 + i) for i in range(ns)]):
                if s: decs.setdefault(s[0], (s[1], s[2]))
            decs = list(decs.values())[:maxd]; print(f"[{tag}] stage 1: {len(decs)} distinct decompositions of the kept slice ({time.time()-t0:.0f}s)", flush=True)
            res = pool.map(lift, [(abc, name, eps, ts, d, r - p, iters, 100 * j + c_) for j, (ts, d) in enumerate(decs) for c_ in range(chains)])
    hits = [h for h, _ in res if h is not None]; miss = sorted(x for h, x in res if h is None)
    print(f"[{tag}] {len(hits)} verified hits in {len(res)} chains; lowest residuals {np.round(miss[:6], 4)}; {time.time()-t0:.0f}s", flush=True)
    if hits: np.save(os.path.join(HERE, f"HITS_{abc[0]}{abc[1]}{abc[2]}_r{r}_{mode}.npy"), np.array(hits))

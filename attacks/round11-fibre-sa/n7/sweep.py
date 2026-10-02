"""Slice-picture rank search for T^n with the C++ fibre annealer, many cores.

usage: sweep.py n mode name eps p k n_samples max_decs chains iters
  mode = direct : decompose the kept slice A itself into p stabilizer states (C++ SA)
         pair   : A = phi (x) rest; decompose rest (= c T^{n-2}) into p states
         w1     : A = c T^{n-1}; decompose T^{n-1} into p states
  T^q is decomposed by the C++ SA for q <= 5, through its cat slice with frozen fibres for q = 6 (p = 6),
  and taken from a hits file (env POOL=file.npy, p = its rank) otherwise.
env: NPROC (default all cores), T0, T1, PF, TAG.
Prints lift statistics per family (= sorted |d_i|^2 pattern of the decomposition of A) and saves verified hits.
"""
import sys, os, time, collections, numpy as np
from multiprocessing import Pool
from fibre_sa import *
from validate import decompose
from recursive_stage1 import factor

T0 = float(os.environ.get('T0', 0.05)); T1 = float(os.environ.get('T1', 0.002)); PF = float(os.environ.get('PF', 0.5))
NPROC = int(os.environ.get('NPROC', os.cpu_count())); POOLF = os.environ.get('POOL'); TAG = os.environ.get('TAG', '')
OUT = os.path.dirname(os.path.abspath(__file__))
FAMILY = os.environ.get('FAMILY')          # comma-separated normalised sorted |d|^2 pattern; keep only matching decompositions
FAMILY = None if not FAMILY else np.array([float(x) for x in FAMILY.split(',')])


def keyof(ts):
    return tuple(sorted(tuple(np.round(t / t[np.argmax(np.abs(t) > 1e-9)], 4)) for t in ts))


def decompose_T(target, q, p, seed):
    """Stabilizer states spanning `target` (a multiple of T^q up to qubit order), or None."""
    from stabrank.stabrank_core import fibre_anneal as cpp_anneal
    if POOLF:
        pool = np.load(POOLF)
        return list(pool[seed % len(pool)])
    if q <= 5 or p != 6:
        dec = decompose(target, q, p, seed)
        return None if dec is None else dec[0]
    t = target / np.linalg.norm(target)
    A6, B6, U6, b6 = slices(t, 'Z' * q, 1)
    dec = decompose(A6, q - 1, 3, seed)
    if dec is None:
        return None
    resid, idx, fe, killed, it = cpp_anneal(B6, list(dec[0]), dec[1].astype(complex), 3, q - 1, iterations=20000, fibre_move_prob=0.0, seed=seed)
    if resid > 1e-8:
        return None
    ts = [unslice(a, f, U6, b6) for a, f in zip(dec[0], fe)] + [unslice(np.zeros_like(u), u, U6, b6) for u in killed]
    return [x / np.linalg.norm(x) for x in ts]


def sample(a):
    n, mode, name, eps, p, seed = a
    m = n - 1
    psi = t_state(n); A, B, U, beta = slices(psi, name, eps)
    if mode == 'direct':
        dec = decompose(A, m, p, seed)
        if dec is None: return None
        ts = dec[0]
    elif mode == 'pair':
        q, phi, rest = factor(A, m)
        small = decompose_T(rest, m - 1, p, seed)
        if small is None: return None
        ts = [np.moveaxis(np.tensordot(phi / np.linalg.norm(phi), t.reshape([2] * (m - 1)), axes=0), 0, q).reshape(-1) for t in small]
    else:
        ts = decompose_T(A, m, p, seed)
        if ts is None: return None
    M = np.array(ts).T; d = np.linalg.lstsq(M, A, rcond=None)[0]
    if np.linalg.norm(M @ d - A) > 1e-9 or np.min(np.abs(d)) < 1e-7 or np.linalg.matrix_rank(M, 1e-7) < len(ts): return None
    if FAMILY is not None:
        pat = np.sort(np.abs(d) ** 2 / np.sum(np.abs(d) ** 2))
        if len(pat) != len(FAMILY) or np.max(np.abs(pat - FAMILY)) > 2e-3: return None
    return keyof(ts), np.array(ts), d


def lift(a):
    from stabrank.stabrank_core import fibre_anneal as cpp_anneal
    n, name, eps, ts, d, k, iters, seed = a
    psi = t_state(n); A, B, U, beta = slices(psi, name, eps)
    resid, idx, fe, killed, it = cpp_anneal(B, list(ts), d.astype(complex), k, n - 1, iterations=iters, fibre_move_prob=PF, seed=seed,
                                            initial_temperature=T0, final_temperature=T1)
    hit = None
    if resid < 1e-8:
        terms = [unslice(t, f, U, beta) for t, f in zip(ts, fe)] + [unslice(np.zeros_like(u), u, U, beta) for u in killed]
        terms = [t / np.linalg.norm(t) for t in terms]
        if verify(psi, terms)[0]: hit = np.array(terms)
    return hit, resid


if __name__ == '__main__':
    n = int(sys.argv[1]); mode, name = sys.argv[2:4]; eps, p, k, ns, maxd, chains, iters = map(int, sys.argv[4:11]); t0 = time.time()
    tag = f"T^{n} {mode} {'+' if eps == 1 else '-'}{name} p={p} k={k} rank {p + k}"
    with Pool(NPROC) as pool:
        decs = {}
        for s in pool.imap_unordered(sample, [(n, mode, name, eps, p, 71000 + i) for i in range(ns)], chunksize=4):
            if s: decs.setdefault(s[0], (s[1], s[2]))
        decs = list(decs.values())[:maxd]
        fam = [tuple(np.round(np.sort(np.abs(d) ** 2 / np.sum(np.abs(d) ** 2)), 3)) for ts, d in decs]
        print(f"[{tag}] stage 1: {len(decs)} distinct decompositions in {len(set(fam))} families; {chains} chains x {iters} moves on {NPROC} procs ({time.time() - t0:.0f}s)", flush=True)
        jobs = [(n, name, eps, ts, d, k, iters, 1000 * j + c) for j, (ts, d) in enumerate(decs) for c in range(chains)]
        res = pool.map(lift, jobs, chunksize=1)
    hits = []; lifted = collections.Counter(); tot = collections.Counter(fam); best = collections.defaultdict(lambda: 1.0)
    for j in range(len(decs)):
        rj = res[j * chains:(j + 1) * chains]
        hs = [h for h, r in rj if h is not None]; hits += hs
        if hs: lifted[fam[j]] += 1
        best[fam[j]] = min([best[fam[j]]] + [r for h, r in rj if h is None])
    print(f"[{tag}] {sum(lifted.values())}/{len(decs)} decompositions lift, {len(hits)} verified hits; lowest miss {min([r for h, r in res if h is None] or [0]):.4f}; {time.time() - t0:.0f}s", flush=True)
    for f, c in sorted(tot.items(), key=lambda x: (-lifted[x[0]], -x[1]))[:12]:
        print(f"    family {f}: {lifted[f]}/{c} lift, best miss {best[f]:.4f}", flush=True)
    if hits:
        np.save(os.path.join(OUT, f"HITS_T{n}_{mode}_{'p' if eps == 1 else 'm'}{name}_p{p}k{k}{TAG}.npy"), np.array(hits))

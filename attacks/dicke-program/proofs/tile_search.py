"""Annealed search for hypergraph tiles that would lower a layer constant.

A k-uniform hypergraph H with edge-indicator rank chi(H) gives c*_k <=
chi(H)/|E(H)| (Note 6d). The records are c*_2 <= 3/16 (K_6 plus a pendant
edge, rank 3) and c*_3 <= 1/12 (K_7^(3) plus one edge through an eighth
vertex, rank 3). A rank-r tile beats the record iff r/|E| is smaller, so the
targets are: k = 2, |E| >= 17 at rank 3, >= 22 at rank 4, >= 11 at rank 2;
k = 3, |E| >= 37 at rank 3, >= 49 at rank 4, >= 25 at rank 2.

Groups (argument 1):
  g7      every graph on 7 vertices with 17..21 edges (20 isomorphism
          classes, complements of <= 4 edges), rank 3
  g8      graphs on 8 vertices built on K_6 or K_7 (17..22 edges), ranks 3, 4
  r2      rank-2 probes at 11 edges (K_5 plus one edge)
  h3      3-uniform: K_7^(3) plus 2 or 3 edges through an eighth vertex, rank 3
  h3r4    3-uniform: K_7^(3) plus a rank-3 link at vertex 8 (50, 51 edges), rank 4
  ctrl    positive controls: the 16-edge and 36-edge record tiles at rank 3
  d82     K_8 = D(8,2) at rank 6 (control against the witness) and rank 5
Every run is appended to tile_search_log.jsonl; a hit (residual < 1e-9) is
verified exactly over Q(i) and saved as tile_hit_<name>.json.
"""
import itertools
import json
import os
import sys
import time
from fractions import Fraction

import numpy as np

ROOT = "/Users/vincent.russo/Projects/genesis/stabrank"
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
from stabrank import generate_random_stabilizer_state  # noqa: E402
from stabrank.stabrank_core import run_sa_pauli_expansion  # noqa: E402
from to_witness import term_from_vector, NotStabilizer  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "tile_search_log.jsonl")
RECORD = {2: Fraction(3, 16), 3: Fraction(1, 12), 4: Fraction(9, 256)}


def indicator(n, edges):
    v = np.zeros(1 << n, dtype=complex)
    for e in edges:
        v[sum(1 << (n - 1 - i) for i in e)] = 1.0
    return v / np.sqrt(len(edges))


def anneal(psi, n, rank, seed, chains=4, iters=2000, cooling=0.99):
    np.random.seed(seed)
    basis = [generate_random_stabilizer_state(n, p=2) for _ in range(rank)]
    _, funcs, _, err, _, _ = run_sa_pauli_expansion(
        target=psi, n_orig=n, p_prime=2, k_subset_size=rank, initial_basis=basis,
        initial_temperature=1.0, cooling_rate=cooling, num_iterations_at_temp=iters,
        min_temperature=1 / 4000, atol=1e-7, two_func_perturb_prob=0.3,
        random_replace_prob=0.05, use_real_qubit_moves=False, clifford_ratio=0.5,
        early_exit_threshold=1e-9, seed=seed, num_chains=chains)
    return float(err), [np.asarray(f, dtype=complex) for f in funcs]


def exact_check(vecs, psi_int, n):
    """Exact identity over Q(i): canonicalize each term to Gaussian integers,
    fit, and re-check with Fractions. Returns coefficients or None."""
    T = []
    for t in vecs:
        term_from_vector(t, 2, n)
        j = np.flatnonzero(np.abs(t) > 1e-9)[0]
        tc = t / t[j]
        g = np.rint(tc.real).astype(int) + 1j * np.rint(tc.imag).astype(int)
        if np.max(np.abs(g - tc)) > 1e-7:
            return None
        T.append(g)
    A = np.stack(T, axis=1)
    c, *_ = np.linalg.lstsq(A, psi_int.astype(complex), rcond=None)
    cf = [(Fraction(x.real).limit_denominator(256), Fraction(x.imag).limit_denominator(256))
          for x in c]
    for x in range(1 << n):
        sre = sum(cr * int(A[x, k].real) - ci * int(A[x, k].imag) for k, (cr, ci) in enumerate(cf))
        sim = sum(cr * int(A[x, k].imag) + ci * int(A[x, k].real) for k, (cr, ci) in enumerate(cf))
        if sre != int(psi_int[x].real) or sim != 0:
            return None
    return [(str(a), str(b)) for a, b in cf]


def run_candidate(name, n, k, edges, rank, seeds, iters, chains, deadline):
    psi = indicator(n, edges)
    psi_int = np.zeros(1 << n, dtype=complex)
    for e in edges:
        psi_int[sum(1 << (n - 1 - i) for i in e)] = 1.0
    ratio = Fraction(rank, len(edges))
    beats = ratio < RECORD[k]
    best = None
    for seed in range(1, seeds + 1):
        if time.time() > deadline:
            print("budget exhausted", flush=True)
            return "budget"
        t0 = time.time()
        err, vecs = anneal(psi, n, rank, seed, chains=chains, iters=iters)
        secs = time.time() - t0
        rec = {"group": name.split(":")[0], "name": name, "n": n, "k": k, "edges": len(edges),
               "rank": rank, "seed": seed, "iters": iters, "chains": chains,
               "residual": err, "secs": round(secs, 1), "beats_record": beats}
        if err < 1e-9:
            try:
                cf = exact_check(vecs, psi_int, n)
            except NotStabilizer:
                cf = None
            rec["exact"] = cf is not None
            if cf is not None:
                path = os.path.join(HERE, f"tile_hit_{name.replace(':', '_').replace('/', '_')}.json")
                with open(path, "w") as f:
                    json.dump({"name": name, "n": n, "k": k, "edges": [list(e) for e in edges],
                               "rank": rank, "coeffs": cf,
                               "terms": [term_from_vector(v, 2, n) for v in vecs]}, f, indent=1)
                rec["hit_file"] = os.path.basename(path)
        with open(LOG, "a") as f:
            f.write(json.dumps(rec) + "\n")
        flag = " HIT" if err < 1e-9 else ""
        print(f"{name}: n={n} k={k} |E|={len(edges)} rank {rank} seed {seed}: "
              f"residual {err:.4e} in {secs:.0f}s{flag}"
              + (" (would beat record)" if beats else ""), flush=True)
        best = err if best is None else min(best, err)
        if err < 1e-9:
            break
    return best


# ---------------------------------------------------------------- candidates

def graphs7_by_complement(max_removed=4):
    """One representative per isomorphism class of graphs on 7 vertices whose
    complement has <= max_removed edges; canonical form = min over S_7 of the
    complement's edge bitmask."""
    V = 7
    edges = list(itertools.combinations(range(V), 2))
    eidx = {e: i for i, e in enumerate(edges)}
    perms = list(itertools.permutations(range(V)))
    pmap = np.zeros((len(perms), len(edges)), dtype=np.int64)
    for a, p in enumerate(perms):
        for i, (u, v) in enumerate(edges):
            pmap[a, i] = eidx[tuple(sorted((p[u], p[v])))]
    weights = (1 << pmap).astype(np.int64)  # image bit value of each edge under each perm
    out = []
    for c in range(0, max_removed + 1):
        seen = set()
        for S in itertools.combinations(range(len(edges)), c):
            key = int(weights[:, list(S)].sum(axis=1).min()) if S else 0
            if key in seen:
                continue
            seen.add(key)
            removed = set(edges[i] for i in S)
            out.append((f"g7:K7-{c}e#{len(seen)}", [e for e in edges if e not in removed]))
    return out


def graphs8():
    K6 = list(itertools.combinations(range(6), 2))
    K7 = list(itertools.combinations(range(7), 2))
    cands = []
    # rank-3 targets at 17 or 18 edges
    cands.append(("g8:K6+pend(5,6)+pend(4,7)", K6 + [(5, 6), (4, 7)], 3))
    cands.append(("g8:K6+pend(5,6)+pend(5,7)", K6 + [(5, 6), (5, 7)], 3))
    cands.append(("g8:K6+path(5,6,7)", K6 + [(5, 6), (6, 7)], 3))
    cands.append(("g8:K6+pend(5,6)+K2(6,7)... triangle", K6 + [(5, 6), (5, 7), (6, 7)], 3))
    cands.append(("g8:K6+2pend-at-5+edge", K6 + [(5, 6), (5, 7), (6, 7)], 3))
    cands.append(("g8:K6+C4-share-edge", K6 + [(4, 6), (5, 7), (6, 7)], 3))
    cands.append(("g8:K6+pend(5,6)+pend(4,6)", K6 + [(5, 6), (4, 6)], 3))
    cands.append(("g8:K6+pend(5,6)+pend(4,6)+pend(3,7)", K6 + [(5, 6), (4, 6), (3, 7)], 3))
    # rank-4 targets at >= 22 edges
    K7me = [e for e in K7 if e != (5, 6)]
    cands.append(("g8:K7-e(56)+pend(5,7)+pend(6,7)", K7me + [(5, 7), (6, 7)], 4))
    cands.append(("g8:K7-e(56)+pend(0,7)+pend(1,7)", K7me + [(0, 7), (1, 7)], 4))
    cands.append(("g8:K7-e(56)+pend(5,7)+pend(0,7)", K7me + [(5, 7), (0, 7)], 4))
    K7m2 = [e for e in K7 if e not in ((5, 6), (3, 4))]
    cands.append(("g8:K7-2e+3pend", K7m2 + [(3, 7), (5, 7), (0, 7)], 4))
    cands.append(("g8:K7-2e+4pend", K7m2 + [(3, 7), (4, 7), (5, 7), (6, 7)], 4))
    cands.append(("g8:K6+K6-share-4", sorted(set(K6) | set(itertools.combinations([2, 3, 4, 5, 6, 7], 2))), 4))
    return [(n_, e_, r_, 8) for n_, e_, r_ in cands]


def rank2_probes():
    K5 = list(itertools.combinations(range(5), 2))
    return [("r2:K5+pend", K5 + [(4, 5)], 2, 6), ("r2:K5+disjoint", K5 + [(5, 6)], 2, 7)]


def hyper3():
    K7_3 = list(itertools.combinations(range(7), 3))
    def with_link(name, link):
        return (name, K7_3 + [(a, b, 7) for a, b in link], 3, 8)
    c = [with_link("h3:K7+2disj", [(0, 1), (2, 3)]),
         with_link("h3:K7+2share", [(0, 1), (0, 2)]),
         with_link("h3:K7+triangle", [(0, 1), (0, 2), (1, 2)]),
         with_link("h3:K7+star3", [(0, 1), (0, 2), (0, 3)]),
         with_link("h3:K7+path3", [(0, 1), (1, 2), (2, 3)]),
         with_link("h3:K7+P3+K2", [(0, 1), (1, 2), (3, 4)]),
         with_link("h3:K7+3K2", [(0, 1), (2, 3), (4, 5)])]
    return c


def hyper3_rank4():
    K7_3 = list(itertools.combinations(range(7), 3))
    K6 = list(itertools.combinations(range(6), 2))
    G16 = K6 + [(5, 6)]
    return [("h3r4:K7+link(K6+pend)", K7_3 + [(a, b, 7) for a, b in G16], 4, 8),
            ("h3r4:K7+link(K6)", K7_3 + [(a, b, 7) for a, b in K6], 4, 8)]


def controls():
    K6 = list(itertools.combinations(range(6), 2))
    K7_3 = list(itertools.combinations(range(7), 3))
    return [("ctrl:G16=K6+pend", K6 + [(5, 6)], 3, 7),
            ("ctrl:T36=K7^3+f", K7_3 + [(0, 1, 7)], 3, 8)]


def d82():
    K8 = list(itertools.combinations(range(8), 2))
    return [("d82:K8-rank6", K8, 6, 8), ("d82:K8-rank5", K8, 5, 8)]


def main():
    group = sys.argv[1]
    seeds = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    budget = float(sys.argv[4]) if len(sys.argv) > 4 else 780.0
    deadline = time.time() + budget
    if group == "g7":
        cands = [(nm, ed, 3, 7) for nm, ed in graphs7_by_complement()]
        cands = [c for c in cands if len(c[1]) >= 17]
        k = 2
    elif group == "g8":
        cands, k = graphs8(), 2
    elif group == "r2":
        cands, k = rank2_probes(), 2
    elif group == "h3":
        cands, k = hyper3(), 3
    elif group == "h3r4":
        cands, k = hyper3_rank4(), 3
    elif group == "ctrl":
        cands, k = controls(), 2
    elif group == "d82":
        cands, k = d82(), 2
    else:
        raise SystemExit("unknown group")
    print(f"group {group}: {len(cands)} candidates, {seeds} seeds, {iters} iters", flush=True)
    for name, edges, rank, n in cands:
        kk = 3 if name.startswith("ctrl:T36") else k
        r = run_candidate(name, n, kk, edges, rank, seeds, iters, 4, deadline)
        if r == "budget":
            break
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

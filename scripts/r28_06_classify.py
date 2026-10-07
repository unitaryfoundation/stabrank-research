#!/usr/bin/env python3
"""Referee recomputation (round 28 route 06) for S0589: all 0/1 targets on 4 qubits.

AGL(4,2)-orbits on subsets of F_2^4 (union-find over the 65536 masks with generators),
chi of each class (flat -> 1; rank-2 collision test; else full 3-span enumeration with
s_1 over all rays covering a fixed support point), exact lattice data of every 3-span.
Usage: python3 r28_06_classify.py [--procs P] [--only MASK ...]
"""
import sys, os, itertools
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r28_06_spans as S
from r28_06_lattice import lattice_data

DIM = 16
AGL_ORDER = 16 * (16 - 1) * (16 - 2) * (16 - 4) * (16 - 8)  # 322560


def generators():
    gens = []
    for i in range(4):
        gens.append([x ^ (1 << i) for x in range(DIM)])  # translation by e_i
    for i in range(4):
        for j in range(4):
            if i != j:  # transvection x_i += x_j
                gens.append([x ^ ((((x >> j) & 1)) << i) for x in range(DIM)])
    return gens


def apply(perm, mask):
    out = 0
    for x in range(DIM):
        if (mask >> x) & 1:
            out |= 1 << perm[x]
    return out


def orbits():
    parent = list(range(1 << DIM))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    gens = generators()
    for mask in range(1 << DIM):
        for g in gens:
            b = apply(g, mask)
            ra, rb = find(mask), find(b)
            if ra != rb:
                parent[max(ra, rb)] = min(ra, rb)
    classes = {}
    for mask in range(1 << DIM):
        classes.setdefault(find(mask), []).append(mask)
    return classes


def is_flat(pts):
    x0 = pts[0]
    lin = {x ^ x0 for x in pts}
    return len(pts) in (1, 2, 4, 8, 16) and all((x ^ y) in lin for x in lin for y in lin)


def rank2_collisions(C, Mp, t):
    """Exact test: does t lie in the span of two rays?  Returns number of such 2-spans."""
    rng = np.random.default_rng(3)
    W = np.array([S.vec_modp(t)])
    Nmat, r = S.nullspace_modp(W)
    funcs = [rng.integers(0, S.P, size=Nmat.shape[0], dtype=np.int64) for _ in range(3)]
    keys, anynz = S.canon_keys(Mp, Nmat, funcs)
    if not anynz.all():
        return -1  # t is itself a ray
    uniq, cnt = np.unique(keys, return_counts=True)
    bad = 0
    for key in uniq[cnt >= 2]:
        idx = np.where(keys == key)[0]
        for i, j in itertools.combinations(idx, 2):
            if S.in_span_Qi(t, [C[i], C[j]]):
                bad += 1
    return bad


def main():
    args = sys.argv[1:]
    procs = int(args[args.index("--procs") + 1]) if "--procs" in args else 1
    only = None
    if "--only" in args:
        only = set(int(m) for m in args[args.index("--only") + 1:])
    E = S.rays()
    C = S.to_complex(E)
    Mp = S.to_modp(E)
    cl = orbits()
    print(f"AGL(4,2) orbits on subsets: {len(cl)} (route: 32)", flush=True)
    rng = np.random.default_rng(5)
    funcs = [rng.integers(0, S.P, size=DIM - 2, dtype=np.int64) for _ in range(3)]
    for rep in sorted(cl, key=lambda m: (bin(m).count("1"), m)):
        orbit = cl[rep]
        pts = [x for x in range(DIM) if (rep >> x) & 1]
        if not pts:
            continue
        rep = min(orbit, key=lambda m: (-sum(((m >> x) & 1) for x in (0,)), m))  # prefer 0 in S
        pts = [x for x in range(DIM) if (rep >> x) & 1]
        stab = AGL_ORDER // len(orbit)
        t = np.zeros(DIM, dtype=np.complex128)
        for x in pts:
            t[x] = 1
        if is_flat(pts):
            print(f"S={pts} |S|={len(pts)} |G_S|={stab} chi=1 (flat)", flush=True)
            continue
        n2 = rank2_collisions(C, Mp, t)
        if n2 > 0:
            print(f"S={pts} |S|={len(pts)} |G_S|={stab} chi=2 ({n2} rank-2 spans)", flush=True)
            continue
        if only is not None and rep not in only:
            print(f"S={pts} |S|={len(pts)} |G_S|={stab} chi>=3 (skipped)", flush=True)
            continue
        x0 = pts[0]
        cover = [int(i) for i in np.where(E[:, x0] >= 0)[0]]
        S.init_globals(Mp, C, funcs, t)
        found = set()
        if procs > 1:
            import multiprocessing as mp
            with mp.Pool(procs, initializer=S.init_globals, initargs=(Mp, C, funcs, t)) as pool:
                for res in pool.imap_unordered(S.spans_for_s1, [(i,) for i in cover], chunksize=64):
                    found.update(res)
        else:
            for i1 in cover:
                found.update(S.spans_for_s1((i1,)))
        found = sorted(found)
        chi = 3 if found else ">=4"
        print(f"S={pts} |S|={len(pts)} |G_S|={stab} chi={chi} spans={len(found)}", flush=True)
        summary = {}
        for sig in found:
            ld = lattice_data([C[j] for j in sig], [t])
            key = (len(sig), ld["a_max"], ld["e_min"][0])
            summary[key] = summary.get(key, 0) + 1
        print("   (|Sigma|, a_max, e_min(V,t)) counts:", sorted(summary.items()), flush=True)
        if found:
            emins = [k[2] for k, c in summary.items() for _ in range(c)]
            print(f"   e_min(t) = {min(emins)}, max_V e = {max(emins)}", flush=True)


if __name__ == "__main__":
    main()

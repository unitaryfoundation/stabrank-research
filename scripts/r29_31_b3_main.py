#!/usr/bin/env python3
"""Round 29 route 31: driver of r29_31_b3 (all optimal decompositions of b, lifts to a).
Usage: python3 scripts/r29_31_b3_main.py file.json trial vecidx NPROC
(vecidx counts the not-excluded vectors of that trial, in file order)
"""
import sys, os, time, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
import r29_31_b3 as R
from r26_01_stab import exact_rank

if __name__ == "__main__":
    fn, trial, vi, nproc = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    t0 = time.time()
    if fn == "data":
        from r29_31_data import DEEP
        sup = DEEP[trial][vi]
    else:
        inst = [d for d in json.load(open(fn)) if d["trial"] == trial][0]
        vecs = [v for v in inst["vectors"] if v["ub"] >= inst["M"]]
        sup = vecs[vi]["support"]
    a = np.zeros(32, complex); b = np.zeros(32, complex)
    for p in sup:
        (a if p < 32 else b)[p & 31] = 1
    print("trial", trial, "vec", vi, "supp a", np.nonzero(a)[0].tolist(), "supp b", np.nonzero(b)[0].tolist(), flush=True)
    S = R.enum_stab_fast(5)
    k1, k2 = R.keys(S)
    h = k1 * np.int64(1000003) + k2
    order = np.argsort(h); hs = h[order]
    assert len(np.unique(hs)) == len(hs)
    print("rays", len(S), "time %.0fs" % (time.time() - t0), flush=True)
    G = R.diag_group(b)
    gens, grp = [], {tuple([0] * 32)}
    for f in G:
        if tuple(f) not in grp:
            gens.append(f)
            new = set(grp)
            for g in grp:
                for k in range(1, 4):
                    new.add(tuple((np.array(g) + k * f) % 4))
            while True:                       # closure
                more = {tuple((np.array(x) + f2) % 4) for x in new for f2 in gens} - new
                if not more:
                    break
                new |= more
            grp = new
    print("|D| =", len(G), "generated", len(grp), "generators", len(gens), flush=True)
    perms = [R.ray_perm(S, hs, order, k1, k2, (1j ** f).astype(complex)) for f in gens]
    labels = np.arange(len(S))
    while True:
        old = labels.copy()
        for P in perms:
            mm = np.minimum(labels, labels[P])
            labels = np.minimum(mm, labels)
            np.minimum.at(labels, P, mm)
        labels = labels[labels]
        if (labels == old).all():
            break
    x0 = int(np.nonzero(np.abs(b) > 0.5)[0][0])
    cand = np.abs(S[:, x0]) > 0.5
    reps = np.nonzero(cand & (labels == np.arange(len(S))))[0]
    print("rays covering x0", int(cand.sum()), "orbit reps", len(reps), "time %.0fs" % (time.time() - t0), flush=True)
    R.S, R.B = S, b
    chunks = [list(map(int, reps[i:i + 20])) for i in range(0, len(reps), 20)]
    found, done = set(), 0
    with Pool(nproc) as pool:
        for res in pool.imap_unordered(R.work, chunks):
            done += 1
            for sig in res:
                found.add(frozenset(sig))
            if done % 20 == 0:
                print("  chunks", done, "/", len(chunks), "spans", len(found), "time %.0fs" % (time.time() - t0), flush=True)
    frontier = list(found)
    while frontier:
        nxt = []
        for sig in frontier:
            idx = np.array(sorted(sig))
            for P in perms:
                s2 = frozenset(int(i) for i in P[idx])
                if s2 not in found:
                    found.add(s2); nxt.append(s2)
        frontier = nxt
    print("3-dim spans containing b:", len(found), "time %.0fs" % (time.time() - t0), flush=True)
    ndec, nlift = 0, 0
    for sig in found:
        for tri in itertools.combinations(sorted(sig), 3):
            rows = [S[i] for i in tri]
            if exact_rank(rows) < 3:
                continue
            D, Dc = R.coefficients(rows, b)
            ndec += 1
            sols = R.lifts(rows, Dc, D, a)
            nlift += len(sols)
            if sols:
                print("LIFT", tri, D, Dc, flush=True)
    print("decompositions of b:", ndec, "lifts to a:", nlift, "time %.0fs" % (time.time() - t0), flush=True)
    print("RESULT:", "chi(t) = 3" if nlift else "chi(t) >= 4 (no lift; S0373(4))", flush=True)

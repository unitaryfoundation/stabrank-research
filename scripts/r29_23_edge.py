#!/usr/bin/env python3
"""Round 29 route 23: explicit check of Theorem 1.2 (edge count) of 23-zero-one-shallow.md.
For a chain span (states from r29_23_quarter.build or r29_03_halving.build) and EVERY 0/1 vector t of V:
build the decomposition of the proof (root constants, one state per protrusion, leaf residuals),
check exactly (integers) that it sums to t and that every edge term is a stabilizer state, and report
max over t of the number of terms against M.  Leaf residuals are counted with r29_16_zo.block_rank.
Usage: uv run --with numpy python scripts/r29_23_edge.py quarter|half m L strands trials seed
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import atoms_of, is_stabilizer, I4
import r29_16_zo as zo


def zero_one_vectors(states):
    M = len(states)
    atom, sig = atoms_of(states)
    ua = [a for a in range(len(sig)) if any(e >= 0 for e in sig[a])]
    P = np.array([[0 if sig[a][l] < 0 else complex(*I4[sig[a][l]]) for l in range(M)] for a in ua])
    U, S, _ = np.linalg.svd(P)
    Q = U[:, int((S > 1e-9).sum()):].conj().T
    pts = {a: [p for p in range(len(atom)) if atom[p] == a] for a in ua}
    for h in zo.zero_one_hits(Q, len(ua)):
        t = np.zeros(len(atom), dtype=np.int64)
        for j in range(len(ua)):
            if (h >> j) & 1:
                t[pts[ua[j]]] = 1
        yield t, atom


def check(states, m):
    M = len(states)
    (blist, blev, own), msg = zo.blocks_of(states, m)
    L = max(blev)
    where = {p: i for i, b in enumerate(blist) for p in b}
    par = {}                                   # block -> (parent block, lower cell points)
    for s in states:
        sup = np.nonzero(s >= 0)[0].tolist()
        ls = sorted({p >> m for p in sup})
        if len(ls) == 2:
            up = [p for p in sup if p >> m == ls[1]]
            lo = [p for p in sup if p >> m == ls[0]]
            par[where[up[0]]] = (where[lo[0]], lo)
    childcells = {}
    for b, (p, lo) in par.items():
        childcells.setdefault(p, []).append(lo)
    worst, nvec, bad = 0, 0, 0
    for t, atom in zero_one_vectors(states):
        nvec += 1
        n = {}
        for i, b in enumerate(blist):
            inner = set().union(*[set(c) for c in childcells.get(i, [])]) if i in childcells else set()
            N = [p for p in b if p not in inner]
            n[i] = int(t[N[0]]) if (N and blev[i] < L) else 0
        terms, cnt = np.zeros_like(t), 0
        for i, b in enumerate(blist):
            if blev[i] == 0 and n[i]:
                terms[list(b)] += n[i]; cnt += 1
        for i, b in enumerate(blist):
            if blev[i] == 0:
                continue
            p, lo = par[i]
            a = int(t[lo[0]]) - n[p]
            best = None
            for beta in ((n[i],) if blev[i] < L else (0, 1)):
                res = t[list(b)] - beta
                cells, cands = zo.block_candidates(b, atom)
                y = [int(res[list(b).index(next(q for q in b if atom[q] == c))]) for c in cells]
                r = zo.block_rank(y, cands, 3) if blev[i] == L else 0
                if best is None or r < best[0]:
                    best = (r, beta)
            r, beta = best
            e = {q: a for q in lo}
            e.update({q: beta for q in b})
            nz = sorted(q for q, v in e.items() if v)
            if nz:
                ok = is_stabilizer(nz, {q: (0 if e[q] == e[nz[0]] else 2) for q in nz})
                bad += (not ok) or len({abs(e[q]) for q in nz}) > 1
                cnt += 1
            for q, v in e.items():
                terms[q] += v
            if blev[i] == L:
                terms[list(b)] += t[list(b)] - beta; cnt += r
            # internal blocks: child corrections are accounted in the children's edges
        inner_ok = all(terms[q] == t[q] for q in range(len(t)))
        bad += not inner_ok
        worst = max(worst, cnt)
    print("M=%d L=%d blocks=%d 0/1 vectors=%d max terms=%d failures=%d (bound %d)" %
          (M, L, len(blist), nvec, worst, bad, M), flush=True)


if __name__ == "__main__":
    kind = sys.argv[1]
    m, L, strands, trials, seed = (int(a) for a in sys.argv[2:7])
    rng = random.Random(seed)
    for tr in range(trials):
        if kind == "quarter":
            import r29_23_quarter as q
            ch = q.build(m, L, strands, rng, False)
        else:
            import r29_03_halving as h
            ch = h.build(m, L, rng, False)
        if ch is not None:
            check(ch["states"], m)

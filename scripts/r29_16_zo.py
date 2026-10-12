#!/usr/bin/env python3
"""Round 29 route 16: 0/1 vectors in sign-chain spans (attacks/round29-depth/16-zero-one-chains.md).

For a chain span V (pieces = states of the builder): enumerate every 0/1 atom vector t in V,
compute e^min(V,t) exactly (r29_02_chain.emin_list, Smith forms over R), and an upper bound UB(t)
on chi(t): the sum over the blocks of the least number of cell-constant stabilizer states on the
block whose span contains t|block (exhaustive over all cell-constant mu_4-valued stabilizer states
supported in the block; span tests in floating point on <= 6 cell coordinates).
Blocks: level-0 blocks = supports of the one-level pieces at level 0; level-k blocks (k >= 1) =
level-k parts of the two-level pieces B^{k-1}.  Owned pieces: a piece belongs to the block that
contains its lowest-level part (condition (iii) of Definition 1.1 is checked).
Theorem 2.2 predicts UB(t) <= M - beta0 - beta+ on affine same-mode chains.
Usage: python3 scripts/r29_16_zo.py two m L trials seed            (route 03 two-strand chains)
       python3 scripts/r29_16_zo.py r02 L trials seed Mcap maxflats m fc bias  (route 02 builder,
       mode same; fc = 21 half-flip, 22 codim-2 flips at every level, 0 random codim)
"""
import sys, os, random, itertools, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import atoms_of, is_stabilizer, I4
from r29_02_rays import sigma_amax_rays
from r29_02_chain import build_chain_rec, emin_list
import r29_03_halving as h03

KMAX = 34
VALS = [None, 0, 1, 2, 3]          # None = 0, k = i^k


def blocks_of(states, m):
    lev = lambda p: p >> m
    info = []
    for s in states:
        sup = np.nonzero(s >= 0)[0].tolist()
        info.append((sup, sorted({lev(p) for p in sup})))
    bl = {}
    for sup, ls in info:
        if ls == [0]:
            bl.setdefault(frozenset(sup), 0)
        elif len(ls) == 2:
            bl.setdefault(frozenset(p for p in sup if lev(p) == ls[1]), ls[1])
    blist = list(bl)
    where = {}
    for i, b in enumerate(blist):
        for p in b:
            if p in where:
                return None, "blocks overlap"
            where[p] = i
    if any(p not in where for sup, _ in info for p in sup):
        return None, "support not covered by blocks"
    own = [0] * len(blist)
    for sup, ls in info:
        bs = {where[p] for p in sup if lev(p) == ls[0]}
        if len(bs) != 1:
            return (blist, [bl[b] for b in blist], None), "iii-fails"
        own[bs.pop()] += 1
    return (blist, [bl[b] for b in blist], own), "ok"


def block_candidates(b, atom):
    """all cell-constant stabilizer states on block b (normalised), as cell-value vectors."""
    cells = sorted({atom[p] for p in b})
    pts = {c: [p for p in b if atom[p] == c] for c in cells}
    cands = []
    for pat in itertools.product(range(5), repeat=len(cells)):
        nz = [j for j in range(len(cells)) if pat[j]]
        if not nz or pat[nz[0]] != 1:            # normalise: first nonzero value = i^0
            continue
        support = sorted(p for j in nz for p in pts[cells[j]])
        zval = {p: VALS[pat[j]] for j in nz for p in pts[cells[j]]}
        if is_stabilizer(support, zval):
            cands.append(np.array([0 if not pat[j] else complex(*I4[VALS[pat[j]]])
                                   for j in range(len(cells))]))
    return cells, cands


def block_rank(y, cands, cap):
    """least number of candidates whose span contains y (floating rank tests)."""
    y = np.asarray(y, dtype=complex)
    if not y.any():
        return 0
    for s in range(1, cap + 1):
        if math.comb(len(cands), s) > 300000:
            return 10 ** 6                     # search too large: UB unknown (huge)
        for comb in itertools.combinations(range(len(cands)), s):
            A = np.array([cands[i] for i in comb])
            r = np.linalg.matrix_rank(A, tol=1e-9)
            if r == s and np.linalg.matrix_rank(np.vstack([A, y]), tol=1e-9) == s:
                return s
    return cap + 1


def zero_one_hits(Q, Ku):
    """all nonzero c in {0,1}^Ku with Q c = 0 (floating; exact check later). Meet in the middle."""
    if Q.shape[0] == 0:
        return list(range(1, 1 << Ku))
    h1 = Ku // 2
    h2 = Ku - h1

    def sums(lo, cnt):
        idx = np.arange(1 << cnt)
        C = ((idx[:, None] >> np.arange(cnt)) & 1).astype(complex)
        return C @ Q[:, lo:lo + cnt].T
    SA, SB = sums(0, h1), sums(h1, h2)
    key = lambda v: tuple(np.round(np.concatenate([v.real, v.imag]) * 1e4).astype(np.int64))
    table = {}
    for i in range(len(SA)):
        table.setdefault(key(SA[i]), []).append(i)
    hits = []
    for j in range(len(SB)):
        for i in table.get(key(-SB[j]), ()):
            if np.abs(SA[i] + SB[j]).max() < 1e-8 and (i or j):
                hits.append(i | (j << h1))
    return hits


def analyse(states, m, tag, maxe=40000):
    M = len(states)
    t0 = time.time()
    res = sigma_amax_rays(states, return_sigma=True, flat_limit=200000)
    atom = res["atom"]
    _, siglist = atoms_of(states)
    ua = [a for a in range(len(siglist)) if any(e >= 0 for e in siglist[a])]
    Ku = len(ua)
    if Ku > KMAX:
        print("%s M=%d K=%d too many atoms, skipped" % (tag, M, Ku), flush=True)
        return None
    pts_of = {a: [] for a in ua}
    for p, a in enumerate(atom):
        if a in pts_of:
            pts_of[a].append(p)
    P = np.array([[0 if siglist[a][l] < 0 else complex(*I4[siglist[a][l]]) for l in range(M)]
                  for a in ua])
    U, S, _ = np.linalg.svd(P)
    Q = U[:, int((S > 1e-9).sum()):].conj().T
    hits = zero_one_hits(Q, Ku)
    bk, msg = blocks_of(states, m)
    pred = None
    if bk is not None:
        blist, blev, own = bk
        Lmax = max(blev)
        if own is not None:
            beta0 = sum(1 for lv in blev if lv == 0)
            betap = sum(1 for lv, o in zip(blev, own) if 0 < lv < Lmax and o >= 2)
            pred = M - beta0 - betap
        bc = [block_candidates(b, atom) for b in blist]
        cache = {}
        where = {p: i for i, b in enumerate(blist) for p in b}
        fam = {}                       # parent block -> list of (leaf block, parent cell atom)
        for s in states:
            sup = np.nonzero(s >= 0)[0].tolist()
            ls = sorted({p >> m for p in sup})
            if len(ls) == 2 and ls[1] == Lmax:
                low = {atom[p] for p in sup if p >> m == ls[0]}
                pb = {where[p] for p in sup if p >> m == ls[0]}
                lb = {where[p] for p in sup if p >> m == ls[1]}
                if len(low) == 1 and len(pb) == 1 and len(lb) == 1:
                    fam.setdefault(pb.pop(), []).append((lb.pop(), low.pop()))
        infam = set(fam) | {lb for v in fam.values() for lb, _ in v}

    def brank(ib, A, zero=(), flip=False):
        cells, cands = bc[ib]
        y = tuple(0 if c in zero else (1 - (c in A) if flip else (1 if c in A else 0))
                  for c in cells)
        if (ib, y) not in cache:
            cache[(ib, y)] = block_rank(y, cands, len(cells) + 1)
        return cache[(ib, y)]
    pre = []
    for h in hits:
        A = {ua[j] for j in range(Ku) if (h >> j) & 1}
        ub = ub2 = None
        if bk is not None:
            ub = sum(brank(ib, A) for ib in range(len(blist)))
            ub2 = sum(brank(ib, A) for ib in range(len(blist)) if ib not in infam)
            for pbk, ch in fam.items():
                plain = brank(pbk, A) + sum(brank(lb, A) for lb, _ in ch)
                absd = brank(pbk, A, zero={c for _, c in ch})
                for lb, c in ch:
                    absd += (1 + min(brank(lb, A), brank(lb, A, flip=True))) if c in A \
                        else brank(lb, A)
                ub2 += min(plain, absd)
            ub = min(ub, ub2)
        pre.append((h, A, ub))
    if len(pre) > maxe:              # e^min for every UB >= M vector, plus a random sample
        rs = random.Random(1)
        top = [r for r in pre if r[2] is not None and r[2] >= M]
        pre = top[:maxe] + rs.sample(pre, maxe)
    rows = []
    for h, A, ub in pre:
        x = {p: 1 for a in A for p in pts_of[a]}
        e = emin_list(res, [x])[0]
        if e is None:
            continue                                   # floating false positive
        rows.append((e, ub, len(A)))
    deep = max((r[0] for r in rows), default=None)
    ubmax = max((r[1] for r in rows if r[1] is not None), default=None)
    cand = [r for r in rows if r[1] is not None and r[1] >= M]
    hist = {}
    for e, ub, _ in rows:
        hist[e] = max(hist.get(e, -1), ub if ub is not None else -1)
    print("%s M=%d K=%d a_max=%s |Sigma|=%d n01=%d (checked %d) blocks=%s pred=%s maxUB=%s "
          "max_emin=%s emin->maxUB=%s notExcluded=%d maxemin_notExcl=%s %.1fs" %
          (tag, M, Ku, res["amax"], res["nsigma"], len(hits), len(rows), msg, pred, ubmax, deep,
           dict(sorted(hist.items())), len(cand), max((r[0] for r in cand), default=None),
           time.time() - t0), flush=True)
    return rows


def main(argv):
    mode = argv[0]
    if mode == "two":
        m, L, trials, seed = map(int, argv[1:5])
        rng = random.Random(seed)
        for tr in range(trials):
            ch = h03.build(m, L, rng, False)
            if ch is not None:
                analyse(ch["states"], m, "two L=%d m=%d trial %d" % (L, m, tr))
    else:
        L, trials, seed, Mcap, maxflats, m, fc = map(int, argv[1:8])
        bias = float(argv[8])
        rng = random.Random(seed)
        for tr in range(trials):
            ch = build_chain_rec(L, rng, m=m, maxflats=maxflats, same_T=True, bias=bias,
                                 force_codim=(fc if fc else None))
            if ch is None or len(ch["states"]) > Mcap:
                continue
            try:
                analyse(ch["states"], m, "r02 L=%d m=%d fc=%d trial %d" % (L, m, fc, tr))
            except ValueError:
                pass


if __name__ == "__main__":
    main(sys.argv[1:])

"""What is the rank-8 slice floor 0.2282? Re-run a few +Z^{x3} chains and report the number of nonzero fibre elements at the best point,
and compare with the pure point f = 0 (best 2-term approximation of B, purepoint.py)."""
import sys, itertools, random, numpy as np
from multiprocessing import Pool
from common import *
import catsweep as cs
if __name__ == '__main__':
    n, r, name, eps = 8, 8, sys.argv[1], 1
    psi = cs.target(n); A, B, U, beta = slices(psi, name, eps); m = n - 1
    facs = factorize(A, m); ranks = [cs.CR[len(qs)] for qs, _ in facs]; p = int(np.prod(ranks)); k = r - p
    with Pool(3) as pool:
        pools = []
        for (qs, vec), rk in zip(facs, ranks):
            ds = {}
            for s in pool.imap_unordered(cs.samp, [(vec, len(qs), rk, 500 + i) for i in range(12 if rk > 1 else 1)]):
                if s: ds.setdefault(s[0], s[1])
            pools.append(list(ds.values()))
        rnd = random.Random(1); decs = []
        for _ in range(int(sys.argv[3]) if len(sys.argv) > 3 else 3):
            cb = [rnd.randrange(len(x)) for x in pools]
            ts = [assemble(facs, ch, m) for ch in itertools.product(*[pools[i][c] for i, c in enumerate(cb)])]
            ts = [t / np.linalg.norm(t) for t in ts]; d = np.linalg.lstsq(np.array(ts).T, A, rcond=None)[0]; decs.append((np.array(ts), d))
        jobs = [(n, name, eps, ts, d, k, int(sys.argv[2]), 7 + j) for j, (ts, d) in enumerate(decs)]
        for h, x, nnz in pool.imap(cs.lift, jobs): print(f"+{name} r=8: best residual {x:.4f}, nonzero fibre elements {nnz}/{p}", flush=True)

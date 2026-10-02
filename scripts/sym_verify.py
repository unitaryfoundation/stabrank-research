"""Verify an R6 block-symmetric spanning set: expand grid vectors to F_2^m,
check every term is a genuine stabilizer state, and check Sym_m is contained
in the span (exact identity for every Dicke layer D^m_k)."""
import sys, itertools
import numpy as np
sys.path.insert(0, 'scripts')
from dicke_common import is_stabilizer
from sym_block_search import search, grid


def expand(bs, gvecs):
    m = sum(bs)
    G = grid(bs)
    gidx = {n: i for i, n in enumerate(G)}
    offs, o = [], 0
    for b in bs:
        offs.append(o)
        o += b
    x = np.arange(1 << m)
    ns = []
    for j, b in enumerate(bs):
        w = np.zeros(1 << m, dtype=np.int64)
        for i in range(offs[j], offs[j] + b):
            w += (x >> i) & 1
        ns.append(w)
    col = np.array([gidx[tuple(int(ns[j][k]) for j in range(len(bs)))] for k in range(1 << m)])
    return np.array([v[col] for v in gvecs]), col


def main(bs, restarts=20):
    m = sum(bs)
    best, D, y, G = search(bs, restarts=restarts)
    if best is None:
        print("no decomposition found")
        return
    gvecs = [D[:, c] for c in best]
    full, col = expand(bs, gvecs)
    ok = all(is_stabilizer(v, m) for v in full)
    x = np.arange(1 << m)
    wt = np.array([bin(int(i)).count('1') for i in x])
    Dk = np.array([(wt == k).astype(complex) for k in range(m + 1)])
    A = full.T                      # 2^m x r
    res = []
    for k in range(m + 1):
        c, *_ = np.linalg.lstsq(A, Dk[k], rcond=None)
        res.append(np.linalg.norm(A @ c - Dk[k]))
    print(f"blocks={bs} m={m} r={len(best)} all_stabilizer={ok} "
          f"max_resid_over_Dicke_layers={max(res):.2e}")
    return full, best


if __name__ == '__main__':
    bs = tuple(int(v) for v in sys.argv[1].split(','))
    main(bs, int(sys.argv[2]) if len(sys.argv) > 2 else 20)

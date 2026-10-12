"""r29_49_chain.py -- referee route 49: lift chain for w_k (x) w_l by the slice lemma S0373(4).
Usage: python3 -u r29_49_chain.py BASE.pkl OUTPREFIX NPROC STEPS
  BASE.pkl: {'order': [labels], 'decs': [(coefs, pieces), ...]} (labels 'x0', 'y2', ...)
  STEPS: string over {x, y}: add one qubit to that factor (new qubit = top bit), e.g. yyyxxxx.
Each level: lifts of every decomposition (no symmetry reduction), exact, in parallel."""
import sys
import time
import pickle
from multiprocessing import Pool
import numpy as np
from r29_49_lift import lift, attach
from r29_49_lib import Q1, J1, modvals

G = {}


def target(order):
    n = len(order)
    x = np.arange(2 ** n)
    wt = {'x': np.zeros(2 ** n, int), 'y': np.zeros(2 ** n, int)}
    for j, lab in enumerate(order):
        wt[lab[0]] += (x >> j) & 1
    return (((wt['x'] % 4) < 2) & ((wt['y'] % 4) < 2)).astype(np.int64)


def span_key(pieces):
    M = modvals(pieces, Q1, J1).astype(object)
    rows, out = [list(r) for r in M], []
    for r in rows:
        for (c, b) in out:
            f = r[c]
            if f:
                r = [(a - f * bb) % Q1 for a, bb in zip(r, b)]
        c = next((k for k, a in enumerate(r) if a), None)
        if c is None:
            return None
        iv = pow(r[c], -1, Q1)
        r = [a * iv % Q1 for a in r]
        out = [(c2, [(a - b2[c] * bb) % Q1 for a, bb in zip(b2, r)]) for (c2, b2) in out]
        out.append((c, r))
    out.sort()
    return tuple(tuple(b) for _, b in out)


def init(B):
    G['B'] = B


def work(dec):
    coefs, pieces = dec
    sols, nf = lift(coefs, pieces, G['B'])
    return [attach(coefs, pieces, vs, 0) for vs in sols], nf


def main():
    base, prefix, nproc, steps = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    d = pickle.load(open(base, 'rb'))
    order, decs = list(d['order']), d['decs']
    print('base', order, 'decompositions', len(decs), flush=True)
    for st in steps:
        t0 = time.time()
        k = 1 + max([int(l[1:]) for l in order if l[0] == st] + [-1])
        new = order + ['%s%d' % (st, k)]
        T = target(new)
        half = len(T) // 2
        assert (T[:half] == target(order)).all()
        G['B'] = (T[half:], np.zeros(half, np.int64))
        with Pool(nproc, initializer=init, initargs=(G['B'],)) as pool:
            res = pool.map(work, decs, chunksize=1)
        out = [nd for r, _ in res for nd in r]
        nfalse = sum(nf for _, nf in res)
        keys = {frozenset(p.tobytes() for p in nd[1]) for nd in out}
        spans = {span_key(nd[1]) for nd in out}
        nlift = sum(1 for r, _ in res if r)
        order, decs = new, out
        x_, y_ = sum(1 for l in order if l[0] == 'x'), sum(1 for l in order if l[0] == 'y')
        print('level (%d,%d): decompositions %d distinct %d spans %d | inputs lifting %d,'
              ' hash false matches %d, %.0f s' % (x_, y_, len(out), len(keys), len(spans),
                                                  nlift, nfalse, time.time() - t0), flush=True)
        pickle.dump({'order': order, 'decs': decs}, open('%s_%d_%d.pkl' % (prefix, x_, y_), 'wb'))
    print('CHAIN DONE', flush=True)


if __name__ == '__main__':
    main()

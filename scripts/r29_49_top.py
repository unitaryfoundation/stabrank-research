"""r29_49_top.py -- referee route 49: one lift step with orbit reduction.  The group of
permutations of the old qubits inside each factor fixes w_k x w_l and the new slice, so
lifts(g.d) = g'.lifts(d) (g' = g, new qubit fixed).  Orbits by BFS with adjacent
transpositions inside each factor; the list must be closed under them (checked).
Usage: python3 -u r29_49_top.py LEVEL.pkl OUTPREFIX NPROC STEP"""
import sys
import time
import pickle
from multiprocessing import Pool
import numpy as np
from r29_49_lift import lift, attach, exact_check
from r29_49_chain import target, init, work, G as CG

PH = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def bitmap(n, i, j):
    x = np.arange(2 ** n)
    bi, bj = (x >> i) & 1, (x >> j) & 1
    return x ^ ((bi ^ bj) << i) ^ ((bi ^ bj) << j)        # swap bits i and j


def act(sig, dec):
    """apply index map sig (new[sig[x]] = old[x]) to a decomposition, renormalised."""
    coefs, pieces = dec
    out_p, out_c = [], []
    for c, p in zip(coefs, pieces):
        q = np.empty_like(p)
        q[sig] = p
        k0 = int(q[np.argmax(q >= 0)])
        out_p.append(np.where(q >= 0, (q - k0) % 4, -1).astype(np.int8))
        ph = PH[k0]
        out_c.append((c[0] * ph[0] - c[1] * ph[1], c[0] * ph[1] + c[1] * ph[0]))
    return out_c, np.array(out_p)


def key(dec):
    return frozenset(p.tobytes() for p in dec[1])


def main():
    lvl, prefix, nproc, st = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    d = pickle.load(open(lvl, 'rb'))
    order, decs = list(d['order']), d['decs']
    n = len(order)
    gens = []
    for f in 'xy':
        pos = [j for j, l in enumerate(order) if l[0] == f]
        gens += [bitmap(n, pos[t], pos[t + 1]) for t in range(len(pos) - 1)]
    idx = {key(dd): i for i, dd in enumerate(decs)}
    assert len(idx) == len(decs)
    orbit_of, sig_of, reps = [-1] * len(decs), [None] * len(decs), []
    closed = True
    for i in range(len(decs)):
        if orbit_of[i] >= 0:
            continue
        reps.append(i)
        orbit_of[i], sig_of[i] = i, np.arange(2 ** n)
        queue = [i]
        while queue:
            m = queue.pop()
            for g in gens:
                img = act(g, decs[m])
                j = idx.get(key(img))
                if j is None:
                    closed = False
                    continue
                if orbit_of[j] < 0:
                    orbit_of[j], sig_of[j] = i, g[sig_of[m]]
                    queue.append(j)
    print('level', order, 'decompositions', len(decs), 'orbits', len(reps),
          'closed under generators:', closed, flush=True)
    k = 1 + max([int(l[1:]) for l in order if l[0] == st] + [-1])
    new = order + ['%s%d' % (st, k)]
    T = target(new)
    h = len(T) // 2
    assert (T[:h] == target(order)).all()
    CG['B'] = (T[h:], np.zeros(h, np.int64))
    t0 = time.time()
    with Pool(nproc, initializer=init, initargs=(CG['B'],)) as pool:
        res = pool.map(work, [decs[r] for r in reps], chunksize=1)
    lifts = {r: L for r, (L, _) in zip(reps, res)}
    print('reps lifted in %.0f s; reps with lifts %d; false hash matches %d'
          % (time.time() - t0, sum(1 for L in lifts.values() if L), sum(nf for _, nf in res)), flush=True)
    out = []
    for i in range(len(decs)):
        sig = sig_of[i]
        ext = np.concatenate([sig, sig + 2 ** n])
        for L in lifts[orbit_of[i]]:
            out.append(act(ext, L))
    Tc = (T, np.zeros(len(T), np.int64))
    ok = all(exact_check(c, p, Tc) for c, p in out)
    print('level', new, 'decompositions', len(out), 'distinct', len({key(o) for o in out}),
          'all exactly verified:', ok, flush=True)
    x_, y_ = sum(1 for l in new if l[0] == 'x'), sum(1 for l in new if l[0] == 'y')
    pickle.dump({'order': new, 'decs': out}, open('%s_%d_%d.pkl' % (prefix, x_, y_), 'wb'))


if __name__ == '__main__':
    main()

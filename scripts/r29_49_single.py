"""r29_49_single.py -- referee route 49: S1043.  All 2-term decompositions of w_2 = u' by brute
force over the 60 two-qubit rays, lifted (own lift code, S0373(4)) to w_k, k <= KMAX, then the
parity lift with zero slice to t_2^{(k+1)} for k = 6..KMAX; also writes the base pickle for
the tensor chain test.  Usage: python r29_49_single.py KMAX"""
import sys
import itertools
import pickle
import numpy as np
from r29_49_lib import stab_rays, gvec, solve_exact
from r29_49_lift import lift, attach
from r29_49_chain import target, span_key


def two_term(order):
    T = target(order)
    rays = stab_rays(len(order))
    tv = gvec([0 if t else -1 for t in T])
    out = []
    for i, j in itertools.combinations(range(len(rays)), 2):
        c = solve_exact([gvec(rays[i]), gvec(rays[j])], tv)
        if c is not None and all(x != (0, 0) for x in c):
            out.append((c, rays[[i, j]]))
    return out


def main():
    kmax = int(sys.argv[1])
    order = ['x0', 'x1']
    decs = two_term(order)
    print('k=2: decompositions %d spans %d' % (len(decs), len({span_key(p) for _, p in decs})))
    pickle.dump({'order': order, 'decs': decs}, open('attacks/round29-depth/data/r29_49_w2.pkl', 'wb'))
    per_k = {2: decs}
    for k in range(3, kmax + 1):
        new = order + ['x%d' % (k - 1)]
        T = target(new)
        h = len(T) // 2
        B = (T[h:], np.zeros(h, np.int64))
        nd, nf = [], 0
        for c, p in decs:
            sols, f = lift(c, p, B)
            nf += f
            nd += [attach(c, p, vs, 0) for vs in sols]
        order, decs = new, nd
        per_k[k] = decs
        print('k=%d: decompositions %d spans %d (false hash matches %d)'
              % (k, len(decs), len({span_key(p) for _, p in decs}), nf), flush=True)
    for k in range(6, kmax + 1):
        decs = per_k[k]
        N = 2 ** k
        Z = (np.zeros(N, np.int64), np.zeros(N, np.int64))
        tot = 0
        for c, p in decs:
            sols, _ = lift(c, p, Z)
            nonzero = [vs for vs in sols if any((v >= 0).any() for v in vs)]
            tot += len(sols)
            print('  parity lift k=%d -> t_2^(%d): solutions %d, with a nonzero p=0 part %d'
                  % (k, k + 1, len(sols), len(nonzero)))
        if len(decs) == 1:
            c, p = decs[0]
            e2 = np.array([(bin(x).count('1') * (bin(x).count('1') - 1) // 2) % 2 for x in range(N)])
            pr = sorted(r.tobytes() for r in p)
            ex = sorted(np.array([np.zeros(N, np.int8), (2 * e2).astype(np.int8)]).tobytes()
                        for _ in [0])
            want = sorted([np.zeros(N, np.int8).tobytes(), (2 * e2).astype(np.int8).tobytes()])
            print('  k=%d unique decomposition = {1, (-1)^e2}: %s, coefficients %s'
                  % (k, pr == want, [(str(a), str(b)) for a, b in c]))


if __name__ == '__main__':
    main()

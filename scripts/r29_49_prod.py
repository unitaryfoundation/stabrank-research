"""r29_49_prod.py -- referee route 49: product decompositions dec(w_k) x dec(w_l) as a base
pickle in the qubit order [x0..x_{k-1}, y0..y_{l-1}] (test input for r29_49_chain.py, and
the product at (6,6) for the final comparison).  Usage: python r29_49_prod.py K L OUT.pkl"""
import sys
import pickle
import numpy as np
from r29_49_lift import lift, attach
from r29_49_chain import target


def decs_w(k):
    d = pickle.load(open('attacks/round29-depth/data/r29_49_w2.pkl', 'rb'))
    order, decs = d['order'], d['decs']
    for j in range(2, k):
        new = order + ['x%d' % j]
        T = target(new)
        h = len(T) // 2
        B = (T[h:], np.zeros(h, np.int64))
        decs = [attach(c, p, vs, 0) for c, p in decs for vs in lift(c, p, B)[0]]
        order = new
    return decs


def main():
    k, l, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    dx, dy = decs_w(k), decs_w(l)
    res = []
    for cx, px in dx:
        for cy, py in dy:
            pieces, coefs = [], []
            for a, p in zip(cx, px):
                for b, q in zip(cy, py):
                    v = np.where((q[:, None] >= 0) & (p[None, :] >= 0),
                                 (q[:, None].astype(int) + p[None, :]) % 4, -1).ravel()
                    pieces.append(v.astype(np.int8))
                    coefs.append((a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]))
            res.append((coefs, np.array(pieces)))
    order = ['x%d' % i for i in range(k)] + ['y%d' % i for i in range(l)]
    T = target(order)
    print('product decompositions', len(res), 'of w_%d x w_%d' % (k, l))
    pickle.dump({'order': order, 'decs': res}, open(out, 'wb'))


if __name__ == '__main__':
    main()

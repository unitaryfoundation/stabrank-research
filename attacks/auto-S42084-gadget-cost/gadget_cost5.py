"""k = 5 run of gadget_cost.py with numpy zero sets: is any affine cost >= 3?

Same parametrisation and exact zero test as gadget_cost.py; prints the number of
distinct zero sets, the non-affine ones, and the maximum affine cost found
(cost_at from gadget_cost.py, which decides c_g <= 2 exactly).
Usage: gadget_cost5.py [k]
"""
import itertools
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from gadget_cost import cost_at, subspaces, zero_in_aff_closed  # noqa: E402


def pc(x):
    return np.vectorize(lambda v: bin(int(v)).count("1"))(x)


def main(k):
    distinct = set()
    for d in range(0, k + 1):
        pairs = list(itertools.combinations(range(d), 2))
        us = np.arange(1 << d)
        Q = np.array([[sum(((u >> i) & (u >> j) & 1) for (i, j) in
                            [p for t, p in enumerate(pairs) if qm >> t & 1]) & 1
                       for u in us] for qm in range(1 << len(pairs))])  # (nq, U)
        L = np.array([[bin(u & l).count("1") for u in us] for l in range(1 << d)])
        base = (2 * L[:, None, :] + 4 * Q[None, :, :]) % 8  # (nl, nq, U)
        NU = 4 * (pc(np.arange(1 << d)[:, None] & us[None, :]) & 1)  # (nnu, U)
        for E in subspaces(k, d):
            Eu = np.zeros(1 << d, dtype=np.int64)
            for j in range(d):
                Eu ^= np.where((us >> j) & 1, E[j], 0)
            W = pc(np.arange(1 << k)[:, None] ^ Eu[None, :])  # (A, U)
            ex = ((W[:, None, :] + NU[None, :, :]) % 8).astype(np.int8)  # (A, NU, U)
            for li in range(base.shape[0]):
                b8 = base[li].astype(np.int8)
                e = (ex[None, :, :, :] + b8[:, None, None, :]) % 8  # (nq,A,NU,U)
                coef = np.stack([(e == j).sum(-1) - (e == j + 4).sum(-1)
                                 for j in range(4)])
                zero = (coef == 0).all(0)  # (nq, A, NU)
                n = k + d
                for zq in zero:
                    idx = np.argwhere(zq)
                    Z = frozenset(int(a) | (int(v) << k) for a, v in idx)
                    distinct.add((n, Z))
        print(f"d={d} done, distinct so far {len(distinct)}")
        sys.stdout.flush()
    nonaff, cmax, wit = 0, 0, None
    for n, Z in distinct:
        if len(Z) == 1 << n or not Z or zero_in_aff_closed(Z):
            continue
        nonaff += 1
        c = max(cost_at(g, Z, n, cmax=2) for g in range(1 << n) if g not in Z)
        if c > cmax:
            cmax, wit = c, (n, sorted(Z))
            print(f"new max cost {c} (3 means >= 3): {wit}")
            sys.stdout.flush()
    print(f"k={k}: {len(distinct)} distinct zero sets, {nonaff} non-affine, "
          f"max affine cost {cmax} (3 means >= 3)")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 5)

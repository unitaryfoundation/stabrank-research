#!/usr/bin/env python3
"""Round 29 route 16: fan chains (16-zero-one-chains.md Section 3).
A two-strand chain (S0662, explicit instance: q_0 = x0 x1 + x2, F^0_1 = {x0=x2=0},
F^0_2 = {x0=1, x2=x1}, H^k_a = T^k_a cap {x_{k+2} = 0}) whose last internal level L-1 splits each
H^{L-1}_a into s cosets (s = 2^j, by the coordinates x_{L+2..L+1+j}); every coset F is translated
(c = 0, or a random translate keeping the leaf blocks disjoint) to a leaf block at level L with a
codimension-2 flip: (-1)^q = -e exactly on P = T cap {x_u = b, x_v = b'} (u, v random free
coordinates of T).  Then lambda = 2s non-flat leaves against I = 2L - 1 internal blocks
(Proposition 2.5), so 0/1 vectors are not excluded from rank attainment once 2s >= 2L - 1.
Usage: python3 scripts/r29_16_fan.py m L j trials seed zero|rand [signs: one|rand]
"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r29_16_zo import analyse


def bit(x, i):
    return (x >> i) & 1


def build_fan(m, L, j, rng, zero, rsigns):
    r = max(1, math.ceil(math.log2(L + 1)))
    N = 1 << (m + r)
    enc = lambda x, k: x | (k << m)
    sg = (lambda: rng.choice((1, -1))) if rsigns else (lambda: 1)
    st = []

    def piece(d):
        s = np.full(N, -1, dtype=np.int64)
        for (x, k), v in d.items():
            s[enc(x, k)] = 0 if v == 1 else 2
        return s
    G = range(1 << m)
    q0 = {x: (bit(x, 0) * bit(x, 1) + bit(x, 2)) & 1 for x in G}
    st.append(piece({(x, 0): 1 for x in G}))
    st.append(piece({(x, 0): (-1) ** q0[x] for x in G}))
    F = [[x for x in G if bit(x, 0) == 0 and bit(x, 2) == 0],
         [x for x in G if bit(x, 0) == 1 and bit(x, 2) == bit(x, 1)]]
    eps = [1, 1]
    used = set()
    for k in range(L):
        last = (k == L - 1)
        parts = []                        # (flat, sign) per protrusion
        for a in range(2):
            if last:
                keys = {}
                for x in F[a]:
                    keys.setdefault(tuple(bit(x, L + 2 + i) for i in range(j)), []).append(x)
                parts += [(v, eps[a]) for v in keys.values()]
            else:
                parts.append((F[a], eps[a]))
        newF, neweps = [], []
        for Fp, e0 in parts:
            for _ in range(2000):
                c = 0 if (zero or not last) else rng.randrange(1 << m)
                T = [x ^ c for x in Fp]
                if not (set(T) & used):
                    break
            else:
                return None
            if last:
                used |= set(T)
            e1 = sg()
            st.append(piece({**{(x, k): e0 for x in Fp}, **{(x, k + 1): e1 for x in T}}))
            if not last:
                H = [x for x in T if bit(x, k + 3) == 0]
                st.append(piece({(x, k + 1): (e1 if x in set(H) else -e1) for x in T}))
                newF.append(H); neweps.append(e1)
            else:
                free = [i for i in range(m) if len({bit(x, i) for x in T}) == 2]
                for _ in range(200):
                    u, v = rng.sample(free, 2)
                    b, b2 = rng.randrange(2), rng.randrange(2)
                    if 4 * sum(1 for x in T if (bit(x, u), bit(x, v)) == (b, b2)) == len(T):
                        break
                else:
                    return None
                st.append(piece({(x, k + 1): (-e1 if (bit(x, u), bit(x, v)) == (b, b2) else e1)
                                 for x in T}))
        F, eps = newF, neweps
    return st


def main(argv):
    m, L, j, trials, seed = map(int, argv[:5])
    zero = argv[5] == "zero"
    rs = len(argv) > 6 and argv[6] == "rand"
    rng = random.Random(seed)
    for tr in range(trials):
        st = build_fan(m, L, j, rng, zero, rs)
        if st is not None:
            analyse(st, m, "fan m=%d L=%d s=%d %s trial %d" % (m, L, 1 << j, argv[5], tr))


if __name__ == "__main__":
    main(sys.argv[1:])

#!/usr/bin/env python3
"""Round 29 route 08: local search for r flats of F_2^n whose indicators sum (mod 2) to the weight-K
layer delta_{n,K}.  Public data only; pure python3 (runs on the box).  A hit is re-verified and
printed; a miss proves nothing.

Flats are int bitmasks over the 2^n points.  Move: pick a slot j, residual g = target + sum of the
other flats; sample flats through a random point of g (or of the current flat j) and take the one
minimising |g + F| (ties random), with Metropolis acceptance at temperature T.

Usage: r29_08_anneal.py N K R SEED ITERS [SAMPLE]
"""
import math
import random
import sys


def subspaces(n, d):
    """all d-dim subspaces of F_2^n as sorted lists of ints (RREF enumeration)."""
    from itertools import combinations, product
    out = []
    for piv in combinations(range(n), d):
        free = [[c for c in range(p + 1, n) if c not in piv] for p in piv]
        for bits in product((0, 1), repeat=sum(len(f) for f in free)):
            rows, t = [], 0
            for i, p in enumerate(piv):
                v = 1 << p
                for c in free[i]:
                    if bits[t]:
                        v |= 1 << c
                    t += 1
                rows.append(v)
            S = [0]
            for v in rows:
                S = S + [s ^ v for s in S]
            out.append(S)
    return out


def all_flats(n):
    flats = []
    for d in range(n + 1):
        for S in subspaces(n, d):
            covered = set()
            for a in range(1 << n):
                if a not in covered:
                    C = [a ^ s for s in S]
                    covered.update(C)
                    flats.append(sum(1 << c for c in C))
    return flats


def popc(x):
    return bin(x).count("1")


def main():
    n, r, seed, iters = int(sys.argv[1]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    K = [int(w) for w in sys.argv[2].split(",")]  # target: |x| in K (comma list)
    sample = int(sys.argv[6]) if len(sys.argv) > 6 else 64
    pointslot = len(sys.argv) > 7 and sys.argv[7] == "point"
    rng = random.Random(seed)
    flats = all_flats(n)
    through = [[] for _ in range(1 << n)]
    for i, F in enumerate(flats):
        x = F
        while x:
            low = x & -x
            through[low.bit_length() - 1].append(i)
            x ^= low
    tgt = sum(1 << x for x in range(1 << n) if popc(x) in K)
    print("n=%d K=%s r=%d: %d flats, |target|=%d" % (n, K, r, len(flats), popc(tgt)), flush=True)
    cur = [flats[rng.randrange(len(flats))] for _ in range(r)]
    if pointslot:
        cur[0] = 1 << rng.randrange(1 << n)
    res = tgt
    for F in cur:
        res ^= F
    best = popc(res)
    T = 2.0
    for it in range(iters):
        j = rng.randrange(r)
        g = res ^ cur[j]
        src = g if (g and rng.random() < 0.8) else cur[j]
        bits = [b for b in range(1 << n) if (src >> b) & 1]
        x = rng.choice(bits) if bits else rng.randrange(1 << n)
        cands = [flats[i] for i in rng.sample(through[x], min(sample, len(through[x])))]
        if pointslot and j == 0:  # slot 0 is always a point (odd |target| forces one)
            cands = [1 << y for y in range(1 << n)]
        elif rng.random() < 0.1:
            cands = [0] + cands  # allow emptying a slot
        Fn = min(cands, key=lambda F: (popc(g ^ F), rng.random()))
        delta = popc(g ^ Fn) - popc(res)
        if delta <= 0 or rng.random() < math.exp(-delta / T):
            cur[j], res = Fn, g ^ Fn
            if popc(res) < best:
                best = popc(res)
                print("it %d best %d" % (it, best), flush=True)
            if res == 0:
                acc = 0
                for F in cur:
                    acc ^= F
                assert acc == tgt
                print("HIT with %d nonempty flats:" % sum(1 for F in cur if F))
                for F in sorted(cur, key=popc):
                    if F:
                        pts = [format(b, "0%db" % n)[::-1] for b in range(1 << n) if (F >> b) & 1]
                        print("  dim %d %s" % (popc(F).bit_length() - 1, " ".join(pts)))
                return
        T = max(0.3, T * 0.99999)
        if it % 200000 == 0:
            print("it %d T %.3f cur %d best %d" % (it, T, popc(res), best), flush=True)
            T = 2.0  # periodic reheat (the residual parity makes weight 1 a deep trap)
    print("no hit; best residual weight %d" % best)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Round 29 route 32: checks for S0987(d) and the two-ladder remark of S0988.

(1) Newton identity: sum_{k=2}^{c} (-2)^(k-2) binom(c,k) = floor(c/2) for c = 0..40.
(2) Two ladders of one quadric q (standard Dickson basis, and a random linear change of
    variables): the multiset P u P' of ladder flats is an F2-dependency; print the ANF degree of
    e_2(P u P') = sum over pairs of the indicator of the intersection, mod 2.
Usage: uv run --with numpy python scripts/r29_32_e2.py TRIALS SEED
"""
import sys, os, random
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_32_chain import ladder

assert all(sum((-2) ** (k - 2) * comb(c, k) for k in range(2, c + 1)) == c // 2 for c in range(41))
print("Newton identity floor(c/2) = sum_{k>=2} (-2)^(k-2) binom(c,k): ok for c <= 40")


def anf_deg(f, n):
    f = list(f)
    for i in range(n):
        for y in range(1 << n):
            if y >> i & 1:
                f[y] ^= f[y ^ (1 << i)]
    return max([bin(y).count("1") for y in range(1 << n) if f[y]], default=-1)


def rand_gl(n, rng):
    while True:
        cols = [rng.randrange(1, 1 << n) for _ in range(n)]
        img = [0] * (1 << n)
        for y in range(1 << n):
            for j in range(n):
                if y >> j & 1:
                    img[y] ^= cols[j]
        if len(set(img)) == 1 << n:
            return img


def e2_degree(n, q, val, rng):
    A = rand_gl(n, rng)
    allp = set(range(1 << n))
    P = [S for S, _ in ladder(allp, {x: q(x) for x in allp}, val, lambda x: x)[0]]
    PA = [{A[x] for x in S} for S, _ in ladder(allp, {x: q(A[x]) for x in allp}, val, lambda x: x)[0]]
    fl = P + PA
    tot = [sum(x in S for S in fl) % 2 for x in range(1 << n)]
    assert not any(tot), "not a dependency"
    e2 = [sum(1 for i in range(len(fl)) for j in range(i + 1, len(fl)) if x in fl[i] and x in fl[j]) % 2
          for x in range(1 << n)]
    return anf_deg(e2, n), anf_deg([sum(1 for i in range(len(P)) for j in range(i + 1, len(P))
                                        if x in P[i] and x in P[j]) % 2 for x in range(1 << n)], n)


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    for n in (4, 5, 6, 7):
        r = n // 2
        q = lambda x: sum((x >> (2 * j) & 1) & (x >> (2 * j + 1) & 1) for j in range(r)) & 1
        degs = [e2_degree(n, q, val, rng) for val in (0, 1) for _ in range(trials)]
        print("n=%d half-rank %d: max deg e2(P u P') = %d; deg e2(P) values %s"
              % (n, r, max(d for d, _ in degs), sorted({d for _, d in degs})))

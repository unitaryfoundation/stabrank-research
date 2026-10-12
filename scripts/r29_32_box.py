#!/usr/bin/env python3
"""Round 29 route 32: independent check of rho_2 > 5 for quadric products on n <= 6 (box).

Anchor x0 = 0 (in supp g for level-0 blocks).  rho_2(g) <= k iff some flat F1 through 0, i.e. a
subspace U, has rho_2(g + U) <= k - 1 (0 is covered an odd number of times).  U is taken up to
the group of LINEAR maps preserving every block's level set (they fix 0 and g), a subgroup of
route 19's H; any subgroup keeps the search complete.  rho_2(h) <= 2: h in S2 = {0} u flats u
{F + F'}; <= 3: (h + flats) meets S2; <= 4: (h + S2) meets S2 (sorted uint64, exact searchsorted).
Usage: python3 scripts/r29_32_box.py KMAX JOBS B1:c1 [B2:c2 ...]
"""
import itertools
import sys
import time
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "scripts")
from r29_32_rho import subspaces, translate, target, block_q  # noqa: E402

G = {}


def meets(q, S):
    k = np.searchsorted(S, q)
    k[k == len(S)] = 0
    return bool((S[k] == q).any())


def rho_le(h, j):
    """rho_2(h) <= j for j <= 4."""
    S2, F = G["S2"], G["F"]
    if j <= 2:
        return meets(np.array([h], dtype=np.uint64), S2) if j == 2 else None
    if j == 3:
        return meets(np.uint64(h) ^ F, S2)
    for a in range(0, len(S2), 1 << 24):
        if meets(np.uint64(h) ^ S2[a:a + (1 << 24)], S2):
            return True
    return False


def work(arg):
    U, k = arg
    return U, rho_le(int(G["g"]) ^ int(U), k - 1)


def lin_auts(B, c):
    f = [block_q(B, y) == c for y in range(1 << B)]
    out = []
    for cols in itertools.product(range(1, 1 << B), repeat=B):
        img = [0] * (1 << B)
        for y in range(1 << B):
            for j in range(B):
                if y >> j & 1:
                    img[y] ^= cols[j]
        if len(set(img)) == 1 << B and all(f[img[y]] == f[y] for y in range(1 << B)):
            out.append(img)
    return out


def main(argv):
    kmax, jobs = int(argv[0]), int(argv[1])
    blocks = [(int(s.split(":")[0]), int(s.split(":")[1])) for s in argv[2:]]
    n, g = target(blocks)
    assert g & 1 and n <= 6, "needs 0 in supp g"
    t0 = time.time()
    U = subspaces(n)
    F = np.array(sorted({translate(S, x, n) for S in U for x in range(1 << n)}), dtype=np.uint64)
    offs = np.cumsum([0] + [B for B, _ in blocks])
    perms = [[sum(cb[b][(x >> int(offs[b])) & ((1 << B) - 1)] << int(offs[b]) for b, (B, _) in enumerate(blocks))
              for x in range(1 << n)] for cb in itertools.product(*[lin_auts(B, c) for B, c in blocks])]
    img = lambda S, p: sum(1 << p[x] for x in range(1 << n) if S >> x & 1)
    assert all(img(g, p) == g for p in perms)
    reps = sorted({min(img(S, p) for p in perms) for S in U})
    S2 = np.unique(np.concatenate([np.zeros(1, np.uint64), F] + [F[i] ^ F[i + 1:] for i in range(len(F))]))
    G.update(S2=S2, F=F, g=np.uint64(g))
    print("blocks %s n=%d |supp|=%d flats=%d subspaces=%d |group|=%d reps=%d |S2|=%d (%.0fs)"
          % (argv[2:], n, bin(g).count("1"), len(F), len(U), len(perms), len(reps), len(S2), time.time() - t0), flush=True)
    for k in range(3, kmax + 1):
        hit = None
        if jobs == 1:  # serial (macOS spawn does not share G)
            hit = next((r for r in reps if work((r, k))[1]), None)
        else:
            with Pool(jobs) as pool:
                for Ur, ok in pool.imap_unordered(work, [(r, k) for r in reps]):
                    if ok:
                        hit = Ur
                        pool.terminate()
                        break
        print("  rho_2 <= %d: %s%s (%.0fs)" % (k, hit is not None, "" if hit is None else " via U=%x" % hit, time.time() - t0), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])

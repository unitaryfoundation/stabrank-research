#!/usr/bin/env python3
"""Round 30 route 06: orbit representatives of all flats of F_2^n under an affine symmetry group H
of a quadric product target (blocks as in scripts/r29_19_f2prod.py, e.g. 4:0 4:0).

H contains, for each block, the affine maps of F_2^B preserving the block's level set (brute force
over AGL(B,2), B <= 4), and the swap of two identical blocks.  Orbits come from union-find under
NGEN random block automorphisms per block plus the swaps; if these generate only a subgroup the
orbits are finer, so the representatives are complete either way.  A flat is stored canonically as
(RREF basis rows with distinct leading bits, coset point reduced modulo the basis).
Output: one line per representative 'dim a row1 row2 ... | orbitsize' (dimension descending).
Usage: r30_06_orbits.py OUTFILE NGEN B1:c1 [B2:c2 ...]
"""
import itertools
import random
import sys
import time

sys.path.insert(0, "scripts")
import r30_06_lib as P  # noqa: E402


def reduce(v, rows):
    for r in rows:  # rows sorted descending, distinct leading bits
        v = min(v, v ^ r)
    return v


def rref(vs):
    rows = []
    for v in vs:
        v = reduce(v, rows)
        if v:
            rows = sorted([min(r, r ^ v) for r in rows] + [v], reverse=True)
    return tuple(rows)


def block_auts(B, c):
    S = {y for y in range(1 << B) if P.block_q(B, y) == c}
    out = []
    for cols in itertools.product(range(1, 1 << B), repeat=B):
        lin = [0] * (1 << B)
        for y in range(1, 1 << B):
            low = y & -y
            lin[y] = lin[y ^ low] ^ cols[low.bit_length() - 1]
        if len(set(lin)) != 1 << B:
            continue
        for t in range(1 << B):
            if all((lin[y] ^ t) in S for y in S):
                out.append((lin, t))
    return out


def generators(specs, ngen, seed=1):
    blocks = [(int(s.split(":")[0]), int(s.split(":")[1])) for s in specs]
    n = sum(B for B, _ in blocks)
    offs = [sum(B for B, _ in blocks[:i]) for i in range(len(blocks))]
    rnd, gens = random.Random(seed), []
    for (B, c), off in zip(blocks, offs):
        auts = block_auts(B, c)
        print("block %d:%d has %d affine automorphisms" % (B, c, len(auts)), flush=True)
        m = ((1 << B) - 1) << off
        for lin, t in rnd.sample(auts, min(ngen, len(auts))):
            L = [(x & ~m) | (lin[(x & m) >> off] << off) for x in range(1 << n)]
            gens.append((L, t << off))
    for i in range(len(blocks) - 1):
        if blocks[i] == blocks[i + 1]:
            B, o1, o2 = blocks[i][0], offs[i], offs[i + 1]
            m1, m2 = ((1 << B) - 1) << o1, ((1 << B) - 1) << o2
            L = [(x & ~(m1 | m2)) | (((x & m1) >> o1) << o2) | (((x & m2) >> o2) << o1)
                 for x in range(1 << n)]
            gens.append((L, 0))
    return n, gens


def all_flats(n):
    for d in range(n, -1, -1):
        for piv in itertools.combinations(range(n), d):
            frees = [[b for b in range(p) if b not in piv] for p in piv]
            nonpiv = [b for b in range(n) if b not in piv]
            for ch in itertools.product(*[range(1 << len(f)) for f in frees]):
                rows = tuple(sorted(((1 << p) | sum(1 << b for k, b in enumerate(f) if c >> k & 1)
                                     for p, f, c in zip(piv, frees, ch)), reverse=True))
                for ach in range(1 << len(nonpiv)):
                    yield rows, sum(1 << b for k, b in enumerate(nonpiv) if ach >> k & 1)


def image(fl, g):
    (rows, a), (L, t) = fl, g
    r2 = rref([L[v] for v in rows])
    return r2, reduce(L[a] ^ t, r2)


def main(argv):
    out, ngen, specs = argv[0], int(argv[1]), argv[2:]
    t0 = time.time()
    n, gens = generators(specs, ngen)
    flats = list(all_flats(n))
    index = {f: i for i, f in enumerate(flats)}
    print("n = %d: %d flats, %d generators  %.0fs" % (n, len(flats), len(gens), time.time() - t0),
          flush=True)
    par = list(range(len(flats)))

    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i

    for i, f in enumerate(flats):
        for g in gens:
            j = index[image(f, g)]
            a, b = find(i), find(j)
            if a != b:
                par[max(a, b)] = min(a, b)
        if i % 1000000 == 0:
            print("  %d flats processed  %.0fs" % (i, time.time() - t0), flush=True)
    size = {}
    for i in range(len(flats)):
        r = find(i)
        size[r] = size.get(r, 0) + 1
    reps = sorted(size, key=lambda r: (-len(flats[r][0]), r))
    with open(out, "w") as fh:
        for r in reps:
            rows, a = flats[r]
            fh.write("%d %d %s | %d\n" % (len(rows), a, " ".join(map(str, rows)), size[r]))
    bydim = {}
    for r in reps:
        bydim[len(flats[r][0])] = bydim.get(len(flats[r][0]), 0) + 1
    print("orbits: %d (by dim %s), sizes sum %d  %.0fs" % (len(reps), sorted(bydim.items()),
          sum(size.values()), time.time() - t0), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])

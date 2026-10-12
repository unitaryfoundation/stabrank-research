#!/usr/bin/env python3
"""Round 29 route 19: exact rho_2 (F2 flat rank) by meet-in-the-middle, n <= 6 (box: python3 + numpy).

Target: product of quadric level sets, blocks 'B:c' as in r29_19_f2prod.py (q = x0x1 + x2x3 + ...
(+ x_{B-1} if B odd), level c).  All nonempty flats of F_2^n as uint64 masks; S2 = sorted unique
{0} u flats u {F ^ F'}.  rho_2 <= 1,2,3,4 by direct lookups; rho_2 <= 5 by: some flat F1 (up to the
symmetry group H = product of the blocks' affine automorphism groups, which fixes g) with
(g ^ F1 ^ S2) meeting S2.  Complete: every 5-term decomposition maps under H to one whose first flat
is an orbit representative.
Usage: python3 r29_19_mitm.py RMAX JOBS B1:c1 [B2:c2 ...]
"""
import itertools
import sys
import time
from multiprocessing import Pool
import numpy as np


def block_q(B, y):
    v = 0
    for j in range(B // 2):
        v ^= ((y >> (2 * j)) & 1) & ((y >> (2 * j + 1)) & 1)
    if B % 2:
        v ^= (y >> (B - 1)) & 1
    return v


def all_flats(n):
    N = 1 << n
    pts = np.arange(N)
    layer = np.eye(N, dtype=bool)  # points
    out = [layer]
    for d in range(n):
        new = []
        for w in range(1, N):
            sh = layer[:, pts ^ w]
            new.append(layer | sh)
        new = np.concatenate(new)
        sizes = new.sum(axis=1)
        new = new[sizes == (1 << (d + 1))]
        layer = np.unique(new, axis=0)
        out.append(layer)
    return np.concatenate(out)


def pack(boolrows):
    return np.packbits(boolrows, axis=1, bitorder="little").view(np.uint64).ravel()


def block_auts(B, c):
    f = [int(block_q(B, y) == c) for y in range(1 << B)]
    auts = []
    for cols in itertools.product(range(1 << B), repeat=B):
        img = [0] * (1 << B)
        for y in range(1 << B):
            v = 0
            for j in range(B):
                if (y >> j) & 1:
                    v ^= cols[j]
            img[y] = v
        if len(set(img)) < (1 << B):
            continue
        for t in range(1 << B):
            if all(f[img[y] ^ t] == f[y] for y in range(1 << B)):
                auts.append([img[y] ^ t for y in range(1 << B)])
    return auts


G = {}


def member(q, S):
    q = np.sort(q)
    k = np.searchsorted(S, q)
    k[k == len(S)] = 0
    return q[S[k] == q]


HMUL = np.uint64(0x9E3779B97F4A7C15)


def hsh(a):
    return (a * HMUL) >> np.uint64(32)  # wraps mod 2^64; top 32 bits


def check5(f1):
    """is (g ^ f1 ^ S2) meeting S2?  2^32-entry bool hash table filter, exact check of candidates."""
    S2, g, T = G["S2"], G["g"], G["T"]
    step = 1 << 24
    for a in range(0, len(S2), step):
        q = g ^ f1 ^ S2[a:a + step]
        q = q[T[hsh(q)]]
        hit = member(q, S2) if len(q) else q
        if len(hit):
            return int(f1), int(hit[0])
    return None


def split2(s, F, S1):
    """write s in S2 as a sum of <= 2 flats (list of masks)."""
    if s == 0:
        return []
    if member(np.array([s], dtype=np.uint64), S1).size:
        return [s]
    h = member(np.uint64(s) ^ F, S1)
    return [int(h[0]), int(h[0]) ^ s]


def main(argv):
    rmax, jobs, specs = int(argv[0]), int(argv[1]), argv[2:]
    blocks = [(int(s.split(":")[0]), int(s.split(":")[1])) for s in specs]
    n = sum(B for B, _ in blocks)
    assert n <= 6
    N = 1 << n
    offs = np.cumsum([0] + [B for B, _ in blocks])
    tgt = np.array([all(block_q(B, (x >> o) & ((1 << B) - 1)) == c for (B, c), o in zip(blocks, offs))
                    for x in range(N)])
    pad = lambda rows: np.concatenate([rows, np.zeros((rows.shape[0], 64 - N), bool)], axis=1)
    t0 = time.time()
    Fb = all_flats(n)
    F = pack(pad(Fb))
    S1 = np.sort(F)
    g = pack(pad(tgt[None, :]))[0]
    print("blocks %s n=%d |supp|=%d flats=%d (%.1fs)" % (specs, n, tgt.sum(), len(F), time.time() - t0), flush=True)
    auts = [block_auts(B, c) for B, c in blocks]
    perms = []
    for combo in itertools.product(*auts):
        perms.append([sum(combo[b][(x >> offs[b]) & ((1 << B) - 1)] << offs[b]
                          for b, (B, _) in enumerate(blocks)) for x in range(N)])
    for p in perms:
        assert (tgt[p] == tgt).all()
    mins = F.copy()
    for p in perms:
        mins = np.minimum(mins, pack(pad(Fb[:, p])))
    reps = np.unique(mins)
    print("|H|=%d orbit reps of flats: %d" % (len(perms), len(reps)), flush=True)
    S2 = np.unique(np.concatenate([np.zeros(1, np.uint64), F] + [F[i] ^ F[i + 1:] for i in range(len(F))]))
    print("|S2| = %d (%.1fs)" % (len(S2), time.time() - t0), flush=True)
    G["S2"], G["g"] = S2, g
    wit = None
    if member(np.array([g]), S1).size:
        wit = [int(g)]
    elif member(np.array([g]), S2).size:
        wit = split2(int(g), F, S1)
    elif member(g ^ F, S2).size:
        s = int(member(g ^ F, S2)[0])  # s = g ^ f for a flat f, s in S2
        wit = [s ^ int(g)] + split2(s, F, S1)
    print("rho_2 <= 3: %s (%.1fs)" % (wit is not None, time.time() - t0), flush=True)
    if wit is None and rmax >= 4:
        for a in range(0, len(S2), 1 << 24):
            h = member(g ^ S2[a:a + (1 << 24)], S2)
            if len(h):
                s = int(h[0])
                wit = split2(s, F, S1) + split2(s ^ int(g), F, S1)
                break
        print("rho_2 <= 4: %s (%.1fs)" % (wit is not None, time.time() - t0), flush=True)
    if wit is None and rmax >= 5:
        T = np.zeros(1 << 32, dtype=bool)
        for a in range(0, len(S2), 1 << 24):
            T[hsh(S2[a:a + (1 << 24)])] = True
        G["T"] = T
        print("hash table built (%.1fs); %d reps to test" % (time.time() - t0, len(reps)), flush=True)
        with Pool(jobs) as pool:
            for cnt, res in enumerate(pool.imap_unordered(check5, list(reps), chunksize=1)):
                if cnt % 25 == 0:
                    print("  %d reps done (%.1fs)" % (cnt, time.time() - t0), flush=True)
                if res is not None:
                    f1, s = res
                    wit = [f1] + split2(s, F, S1) + split2(s ^ f1 ^ int(g), F, S1)
                    pool.terminate()
                    break
        print("rho_2 <= 5: %s (%.1fs)" % (wit is not None, time.time() - t0), flush=True)
    if wit is not None:
        acc = 0
        for w in wit:
            assert member(np.array([w], dtype=np.uint64), S1).size
            acc ^= w
        assert acc == int(g)
        print("witness (%d flats, verified):" % len(wit), [format(w, "0%dx" % (N // 4)) for w in wit])


if __name__ == "__main__":
    main(sys.argv[1:])

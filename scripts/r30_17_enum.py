#!/usr/bin/env python3
"""Round 30 route 17: enumerate connected exact 2-covers by flats of F_2^n with K <= KMAX pieces.
Complete search: WLOG piece 1 has the largest dimension d0 and (affine group) is the coordinate
flat <e_1..e_d0>; then repeatedly the least point covered once must lie on exactly one further
piece, of dimension <= d0, avoiding the points covered twice.  Given the cover and piece 1 the
sequence of choices is unique, so every connected cover (up to AGL) is produced.  Output: per
union U (as a subset), the least K, the least beta(G) at that K, and a witness cover.
Usage: r30_17_enum.py N KMAX OUTFILE"""
import sys
from r30_17_lib import all_flats


def maxcut_beta(pieces):
    K = len(pieces)
    E = [(i, j) for i in range(K) for j in range(i + 1, K) if pieces[i] & pieces[j]]
    best = len(E)
    for col in range(1 << (K - 1)):
        mono = sum(1 for i, j in E if ((col >> i) & 1) == ((col >> j) & 1))
        best = min(best, mono)
    return best, len(E)


def enumerate_covers(n, kmax, dmax=None):
    """dmax: only covers whose largest piece has dimension <= dmax (d0 = n gives U = F_2^n)."""
    FL = all_flats(n)
    res = {}
    for d0 in range(n if dmax is None else dmax, -1, -1):
        cand = [m for d in range(d0 + 1) for m in FL[d]]
        through = [[m for m in cand if (m >> x) & 1] for x in range(1 << n)]
        first = sum(1 << x for x in range(1 << d0))
        stack = [([first], first, 0)]
        nodes = 0
        while stack:
            pcs, c1, c2 = stack.pop()
            nodes += 1
            if c1 == 0:
                U, K = c2, len(pcs)
                b, ne = maxcut_beta(pcs)
                old = res.get(U)
                if old is None or (K, b) < (old[0], old[1]):
                    res[U] = (K, b, ne, tuple(pcs))
                continue
            if len(pcs) + -(-bin(c1).count("1") >> d0) > kmax:  # each piece covers <= 2^d0
                continue
            x = (c1 & -c1).bit_length() - 1
            for m in through[x]:
                if m & c2:
                    continue
                stack.append((pcs + [m], c1 ^ m, c2 | (c1 & m)))  # m avoids c2
        print("d0=%d nodes=%d distinct U so far %d" % (d0, nodes, len(res)), flush=True)
    return res


if __name__ == "__main__":
    n, kmax, outf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    dmax = int(sys.argv[4]) if len(sys.argv) > 4 else None
    res = enumerate_covers(n, kmax, dmax)
    with open(outf, "w") as fh:
        for U, (K, b, ne, pcs) in sorted(res.items()):
            fh.write("%d %d %d %d %s\n" % (U, K, b, ne, " ".join(map(str, pcs))))
    print("wrote %d unions to %s" % (len(res), outf), flush=True)

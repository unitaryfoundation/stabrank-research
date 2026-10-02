"""R28: verify the combinatorial lemma behind F(D^n_2).

Claim (Lemma, barriers paper): for every affine subspace A of F_2^n of dimension d,
with b = |A ^ Lambda_2| the number of weight-2 points of A,

        b^2 / 2^d  <=  225/32,

with equality iff d=5 and A is the even-weight subcube of a 6-set.
Hence max_s |<s, D^n_2>|^2 = 225/32 and F(D^n_2) = (225/32) / binom(n,2) for n >= 6.

This script enumerates ALL affine subspaces of F_2^n for n <= NMAX (via RREF bases
and coset representatives) and reports the maximum of b^2/2^d, plus the maximum
split by the two branches of the proof (H bipartite / non-bipartite), and the
per-dimension profile.
"""
import sys
from itertools import combinations

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 7


def rref_subspaces(n, d):
    """All d-dimensional subspaces of F_2^n, as lists of basis rows (ints),
    enumerated by reduced row echelon form: choose pivot columns, free entries."""
    if d == 0:
        yield []
        return
    for pivots in combinations(range(n), d):
        free = []
        for i in range(d):
            # row i has 1 at pivots[i], 0 at all other pivot columns,
            # free entries only at non-pivot columns > pivots[i]
            free.append([c for c in range(pivots[i] + 1, n) if c not in pivots])
        total = 1
        for f in free:
            total <<= len(f)
        for mask in range(total):
            rows = []
            m = mask
            for i in range(d):
                r = 1 << pivots[i]
                for c in free[i]:
                    if m & 1:
                        r |= 1 << c
                    m >>= 1
                rows.append(r)
            yield rows


def span(rows):
    pts = [0]
    for r in rows:
        pts += [p ^ r for p in pts]
    return pts


def popcount(x):
    return bin(x).count("1")


def bipartite(edges, n):
    """edges: list of weight-2 ints. 2-colour each component."""
    adj = {}
    for e in edges:
        bits = [i for i in range(n) if e >> i & 1]
        u, v = bits
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    colour = {}
    for s in adj:
        if s in colour:
            continue
        colour[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in colour:
                    colour[v] = colour[u] ^ 1
                    stack.append(v)
                elif colour[v] == colour[u]:
                    return False
    return True


for n in range(2, NMAX + 1):
    best = 0.0
    best_desc = None
    best_bip = 0.0
    best_nonbip = 0.0
    per_dim = {}
    for d in range(0, n + 1):
        for rows in rref_subspaces(n, d):
            V = span(rows)
            Vset = set(V)
            # coset representatives: one per class of F_2^n / V
            seen = set()
            for p in range(1 << n):
                if p in seen:
                    continue
                A = [p ^ v for v in V]
                seen.update(A)
                edges = [x for x in A if popcount(x) == 2]
                b = len(edges)
                if b == 0:
                    continue
                ratio = b * b / (1 << d)
                bip = bipartite(edges, n)
                if bip:
                    best_bip = max(best_bip, ratio)
                else:
                    best_nonbip = max(best_nonbip, ratio)
                if ratio > per_dim.get(d, 0.0):
                    per_dim[d] = ratio
                if ratio > best:
                    best = ratio
                    best_desc = (d, b, p, sorted(A), bip)
    d, b, p, A, bip = best_desc
    print(f"n={n}: max b^2/2^d = {best:.6f} = {b}^2/2^{d}"
          f"   (linear={p in A and 0 in A}, bipartite={bip})")
    print(f"       best bipartite branch   = {best_bip:.6f}")
    print(f"       best non-bipartite      = {best_nonbip:.6f}")
    print(f"       per-dimension max       = "
          + ", ".join(f"d={k}:{v:.4f}" for k, v in sorted(per_dim.items())))
    print(f"       225/32 = {225/32:.6f},  81/16 = {81/16:.6f}")
    sys.stdout.flush()

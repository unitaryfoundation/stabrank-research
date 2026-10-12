#!/usr/bin/env python3
"""Round 30 route 14: independent checks of the facts behind card S1727 (route 06, Section E).
  (1) number of flats of F_2^6 and F_2^8 (Gaussian binomials), against 26387 and 7866259;
  (2) affine automorphisms of 4:0 = {y0y1+y2y3 = 0} by my own brute force over AGL(4,2);
  (3) the 4 + 4 random generators chosen by r30_06_orbits.generators (seed 1) generate the full
      720-element group on each block (closure as permutations of F_2^4);
  (4) Lemma E1 on random flats / subspaces of F_2^6;
  (5) the derivative data of g = 1_{4:0} (x) 1_{4:0}: |supp D_H g| / |H| for the four H.
Usage: r30_14_s1727.py SEED
"""
import itertools
import random
import sys
sys.path.insert(0, "scripts")


def gauss_binom(n, k):
    num = den = 1
    for i in range(k):
        num *= (1 << (n - i)) - 1
        den *= (1 << (i + 1)) - 1
    return num // den


def q4(y):
    return ((y & 1) & (y >> 1 & 1)) ^ ((y >> 2 & 1) & (y >> 3 & 1))


def apply_lin(cols, y):
    r = 0
    for j in range(4):
        if y >> j & 1:
            r ^= cols[j]
    return r


def my_auts():
    Q = [y for y in range(16) if q4(y) == 0]
    out = []
    for cols in itertools.product(range(1, 16), repeat=4):
        if len({apply_lin(cols, y) for y in range(16)}) != 16:
            continue
        for t in range(16):
            if all(q4(apply_lin(cols, y) ^ t) == 0 for y in Q):
                out.append(tuple(apply_lin(cols, y) ^ t for y in range(16)))
    return out


def closure(gens):
    G, frontier = {tuple(range(16))}, [tuple(range(16))]
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                gh = tuple(h[g[y]] for y in range(16))
                if gh not in G:
                    G.add(gh)
                    new.append(gh)
        frontier = new
    return G


def span(vs, a=0):
    S = {a}
    for v in vs:
        S |= {s ^ v for s in S}
    return S


def deriv(f, H, N):
    basis = []
    for h in H:
        if h and h not in span(basis):
            basis.append(h)
    out = list(f)
    for h in basis:
        out = [out[x] ^ out[x ^ h] for x in range(N)]
    return out, len(basis)


def main(argv):
    rnd = random.Random(int(argv[0]))
    for n, claim in ((6, 26387), (8, 7866259)):
        cnt = sum((1 << (n - k)) * gauss_binom(n, k) for k in range(n + 1))
        print("(1) flats of F_2^%d: %d (route: %d) %s" % (n, cnt, claim, cnt == claim))
    mine = set(my_auts())
    import r30_06_orbits as O
    theirs = {tuple(lin[y] ^ t for y in range(16)) for lin, t in O.block_auts(4, 0)}
    print("(2) affine automorphisms of 4:0: mine %d, route's %d, equal %s; closed group: %s"
          % (len(mine), len(theirs), mine == theirs, len(closure(list(mine))) == len(mine)))
    n, gens = O.generators(["4:0", "4:0"], 4)
    b1 = [tuple(L[y] ^ t for y in range(16)) for L, t in gens[:4]]
    b2 = [tuple((L[y << 4] ^ t) >> 4 for y in range(16)) for L, t in gens[4:8]]
    for name, gs in (("block 1", b1), ("block 2", b2)):
        G = closure(gs)
        print("(3) %s: the 4 chosen generators generate %d elements, = full group %s"
              % (name, len(G), G == mine))
    L, t = gens[8]
    print("(3) generator 9 is the block swap: %s" %
          all(L[x] ^ t == ((x & 15) << 4 | x >> 4) for x in range(256)))
    bad = 0
    for _ in range(300):
        d, j = rnd.randrange(0, 6), rnd.randrange(1, 5)
        dirF = span([rnd.randrange(1, 64) for _ in range(d)])
        F = {x ^ rnd.randrange(64) for x in dirF} if dirF else set()
        F = span([v for v in dirF if v], rnd.randrange(64))
        H = span([rnd.randrange(1, 64) for _ in range(j)])
        dF = span([a ^ b for a in F for b in F])
        D, _ = deriv([1 if x in F else 0 for x in range(64)], H, 64)
        FH = {f ^ h for f in F for h in H}
        exp = [1 if (x in FH and len(H & dF) == 1) else 0 for x in range(64)]
        bad += D != exp
    print("(4) Lemma E1 on 300 random (F, H) in F_2^6: %d failures" % bad)
    g = [int(q4(x & 15) == 0 and q4(x >> 4) == 0) for x in range(256)]
    for name, Hb in (("<(u,0)>", [1]), ("P x 0", [1, 2]), ("P x <v>", [1, 2, 16]),
                     ("P x Q'", [1, 2, 16, 32])):
        D, k = deriv(g, span(Hb), 256)
        print("(5) H = %-8s: |supp D_H g| / |H| = %d" % (name, sum(D) >> k))
    D, _ = deriv(g, span([1, 2]), 256)
    print("(5) D_{P x 0} g = 1 (x) 1_{4:0}: %s" % (D == [int(q4(x >> 4) == 0) for x in range(256)]))


if __name__ == "__main__":
    main(sys.argv[1:])

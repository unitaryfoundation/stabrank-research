"""Tile-based upper bounds on chi(D^n_2): partition the edge set of K_n into tiles whose indicator has known
stabilizer rank, and add the ranks.  Tiles and costs (all verified elsewhere as explicit vector identities):
  K_2 (one weight-2 point)                 cost 1     (a point)
  2K_2 / any two edges (a line)            cost 1     (affine line {a, b})
  C_4  (4-cycle {ab, cd, ac, bd}: a plane) cost 1     (affine plane: the 4 edges sum to 0)
  K_3, K_4                                  cost 2
  K_5  (mod-4 sieve on the 5 vertices)     cost 2     1_{|x_S| = 2} = (1_{V_even(S)} - (-1)^{e_2} 1_{V_even(S)})/2 (x) delta_0
  K_6  (sieve minus delta_{1^6})           cost 3
  K_7                                       cost c7    (argument --c7, default 6)
Search: DFS over packings of K_6/K_5 (and K_7 if c7 <= 5 would help), then the leftover graph is decomposed into
C_4's (exact cover DFS, with a cheap lower bound) and finally paired arbitrarily; cost = 2 #K5 + 3 #K6 + #C4 + ceil(#rest/2).
This is a heuristic minimisation over a restricted menu; the output is a valid upper bound for every n.
Run: uv run --with numpy python scripts/dicke_tiling.py nmax [--c7 C]
"""
import sys, itertools, argparse, time


def c4_decompose(edges, return_tiles=False):
    """min number of tiles (C_4 = 1, leftover pair = 1, single = 1) covering the edge set exactly; small DFS."""
    edges = frozenset(edges)
    best = [None, None]

    def lb(E):
        return (len(E) + 3) // 4

    def rec(E, cost, tiles=()):
        if best[0] is not None and cost + lb(E) >= best[0]:
            return
        if not E:
            best[0], best[1] = cost, list(tiles)
            return
        e = min(E)
        a, b = e
        # C_4's through e: a-b-c-d-a with edges ab, bc, cd, da
        cands = []
        for c in range(nmax_v[0]):
            if c in (a, b) or (min(b, c), max(b, c)) not in E:
                continue
            for d in range(nmax_v[0]):
                if d in (a, b, c) or (min(c, d), max(c, d)) not in E or (min(d, a), max(d, a)) not in E:
                    continue
                cands.append({e, (min(b, c), max(b, c)), (min(c, d), max(c, d)), (min(d, a), max(d, a))})
        for Q in cands:
            rec(E - Q, cost + 1, tiles + (("C4", frozenset(Q)),))
        # e not in any C_4: pair it with an arbitrary other edge (cost 1 for two edges) or alone
        E2 = E - {e}
        if E2:
            f = min(E2)
            rec(E2 - {f}, cost + 1, tiles + (("pair", frozenset({e, f})),))
        else:
            rec(E2, cost + 1, tiles + (("edge", frozenset({e})),))

    rec(edges, 0)
    return best[0] if not return_tiles else (best[0], best[1])


nmax_v = [0]


def best_tiling(n, c7=6, time_limit=60):
    nmax_v[0] = n
    allE = frozenset((i, j) for i in range(n) for j in range(i + 1, n))
    cliques = []
    for s, cost in ((6, 3), (5, 2)) + (((7, c7),) if c7 <= 5 else ()):
        for S in itertools.combinations(range(n), s):
            cliques.append((cost, frozenset((S[i], S[j]) for i in range(s) for j in range(i + 1, s))))
    best = [None, None]
    t0 = time.time()
    seen = set()

    def rec(E, cost, start, used):
        if time.time() - t0 > time_limit:
            return
        key = E
        if key in seen:
            return
        seen.add(key)
        if len(E) <= 40:
            rest, rtiles = c4_decompose(E, return_tiles=True)
        else:
            Es = sorted(E)
            rest, rtiles = (len(E) + 1) // 2, [("pair", frozenset(Es[i:i + 2])) for i in range(0, len(Es), 2)]
        total = cost + rest
        if best[0] is None or total < best[0]:
            best[0], best[1] = total, [("K%d" % len({v for e in cliques[k][1] for v in e}), cliques[k][1]) for k in used] + rtiles
        for k in range(start, len(cliques)):
            c, Q = cliques[k]
            if Q <= E:
                rec(E - Q, cost + c, k + 1, used + [k])

    rec(allE, 0, 0, [])
    return best[0], best[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nmax", type=int)
    ap.add_argument("--c7", type=int, default=6)
    ap.add_argument("--time", type=float, default=60)
    args = ap.parse_args()
    for n in range(4, args.nmax + 1):
        t0 = time.time()
        b, used = best_tiling(n, args.c7, args.time)
        desc = ", ".join(t for t, _ in used if t.startswith("K"))
        print(f"n={n:2d}: tiling bound {b:3d}   ({desc or 'no cliques'}; leftover by C4/pairs)   ratio {b/n**2:.4f}   [{time.time()-t0:.1f}s]", flush=True)


if __name__ == "__main__":
    main()

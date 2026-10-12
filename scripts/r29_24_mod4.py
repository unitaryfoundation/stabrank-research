"""Round 29 route 24 (referee of S0182): exact checks on S_n = {|x| = 1 mod 4}.
(a) the depth-0 rank-2 decompositions of 1_{S_n} for n = 3..6 from the route file;
(b) |S_n| and m(S_n) (largest flat inside S_n) for n = 3..9 (n = 9 with a cap);
(c) the bound |S_n| >= 2^(m+2) for n >= 7.
Usage: uv run --with numpy python scripts/r29_24_mod4.py"""
import itertools
from r26_04_amax import is_stabilizer, popcount


def S(n):
    return [x for x in range(1 << n) if popcount(x) % 4 == 1]


def e(*idx):  # e(1,2,3) = e_{123}, coordinates 1-based, bit i-1
    return sum(1 << (i - 1) for i in idx)


def flat(x0, dirs):
    pts = set()
    for k in range(len(dirs) + 1):
        for c in itertools.combinations(dirs, k):
            y = x0
            for d in c:
                y ^= d
            pts.add(y)
    return pts


def check_decomp(n, pieces):
    """pieces: list of (support set, phase dict exponent mod 4); coefficients 1."""
    tot = {}
    for sup, ph in pieces:
        assert is_stabilizer(sorted(sup), {x: ph(x) % 4 for x in sup}), "not a stabilizer piece"
        for x in sup:
            tot[x] = tot.get(x, 0) + [1, 1j, -1, -1j][ph(x) % 4]
    sup_t = {x for x, v in tot.items() if abs(v) > 1e-12}
    vals_ok = all(abs(tot[x] - 1) < 1e-12 for x in sup_t)
    return sup_t == set(S(n)) and vals_ok


one = lambda n: (1 << n) - 1
dec = {
    3: [({e(1), e(2)}, lambda x: 0), ({e(3)}, lambda x: 0)],
    4: [({e(1), e(2)}, lambda x: 0), ({e(3), e(4)}, lambda x: 0)],
    5: [({e(1), e(2), e(3), e(1, 2, 3)}, lambda x: 2 * (x == e(1, 2, 3))),
        ({e(4), e(5), one(5), e(1, 2, 3)}, lambda x: 0)],
    6: [(flat(e(1), [one(6), e(1, 2), e(1, 3)]), lambda x: 2 * (x in (e(1, 2, 3), e(4, 5, 6)))),
        (flat(e(4), [one(6), e(4, 5), e(4, 6)]), lambda x: 0)],
}
for n, pcs in dec.items():
    A = [p[0] for p in pcs]
    print("n=%d depth-0 decomposition valid: %s  |A_j| = %s  |C| = %d"
          % (n, check_decomp(n, pcs), [len(a) for a in A], len(A[0] & A[1])))


def largest_flat(Sset, cap=None):
    """largest k with an affine k-flat inside Sset (DFS over directions, x0 fixed)."""
    best = 0
    pts = sorted(Sset)
    for x0 in pts:
        diffs = sorted({y ^ x0 for y in pts if y != x0})

        def grow(F, dirs, start):
            nonlocal best
            best = max(best, len(dirs))
            if cap is not None and best >= cap:
                return
            for i in range(start, len(diffs)):
                d = diffs[i]
                if (x0 ^ d) in F:
                    continue
                G = F | {y ^ d for y in F}
                if G <= Sset:
                    grow(G, dirs + [d], i + 1)
        grow({x0}, [], 0)
    return best


for n in range(3, 9):
    Sn = set(S(n))
    m = largest_flat(Sn, cap=(n // 2 + 1))
    print("n=%d |S_n|=%d m(S_n)=%d floor(n/2)=%d 2^(m+2)=%d  |S|>=2^(m+2): %s"
          % (n, len(Sn), m, n // 2, 2 ** (m + 2), len(Sn) >= 2 ** (m + 2)))

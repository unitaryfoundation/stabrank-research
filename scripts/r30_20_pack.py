"""r30_20_pack.py -- round 30 route 20: check the K_5 packing of S1925 at n = 21 (PG(2,4)).

Blocks = lines of PG(2,4); on each block V the D^5_2 cell (1/2)(1_E - (-1)^{e_2} 1_E), E = even
subsets of V.  Checks (sparse, exact in halves): sum = 1_{Lambda_2} on F_2^21, M = 42 = C(21,2)/5,
every 2-set in exactly one block, deep multiplicity m_W(0) = 42 and m_W(x) <= 2 for x != 0.
Usage: r30_20_pack.py
"""
from itertools import combinations, product
from collections import Counter, defaultdict

EXP = [1, 2, 3]            # GF(4) = {0,1,w,w^2} as 0,1,2,3; w^0=1, w^1=2, w^2=3, addition = xor
LOG = {1: 0, 2: 1, 3: 2}


def mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[(LOG[a] + LOG[b]) % 3]


def normalised():
    out = []
    for v in product(range(4), repeat=3):
        if any(v) and v[[i for i in range(3) if v[i]][0]] == 1:
            out.append(v)
    return out


pts = normalised()
assert len(pts) == 21
blocks = []
for L in pts:
    blk = [j for j, p in enumerate(pts) if mul(L[0], p[0]) ^ mul(L[1], p[1]) ^ mul(L[2], p[2]) == 0]
    blocks.append(blk)
assert len(blocks) == 21 and all(len(b) == 5 for b in blocks)
pair = Counter(pr for b in blocks for pr in combinations(b, 2))
assert len(pair) == 210 and set(pair.values()) == {1}, "not a 2-(21,5,1) design"

acc = defaultdict(int)       # value * 2
mW = Counter()
M = 0
for b in blocks:
    for piece in (0, 1):
        M += 1
        for r in range(0, 6, 2):
            for sub in combinations(b, r):
                x = sum(1 << j for j in sub)
                sign = 1 if piece == 0 else -((-1) ** (r * (r - 1) // 2))
                acc[x] += sign       # coefficient 1/2 times phase, recorded doubled
                mW[x] += 1           # both pieces have coefficient +-1/2, valuation -2: deep
ok = all((v == 2) == (bin(x).count("1") == 2) and v in (0, 2) for x, v in acc.items())
lay = sum(1 for x, v in acc.items() if v == 2)
print("M =", M, " C(21,2)/5 =", 210 // 5, " identity on supports:", ok, " layer points hit:", lay)
print("m_W(0) =", mW[0], " max m_W off 0 =", max(v for x, v in mW.items() if x),
      " points with m_W = 2:", sum(1 for x, v in mW.items() if x and v == 2))

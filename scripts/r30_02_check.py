"""Round 30 route 02: exact checks of Lemma 1.0, Theorem 1.1 and Corollary 1.3
(attacks/round30-structure/02-flat-layer-stability.md) on random structured flats.

A flat is A = {x : Hx = b}, columns of H stored as ints. Swap classes of A are the
groups of equal columns (zero columns = free class). Usage: r30_02_check.py TRIALS SEED
"""
import sys, random, itertools
from math import comb

def rank_and_pivots(cols, order):
    basis = {}  # leading bit -> vector
    piv = []
    for a in order:
        v = cols[a]
        while v:
            hb = v.bit_length() - 1
            if hb in basis:
                v ^= basis[hb]
            else:
                basis[hb] = v; piv.append(a); break
    return len(piv), piv

def D(d, k):
    return sum(comb(d, j) for j in range(0, k + 1)) if k >= 0 else 0

def trial(rng):
    n = rng.randint(6, 14); c = rng.randint(1, min(8, n - 1)); k = rng.randint(1, 4)
    mode = rng.random()
    if mode < 0.15 and (1 << c) - 1 >= n:      # Hamming-like: distinct nonzero columns
        cols = rng.sample(range(1, 1 << c), n)
    else:
        p = rng.randint(1, min(1 << c, n))
        pal = [rng.randrange(1 << c) for _ in range(p)]
        cols = [rng.choice(pal) for _ in range(n)]
    r, _ = rank_and_pivots(cols, list(range(n)))
    d = n - r
    if d < k:
        return None
    x0 = rng.randrange(1 << n)
    b = 0
    for a in range(n):
        if x0 >> a & 1: b ^= cols[a]
    order = list(range(n)); rng.shuffle(order)
    _, piv = rank_and_pivots(cols, order)      # B^c = pivots, B = the rest
    Bset = set(range(n)) - set(piv)
    classes = {}
    for a in range(n): classes.setdefault(cols[a], []).append(a)
    sigma = max(len(v) for v in classes.values())
    layer = []
    for X in itertools.combinations(range(n), k):
        s = 0
        for a in X: s ^= cols[a]
        if s == b: layer.append(X)
    L = len(layer)
    out = {}
    off = sum(1 for X in layer if not set(X) <= Bset)
    out['lem10'] = off / D(d, k - 1)
    ext = (comb(k, 2) * sigma / d + sigma / (d - k + 1)) * comb(d, k)
    out['cor13'] = L / (D(d, k - 1) + ext)
    if sigma == 1:
        out['johnson'] = (L - off) / (comb(d, k - 1) / k)
    worst = 0.0
    for delta in [1.0 / d * t for t in range(1, d + 1)]:
        W = set()
        for v in classes.values():
            cb = [a for a in v if a in Bset]
            if len(cb) > delta * d: W |= set(cb)
        bad = sum(1 for X in layer if set(X) <= Bset and not set(X) <= W)
        bound = (comb(k, 2) + k * k) * delta * comb(d, k)
        worst = max(worst, bad / bound)
    out['thm11'] = worst
    return out

def main():
    T = int(sys.argv[1]); rng = random.Random(int(sys.argv[2]))
    mx = {}; cnt = 0
    for _ in range(T):
        o = trial(rng)
        if o is None: continue
        cnt += 1
        for key, v in o.items(): mx[key] = max(mx.get(key, 0.0), v)
    print('trials', cnt)
    for key in sorted(mx): print(key, 'max ratio (must be <= 1):', round(mx[key], 4))

if __name__ == '__main__':
    main()

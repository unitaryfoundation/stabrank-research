"""Small exact checks for the reconstruction. Pure Python, no spectral oracle."""
from collections import Counter, defaultdict
from itertools import product
from math import sqrt
from random import Random


def sign(x):
    return (-1) ** x.bit_count()


def perturbation(k, words, t, sector, decoders):
    """Apply the normalized contraction to CCZ plus complex noise for k <= 3."""
    n = 1 << k
    r = len(words).bit_length() - 1
    rng = Random(k)
    triples = list(product(range(n), repeat=3))
    noise = {q: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for q in triples}
    scale = 2**(-3*k) / sqrt(sum(abs(z)**2 for z in noise.values()))
    f = {(x, y, z): sign(x & y & z)/sqrt(n**3) + scale*noise[x, y, z]
         for x, y, z in triples}
    labels = list(product(range(n), repeat=2))
    u = defaultdict(complex)
    for buckets, assigned in decoders:
        for h, a in assigned.items():
            for x, y in buckets[h]:
                coeff = sum(sign(j & t) * f[x, y, z] for j, z in enumerate(words))
                coeff /= sqrt(len(words)) * n  # code and plus bras
                for b in range(n):
                    u[(b, b ^ x), a] += (2**((5*k-r)/2) * coeff * sign(y & b)/sqrt(n))
    def target(row, a):
        x, y = a
        b, c = row
        return sign(y & b)/sqrt(n) if (b ^ c) == x and a in sector else 0
    err = sqrt(sum(abs(u[i, a]-target(i, a))**2 for i in labels for a in labels))
    assert 0 < err <= len(decoders)*2**(-(k+r)/2)
    total = 0
    for i, j in product(labels, repeat=2):
        x = len(words)*sum(u[i, a]*u[j, a] for a in labels)
        for idx, d in enumerate(words[1:], 1):
            mask = (j[0] ^ j[1]) & d
            if (j[0] ^ mask, j[1] ^ mask) == i:
                x -= sign(idx & t)
        total += abs(x - int(i == j))**2
    assert sqrt(total) <= len(words)*(2*err + err**2)
    print(f"  complex perturbation: U error {err:.6g}, identity error {sqrt(total):.6g}")


def run(k, basis):
    rng = Random(20261213 + k)
    n = 1 << k
    r = len(basis)
    words = [0]
    for b in basis:
        words += [d ^ b for d in words]
    assert len(set(words)) == 1 << r
    labels = list(product(range(n), repeat=2))
    sectors = defaultdict(list)
    for x, y in labels:
        # Fourier contraction of the CCZ sign table, independently of Bell columns
        for t in range(1 << r):
            v = sum(sign(j & t) * sign(d & x & y) for j, d in enumerate(words))
            assert v == (1 << r) * all(sign(b & x & y) == sign(t & (1 << i))
                                       for i, b in enumerate(basis))
            if v:
                sectors[t].append((x, y))
    assert len(sectors) == 1 << r and sum(map(len, sectors.values())) == n*n
    ell = 2*k-r+1
    t_min = min(sectors, key=lambda t: len(sectors[t]))
    assert len(sectors[t_min]) <= 1 << (2*k-r)
    for t, sector in sectors.items():
        # W = sqrt(2^k) U in unnormalised integer coordinates
        gram, swap = Counter(), Counter()
        for x, y in sector:
            for a, b in labels:
                gram[(a, a ^ x, b, b ^ x)] += (1 << r)*sign((a ^ b) & y)
        for j, d in enumerate(words):
            for a, b in labels:
                mask = d & (a ^ b)
                swap[(a ^ mask, b ^ mask, a, b)] += n*sign(j & t)
        assert all(gram[q] == swap[q] for q in set(gram) | set(swap))
    sector = sectors[t_min]
    recovered, collisions, decoders = {}, 0, []
    for _ in range(2*k+1):
        rows = [rng.randrange(n*n) for _ in range(ell)]
        buckets = defaultdict(list)
        for x, y in sector:
            h = tuple(sign(row & (x*n+y)) for row in rows)
            buckets[h].append((x, y))
        assigned = {}
        for h, bucket in buckets.items():
            if len(bucket) != 1:
                collisions += 1
                continue
            x, y = bucket[0]
            if (x, y) not in recovered:
                assigned[h] = (x, y)
                recovered[x, y] = {(a, a ^ x): sign(y & a) for a in range(n)}
        decoders.append((buckets, assigned))
    assert set(recovered) == set(sector)
    print(f"k={k}, r={r}, all {1<<r} projectors exact, "
          f"{len(recovered)} decoded columns, {collisions} collision buckets discarded")
    if k <= 3:
        perturbation(k, words, t_min, sector, decoders)


if __name__ == "__main__":
    for case in [(2, [3]), (3, [3, 5]), (4, [3, 5, 9]), (5, [7, 25, 30 ^ 1])]:
        run(*case)

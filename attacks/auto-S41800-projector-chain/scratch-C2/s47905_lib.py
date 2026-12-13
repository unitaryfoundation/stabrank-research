"""Referee C2, S47905: common objects. Pure Python.
Labels a = (x << k) | y with x, y in F_2^k. Row index of a 2^{2k} x 2^{2k} matrix = (p << k) | q."""
import itertools, random


def par(v):
    return bin(v).count("1") & 1


class Setup:
    def __init__(self, k, gens):
        self.k, self.gens, self.r = k, gens, len(gens)
        self.n, self.N = 1 << k, 1 << (2 * k)
        self.ell, self.J, self.M = 2 * k - self.r + 1, 2 * k + 1, 1 << (2 * k - self.r)
        # D as dict d -> coefficient tuple over the generators
        self.D = {}
        for co in itertools.product((0, 1), repeat=self.r):
            d = 0
            for c, g in zip(co, gens):
                if c:
                    d ^= g
            self.D[d] = co
        assert len(self.D) == 1 << self.r, "generators dependent"
        self.hyp = sum(2.0 ** (-bin(d).count("1")) for d in self.D if d)
        # character key of label a: bits (g . (x*y)) over the generators
        self.key = [tuple(par(g & (a >> k) & a) for g in gens) for a in range(self.N)]
        self.sectors = {}
        for a in range(self.N):
            self.sectors.setdefault(self.key[a], []).append(a)
        self.sig_key = min(sorted(self.sectors), key=lambda t: len(self.sectors[t]))
        self.S = self.sectors[self.sig_key]

    def sigma(self, d, key=None):
        key = self.sig_key if key is None else key
        return -1 if sum(c * t for c, t in zip(self.D[d], key)) & 1 else 1

    def chi(self, a, d):  # eigenvalue of S_d on B_a
        return -1 if par(d & (a >> self.k) & a) else 1

    def bell(self, a):
        k, n = self.k, self.n
        x, y = a >> k, a & (n - 1)
        v = [0.0] * self.N
        for b in range(n):
            v[(b << k) | (b ^ x)] = (-1.0 if par(b & y) else 1.0) / n ** 0.5
        return v

    def swap_index(self, d, idx):  # S_d |p,q> = |p',q'>
        k, n = self.k, self.n
        p, q = idx >> k, idx & (n - 1)
        return (((p & ~d) | (q & d)) << k) | ((q & ~d) | (p & d))

    def rand_hash(self, rng):
        return [rng.getrandbits(2 * self.k) for _ in range(self.ell)]

    @staticmethod
    def h(masks, a):
        return sum(par(m & a) << i for i, m in enumerate(masks))

    def assign(self, hs):
        """label -> first hash isolating it inside S; None if some label is never isolated."""
        asg = {}
        tables = []
        for masks in hs:
            cnt = {}
            for a in self.S:
                cnt[self.h(masks, a)] = cnt.get(self.h(masks, a), 0) + 1
            tables.append(cnt)
        for a in self.S:
            for j, masks in enumerate(hs):
                if tables[j][self.h(masks, a)] == 1:
                    asg[a] = j
                    break
            else:
                return None
        return asg

    def draw(self, rng):
        """J uniform hashes conditioned on isolation (rejection). Returns hs, asg, rejected count."""
        rej = 0
        while True:
            hs = [self.rand_hash(rng) for _ in range(self.J)]
            asg = self.assign(hs)
            if asg is not None:
                return hs, asg, rej
            rej += 1

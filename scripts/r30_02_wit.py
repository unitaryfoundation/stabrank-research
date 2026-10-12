"""Round 30 route 02: swap classes, layer density and Young invariance of the phases of the
pieces of the known Dicke witnesses (S0726, S0765). LAPTOP ONLY: reads the private witness
files through scripts/r29_06_layer.py and prints only numbers.
For each term s = tau 1_A: d = dim A, L = |A cap Lambda_k|, rho = L / binom(d,k),
sigma = largest swap class (a~b iff e_a+e_b in A_0; free class = {a : e_a in A_0}),
bound = Corollary 1.3, inv = transpositions (a0 a) inside classes that fix s / tested.
Usage: r30_02_wit.py CELL [CELL ...] | all
"""
import os, sys
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_06_layer import CELLS, ORDER, ROOT, parse_lean, parse_json, term_vector  # noqa: E402

def in_span(rows, v):
    basis = {}
    for r in rows:
        while r:
            hb = r.bit_length() - 1
            if hb in basis: r ^= basis[hb]
            else: basis[hb] = r; break
    while v:
        hb = v.bit_length() - 1
        if hb not in basis: return False
        v ^= basis[hb]
    return True

def swap(x, a, b):
    if ((x >> a) ^ (x >> b)) & 1: x ^= (1 << a) | (1 << b)
    return x

def analyse(name):
    k, path = CELLS[name]
    path = os.path.join(ROOT, path)
    n, terms, coeffs = (parse_json if path.endswith(".json") else parse_lean)(path)
    print("cell %s n=%d k=%d M=%d" % (name, n, k, len(terms)))
    for j, t in enumerate(terms):
        d, x0, W, Q, l = t
        rows = [sum(int(W[r][i]) << i for i in range(n)) for r in range(d)]
        s = term_vector(n, *t)
        supp = [x for x in range(1 << n) if s[x] >= 0]
        L = sum(1 for x in supp if bin(x).count("1") == k)
        free = [a for a in range(n) if in_span(rows, 1 << a)]
        cls, seen = [], set(free)
        if free: cls.append(free)
        for a in range(n):
            if a in seen: continue
            c = [a] + [b for b in range(a + 1, n) if b not in seen
                       and in_span(rows, (1 << a) | (1 << b))]
            seen |= set(c); cls.append(c)
        sig = max(len(c) for c in cls)
        if d >= k:
            bnd = sum(comb(d, i) for i in range(k)) + \
                (comb(k, 2) * sig / d + sig / (d - k + 1)) * comb(d, k)
            rho = L / comb(d, k)
        else:
            bnd, rho = 2 ** d, float('nan')
        tested = inv = 0
        par = list(range(n))
        def find(u):
            while par[u] != u: u = par[u]
            return u
        for c in cls:
            for ia in range(len(c)):
                for a in c[ia + 1:]:
                    if all(s[swap(x, c[ia], a)] == s[x] for x in supp):
                        par[find(a)] = find(c[ia])
            for a in c[1:]:
                tested += 1
                if all(s[swap(x, c[0], a)] == s[x] for x in supp): inv += 1
        comp = {}
        for a in range(n): comp.setdefault(find(a), []).append(a)
        psz = sorted((len(v) for v in comp.values() if len(v) > 1), reverse=True)
        if BLOCKS:
            psz = sorted((tuple(v) for v in comp.values() if len(v) > 1), key=len, reverse=True)
        sizes = sorted((len(c) for c in cls if len(c) > 1), reverse=True)
        print("  t%-2d d=%d L=%d rho=%.3f sigma=%d classes>1=%s bound=%.1f inv=%d/%d phase-orbits>1=%s"
              % (j, d, L, rho, sig, sizes, bnd, inv, tested, psz))
        assert L <= bnd + 1e-9

if __name__ == "__main__":
    names = sys.argv[1:]
    BLOCKS = "--blocks" in names
    names = [m for m in names if m != "--blocks"]
    if names == ["all"]: names = ORDER + ["D92", "D102"]
    for nm in names: analyse(nm)

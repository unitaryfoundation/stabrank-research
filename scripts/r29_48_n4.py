"""Route 48: sample of the rank-4 spans of T^4 with own code.  Sources: (a) the three products of the
n=2 decomposition, (b) all lifts through Pi_{+X} on the last qubit of the 16 decompositions of T^3
(one term in the X=-1 eigenspace), (c) closure of (a),(b) under <C_i, qubit swaps, S^{(x)4} o conj>.
Exact invariants on every span found.  usage (watchdog): scripts/r29_48_n4.py
"""
import collections, time
from r29_48_span import *
from r29_48_n3 import search

n = 4; NN = 16
w = np.exp(1j * np.pi / 4)


def ccode(code):
    nz = [x for x, c in enumerate(code) if c >= 0]
    return tuple(-1 if c < 0 else (c - code[nz[0]]) % 4 for c in code)


def fkey(v):
    nz = np.flatnonzero(np.abs(v) > 1e-7)
    if len(nz) == 0:
        return None
    u = v / v[nz[0]]
    if np.any(np.abs(np.abs(u[nz]) - 1) > 1e-6):
        return None
    return tuple(-1 if abs(z) < 1e-7 else int(np.round(np.angle(z) / (np.pi / 2))) % 4 for z in u)


def gens():
    def C(i):
        return lambda s: ccode([-1 if s[x ^ (1 << i)] < 0 else (s[x ^ (1 << i)] + 3 * ((x ^ (1 << i)) >> i & 1)) % 4
                                for x in range(NN)])

    def swap(i, j):
        def p(x):
            bi, bj = x >> i & 1, x >> j & 1
            return x ^ ((bi ^ bj) << i) ^ ((bi ^ bj) << j)
        return lambda s: ccode([s[p(x)] for x in range(NN)])
    K = lambda s: ccode([-1 if s[x] < 0 else (-s[x] + pc(x)) % 4 for x in range(NN)])
    return [C(i) for i in range(n)] + [swap(i, i + 1) for i in range(n - 1)] + [K]


def lifts(allst4, D4, allst3):
    S3 = np.array([cplx(c) for c in allst3]); S3n = S3 / np.linalg.norm(S3, axis=1)[:, None]
    D3 = {c: j for j, c in enumerate(allst3)}
    fib = collections.defaultdict(list)
    for i, c in enumerate(allst4):
        v = cplx(c); q = v[0::2] + v[1::2]; key = fkey(q)  # last qubit = bit 0
        if key is not None and key in D3:
            j = D3[key]; fib[j].append((i, q[np.flatnonzero(np.abs(q) > 1e-7)[0]]))  # q = mu * code3
    t3 = np.array([w ** pc(x) for x in range(8)]); t4 = np.array([w ** pc(x) for x in range(NN)])
    out = []
    for tr in search(allst3, 3):
        c = np.linalg.lstsq(np.stack([S3[j] for j in tr], 1), t3, rcond=None)[0]
        F = [fib[j] for j in tr]
        for (i0, m0) in F[0]:
            for (i1, m1) in F[1]:
                base = t4 - (1 + w) * (c[0] / m0 * cplx(allst4[i0]) + c[1] / m1 * cplx(allst4[i1]))
                for (i2, m2) in F[2]:
                    R = base - (1 + w) * c[2] / m2 * cplx(allst4[i2])
                    key = fkey(R)
                    if key is not None and key in D4:
                        out.append([allst4[i0], allst4[i1], allst4[i2], key])
    return out


def main():
    t0 = time.time()
    allst4 = gen_stab(n); allst3 = gen_stab(3); D4 = {c: j for j, c in enumerate(allst4)}
    Sn = np.array([cplx(c) for c in allst4]); Sn /= np.linalg.norm(Sn, axis=1)[:, None]
    rng = np.random.default_rng(1); full = [ccode([0] + list(rng.integers(0, 4, 7))) for _ in range(4000)]
    print("states", len(allst4), "distinct", len(set(allst4)), "; is_stab on 4000 random 3-qubit full-support"
          " mu4 patterns:", sum(is_stab(f) for f in full), "(expect about 4000/32 = 125)", flush=True)
    p0, p1 = (0, -1, -1, 1), (-1, 0, 0, -1)  # |00>+i|11>, |01>+|10> (bit 0 = first qubit here)
    seeds = []
    for perm in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        dec = []
        for a in (p0, p1):
            for b in (p0, p1):
                code = [-1] * NN
                for x in range(NN):
                    bits = [x >> k & 1 for k in range(n)]
                    ya = bits[perm[0]] | bits[perm[1]] << 1; yb = bits[perm[2]] | bits[perm[3]] << 1
                    if a[ya] >= 0 and b[yb] >= 0:
                        code[x] = (a[ya] + b[yb]) % 4
                dec.append(ccode(code))
        seeds.append(dec)
    lf = lifts(allst4, D4, allst3)
    print("product seeds:", len(seeds), " X-lift decompositions:", len(lf), " (%.0fs)" % (time.time() - t0), flush=True)
    spans = set()
    for dec in seeds + lf:
        if depth(list(dec), n) is None:
            continue
        spans.add(frozenset(ccode(r) for r in rays_of(list(dec), allst4, Sn)))
    print("distinct seed spans:", len(spans), flush=True)
    G = gens(); orbits = []; seen = set()
    for sp in sorted(spans, key=sorted):
        if sp in seen:
            continue
        orb = {sp}; fr = [sp]
        while fr:
            x = fr.pop()
            for g in G:
                y = frozenset(g(r) for r in x)
                if y not in orb:
                    orb.add(y); fr.append(y)
        seen |= orb; orbits.append(orb)
    print("orbits:", sorted(len(o) for o in orbits), " spans:", len(seen), flush=True)
    tot = collections.Counter(); emins = collections.Counter()
    for orb in sorted(orbits, key=len):
        rows = collections.Counter(); dd = collections.Counter()
        for sp in orb:
            rl = sorted(sp)
            basis = next(list(B) for B in itertools.combinations(rl, 4) if depth(list(B), n) is not None)
            rep, rays = analyze(basis, n, allst4, Sn)
            assert frozenset(ccode(r) for r in rays) == sp, "ray set not group-equivariant"
            rows[(rep["nrays"], tuple(rep["exps_pi"]), rep["emin"])] += 1; emins[rep["emin"]] += 1
            for B in itertools.combinations(rl, 4):
                r = depth(list(B), n)
                if r is not None:
                    dd[(r["d"], r["ep"], r["em"], r["delta"])] += 1; tot[r["d"]] += 1
        print("orbit size %d: (nrays, pi-exps, emin) %s; bases (d,e+,e-,delta) %s" % (len(orb), dict(rows), dict(dd)),
              flush=True)
    print("decompositions in sample:", sum(tot.values()), dict(tot), " e_min over spans:", dict(emins),
          " time %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()

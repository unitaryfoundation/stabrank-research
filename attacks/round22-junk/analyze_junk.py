"""Analyse junk vectors of 4-term junk-relaxed decompositions of T^5 with W = {2} (from junksearch -c).

Junk of a full decomposition: J = sum_a c_a s_a - T^5, restricted to the 10 weight-2 strings = edges of K_5.
We report J in units of -w^2, i.e. e(J) = J / (-w^2), so that "cluster vanishes on weight 2" <=> e = all-ones
(the D^5_2 indicator). Each restricted solution gives a product set of junk vectors (one extension per term).
Run: uv run --with numpy python analyze_junk.py sols_m5_w2.txt
"""
import sys, itertools, collections
import numpy as np

W8 = np.exp(1j * np.pi / 4)
LUT = np.array([0, 1, 1j, -1, -1j])
M = 5
EDGES = [x for x in range(1 << M) if bin(x).count('1') == 2]
U = [x for x in range(1 << M) if bin(x).count('1') != 2]
EDGE_NAME = ['%d%d' % tuple(i for i in range(M) if x >> i & 1) for x in EDGES]


def parse(path):
    sols, cur, term = [], None, None
    for line in open(path):
        p = line.split()
        if p[0] == 'SOL':
            cur = []; sols.append(cur)
        elif p[0] == 'TERM':
            term = {'idx': int(p[1]), 'c': complex(float(p[2]), float(p[3])), 'ext': []}
            cur.append(term)
        elif p[0] == 'U':
            term['u'] = np.array([int(v) for v in p[1:]])
        elif p[0] == 'E':
            f = int(p[1])
            term['ext'].append((1j) ** (-f) * LUT[np.array([int(v) for v in p[2:]])])
    return sols


PERMS = list(itertools.permutations(range(M)))


def permute_x(x, p):
    return sum(((x >> i) & 1) << p[i] for i in range(M))


EPERM = [[EDGES.index(permute_x(x, p)) for x in EDGES] for p in PERMS]


def canon_edge_fn(e, digits=6):
    """Canonical form of an edge function under S_5 (and a global phase: not applied, units fixed)."""
    best = None
    for pm in EPERM:
        v = np.empty(10, complex); v[pm] = e
        key = tuple(np.round(np.concatenate([v.real, v.imag]), digits) + 0.0)
        if best is None or key < best:
            best = key
    return best


def fmt(e):
    out = []
    for z in e:
        z = complex(np.round(z.real, 4) + 0.0, np.round(z.imag, 4) + 0.0)
        out.append(('%g' % z.real if abs(z.imag) < 1e-9 else '%s' % z).replace('(', '').replace(')', ''))
    return '[' + ', '.join(out) + ']'


UPERM = [[U.index(permute_x(x, p)) for x in U] for p in PERMS]


def canon_code(v):
    nz = np.flatnonzero(v)
    f = v[nz[0]] - 1
    out = v.copy()
    out[nz] = ((v[nz] - 1 - f) % 4) + 1
    return out


def sol_orbit_key(s):
    best = None
    for pm in UPERM:
        terms = []
        for t in s:
            v = np.empty_like(t['u']); v[pm] = t['u']
            terms.append(tuple(canon_code(v)))
        key = tuple(sorted(terms))
        if best is None or key < best:
            best = key
    return best


def main(path):
    raw = parse(path)
    # the file may hold several runs: dedupe by the set of term indices
    seen, sols = set(), []
    for s in raw:
        k = tuple(sorted(t['idx'] for t in s))
        if len(s) == 4 and all('u' in t for t in s) and k not in seen:
            seen.add(k); sols.append(s)
    print(f'{len(sols)} distinct restricted solutions ({len(raw)} records)')
    orbits = collections.Counter()
    reps = {}
    for s in sols:
        k = sol_orbit_key(s)
        orbits[k] += 1
        reps.setdefault(k, s)
    print(f'{len(orbits)} S_5-orbits of solutions; orbit hit counts: {sorted(orbits.values(), reverse=True)[:20]}')
    sols = list(reps.values())  # junk analysis on one representative per orbit
    target_W = W8 ** 2
    allJ = collections.Counter()
    per_sol_best = []
    ext_sizes = collections.Counter()
    support_hist = collections.Counter()
    for s in sols:
        # sanity: residual on U
        A = np.stack([LUT[t['u']] for t in s], axis=1)
        c = np.array([t['c'] for t in s])
        tU = W8 ** np.array([bin(x).count('1') for x in U])
        assert np.linalg.norm(A @ c - tU) < 1e-8
        ext_sizes[tuple(sorted(len(t['ext']) for t in s))] += 1
        choices = [t['ext'] for t in s]
        n = np.prod([len(ch) for ch in choices])
        if n > 200000:
            rng = np.random.default_rng(0)
            combos = (tuple(ch[rng.integers(len(ch))] for ch in choices) for _ in range(200000))
        else:
            combos = itertools.product(*choices)
        best = None
        for combo in combos:
            J = sum(t['c'] * e for t, e in zip(s, combo)) - target_W
            e = J / (-target_W)
            key = canon_edge_fn(e)
            allJ[key] += 1
            supp = int((np.abs(e) > 1e-9).sum())
            if best is None or supp < best[0]:
                best = (supp, e)
        per_sol_best.append(best)
        support_hist[best[0]] += 1
    print('term extension-count patterns:', dict(ext_sizes))
    print('min junk support per solution (histogram):', dict(sorted(support_hist.items())))
    print(f'{len(allJ)} distinct junk edge-functions up to S_5 (units of -w^2)')
    ones = canon_edge_fn(np.ones(10))
    print('D_2-type junk (all ones, i.e. cluster = 0 on weight 2) achieved:', ones in allJ)
    # the smallest-support junk vectors
    keys = sorted(allJ, key=lambda k: (int((np.abs(np.array(k[:10]) + 1j * np.array(k[10:])) > 1e-9).sum()), k))
    print('smallest-support junk (edges ' + ' '.join(EDGE_NAME) + '):')
    for k in keys[:15]:
        e = np.array(k[:10]) + 1j * np.array(k[10:])
        print(f'  supp {int((np.abs(e) > 1e-9).sum()):2d}  x{allJ[k]:<5d} {fmt(e)}')
    # linear span of all junk vectors (in edge space, 10-dim)
    Jmat = np.array([np.array(k[:10]) + 1j * np.array(k[10:]) for k in allJ])
    print('span dimension of canonical junk vectors:', np.linalg.matrix_rank(Jmat, tol=1e-6))


if __name__ == '__main__':
    main(sys.argv[1])

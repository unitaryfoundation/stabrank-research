"""r29_49_prep.py -- referee route 49: 4-qubit rays, target a = u' x u', its monomial symmetry
group H = G x| D, H-orbits of rays, representatives s1 meeting supp a; writes the C input.
Index: x = x0 + 2 x1 + 4 x2 + 8 x3, a = 1_{x0 x1 = 0 = x2 x3}.
Usage: python r29_49_prep.py OUT.txt OUT.npz
"""
import sys
import itertools
import numpy as np
from r29_49_lib import stab_rays, ray_index, normalise


def bit(x, j):
    return (x >> j) & 1


def amap(cols, t, x):
    y = t
    for j in range(4):
        if bit(x, j):
            y ^= cols[j]
    return y


def rank2(vs):
    rows, r = list(vs), 0
    basis = []
    for v in rows:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def main():
    rays = stab_rays(4)
    idx = ray_index(rays)
    a = np.array([1 if (bit(x, 0) * bit(x, 1) == 0 and bit(x, 2) * bit(x, 3) == 0) else 0
                  for x in range(16)])
    S = set(int(x) for x in np.nonzero(a)[0])
    G = []
    for cols in itertools.product(range(1, 16), repeat=4):
        if rank2(cols) < 4:
            continue
        for t in range(16):
            if {amap(cols, t, x) for x in S} == S:
                G.append([amap(cols, t, x) for x in range(16)])
    print('|G| (AGL(4,2)-stabiliser of supp a) =', len(G))
    # D: diagonal Clifford phases equal to 1 on supp a: (-1)^{c1 x0x1 + c2 x2x3}
    ph = [np.array([2 * (bit(x, 0) * bit(x, 1)) for x in range(16)]),
          np.array([2 * (bit(x, 2) * bit(x, 3)) for x in range(16)])]
    gens = []
    for g in G:
        inv = np.argsort(g)                      # (g.v)[g(x)] = v[x]  =>  (g.v)[y] = v[g^-1 y]
        gens.append(('perm', inv))
    gens += [('phase', p) for p in ph]
    parent = list(range(len(rays)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for kind, g in gens:
        if kind == 'perm':
            img = rays[:, g]
        else:
            img = np.where(rays >= 0, (rays + g[None, :]) % 4, -1).astype(np.int8)
        img = normalise(img)
        for k in range(len(rays)):
            j = idx[img[k].tobytes()]
            ra, rb = find(k), find(j)
            if ra != rb:
                parent[max(ra, rb)] = min(ra, rb)
    roots = np.array([find(k) for k in range(len(rays))])
    orb = sorted(set(roots.tolist()))
    meets = (rays[:, a == 1] >= 0).any(axis=1)
    reps = [r for r in orb if meets[r]]
    assert all(meets[roots == r].all() or not meets[roots == r].any() for r in orb)
    print('H-orbits on rays:', len(orb), ' meeting supp a:', len(reps))
    with open(sys.argv[1], 'w') as f:
        f.write('%d %d\n' % (len(rays), len(reps)))
        for r in rays:
            f.write(' '.join(str(int(c)) for c in r) + '\n')
        f.write(' '.join(str(int(v)) for v in a) + '\n')
        f.write(' '.join(str(r) for r in reps) + '\n')
    np.savez(sys.argv[2], rays=rays, a=a, G=np.array(G), roots=roots, reps=np.array(reps))


if __name__ == '__main__':
    main()

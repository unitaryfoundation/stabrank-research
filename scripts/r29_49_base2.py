"""r29_49_base2.py -- referee route 49, part 2 of the base: the 4-term decompositions of
u' x u = [a | b] (5 qubits, order x0 x1 y0 y1 y2).  A3: lifts of the decompositions of a in
the 4-dim spans (own lift); A1: a 3-term decomposition of a lifted plus a piece (0 | v4);
A2: four nonzero 0-slices in a 3-span with 3 rays (one ray twice).  Exhaustive, exact.
Usage: python3 -u r29_49_base2.py PREP.npz BASE.pkl OUT.pkl NPROC"""
import sys
import time
import pickle
from math import lcm
from fractions import Fraction as Fr
from multiprocessing import Pool
import numpy as np
from r29_49_lib import ray_index
from r29_49_lift import lift, attach, pauli_images, image_codes
from r29_49_chain import target

S = {}
CU = np.array([1, 1j, -1, -1j, 0])


def cplx(codes):
    return CU[codes.astype(np.int64)]


def init(rays, B):
    S['rays'], S['B'] = rays, B


def work(item):
    q, c = item
    sols, nf = lift(c, S['rays'][list(q)], S['B'])
    return [attach(c, S['rays'][list(q)], vs, 0) for vs in sols], nf


def orbit_set(u):
    """the 65 vectors {0} u {i^k P u} as codes (assert distinct)."""
    N = len(u)
    w = np.random.default_rng(1).integers(1, 1000, N)
    _, _, al, zz = pauli_images(u, w, w)
    out = [np.full(N, -1, np.int8)] + [image_codes(u, int(a), int(z), k)
                                       for a, z in zip(al, zz) for k in range(4)]
    assert len({o.tobytes() for o in out}) == 1 + 4 * N
    return np.array(out)


def gauss(z, D):
    """complex Gaussian integer z / D as a Gaussian rational."""
    return (Fr(int(round(z.real)), D), Fr(int(round(z.imag)), D))


def to_codes(V):
    out = np.full(V.shape, -1, np.int8)
    for k, z in enumerate((1, 1j, -1, -1j)):
        out[np.abs(V - z) < 1e-9] = k
    return out


def scale(c):
    D = lcm(*[x[0].denominator for x in c], *[x[1].denominator for x in c])
    return D, [complex(int(x[0] * D), int(x[1] * D)) for x in c]


def case_a1(q, c, rays, idx, B):
    """pieces (u_j | v_j), j = 1..3, plus (0 | v4)."""
    D, C = scale(c)
    O = [cplx(orbit_set(rays[j])) for j in q]
    I = np.indices((65, 65, 65)).reshape(3, -1).T
    R = D * B[None, :] - (C[0] * O[0][I[:, 0]] + C[1] * O[1][I[:, 1]] + C[2] * O[2][I[:, 2]])
    nz = np.abs(R) > 0.5
    ok = nz.any(axis=1)
    f = R[np.arange(len(R)), np.argmax(nz, axis=1)]
    G = R * np.conj(f)[:, None]
    n2 = np.abs(f) ** 2
    unit = (np.abs(G) < 0.5) | (np.abs(np.abs(G) - n2[:, None]) < 0.5)
    ok &= unit.all(axis=1)
    out = []
    for t in np.nonzero(ok)[0]:
        v4 = to_codes(R[t] / f[t])
        if not np.allclose(cplx(v4), R[t] / f[t]) or v4.tobytes() not in idx:
            continue
        vs = [to_codes(O[k][I[t, k]]) for k in range(3)]
        c4 = gauss(f[t], D)
        pieces = [np.concatenate([rays[j], v]) for j, v in zip(q, vs)]
        pieces.append(np.concatenate([np.full(16, -1, np.int8), v4]))
        out.append((list(c) + [c4], np.array(pieces)))
    return out


def case_a2(q, c, rays, B):
    """0-slices r_1, r_2, r_3, r_m (m repeated): pieces (r_m | v'), (r_m | v'')."""
    D, C = scale(c)
    O = [cplx(orbit_set(rays[j])) for j in q]
    out = []
    for m in range(3):
        ks = [k for k in range(3) if k != m]
        I = np.indices((65, 65)).reshape(2, -1).T
        base = D * B[None, :] - (C[ks[0]] * O[ks[0]][I[:, 0]] + C[ks[1]] * O[ks[1]][I[:, 1]])
        for i2 in range(65):
            R = base - C[m] * O[m][i2][None, :]
            Dl = O[m] - O[m][i2][None, :]
            for i1 in range(65):
                if i1 == i2:
                    continue
                d = Dl[i1]
                fx = int(np.argmax(np.abs(d) > 0.5))
                prop = np.abs(R * d[fx] - R[:, fx:fx + 1] * d[None, :]).max(axis=1) < 0.5
                for t in np.nonzero(prop)[0]:
                    lam = R[t, fx] / d[fx]               # = D c'
                    if abs(lam) < 1e-9 or abs(lam - C[m]) < 1e-9:
                        continue
                    out.append((m, t, i1, i2))
    return out


def main():
    prep = np.load(sys.argv[1])
    rays = prep['rays']
    idx = ray_index(rays)
    res = pickle.load(open(sys.argv[2], 'rb'))
    order = ['x0', 'x1', 'y0', 'y1', 'y2']
    T = target(order)
    assert (T[:16] == prep['a']).all()
    B = T[16:].astype(complex)
    S['rays'], S['B'] = rays, (T[16:], np.zeros(16, np.int64))
    Wspans, Wdec = res['W']
    print('3-spans containing a:', len(Wspans), [len(s) for s in Wspans],
          '3-term decompositions:', len(Wdec), flush=True)
    A1, A2 = [], []
    for q, c in Wdec.items():
        A1 += case_a1(q, c, rays, idx, B)
        A2 += case_a2(q, c, rays, B)
    print('A1:', len(A1), ' A2 (ordered (v\',v\'\') solutions):', len(A2), flush=True)
    Uspans, Udec = res['U']
    t0 = time.time()
    with Pool(int(sys.argv[4]), initializer=init, initargs=(S['rays'], S['B'])) as pool:
        out = pool.map(work, list(Udec.items()), chunksize=64)
    A3 = [d for r, _ in out for d in r]
    print('A3: decompositions of a in 4-spans %d, lifting %d, lifts %d, false hash matches %d, %.0f s'
          % (len(Udec), sum(1 for r, _ in out if r), len(A3), sum(nf for _, nf in out),
             time.time() - t0), flush=True)
    allde = A1 + A3
    keys = {frozenset(p.tobytes() for p in d[1]) for d in allde}
    Tc = T.astype(complex)
    for c, p in allde:                       # independent exact re-check of every decomposition
        tot = sum(complex(float(x[0]), float(x[1])) * cplx(v) for x, v in zip(c, p))
        assert np.abs(tot - Tc).max() < 1e-9
    print('TOTAL 4-term decompositions of u\' x u: %d (distinct %d): A1 %d, A2 %d, A3 %d'
          % (len(allde), len(keys), len(A1), len(A2), len(A3)), flush=True)
    pickle.dump({'order': order, 'decs': allde}, open(sys.argv[3], 'wb'))


if __name__ == '__main__':
    main()

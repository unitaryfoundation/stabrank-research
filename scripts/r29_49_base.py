"""r29_49_base.py -- referee route 49, part 1 of the base: from the C output, H-orbits of the
4-dim spans U (and 3-dim spans W) containing a, exact verification of every orbit
representative, all decompositions of a in every span (transported by H), pickled.
Usage: python3 -u r29_49_base.py PREP.npz OUT.pkl FILES..."""
import sys
import itertools
import pickle
import numpy as np
from r29_49_lib import ray_index, normalise, gvec, solve_exact, modvals, Q1, J1


def hmaps(rays, G):
    idx = ray_index(rays)
    ph = np.array([[2 * (((x >> 0) & (x >> 1) & 1) * c1 + ((x >> 2) & (x >> 3) & 1) * c2)
                    for x in range(16)] for c1 in (0, 1) for c2 in (0, 1)])
    maps, k0s = [], []
    for g in G:
        ginv = np.argsort(g)
        for p in ph:
            img = rays[:, ginv]
            img = np.where(img >= 0, (img + p[None, :]) % 4, -1).astype(np.int8)
            k0 = img[np.arange(len(img)), np.argmax(img >= 0, axis=1)]
            nimg = normalise(img)
            maps.append(np.array([idx[r.tobytes()] for r in nimg]))
            k0s.append(k0)
    return maps, k0s


def rank_mod(V):
    M = V.copy() % Q1
    r = 0
    for c in range(M.shape[1]):
        k = next((i for i in range(r, len(M)) if M[i, c]), None)
        if k is None:
            continue
        M[[r, k]] = M[[k, r]]
        M[r] = M[r] * pow(int(M[r, c]), -1, Q1) % Q1
        for i in range(len(M)):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % Q1
        r += 1
    return r


def decomps(S, rays, a, aval, RV):
    """all 4-subsets of S that are bases with all coefficients of a nonzero (exact)."""
    out = []
    for q in itertools.combinations(sorted(S), 4):
        V = RV[list(q)]
        if rank_mod(V) < 4 or any(rank_mod(np.vstack([V[[j for j in range(4) if j != i]], aval[None]])) < 4
                                  for i in range(4)):
            continue
        c = solve_exact([gvec(rays[j]) for j in q], gvec([0 if t else -1 for t in a]))
        assert c is not None and all(x != (0, 0) for x in c)
        out.append((q, c))
    return out


def decomps3(S, rays, a):
    out = []
    for q in itertools.combinations(sorted(S), 3):
        c = solve_exact([gvec(rays[j]) for j in q], gvec([0 if t else -1 for t in a]))
        if c is not None and all(x != (0, 0) for x in c):
            out.append((q, c))
    return out


def verify(s, dim, rays, a, RV, aval):
    """exact: the listed rays span a dim-space containing a; mod-p (exact by S1044): no
    other ray lies in it."""
    L = sorted(s)
    basis = []
    for r in L:
        if rank_mod(RV[basis + [r]]) > len(basis):
            basis.append(r)
    assert len(basis) == dim
    cols = [gvec(rays[j]) for j in basis]
    for r in L:
        assert solve_exact(cols, gvec(rays[r])) is not None
    assert solve_exact(cols, gvec([0 if t else -1 for t in a])) is not None
    M = RV[basis].copy()
    piv = []
    for i in range(dim):                     # RREF mod Q1 of the basis
        c = int(np.nonzero(M[i])[0][0])
        M[i] = M[i] * pow(int(M[i, c]), -1, Q1) % Q1
        for k in range(dim):
            if k != i and M[k, c]:
                M[k] = (M[k] - M[k, c] * M[i]) % Q1
        piv.append(c)
    X = RV.copy()
    for i, c in enumerate(piv):
        X = (X - X[:, c:c + 1] * M[i][None, :]) % Q1
    inside = np.nonzero(~X.any(axis=1))[0].tolist()
    assert inside == L, (len(inside), len(L))


PH = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def transport(decs, maps, k0s):
    out = {}
    for m, k0 in zip(maps, k0s):
        for q, c in decs:
            q2 = [int(m[j]) for j in q]
            c2 = [(x[0] * PH[k0[j]][0] - x[1] * PH[k0[j]][1], x[0] * PH[k0[j]][1] + x[1] * PH[k0[j]][0])
                  for x, j in zip(c, q)]
            o = sorted(range(len(q2)), key=lambda i: q2[i])
            span = None
            out.setdefault(tuple(q2[i] for i in o), [c2[i] for i in o])
    return out


def main():
    prep = np.load(sys.argv[1])
    rays, a, G = prep['rays'], prep['a'], prep['G']
    U, W, nl = set(), set(), 0
    files = sys.argv[3:]
    if len(files) == 2 and files[1].isdigit():          # PREFIX K -> PREFIX_k.out
        files = ['%s_%d.out' % (files[0], k) for k in range(int(files[1]))]
    for fn in files:
        for line in open(fn):
            t = line.split()
            s = frozenset(int(x) for x in t[2:])
            assert len(s) == int(t[1])
            (U if t[0] == 'U' else W).add(s)
            nl += 1
    print('lines', nl, 'distinct U', len(U), 'distinct W', len(W), flush=True)
    maps, k0s = hmaps(rays, G)
    res = {}
    RV = modvals(rays, Q1, J1)
    aval = modvals(np.where(a == 1, 0, -1), Q1, J1)
    for name, sets, dim in (('W', W, 3), ('U', U, 4)):
        seen, reps = set(), []
        for s in sorted(sets, key=sorted):
            if s not in seen:
                reps.append(s)
                seen |= {frozenset(m[list(s)].tolist()) for m in maps}
        assert sets <= seen
        print(name, 'H-orbits', len(reps), 'spans', len(seen), flush=True)
        for s in reps:
            verify(s, dim, rays, a, RV, aval)
        print(name, 'all orbit representatives verified exactly', flush=True)
        dec, nod, nods, sizes = {}, 0, 0, []
        for s in reps:
            ds = decomps(s, rays, a, aval, RV) if dim == 4 else decomps3(s, rays, a)
            orb = {frozenset(m[list(s)].tolist()) for m in maps}
            if not ds:
                nod += 1
                nods += len(orb)
                sizes.append(len(s))
            dec.update(transport(ds, maps, k0s))
        print(name, 'orbits WITHOUT a decomposition with all coefficients nonzero: %d (%d spans),'
              ' |Sigma| of their reps %s' % (nod, nods, sorted(sizes)), flush=True)
        withdec = {frozenset(q) for q in dec}
        print(name, 'decompositions of a (all spans)', len(dec), flush=True)
        res[name] = (sorted(sorted(s) for s in seen), dec)
    pickle.dump(res, open(sys.argv[2], 'wb'))


if __name__ == '__main__':
    main()

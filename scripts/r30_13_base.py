"""r30_13_base.py -- referee route 13: exhaustive complete lists of <= 3-term decompositions on
4 qubits by quotient grouping (own code, r30_13_lib only).
  sym OUT.pkl  : the 31 unions of layers t_S on 4 qubits (S_4 orbit reps for the first term)
  agl          : the AGL(4,2) classes of subsets of F_2^4 (chi <= 2 exhaustive; chi = 3 classes
                 with the setwise stabiliser in AGL(4,2) for the first term)
Rank 2: rays grouped by their projective image modulo t.  Rank 3: for each first ray s1 (orbit
representatives), rays grouped by their projective image modulo span(t, s1); every pair in a
group is solved exactly (r30_13_lib.make_dec).  Lists are closed under the symmetry group.
"""
import sys, os, time, pickle, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_13_lib import (all_rays, rkey, tvec, make_dec, check, dkey, summary, normalise)  # noqa


def plabels(images):
    """projective class label of every row; -1 for zero rows."""
    nrm = np.linalg.norm(images, axis=1)
    live = np.nonzero(nrm > 1e-9)[0]
    I = images[live]
    k = np.argmax(np.abs(I) > 1e-6, axis=1)
    I = I / I[np.arange(len(I)), k][:, None]
    sc = 3 * 2 ** 20
    enc = np.concatenate([np.rint(I.real * sc), np.rint(I.imag * sc)], axis=1).astype(np.int64)
    _, inv = np.unique(enc, axis=0, return_inverse=True)
    lab = -np.ones(len(images), np.int64)
    lab[live] = np.asarray(inv).ravel()
    return lab, live, np.asarray(inv).ravel()


def groups(images):
    lab, live, inv = plabels(images)
    order = np.argsort(inv, kind="stable")
    out, cur = [], []
    for j in order:
        if cur and inv[j] != inv[cur[-1]]:
            if len(cur) > 1:
                out.append([int(live[c]) for c in cur])
            cur = []
        cur.append(j)
    if len(cur) > 1:
        out.append([int(live[c]) for c in cur])
    return out


def act(dec, p):
    st = [s[p] for s in dec[0]]
    return st


def close(found, perms, t):
    out = {}
    for d in found:
        for p in perms:
            dd = make_dec(act(d, p), t)
            assert dd is not None
            out.setdefault(dkey(dd), dd)
    return out


def rank12(R, keys, t):
    if rkey(t) in keys:
        return 1, [make_dec([t], t)]
    proj = R - np.outer(R @ t.conj() / np.vdot(t, t).real, t)
    found = {}
    for g in groups(proj):
        for a, b in itertools.combinations(g, 2):
            d = make_dec([R[a], R[b]], t)
            if d is not None:
                found.setdefault(dkey(d), d)
    return (2, list(found.values())) if found else (None, [])


def orbit_reps(R, keys, perms):
    seen = np.zeros(len(R), bool)
    reps = []
    for i in range(len(R)):
        if seen[i]:
            continue
        reps.append(i)
        for p in perms:
            seen[keys[rkey(R[i][p])]] = True
    return reps


def rank3(R, keys, t, perms):
    found = {}
    for i in orbit_reps(R, keys, perms):
        s1 = R[i]
        Q, _ = np.linalg.qr(np.array([t, s1]).T)
        if np.linalg.matrix_rank(np.array([t, s1]), tol=1e-8) < 2:
            continue
        proj = R - (R @ Q.conj()) @ Q.T
        q1 = s1 / np.linalg.norm(s1)
        lab1 = plabels(R - np.outer(R @ q1.conj(), q1))[0]   # same class mod s1: dependent
        for g in groups(proj):
            for a, b in itertools.combinations(g, 2):
                if lab1[a] == lab1[b]:
                    continue
                d = make_dec([s1, R[a], R[b]], t)
                if d is not None:
                    found.setdefault(dkey(d), d)
    return list(close(list(found.values()), perms, t).values())


def qubit_perms(n):
    x = np.arange(1 << n)
    out = []
    for pi in itertools.permutations(range(n)):
        out.append(sum(((x >> pi[j]) & 1) << j for j in range(n)))
    return out


def full_list(R, keys, t, perms):
    r, decs = rank12(R, keys, t)
    if r is None:
        r, decs = 3, rank3(R, keys, t, perms)
        assert decs, "no 3-term decomposition"
    else:
        decs = list(close(decs, perms, t).values())
    for d in decs:
        check(d, t)
    return r, decs


if __name__ == "__main__" and sys.argv[1] == "combine":      # combine OUT part1 part2 ...
    out = {}
    for f in sys.argv[3:]:
        out.update(pickle.load(open(f, "rb")))
    pickle.dump(out, open(sys.argv[2], "wb"))
    print("combined", len(out), flush=True)

if __name__ == "__main__" and sys.argv[1] == "summ":       # summ BASE.pkl : re-summarise
    from collections import Counter
    for S, (r, decs) in sorted(pickle.load(open(sys.argv[2], "rb")).items(),
                               key=lambda z: (len(z[0]), sorted(z[0]))):
        t = tvec(4, S)
        for d in decs:
            check(d, t)
        nd, ns, emin, emax, prof = summary(decs, t)
        print("n=4 S=%s chi=%d decs=%d spans=%d e_min=%d e_max=%d (|Sigma|,e)=%s" % (
            sorted(S), r, nd, ns, emin, emax, sorted(Counter(prof).items())), flush=True)

if __name__ == "__main__" and sys.argv[1] == "sym":
    t0 = time.time()
    n = 4
    R = all_rays(n)
    keys = {rkey(s): i for i, s in enumerate(R)}
    print("rays", len(R), "distinct", len(keys), flush=True)
    perms = qubit_perms(n)
    out = {}
    K, I = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 0)
    allS = [S for k in range(1, n + 2) for S in itertools.combinations(range(n + 1), k)]
    for k, S in [(len(S), S) for S in allS[I::K]]:
        if True:
            t = tvec(n, S)
            r, decs = full_list(R, keys, t, perms)
            out[frozenset(S)] = (r, decs)
            nd, ns, emin, emax, prof = summary(decs, t)
            print("n=4 S=%s chi=%d decs=%d spans=%d e_min=%d e_max=%d prof=%s %.0fs" % (
                sorted(S), r, nd, ns, emin, emax, sorted(set(prof)), time.time() - t0),
                flush=True)
    pickle.dump(out, open(sys.argv[2], "wb"))
    print("wrote", sys.argv[2], flush=True)


def agl4():
    """all 322560 affine permutations x -> L(x)+b of F_2^4 as index arrays."""
    x = np.arange(16)
    lins = []
    for cols in itertools.product(range(1, 16), repeat=4):
        img = np.zeros(16, int)
        for j, c in enumerate(cols):
            img ^= ((x >> j) & 1) * c
        if len(set(img.tolist())) == 16:
            lins.append(img)
    return [L ^ b for L in lins for b in range(16)]


def classes4(gens):
    masks = np.arange(1 << 16)
    bits = (masks[:, None] >> np.arange(16)) & 1
    par = list(range(1 << 16))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for p in gens:
        img = (bits << p[None, :]).sum(axis=1)
        for a, b in zip(masks.tolist(), img.tolist()):
            ra, rb = find(a), find(b)
            if ra != rb:
                par[max(ra, rb)] = min(ra, rb)
    reps = sorted({find(a) for a in range(1 << 16)})
    return reps


if __name__ == "__main__" and sys.argv[1] == "agl":
    t0 = time.time()
    R = all_rays(4)
    keys = {rkey(s): i for i, s in enumerate(R)}
    G = agl4()
    print("rays", len(R), "|AGL(4,2)|", len(G), flush=True)
    x = np.arange(16)
    gens = [x ^ 1, x ^ (((x >> 0) & 1) << 1), x ^ (((x >> 1) & 1) ^ ((x >> 0) & 1)) * 3,
            ((x << 1) & 15) | (x >> 3)] + [G[k] for k in range(0, len(G), 4999)]
    reps = classes4(gens)
    print("classes", len(reps), flush=True)
    do3 = len(sys.argv) > 2 and sys.argv[2] == "with3"
    for m in reps:
        t = ((m >> x) & 1).astype(np.complex128)
        if m == 0:
            continue
        r, decs = rank12(R, keys, t)
        if r is None and do3:
            stab = [p for p in G if np.array_equal(t[p], t)]
            r, decs = 3, rank3(R, keys, t, stab)
        if r is None:
            print("class mask=%d size=%d chi=3 (no <=2-term decomposition)" % (
                m, int(t.real.sum())), flush=True)
            continue
        nd, ns, emin, emax, prof = summary(decs, t)
        print("class mask=%d size=%d chi=%d decs=%d spans=%d e_min=%d e_max=%d prof=%s %.0fs" % (
            m, int(t.real.sum()), r, nd, ns, emin, emax, sorted(set(prof)), time.time() - t0),
            flush=True)

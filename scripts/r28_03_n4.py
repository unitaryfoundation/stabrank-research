"""r28_03_n4.py -- round 28 route 03: 4-qubit 0/1 targets with chi >= 3 (the 11 AGL(4,2)-classes
found by r28_03_classes4.py): exact chi via complete span enumeration up to symmetry, and the
lattice data (|Sigma(V)|, a_max(V), e_min(V,t)) of every rank-attaining span found.

Symmetry: G = setwise stabilizer of S in AGL(4,2) acts on rays by coordinate permutation and
fixes t = 1_S, hence permutes rank-attaining spans and preserves all lattice data.  Every
rank-attaining V contains a ray meeting S, so s_1 may run over G-orbit representatives of the
rays meeting S; the spans found contain at least one representative of every G-orbit of spans
(counts are 'found', not orbit-expanded).

Usage: python3 scripts/r28_03_n4.py MASKS... [--maxM 3|4] [--s2max K]
  MASK = comma-separated support points (ints 0..15), e.g. 0,1,2,4,8
"""
import sys, time, itertools
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, exact_rank
from r28_03_spans import spans, lattice_data, agl_generators, target_of
from collections import Counter

N = 16


def full_agl():
    gens = agl_generators(4)
    G = {tuple(range(N))}
    frontier = [tuple(range(N))]
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                k = tuple(h[g[x]] for x in range(N))
                if k not in G:
                    G.add(k)
                    new.append(k)
        frontier = new
    return list(G)


def ray_keys(S):
    re = np.rint(S.real).astype(np.int64)
    im = np.rint(S.imag).astype(np.int64)
    code = np.zeros(re.shape, np.int64)
    code[re == 1] = 1
    code[im == 1] = 2
    code[re == -1] = 3
    code[im == -1] = 4
    w = 5 ** np.arange(N, dtype=np.int64)
    return code @ w


def normalise(S):
    first = np.argmax(np.abs(S) > 0.5, axis=1)
    S = S / S[np.arange(len(S)), first][:, None]
    return np.round(S.real) + 1j * np.round(S.imag)


def ray_perm(S, keys, order, g):
    """index permutation of rays induced by the coordinate permutation g (new[g[x]] = old[x])."""
    new = np.zeros_like(S)
    new[:, list(g)] = S
    new = normalise(new)
    k = ray_keys(new)
    pos = np.searchsorted(keys[order], k)
    ids = order[pos]
    assert (keys[ids] == k).all()
    return ids


def orbit_reps(nrays, perms, mask):
    labels = np.arange(nrays)
    while True:
        old = labels.copy()
        for P in perms:
            m = np.minimum(labels, labels[P])
            labels = np.minimum(m, labels)
            np.minimum.at(labels, P, m)
        labels = labels[labels]
        if (labels == old).all():
            break
    reps = np.nonzero((labels == np.arange(nrays)) & mask)[0]
    return [int(r) for r in reps], len(np.unique(labels))


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    maxM = 3
    if '--maxM' in sys.argv:
        maxM = int(sys.argv[sys.argv.index('--maxM') + 1])
    t0 = time.time()
    S4 = enum_stab(4)
    keys = ray_keys(S4)
    order = np.argsort(keys)
    assert len(np.unique(keys)) == len(keys)
    G = full_agl()
    print("rays", len(S4), "|AGL(4,2)|", len(G), "time %.0fs" % (time.time() - t0), flush=True)
    for arg in args:
        pts = [int(x) for x in arg.split(',')]
        mask = sum(1 << x for x in pts)
        t = target_of(mask, 4)
        stab = [g for g in G if {g[x] for x in pts} == set(pts)]
        perms = [ray_perm(S4, keys, order, g) for g in stab]
        meets = (np.abs(S4[:, pts]) > 0.5).any(axis=1)
        reps, norb = orbit_reps(len(S4), perms, meets)
        print("S=%s |S|=%d |Stab|=%d ray orbits=%d s1 reps meeting S=%d time %.0fs"
              % (pts, len(pts), len(stab), norb, len(reps), time.time() - t0), flush=True)
        chi = None
        for M in range(3, maxM + 1):
            sp = spans(t, S4, M, s1_list=reps, verbose=(M == 4))
            print("  M=%d: spans found %d, time %.0fs" % (M, len(sp), time.time() - t0), flush=True)
            if sp:
                chi = M
                data = [lattice_data(t, S4, sorted(sig)) for sig in sp]
                emins = [d[2] for d in data]
                print("  chi=%d e_min(t)=%d max_V e=%d  (|Sigma|,a_max,e) found: %s"
                      % (M, min(emins), max(emins),
                         sorted(Counter((d[0], d[1], d[2]) for d in data).items())), flush=True)
                # one witness span per distinct (|Sigma|, a_max, e)
                seen = set()
                for sig, d in zip(sp, data):
                    key = (d[0], d[1], d[2])
                    if key in seen:
                        continue
                    seen.add(key)
                    print("   witness", key, "exps", d[3], "rays", sorted(sig)[:6], flush=True)
                break
        if chi is None:
            print("  chi >= %d (no stabilizer span of dimension <= %d contains t)" % (maxM + 1, maxM), flush=True)
    print("done time %.0fs" % (time.time() - t0))

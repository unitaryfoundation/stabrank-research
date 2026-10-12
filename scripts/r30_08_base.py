"""r30_08_base.py -- complete lists of optimal decompositions of every t^(N)_S, N <= 4, by the
exhaustive double-quotient enumerator of route 41 (r29_41_rank3.run, complete for rank <= 3,
refereed in S1429) plus a rank-1 test; chi <= 3 for every 0/1 target on <= 4 qubits (S0589),
and the script asserts that some list is nonempty.  X^{(x)N} images fill t_{N-S}.
Usage: python scripts/r30_08_base.py N OUT.pkl
"""
import sys, os, time, pickle, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_41_rank3 import run as rank3_run          # noqa: E402
from r29_41_exact import solve                     # noqa: E402
from r30_08_lib import tvec, from_fractions, normalise, dkey, check, xflip, depth  # noqa


def subsets(n):
    for k in range(1, n + 2):
        for S in itertools.combinations(range(n + 1), k):
            yield frozenset(S)


def flipS(n, S):
    return frozenset(n - j for j in S)


def base_list(n, S):
    t = tvec(n, S)
    k = int(np.argmax(np.abs(t) > 0.5))
    supp = [x for x in range(1 << n) if t[x] != 0]
    from r26_04_amax import is_stabilizer
    if is_stabilizer(supp, {x: 0 for x in supp}):
        return 1, [([t / t[k]], [complex(1, 0)], 1)]
    Sts, maps, f2, f3 = rank3_run(n, t)
    for r, found in ((2, f2), (3, f3)):
        full = set()
        for Dd in found:
            for m in maps:
                full.add(tuple(sorted(int(m[i]) for i in Dd)))
        good = {}
        for Dd in sorted(full):
            c = solve([Sts[i] for i in Dd], t)
            if c is not None and all(z != (0, 0) for z in c):
                dec = from_fractions([Sts[i] for i in Dd], c)
                s2, c2 = normalise(dec[0], dec[1])
                dec = (s2, c2, dec[2])
                check(dec, t)
                good[dkey(s2)] = dec
        if good:
            return r, list(good.values())
    raise AssertionError("no decomposition with <= 3 terms: contradicts S0589")


if __name__ == "__main__":
    if sys.argv[1] == "combine":              # combine OUT part1.pkl part2.pkl ...
        info = {}
        for f in sys.argv[3:]:
            info.update(pickle.load(open(f, "rb")))
        pickle.dump(info, open(sys.argv[2], "wb"))
        print("combined", len(info), "targets", flush=True)
        sys.exit(0)
    N, out = int(sys.argv[1]), sys.argv[2]
    K, I = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 0)
    t0 = time.time()
    info = {}
    reps = []
    for S in subsets(N):
        if S not in reps and flipS(N, S) not in reps:
            reps.append(S)
    for S in reps[I::K]:
        r, decs = base_list(N, S)
        info[(N, S)] = dict(lo=r, hi=r, decs=decs)
        F = flipS(N, S)
        if F != S:
            fd = [xflip(d, N) for d in decs]
            for d in fd:
                check(d, tvec(N, F))
            info[(N, F)] = dict(lo=r, hi=r, decs=fd)
        print("n=%d S=%s chi=%d decs=%d  %.0fs" % (N, sorted(S), r, len(decs),
              time.time() - t0), flush=True)
    info[(N, frozenset())] = dict(lo=0, hi=0, decs=[])
    pickle.dump(info, open(out, "wb"))
    print("wrote", out, flush=True)

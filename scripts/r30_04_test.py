"""r30_04_test.py -- sanity checks for r30_04_lib: stabilizer test counts (2 and 3 qubits),
pieces are stabilizer states, slice-option counts, |V cap D^atoms| and depth histogram for
D = {0..4} (route 47: 6104 and 1854 vectors on chains 1, 2 of seed 1).
Usage: python scripts/r30_04_test.py SEED TRIAL
"""
import sys, itertools
import numpy as np
sys.path.insert(0, 'scripts')
import r30_04_lib as Lb

if __name__ == '__main__':
    seed, trial = int(sys.argv[1]), int(sys.argv[2])
    for q in (2, 3):
        cnt = 0
        vals = [(0, 0)] + Lb.MU
        for tup in itertools.product(range(5), repeat=1 << q):
            if q == 3 and tup[0] not in (0, 1):
                continue
            re = [vals[j][0] for j in tup]
            im = [vals[j][1] for j in tup]
            cnt += Lb.is_stab(re, im)
        print("qubits %d: stabilizer vectors %d (expect %s)" % (q, cnt, "240" if q == 2 else
              "2025 = 4*315 + 765"), flush=True)
    ch = Lb.chain(4, 1, seed, trial)
    S = Lb.setup(ch)
    print("n=%d M=%d K=%d den=%d" % (S["n"], S["M"], S["K"], S["den"]))
    print("pieces stabilizer:", [Lb.is_stab(S["R"][l], S["I"][l]) for l in range(S["M"])])
    nopt = []
    for l in range(S["M"]):
        orr, oi = Lb.options(S, l)
        ok = all(Lb.is_stab(np.concatenate([S["R"][l], orr[j]]), np.concatenate([S["I"][l], oi[j]]))
                 for j in range(1, len(orr)))
        nopt.append((len(orr), ok))
    print("options per piece (count, all |0>r+|1>o stabilizer):", nopt, flush=True)
    D = [(a, 0) for a in range(5)]
    hist = {}
    for cv in Lb.vectors(S, D):
        e = Lb.depth(S, cv)
        hist[e] = hist.get(e, 0) + 1
    print("|V cap {0..4}^atoms| = %d, depth histogram %s" % (sum(hist.values()), sorted(hist.items())))
    cv = next(c for c in Lb.vectors(S, D) if Lb.depth(S, c) == 4)
    print("a depth-4 vector:", cv, "coords:", [(str(a), str(b)) for a, b in Lb.coords(S, cv)])

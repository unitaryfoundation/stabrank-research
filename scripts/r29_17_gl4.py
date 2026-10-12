#!/usr/bin/env python3
"""Round 29 route 17: completeness of the F_2^4 enumeration of r28_01_realM6_thin.py (S0545).
uv run --with numpy python scripts/r29_17_gl4.py orbits
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_17_gl4.py run
r28_01 fixes the realised pattern set P EXACTLY (all q(0)=0) and lets q_a run over the four AGL(4,2)
representatives x0, x0x1, x0x1+x2, x0x1+x2x3.  Maps preserving P exactly fix 0 (up to translations
inside the zero atom, which keep the number of zeros of q_a), so the honest reduction is GL(4,2).
'orbits': GL(4,2)-orbits of the nonzero quadratics with q(0)=0, zero counts, which contain a rep.
'run': the route's algorithm (same class reps, same injective triples) for q_a in the MISSED orbits."""
import itertools, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax  # noqa: E402

N = 16
b = lambda x, j: x >> j & 1
mons = [[b(x, j) for x in range(N)] for j in range(4)] + \
       [[b(x, j) * b(x, l) for x in range(N)] for j, l in itertools.combinations(range(4), 2)]
quads = sorted({sum((sum(mons[m][x] for m in range(10) if c >> m & 1) % 2) << x for x in range(N))
                for c in range(1, 1 << 10)})
assert len(quads) == 1023
qset = set(quads)
tt = lambda f: sum(f(x) << x for x in range(N))
route_reps = [tt(lambda x: b(x, 0)), tt(lambda x: b(x, 0) & b(x, 1)), tt(lambda x: (b(x, 0) & b(x, 1)) ^ b(x, 2)),
              tt(lambda x: (b(x, 0) & b(x, 1)) ^ (b(x, 2) & b(x, 3)))]
gens = []  # transvections x_i += x_j generate GL(4,2)
for i, j in itertools.permutations(range(4), 2):
    gens.append([x ^ (b(x, j) << i) for x in range(N)])
compose = lambda q, g: sum(b(q, g[x]) << x for x in range(N))
orbit_of, orbits = {}, []
for q in quads:
    if q in orbit_of:
        continue
    orb, todo = {q}, [q]
    while todo:
        u = todo.pop()
        for g in gens:
            w = compose(u, g)
            if w not in orb:
                orb.add(w)
                todo.append(w)
    for u in orb:
        orbit_of[u] = len(orbits)
    orbits.append(sorted(orb))
covered = {orbit_of[r] for r in route_reps}
missed = [k for k in range(len(orbits)) if k not in covered]
if __name__ == "__main__" and sys.argv[1] == "orbits":
    for k, orb in enumerate(orbits):
        print("orbit %d: size %d, zeros %d, rep %s, contains a route rep: %s"
              % (k, len(orb), N - bin(orb[0]).count("1"), format(orb[0], "016b")[::-1], k in covered))
    print("missed orbits:", missed)

if __name__ == "__main__" and sys.argv[1] == "run":
    from r29_17_eps import deep_sets
    t0 = time.time()
    deep, _, _ = deep_sets()
    perms = list(itertools.permutations(range(5)))
    canon = lambda P: min(tuple(sorted(sum((p >> j & 1) << s[j] for j in range(5)) for p in P)) for s in perms)
    reps = sorted({canon(P) for P in deep})
    J = canon([0] + [31 ^ (1 << j) for j in range(5)])
    ref = lambda P, r: [sum(((p >> l & 1) ^ (p >> r & 1 if l != r else 0)) << l for l in range(5)) for p in P]
    Ks = [P for P in reps if P != J and not any(
        len({sum((p >> t[i] & 1) << i for i in range(3)) for p in P}) == len(P) for t in itertools.combinations(range(5), 3))]
    for K in Ks:
        print("no injective 3-projection:", [format(p, "05b") for p in K], "reference change to J:",
              any(canon(ref(K, r)) == J for r in range(5)) or K == J)
    Qa = np.array(quads, dtype=np.int64)
    bits = [(Qa >> x) & 1 for x in range(N)]
    hist, total = {}, 0
    for P in reps:
        inj = next((t for t in itertools.combinations(range(5), 3)
                    if len({sum((p >> t[i] & 1) << i for i in range(3)) for p in P}) == len(P)), None)
        if inj is None:
            continue
        a, bb, c = inj
        others = [j for j in range(5) if j not in inj]
        code = {sum((p >> t & 1) << i for i, t in enumerate(inj)): p for p in P}
        target, hits = sum(1 << v for v in code), 0
        for k in missed:
            qa = orbits[k][0]
            for qb in quads:
                if qb == qa:
                    continue
                mask = np.zeros(len(quads), dtype=np.int64)
                for x in range(N):
                    mask |= np.int64(1) << ((qa >> x & 1) | (qb >> x & 1) << 1 | (bits[x] << 2))
                for kk in np.nonzero(mask == target)[0]:
                    qc = quads[kk]
                    rest = [0, 0]
                    for x in range(N):
                        p = code[(qa >> x & 1) | (qb >> x & 1) << 1 | (qc >> x & 1) << 2]
                        for i, j in enumerate(others):
                            rest[i] |= (p >> j & 1) << x
                    fam = {a: qa, bb: qb, c: qc, others[0]: rest[0], others[1]: rest[1]}
                    if not all(r in qset for r in rest) or len(set(fam.values())) < 5:
                        continue
                    st = [np.zeros(N, dtype=np.int64)] + [np.array([2 * (fam[j] >> x & 1) for x in range(N)])
                                                          for j in range(5)]
                    r = sigma_and_amax(st)
                    key = (len(P), r["amax"], tuple(r["exps"]))
                    hist[key] = hist.get(key, 0) + 1
                    hits += 1
                    if r["amax"] >= 3:
                        print("   DEEP a_max=%d P=%s fam=%s" % (r["amax"], P, fam), flush=True)
        total += hits
        print("class %s: %d realisations with q_a in missed orbits (%.0fs)"
              % ([format(p, "05b") for p in P], hits, time.time() - t0), flush=True)
    for k in sorted(hist):
        print("   |P|=%d a_max=%s exps=%s : %d" % (k + (hist[k],)))
    print("total %d, max a_max %s, done %.0fs" % (total, max((k[1] for k in hist), default=None), time.time() - t0))

import sys, numpy as np, time, lib, sym
t = int(sys.argv[1]); t0 = time.time(); m = sym.Model(t); tg = lib.target(t)
gens = [m.gen_twist(j) for j in range(t)] + [m.gen_perm(tuple(s)) for s in ([[1, 0] + list(range(2, t))] if t > 1 else []) + ([list(range(1, t)) + [0]] if t > 2 else [])]
for p, M in gens: assert m.check(p, M) and np.allclose(M @ tg, tg) and np.array_equal(np.sort(p), np.arange(m.N))
G = sym.group_mats([M for p, M in gens]); Pi = sum(G) / len(G)
lab = sym.orbits(m.N, [p for p, M in gens]); u, cnt = np.unique(lab, return_counts=True)
print(f't={t}: |Gamma|={len(G)}, dim V^G={np.linalg.matrix_rank(Pi)}, orbits={len(u)}, size histogram={dict(zip(*np.unique(cnt, return_counts=True)))}  ({time.time()-t0:.0f}s)')

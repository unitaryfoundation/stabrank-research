import numpy as np, lib, time
for n, N in [(1, 6), (2, 60), (3, 1080), (4, 36720)]:
    t0 = time.time(); S = lib.stab_states(n)
    keys = set()
    for v in S:
        nz = np.flatnonzero(np.abs(v) > 1e-9)[0]; keys.add(np.round(v / v[nz], 6).tobytes())
    print(n, len(S), len(keys), N, f'{time.time()-t0:.1f}s', flush=True)
    if n <= 3:
        import random
        assert all(lib.is_stabilizer(S[i]) for i in random.sample(range(len(S)), min(40, len(S))))
# dictionary counts and spans for t = 1, 2
for t in (1, 2):
    S = lib.stab_states(t); D = np.concatenate([S @ lib.enc(P).T for P in lib.patterns(t)])
    keys = {np.round(v / v[np.flatnonzero(np.abs(v) > 1e-9)[0]], 6).tobytes() for v in D}
    print('t', t, 'dict', len(D), 'distinct', len(keys), 'rank', np.linalg.matrix_rank(D))

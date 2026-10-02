import sys, itertools, numpy as np, lib
t = 3; tg = lib.target(t)
for special in itertools.product('ZXY', repeat=t):
    for par in (0, 1):
        PAT = [P for P in lib.patterns(t) if sum(p == s for p, s in zip(P, special)) % 2 == par]
        A = np.concatenate([lib.enc(P) for P in PAT], 1); c = np.linalg.lstsq(A, tg, rcond=None)[0]
        print(''.join(special), par, len(PAT), 'rank', np.linalg.matrix_rank(A), 'target residual %.2e' % np.linalg.norm(A @ c - tg))

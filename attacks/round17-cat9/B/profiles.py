"""Enumerate 3x3 code-pattern profiles n_S (rows: code of block A, cols: code of block B, order Z,X,Y) of total K for
T^8 in S_1^2 x S_3^2 satisfying every code-qubit test: any two rows / any two columns sum >= f(3,1) = 6, any 2x2 minor
(two rows x two cols) sums >= chi(T^4) = 4.  Up to the symmetry X<->Y on each block and the block swap.
usage: profiles.py K"""
import sys, itertools, numpy as np
K = int(sys.argv[1]); out = set()
def ok(n):
    for r in itertools.combinations(range(3), 2):
        if n[list(r)].sum() < 6 or n[:, list(r)].sum() < 6: return False
        for c in itertools.combinations(range(3), 2):
            if n[np.ix_(r, c)].sum() < 4: return False
    return True
def canon(n):
    best = None
    for pr in ([0, 1, 2], [0, 2, 1]):
        for pc in ([0, 1, 2], [0, 2, 1]):
            for tr in (False, True):
                m = n[np.ix_(pr, pc)]; m = m.T if tr else m; key = tuple(m.ravel())
                if best is None or key < best: best = key
    return best
def comps(total, parts):
    if parts == 1: yield (total,); return
    for i in range(total + 1):
        for rest in comps(total - i, parts - 1): yield (i,) + rest
for c in comps(K, 9):
    n = np.array(c).reshape(3, 3)
    if ok(n): out.add(canon(n))
print(f'K={K}: {len(out)} profiles up to symmetry')
for p in sorted(out): print(''.join(map(str, p)))

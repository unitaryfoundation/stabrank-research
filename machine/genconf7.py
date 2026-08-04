"""Structured diagonal candidates for r(7) hunts (paired patterns).

Configs are multisets of pairs (v,v), so the zero-sum constraint is
automatic. Weight-profile canonicalization keeps one representative per
S_7 class of the pair/triple of nonzero vectors.
"""
import sys

n = 7
N = int(sys.argv[1])


def vec(coords):
    m = 0
    for c in coords:
        m |= 1 << c
    return m


def classes_k(k):
    """representative k-tuples of distinct nonzero vectors up to S_7,
    classified by weights and pairwise/triple overlap pattern (greedy
    left-packed representatives)"""
    reps = set()
    if k == 1:
        for w in range(1, n + 1):
            reps.add((vec(range(w)),))
    elif k == 2:
        for wa in range(1, n + 1):
            for wb in range(wa, n + 1):
                for t in range(max(0, wa + wb - n), wa + 1):
                    a = vec(range(wa))
                    b = vec(range(wa - t, wa - t + wb))
                    if a != b:
                        reps.add(tuple(sorted((a, b))))
    elif k == 3:
        # left-packed triples: a = prefix, b = window, c = window
        for wa in range(1, 5):
            for wb in range(wa, 5):
                for tb in range(max(0, wa + wb - n), wa + 1):
                    for wc in range(wb, 5):
                        for sc in range(0, n - wc + 1):
                            a = vec(range(wa))
                            b = vec(range(wa - tb, wa - tb + wb))
                            c = vec(range(sc, sc + wc))
                            if len({a, b, c}) == 3:
                                reps.add(tuple(sorted((a, b, c))))
    return sorted(reps)


out = []
if N == 6:
    for (a, b) in classes_k(2):
        out.append((0, 0, a, a, b, b))
    for (a,) in classes_k(1):
        out.append((0, 0, 0, 0, a, a))
elif N == 8:
    for (a, b, c) in classes_k(3):
        out.append((0, 0, a, a, b, b, c, c))
    for (a, b) in classes_k(2):
        out.append((0, 0, 0, 0, a, a, b, b))
    for (a,) in classes_k(1):
        out.append((0, 0, 0, 0, 0, 0, a, a))

for cfg in out:
    print(" ".join(str(v) for v in cfg))
print(f"{len(out)} configs for N={N}", file=sys.stderr)

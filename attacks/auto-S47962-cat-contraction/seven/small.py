"""Obtain the independent and dependent inputs at the small lengths."""

from itertools import combinations

from common import (
    a,
    absrep,
    amounts,
    dependent,
    fixed,
    linehits,
    param,
    plain,
    sumvec,
    v,
    write,
)


def start():
    # Recompute the two smaller classifications used here.
    U = v.three()
    F = v.four(U)
    m5 = v.five(F)
    v.check_closed(5, m5)
    L5 = sorted(v.sixteen(F))
    X = v.six([m5], [m5], 6)
    Y = v.six([m5], L5, 7)
    M6 = v.six(L5, L5, 8)
    assert len(X) == len(Y) == 1 and len(M6) == 3 and X | Y <= M6
    M6 = sorted(M6)
    v.patterns(M6)
    for s in M6:
        v.check_closed(6, s)
    small = [m5] + L5
    L6 = a.classify(small)
    a.certify(L6)
    write("five_small.txt", 5, small)
    write("six_small.txt", 6, M6 + L6)
    plain("inc5.in", L5)
    plain("inc6.in", L6)
    D4 = dependent(4, F[9], F[10])
    D5 = dependent(5, [m5], L5)
    D6 = dependent(6, M6, L6)
    assert list(map(len, (D4, D5, D6))) == [98, 25, 62]
    for n, S in enumerate((D4, D5, D6), 4):
        plain(f"dep{n}.in", S)


def indep3():
    # Test rational memberships in a hyperplane, anchored at word zero
    x, y = tuple(zip(*v.data(3)[2]))
    V = v.data(3)[1]
    Y = set()
    for r in combinations(range(1, 27), 6):
        s = (0,) + r
        A = v.normals(V, s)
        if A is None:
            continue
        (a,) = A
        if sum(i * j for i, j in zip(x, a)) or sum(i * j for i, j in zip(y, a)):
            continue
        C = fixed(3, tuple(v.data(3)[2]), s)
        if C is not None:
            Y.add(v.canonical(3, s))
    return sorted(Y)


def split(n, r, L):
    return tuple(w + (2 * 3**n if i in L else 0) for i, w in enumerate(r))


def rowchoices(n, target, r, dep=False):
    k = target - len(r)
    if dep:
        c, diag = param(n, r)
    else:
        c = absrep(n, r)
        diag = None
        assert c
    b = v.data(n)[1]
    init = tuple(v.mul(t, (0, 1)) for t in v.data(n)[2])
    for s in range(len(r) - k, k + 1):
        for l in combinations(range(len(r)), s):
            val = tuple(r[i] for i in l)
            y = sumvec(n, val, [c[i] for i in l])
            rhs = v.vdiff(init, y)
            if diag is not None:
                adj = tuple(
                    -sum(b[r[i]][j] * diag[i] for i in l) for j in range(1 << n)
                )
            else:
                adj = None
            yield split(n, r, l), rhs, adj


def pivclose(n, R):
    L = list(R)
    Y = set(R)
    for r in L:
        for u in v.pivots(n, r):
            y = v.canonical(n, u)
            if y in Y:
                continue
            if absrep(n, y) is not None:
                Y.add(y)
                L.append(y)
    return sorted(Y)


def eleven():
    U3 = sorted(v.three())
    F = v.four(U3)
    I3 = indep3()
    D3 = dependent(3, [], U3)
    assert (len(I3), len(D3)) == (61, 6)
    out = set()
    for keys, dep in [(U3, False), (I3, False), (D3, True)]:
        k = 11 - len(keys[0])
        for r in keys:
            for h, t, w in rowchoices(3, 11, r, dep):
                for b in linehits(t, w, k) if dep else v.hits(t, k):
                    y = h + tuple(j + 27 for j in b)
                    if max(map(max, amounts(4, y))) > k:
                        continue
                    canon = v.canonical(4, y)
                    if canon not in out and absrep(4, canon):
                        out.add(canon)
    # Undo every contraction where the pivot cancelled a term.
    for s in F[10]:
        for w in s:
            for j in range(4):
                n = 3**j
                r = tuple(t for t in s if t != w) + tuple(
                    w + (d - w // n % 3) * n for d in range(3) if d != w // n % 3
                )
                if len(set(r)) == 11 and absrep(4, r):
                    out.add(v.canonical(4, r))
    L = pivclose(4, out)
    assert len(L) == 5069
    write("four.txt", 4, sorted(F[9]) + sorted(F[10]) + L)
    print("Independent eleven-word classes", len(L))


if __name__ == "__main__":
    print(
        "Largest 80730 x 5 support dictionary and bitsets. Generating the small cases."
    )
    start()
    eleven()

"""Binary linear algebra checks for JOINT.md. No numerical spectral inputs."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from random import Random
import sys


def check(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def basis(rows):
    pivots = {}
    for r in rows:
        while r:
            j = r.bit_length()
            if j not in pivots:
                pivots[j] = r
                break
            r ^= pivots[j]
    return tuple(pivots.values())


def reduce_by(b):
    step = sorted(b, reverse=True)
    def f(r):
        for v in step:
            if (v ^ r) < r:
                r ^= v
        return r
    return f


def dependent(rows, f):
    """Basis of the kernel of f restricted to a space with the given basis."""
    pivots = {}
    out = []
    for u in rows:
        r = f(u)
        while r:
            j = r.bit_length()
            if j not in pivots:
                pivots[j] = r, u
                break
            c, v = pivots[j]
            r ^= c
            u ^= v
        else:
            out.append(u)
    return tuple(out)


def units(n):
    return tuple(1 << i for i in range(n))


def pad(rows, mask):
    return dependent(rows, lambda v: v & ~mask)


def space(b):
    s = [0]
    for u in b:
        s.extend([v ^ u for v in s])
    return s


# Paulis are interleaved X,Z pairs of bits.
XX = sum(1 << i for i in range(0, 160, 2))


def symp(x):
    return ((x & XX) << 1) | ((x >> 1) & XX)


def comm(x, y):
    return (symp(x) & y).bit_count() % 2


def syndrome(rows):
    test = [symp(r) for r in rows]
    def f(x):
        return sum(((t & x).bit_count() & 1) << i for i, t in enumerate(test))
    return f


def canon(b):
    return tuple(sorted(reduce_by([v for v in b if v != u])(u) for u in b))


@lru_cache(None)
def lagrangians(k):
    if k == 0:
        return ((),)
    spaces = {()}
    for _ in range(k):
        extra = set()
        for b in spaces:
            span = set(space(b))
            ok = syndrome(b)
            for v in range(1, 1 << (2*k)):
                if v not in span and not ok(v):
                    pivots = basis(b + (v,))
                    extra.add(canon(pivots))
        spaces = extra
    check(len(spaces) == prod((1 << j)+1 for j in range(1, k+1)), "Lagrangians")
    return tuple(sorted(spaces))


def prod(xs):
    v = 1
    for x in xs:
        v *= x
    return v


def masks(part):
    a, b, c = part
    return (1 << (2*a))-1, ((1 << (2*b))-1) << (2*a), ((1 << (2*c))-1) << (2*(a+b))


def combo(rows):
    def f(x):
        s = 0
        while x:
            i = x & -x
            s ^= rows[i.bit_length()-1]
            x ^= i
        return s
    return f


def circuit(n, k, ops):
    """Pauli images of zero ancilla checks and logical Paulis of an isometry."""
    g = list(units(2*n))
    for op, i, j in ops:
        x, z, y = 1 << (2*i), 2 << (2*i), 1 << (2*j)
        if op == 0:
            g = [w ^ ((x | z) if bool(w & x) != bool(w & z) else 0) for w in g]
        elif op == 1:
            g = [w ^ (z if w & x else 0) for w in g]
        else:
            g = [w ^ (2*y if w & x else 0) ^ (z if w & y else 0) for w in g]
    return tuple(g[2*k+1::2]), tuple(g[:2*k])


def classify(part, code, reps):
    n, k = sum(part), len(reps)//2
    a, b, c = masks(part)
    if any(pad(code, m) for m in (a,b,c)):
        return None
    check(len(basis(code + reps)) == n+k, "independence")
    sc = syndrome(code)
    check(not any(map(sc, code + reps)), "code")
    q = syndrome(tuple(reps[i ^ 1] for i in range(2*k)))
    check(tuple(map(q, reps)) == units(2*k), "logical symplectic basis")
    X = dependent(units(2*n), lambda v: sc(v & (a | c)) | (sc(v & (b | c)) << (n-k)))
    # Use Y_A,Y_B in that order.
    z = [q(v & (b|c)) | q(v & (a|c)) << (2*k) for v in X]
    Q = basis(z)
    h = len(X)-len(Q)
    check(len(Q) == 2*k, "dimension of the comparison space")
    low = (1 << (2*k))-1
    def pair(w):
        return w & low, w >> (2*k)
    check(all(not comm(*pair(x)) for x in Q), "quadratic on basis")
    check(all(not comm(*pair(x^y)) for x,y in combinations(Q,2)), "polar")
    wa = tuple(len(pad(code+reps, m)) for m in (a,b,c))
    r = tuple(len(dependent(Q, f)) for f in (
        lambda x: x & low, lambda x: x >> (2*k),
        lambda x: (x & low) ^ (x >> (2*k))))
    ep = []
    for i, mask in enumerate((a,b,c)):
        cm = dependent(code, lambda x: x & mask)
        other = (a,b,c)[(i+1)%3]
        projected = [v & other for v in cm]
        g = syndrome(projected)
        rank = len(basis(map(g,projected)))
        check(rank % 2 == 0, "edge rank")
        ep.append(rank//2)
        check(r[i] == wa[i] + len(cm)-rank-h, "common labels on an edge")
    # Remove pure Bell factors and allow common bits at every party.
    if max(r) == 2*k and k:
        i = r.index(2*k)
        size = [x-sum(ep)+e for x, e in zip(part, ep)]
        for j, x in enumerate(size):
            check(x == h+(k if i == j else 2*k-wa[i]), "full kernel sizes")
        check(sum(wa) == wa[i], "off-edge logical support")
        if h:
            stats["full with shared bits"] += 1
    return wa, r, h, Q


def actual(part, code, reps, L):
    """Read off local pure bits and GHZ triples directly on the projected state."""
    S = code + tuple(map(combo(reps), L))
    mask = masks(part)
    local = tuple(len(pad(S, m)) for m in mask)
    colocal = [v for i in mask for v in dependent(S, lambda w: w & i)]
    return local, sum(part) - len(basis(colocal))


def test(part, code, reps, exhaustive=True):
    data = classify(part, code, reps)
    if data is None:
        return
    w, r, h, Q = data
    k = len(reps)//2
    check(max(w) <= max(r), "maximum")
    stats["codes"] += 1
    stats["common"] += int(h > 0)
    stats["full"] += int(max(r)==2*k and k>0)
    stats["excess"] += int(max(w)>k)
    fun = [syndrome(pad(code + reps, m)) for m in masks(part)]
    values = []
    if exhaustive:
        cases = lagrangians(k)
    else:
        cases = [tuple(1 << (2*j+i) for j in range(k)) for i in (0,1)]
    for L in cases:
        test_l = syndrome(L)
        sd = tuple(k - len(basis(f(combo(reps)(v)) for v in L)) for f in fun)
        # sd counts the stabilizers perpendicular to each local logical space,
        # from which the intersection with the logical Lagrangian follows.
        s = tuple(t + x-k for t, x in zip(sd,w))
        M = (1 << (2*k))-1
        d = len(dependent(Q, lambda x: test_l(x & M) | test_l(x >> (2*k)) << k))
        loc, ghz = actual(part, code, reps, L)
        check(s == loc, "local formula")
        check(ghz + sum(loc) == h+d, "GHZ formula")
        values.append((s,d))
        stats["inputs"] += 1
    if not exhaustive:
        return
    D = 1 << k
    m1 = sum((1 << x)-1 for x in r)
    m2 = D*D-1-m1
    U = (D+1)*(D+2)
    check(sum(1 << d for s,d in values)*U ==
          len(cases)*(U+(D+2)*m1+2*m2), "joint moment")
    for i, a in enumerate(w):
        check(sum(1 << s[i] for s,d in values)*(D+1) ==
              len(cases)*(D+(1 << a)), "local moment")
    base = max(0, max(r)-k)
    floors = tuple(max(0,t-k) for t in w)
    check(sum(floors) <= base, "floor")
    check(sum(d-base for _, d in values) <= 2*len(cases), "mean GHZ excess")
    check(all((d-r[i]+k) % 2 == 0 for _,d in values for i in range(3)), "parity")
    for i in range(3):
        check(sum(s[i]-floors[i] for s,_ in values) <= len(cases), "mean local excess")
    # Recompute the exact dimension formula using the restricted alternating form.
    M = (1 << (2*k))-1
    first = basis(v & M for v in Q)
    lift = {v & M: v >> (2*k) for v in space(Q)}
    for L, (_, d) in zip(cases, values):
        U = dependent(L, reduce_by(first))
        f = syndrome(U)
        rank = len(basis(f(lift[v]) for v in U))
        check(d == r[0]-k+2*len(U)-rank, "restricted form")


def graphs(n):
    edges = list(combinations(range(n),2))
    init = [(0,i,i) for i in range(n)]
    for m in range(1 << len(edges)):
        yield init + [(2,i,j) for e,(i,j) in enumerate(edges) if (m >> e)&1]


def choi_graph(k, part, gates):
    """Prepare a graph state, keeping it when its input is fully mixed."""
    n = sum(part)
    full, _ = circuit(n+k, 0, gates)
    input_mask = (1 << (2*k))-1
    kernel = dependent(full, lambda x: x & input_mask)
    if len(kernel) != n-k:
        return
    code = tuple(v >> (2*k) for v in kernel)
    lookup = {}
    for v in full:
        y = v & input_mask
        while y:
            j = y.bit_length()
            if j not in lookup:
                lookup[j] = v
                break
            v ^= lookup[j]
            y = v & input_mask
    reps = []
    for x in units(2*k):
        v = x
        while v & input_mask:
            v ^= lookup[(v & input_mask).bit_length()]
        reps.append(v >> (2*k))
    test(part,code,tuple(reps))


def two_input_spaces():
    """Enumerate all totally singular four-spaces in the eight-dimensional model."""
    labels = [x for x in range(1,256) if not comm(x & 15, x >> 4)]
    levels = {()}
    for i in range(4):
        nxt = set()
        for rows in levels:
            span = set(space(rows))
            for v in labels:
                if v in span:
                    continue
                if any(comm((v^u) & 15, (v^u) >> 4) for u in rows):
                    continue
                nxt.add(canon(basis(rows + (v,))))
        levels = nxt
    check(len(levels) == 270, "orthogonal four-spaces")
    hist = Counter()
    for q in levels:
        vec = space(q)
        r = [sum(f(x)==0 for x in vec).bit_length()-1 for f in
             (lambda x: x & 15, lambda x: x >> 4,
              lambda x: (x & 15) ^ (x >> 4))]
        ex = []
        for b in lagrangians(2):
            ls = set(space(b))
            ex.append(sum((x & 15) in ls and (x >> 4) in ls for x in vec))
        hist[max(r), min(ex).bit_length()-1] += 1
        check(sum(ex) == 15 + 3*sum((1 << x)-1 for x in r)
              + 15-sum((1 << x)-1 for x in r), "two-input average")
    print("All 270 comparison spaces at two logical qubits", sorted(hist.items()))


def main():
    two_input_spaces()
    print("Checking binary vectors on at most 24 physical qubits. Enumerating small Choi graphs.")
    shapes = [(1,(1,1,1)), (2,(1,1,1)), (2,(1,1,2))]
    if "--all" in sys.argv:
        shapes.append((3,(1,1,1)))
    for k, part in shapes:
        for gates in graphs(k+sum(part)):
            choi_graph(k,part,gates)
    print("Graph checks",dict(stats))
    rng = Random(48117)
    for k in range(1,8):
        for _ in range(120 if k <= 3 else 50):
            part = tuple(rng.randint(1, 2+min(k,6)) for _ in range(3))
            n = sum(part)
            if n < k:
                continue
            def gate():
                i,j = rng.sample(range(n),2)
                return rng.choice([0,1,2,2]), i,j
            test(part,*circuit(n,k,[gate() for _ in range(12*n)]), exhaustive=k<=3)
    print("Total",dict(stats))
    check(all(stats[x] for x in ("common","full","full with shared bits","excess")), "special cases")
    print("PASS")


stats = Counter()
if __name__ == "__main__":
    main()

"""Exact length-six classification one word above the minimum.
Python 3.10+, with verify_face.py alongside this file. The largest arrays
are a 729 by 729 difference table and a 720 by 729 permutation table.
Packed integers hold one byte for each of at most 65536 splits.
"""

import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path

import verify_face as v
from verify_face import check


def screen(s, c):
    """Bit-parallel lower bound, one byte per split."""
    k = len(s)
    r = 25 - k
    count = 1 << k
    L = int.from_bytes(b"\x01" * count, "little")
    bias = L << 7
    low = bias - L
    X = [
        int.from_bytes(
            (b"\x00" * (1 << i) + b"\x01" * (1 << i)) * (count >> (i + 1)), "little"
        )
        for i in range(k)
    ]

    def nz(a, b):
        # a,b carry signed values plus 128 in each byte.
        x = (a ^ bias) | (b ^ bias)
        return ((x | ((x & low) + low)) & bias) >> 7

    def bigger(a, b):
        choice = (a + bias - b) & bias
        mask = choice - (choice >> 7)
        return b ^ ((a ^ b) & mask)

    def join(a, b, c):
        return bigger(bigger(a, b), bigger(c, ((a + b + c + L) >> 1) & low))

    # All tested linear forms on the input have coefficients 0,1,-1
    # or the difference of two such numbers. Keep their values bounded.
    check(2 * (1 + sum(max(abs(x), abs(y)) for x, y in c)) < 128, "byte bound")
    V = v.data(5)[1]
    # Pack all coefficients of z v^5 minus the selected tail sum.
    W = {}
    for x, d in enumerate(product((0, 1), repeat=5)):
        W[d] = tuple(
            bias
            + v.zp(1 + sum(d))[h] * L
            - sum(V[i][x] * b[h] * u for i, b, u in zip(s, c, X))
            for h in (0, 1)
        )

    def combine(u, w):
        return tuple(bias + a - b for a, b in zip(u, w))

    for j in range(5):
        D = {}
        for word, a in W.items():
            if word[j]:
                continue
            w = word[:j] + (1,) + word[j + 1 :]
            b = W[w]
            D[word] = b
            D[w] = tuple(2 * bias - x for x in a)
            D[word[:j] + (2,) + word[j + 1 :]] = combine(a, b)
        W = D
    Q = {a: nz(*x) for a, x in W.items()}
    for level in range(1, 6):
        R = {}
        for loc in combinations(range(5), level):
            for code in product(range(3), repeat=5 - level):
                p = iter(code)
                index = tuple(3 if i in loc else next(p) for i in range(5))

                def bind(j, d, index=index):
                    return index[:j] + (d,) + index[j + 1 :]

                score = 0
                for j in loc:
                    x = join(*(Q[bind(j, d)] for d in range(3)))
                    score = bigger(score, x) if score else x
                if level == 2:
                    # Any three letter pairs lie in a row and column or on
                    # a permutation. Test all the corresponding normals.
                    j, h = loc
                    F = []
                    for d in range(3):
                        f = bind(j, d)
                        F.append([W[f[:h] + (i,) + f[h + 1 :]] for i in range(3)])
                    hard = L
                    for row in F:
                        for u in row:
                            hard &= nz(*u)
                    for t in permutations(range(3)):
                        if not hard:
                            break
                        hard &= nz(*combine(F[0][t[1]], F[1][t[0]]))
                    score = bigger(score, 4 * hard)
                R[index] = score
        Q = R
    values = Q[(3,) * 5].to_bytes(count, "little")
    return {
        j: q for j, q in enumerate(values) if k - r <= j.bit_count() <= r and q <= r
    }


def sumvec(n, s, co):
    vecs = v.data(n)[1]
    return tuple(
        tuple(sum(a[h] * vecs[w][j] for a, w in zip(co, s)) for h in (0, 1))
        for j in range(1 << n)
    )


def residual(s, c, h):
    b = tuple(k for k in range(len(s)) if h >> k & 1)
    return v.vdiff(
        tuple(v.mul(t, (0, 1)) for t in v.data(5)[2]),
        sumvec(5, [s[k] for k in b], [c[k] for k in b]),
    )


def levels(n, u, j):
    x, y = zip(*[(u[i], u[i + (1 << j)]) for i in range(1 << n) if not i & (1 << j)])
    z = ((0, 0),) * (1 << (n - 1))
    q = (x, y, z)
    return tuple(v.vdiff(q[(a + 1) % 3], q[(a + 2) % 3]) for a in range(3))


def norm(u):
    # specify a cache normalization immaterial for costs
    a, b = next((y for y in u if any(y)), (0, 0))
    if a == b == 0:
        return u
    return tuple(v.mul((a + b, -b), x) for x in u)


@lru_cache(100000)
def weight3(u):
    if not any(map(any, u)):
        return 0
    for j in range(1, 5):
        if v.good(u, j):
            return j
    return 5


def prices(n, u):
    return tuple(tuple(price(n - 1, x) for x in levels(n, u, j)) for j in range(n))


def price(n, u):
    return basic(n, norm(u))


@lru_cache(16000)
def basic(n, u):
    if n == 3:
        return weight3(u)
    return max(max(max(t), (sum(t) + 1) // 2) for t in prices(n, u))


def step(n, u, N, sp=None):
    def describe(j, p):
        if sum(p) > 2 * N or max(p) > N:
            return -1, -1, j, p
        y = sorted(p)
        d = 2 * N - sum(p)
        return (y[d] if d <= 2 else 99, -sum(p), j, p)

    return min(describe(j, p) for j, p in enumerate(sp or prices(n, u)))


def fixed(n, wi, s):
    if v.elimination([v.data(n)[1][i] for i in s]) is None:
        return None
    a = v.solve_projected(v.data(n)[1], wi, s)
    if not all(map(any, a)):
        return None
    check(sumvec(n, s, a) == wi, "projected coefficients")
    return a


@lru_cache(3000)
def search(n, w, N):
    return tuple(generate(n, w, N))


def generate(n, w, N):
    # Enumerate independent supports with no zero coefficient.
    if not N:
        if not any(map(any, w)):
            yield ()
        return
    if not any(map(any, w)):
        return
    if n == 3:
        if N > 4:
            raise ValueError("oversize 3")
        for h in v.hits(w, N):
            if fixed(n, w, h):
                yield h
        return
    # For the chosen slot, every feasible triple of group sizes must
    # have a direction where the lower estimate is attained.
    p = prices(n, w)
    r, _loss, j, t = step(n, w, N, p)
    if r < 0:
        return
    check(r < 99, "need a tight projection for every branch")
    proj = levels(n, w, j)
    f = 3**j

    def add(s, p):
        return tuple((u // f * 3 + p) * f + u % f for u in s)

    for cnt in v.choices(N, t):
        h, d = min((N - k, i) for i, k in enumerate(cnt) if N - k == t[i])
        left = (d + 1) % 3
        right = (d + 2) % 3
        y = proj[d]
        for s in search(n - 1, y, h):
            a = fixed(n - 1, y, s)
            check(a is not None, "independent tight projection")
            for L in combinations(range(h), cnt[left]):
                B = tuple(s[i] for i in L)
                C = tuple(s[i] for i in range(h) if i not in L)
                Z = sumvec(n - 1, B, [a[i] for i in L])
                U = tuple((m + l, u + q) for (m, u), (l, q) in zip(Z, proj[right]))
                for R in search(n - 1, U, N - h):
                    V = tuple(sorted(add(R, d) + add(B, left) + add(C, right)))
                    if fixed(n, w, V):
                        yield V


def starting_orbits():
    four = v.four(v.three())
    s = v.five(four)
    v.check_closed(5, s)
    X = v.six([s], [s], 6)
    Y = v.sixteen(four)
    A = v.six([s], Y, 7)
    B = v.six(Y, Y, 8)
    check(len(X) == len(A) == 1 and len(B) == 3 and X | A <= B, "size 24")
    v.patterns(B)
    for basis in B:
        v.check_closed(6, basis)
    print("Closed minimum supports at lengths five and six")
    return [s] + sorted(Y)


def classify(seeds):
    tested = passed = found = 0
    classes = set()
    target = tuple(v.data(6)[2])
    for number, s in enumerate(seeds):
        c = v.solution(5, s)
        k = len(s)
        r = 25 - k
        tested += sum(comb(k, j) for j in range(k - r, r + 1))
        keep = screen(s, c)
        passed += len(keep)
        for mask in keep:
            y = residual(s, c, mask)
            for u in search(5, y, r):
                basis = tuple(
                    w + 486 * ((mask >> i) & 1) for i, w in enumerate(s)
                ) + tuple(w + 243 for w in u)
                if fixed(6, target, basis) is not None:
                    classes.add(v.canonical(6, basis))
                    found += 1
        if number % 5 == 3:
            print(
                number + 1,
                "of",
                len(seeds),
                "starting orbits,",
                len(classes),
                "classes so far",
            )
    print(tested, "splits,", passed, "survivors,", found, "solutions before symmetry")
    check(
        (tested, passed, found, len(classes)) == (1566136, 697, 1558, 54), "split tally"
    )
    return sorted(classes)


def certify(classes):
    target = tuple(v.data(6)[2])
    words = v.data(6)[0]
    profiles = []
    scores = Counter()
    for basis in classes:
        c = fixed(6, target, basis)
        check(c is not None, "basis check")
        check(all(u.denominator == 1 for y in c for u in y), "coefficient check")
        scores[v.score(c)] += 1
        for s in v.pivots(6, basis):
            if fixed(6, target, s) is not None:
                check(v.canonical(6, s) in classes, "pivot closure")
        p = [v.mul(y, v.zp(-2 * sum(words[j]))) for j, y in zip(basis, c)]
        profiles.extend((Counter(p), Counter(v.conj(t) for t in p)))
    check(scores == {-15: 34, -18: 20}, "score tally")
    # Comparing multisets ignores which words actually coincide.
    shifts = [Counter({v.mul(t, (0, 1)): n for t, n in h.items()}) for h in profiles]
    best = max(sum((g & h).values()) for g, h in product(profiles, shifts))
    check(best == 6, "phase-normalized matching")
    print("54 classes, closed under pivots. Scores", dict(scores))
    print("At most", best, "coefficient matches. A 38-word identity needs 12.")
    print("Length seven needs at least 39 words in this dictionary.")


def main():
    classes = classify(starting_orbits())
    certify(classes)
    if len(sys.argv) == 3 and sys.argv[1] == "--output":
        Path(sys.argv[2]).write_text(
            "".join(" ".join(map(str, s)) + "\n" for s in classes)
        )
    elif len(sys.argv) > 1:
        raise SystemExit("usage: python verify_25.py [--output file]")


if __name__ == "__main__":
    main()

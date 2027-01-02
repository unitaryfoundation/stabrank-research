"""Integral checks for the three-letter substitution. No numerical eigensolver."""

from itertools import product


def require(ok, what):
    if not ok:
        raise ArithmeticError(what)


# (r,s) represents r+s*z, where z^2=z-1.
zero, one, z = (0, 0), (1, 0), (0, 1)


def times(x, y):
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c + b * d)


def total(seq):
    a = b = 0
    for r, s in seq:
        a += r
        b += s
    return a, b


def check_face():
    # Tang, Zhu, Bai and Wang, Appendix E. These are the entries of M.
    A, B, C = "aaaa", "bbbb", "cccc"

    def pair(w, coeff=one, extra=None):
        u, v = sorted(set(w))
        other = w.translate(str.maketrans(u + v, v + u))
        return {w: coeff, other: coeff, **(extra or {})}

    M = [
        [pair("acac"), pair("abba", (0, -1), {B: (-1, 2)}), pair("bbcc", (1, -1))],
        [
            pair("aabb", one, {A: (-2, 1)}),
            pair("bcbc", (0, -1)),
            pair("acca", (1, -1), {C: (-1, 2)}),
        ],
        [
            pair("bccb", (-1, 0), {B: (2, -1), C: (1, 1)}),
            pair("aacc", z, {A: (1, -2)}),
            pair("abab", (-1, 1)),
        ],
    ]
    N = {A: (-1, 1), B: (-1, 1), C: (0, -1)}
    D = {A: one, B: (0, -1), C: one}
    n = [one, one, (-1, 0)]
    e = [(0, -1), one, (1, -1)]
    r = [one, z, zero]
    ids = range(3)

    def dot(row, v):
        return total(times(x, y) for x, y in zip(row, v, strict=True))

    for w in product("ab", repeat=4):

        def evaluate(entry):
            return total(
                t
                for word, t in entry.items()
                if all(i in (j, "c") for i, j in zip(word, w, strict=True))
            )

        T = [[evaluate(M[j][i]) for j in ids] for i in ids]
        for i in ids:
            require(dot(T[i], n) == times(evaluate(N), n[i]), "kernel")
            require(
                dot([T[j][i] for j in ids], e) == times(evaluate(D), e[i]), "cokernel"
            )
        u = [dot(row, r) for row in T]
        v = one
        for _ in range(w.count("b")):
            v = times(v, z)
        require(
            total([u[0], u[2]]) == v and total([u[1], u[2]]) == times(z, v), "middle"
        )

    # Enumerate closed walks. Count every path outside the constant-block sector.
    def constant(w):
        return w in (A, B, C)

    counted = [[0] * 3 for _ in ids]

    def record(first):
        i, j = map("abc".index, first[:2])
        counted[i][j] += 1

    for start in product(ids, repeat=4):
        entries = [M[i][j] for i, j in zip(start, start[1:] + start[:1], strict=True)]
        for w in product(*entries):
            if not all(map(constant, w)):
                record(w[0])
    for w in product((A, B, C), repeat=4):
        record(w[0])
    require(
        counted == [[623, 350, 350], [350, 697, 300], [350, 300, 697]], "joint count"
    )
    K = [counted[2], counted[0], counted[1]]
    h = [1017853170755, 1000000000000, 1013770253051]
    margins = [
        1338942114 * y - 10**6 * sum(x * v for x, v in zip(row, h, strict=True))
        for row, y in zip(K, h, strict=True)
    ]
    require(min(margins) > 0, "growth")
    print("16 flag checks, 4017 words. Positive integer margins", margins)


if __name__ == "__main__":
    check_face()

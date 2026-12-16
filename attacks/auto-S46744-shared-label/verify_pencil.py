"""Checks for the polynomial pencil test. Python 3.10+, standard library."""
from fractions import Fraction as Q


def check(ok, name):
    if not ok:
        raise ArithmeticError(name)


def cut(q, i):
    j = q-i-1
    cycle = {(a, b, (b+a) % q) for b in range(q) for a in (0, 1)}
    kept = set()
    for a, b, c in cycle:
        weight = int(c <= i) - int(b < i)
        check(weight >= 0, "nonnegative weights")
        if not weight:
            kept.add((a, b, c))
    left = {(a, b, b+a) for b in range(i) for a in (0, 1)}
    right = {(a, q-1-c-a, q-1-c) for c in range(j) for a in (0, 1)}
    check(kept == left | right, "two orientations")
    for h in (1, 2):
        check(not {x[h] for x in left} & {x[h] for x in right}, "disjoint legs")


def companion(m):
    # Companion in the Krylov basis. The last column is arbitrary.
    for seed in range(7):
        c = [(seed+k+1)**2 % 17-8 for k in range(m)]
        x = [[int(i == j+1) if j < m-1 else c[i] for j in range(m)] for i in range(m)]
        cols = [[int(i == j) for i in range(m)] for j in range(m)] + [c]
        got = [[[0]*m for _ in range(m)] for _ in range(2)]
        for a in (0, 1):
            for j in range(m):
                for i, v in enumerate(cols[a+j]):
                    got[a][i][j] += v
        check(got == [cols[:-1], x], "companion restriction")



def sym_dimension(d, b, output):
    # Eliminate modulo 101. The integer proof supplies matching lower bounds.
    rows = {}
    for x in range(d):
        for y in range(x):
            eqs = {}
            for z in range(b):
                eqs.setdefault(output(x, z), {})[y*b+z] = 1
                eqs.setdefault(output(y, z), {})[x*b+z] = -1
            for row in eqs.values():
                while row:
                    p = min(row)
                    if p not in rows:
                        q = pow(row[p], -1, 101)
                        rows[p] = {i: v*q % 101 for i, v in row.items()}
                        break
                    q = row[p]
                    for i, v in rows[p].items():
                        row[i] = (row.get(i, 0)-q*v) % 101
                        if row[i] == 0:
                            del row[i]
    return d*b-len(rows)


def symmetrizers():
    for d in range(2, 13):
        for b in range(1, 19):
            k = sym_dimension(d, b, lambda a, c: a+c)
            check(k == max(0, b-d+1), "multiplication symmetrizer")
    for n in range(1, 5):
        k = sym_dimension(2**n, 2**n, lambda a, c: (a & c, a ^ c))
        check(k == 1, "multilinear symmetrizer")
    check(3*2+2*3 == 12 and 3*5+2*6 == 27, "block dimensions")
    print("202 symmetrizer dimensions passed")


def commutant(size_b, size_c, table):
    # Each input pair maps to one output coordinate.
    rows = {}
    n = size_b**2
    for line in table:
        for j, z in enumerate(line):
            by_output = [{n+y*size_c+z: -1} for y in range(size_c)]
            for i, y in enumerate(line):
                by_output[y][i*size_b+j] = 1
            for row in by_output:
                while row:
                    k = min(row)
                    value = row[k]
                    if k not in rows:
                        inv = pow(value, -1, 101)
                        rows[k] = {i: v*inv % 101 for i, v in row.items()}
                        break
                    for i, v in rows[k].items():
                        row[i] = (row.get(i, 0)-value*v) % 101
                        if not row[i]:
                            del row[i]
    return n+size_c**2-len(rows)


def exchange():
    # S = P_2^2 times a BC wire, T = P_8 times an AC wire
    src = [[9*h+3*(a+j)+b+k for h in range(2) for j in range(2) for k in range(2)]
           for a in range(2) for b in range(2)]
    tgt = [[9*h+a+j for j in range(8)] for h in range(2) for a in range(2)]
    check(commutant(8, 18, src) == 4, "source invariant")
    check(commutant(8, 18, tgt) == 1, "target invariant")
    for n in range(1, 25):
        p = [list(range(n)), list(range(1, n+1))]
        check(commutant(n, n+1, p) == 1, "pencil invariant")
    print("Wire exchange dimensions 4 and 1 passed")


S = 10**25


def lower(x):
    return Q(int(x*S), S)


def upper(x):
    return lower(x) + Q(1, S)


def ln(x):
    check(1 <= x <= 2, "log range")
    r = (x-1)/(x+1)
    part = 2*sum(r**j/j for j in range(1, 62, 2))
    return lower(part), upper(part+2*r**63/(63*(1-r*r)))


ll, lh = ln(Q(2))


def bits(x):
    a, b = ln(x)
    return lower(a/lh), upper(b/ll)


def exp(y):
    check(0 < y < 3, "exp range")
    p = Q(1)
    s = p
    for k in range(1, 55):
        p *= y/k
        s += p
    return lower(s), upper(s+p*y/55/(1-y/56))


def constants():
    a0, a1 = bits(Q(4, 3))
    u0, u1 = lower(Q(1, 2)+1/(8*a1)), upper(Q(1, 2)+1/(8*a0))
    t0, t1 = lower(1-1/(16*a0*a0)), upper(1-1/(16*a1*a1))
    l, h = bits(Q(5, 3))
    check(Q(12707486468, 10**10) < u0+t0*l <= u1+t1*h < Q(12707486469, 10**10),
          "point test threshold")

    # Compare 2^(x/t)+2^(u/t) with 2^((1+c+t)/t).
    def compare(x, c, above):
        low = exp(lower(x*ll/t1))[0] + exp(lower(u0*ll/t1))[0]
        high = exp(upper(x*lh/t0))[1] + exp(upper(u1*lh/t0))[1]
        want0 = exp(lower((1+c+t1)*ll/t1))[0]
        want1 = exp(upper((1+c+t0)*lh/t0))[1]
        check(low > want1 if above else high < want0, "rate comparison")

    compare(Q(12777366100, 10**10), Q(7, 100), False)
    compare(Q(12777366101, 10**10), Q(7, 100), True)
    compare(Q(1278, 1000), Q(701650963, 10**10), True)
    compare(Q(1278, 1000), Q(701650964, 10**10), False)
    # log_2((5+sqrt(33))/4) = 1 + log_2((5+sqrt(33))/8)
    r = Q(57445626465380286, 10**16)
    check(r*r < 33 < (r+Q(1, 10**16))**2, "root bounds")
    z0 = bits((5+r)/8)[0]
    z1 = bits((5+r+Q(1, 10**16))/8)[1]
    check(Q(7231488268, 10**11) < u0+t0*z0-1 < u1+t1*z1-1 < Q(7231488269, 10**11),
          "conditional exchange threshold")
    print("Pencil thresholds and sufficient rate passed")


if __name__ == "__main__":
    for m in range(1, 65):
        companion(m)
    for q in range(3, 81):
        for i in range(1, q-1):
            cut(q, i)
    print("448 companion restrictions and 3081 cuts passed")
    symmetrizers()
    exchange()
    constants()

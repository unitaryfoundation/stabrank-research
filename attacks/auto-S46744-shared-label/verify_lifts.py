"""Finite checks for LIFTS.md. All phases are powers of i, stored modulo four."""
from collections import Counter
from itertools import combinations, product


def check(value, why):
    if not value:
        raise ArithmeticError(why)


def dot(a, b):
    return (a & b).bit_count() & 1


def linear_coordinates(n, first=()):
    """A linear isomorphism sending the independent list first to unit bits."""
    basis = [0]
    for x in (*first, *range(1 << n)):
        if x not in basis:
            basis += [x ^ y for y in basis]
    check(len(basis) == 1 << n, "basis")
    return {v: i for i, v in enumerate(basis)}


EDGES = ((0, 1), (0, 2), (1, 2))


def local_phase(k, ghz, marks, shifts, f):
    """One local diagonal, using only GHZ bits at k and its incident edges."""
    e = 0
    for mark, (i, j) in zip(marks, EDGES):
        if k in (i, j) and shifts[i] != shifts[j]:
            diff = shifts[i] ^ shifts[j]
            bit = diff & -diff
            e += 2 * mark * int(bool(ghz & bit))
    d = shifts[0]
    if d and k in (0, 2):
        anchor = d & -d
        # Opposite S powers on the shifted sites, paired CZs elsewhere.
        e += (-1 if k == 0 else 1) * (f & d & ghz).bit_count()
        if ghz & anchor:
            e += 2 * dot(ghz, f & ~d)
    return e


def compressed_forms():
    count = Counter()
    for g in range(4):
        vectors = range(1 << g)
        for d, e in product(vectors, repeat=2):
            old = (d, e, 0)
            rank = len(set(old)) - 1
            if rank == 1:
                i = next(k for k in range(3) if old.count(old[k]) == 1)
                perm = (i,) + tuple(k for k in range(3) if k != i)
            else:
                perm = (0, 1, 2)
            shifts = tuple(old[k] ^ old[perm[2]] for k in perm)
            a, b, c = shifts
            check(c == 0 and (a != 0) == (rank > 0)
                  and (b != 0) == (rank == 2), "permutation")
            change = linear_coordinates(g, (a, b))
            choices = [tuple(product(*([0, 1] if (m >> j) & 1 else [0]
                                       for j in range(3)))) for m in range(8)]
            for f, m in product(vectors, range(8)):
                case = ("W" if rank == 2 else
                        "Pauli" if rank == 1 and (m & 4) else
                        "local GHZ shift" if rank == 1 else
                        "W after H" if m == 7 else "local diagonal")
                count[case] += 1
                if case == "local diagonal":
                    check(any(all(k in edge for j, edge in enumerate(EDGES)
                                  if m & (1 << j)) for k in range(3)), "one site")
                seen = set()
                for l, r0, marks in product(range(2), vectors, choices[m]):
                    oldbits = tuple(r0 ^ (t*l) for t in old)
                    bits = tuple(oldbits[k] for k in perm)
                    r = bits[2]
                    x, y, z = marks
                    phase = 2*l*(dot(f, r0)+x+y+z)
                    phase += sum(local_phase(k, bits[k], marks, shifts, f)
                                 for k in range(3))
                    # Constant branch phase removed by an input S power.
                    phase -= l*(2*dot(f, old[perm[2]])-(f & a).bit_count())
                    if rank == 0:
                        label = dot(f, r) ^ x ^ y ^ z
                        if m == 7:
                            X = x ^ dot(f, r)  # A and B both hold r
                            check(label == (X ^ y ^ z), "Hadamard parity")
                            seen.add((r, X, y, z, l))
                        check((phase-2*l*label) % 4 == 0, "diagonal")
                        continue
                    A, B, C = (change[t] for t in bits)
                    check(A >> rank == B >> rank == C >> rank, "unused GHZ")
                    if rank == 1:
                        check((phase-2*l*z) % 4 == 0, "Pauli sign")
                        check((A ^ l) == B == C, "Pauli permutation")
                        seen.add((C, l, x, y, z))
                    else:
                        check(phase % 4 == 0, "all phases removed")
                        from_a = ((A ^ (A >> 1)) & 1, (A >> 1) & 1)
                        from_b = ((B ^ (B >> 1)) & 1, B & 1)
                        from_c = ((C >> 1) & 1, C & 1)
                        X, Y = from_a
                        Z = from_b[1]
                        check(from_b[0] == X and from_c == (Y, Z)
                              and X ^ Y ^ Z == l, "three wire labels")
                        seen.add((A >> 2, X, Y, Z, x, y, z))
                if rank or m == 7:
                    check(len(seen) == (2 << g)*len(choices[m]), "bijection")
    check(sum(count.values()) == 4680, "all small binary data")
    print("Normal forms through three GHZ factors", dict(count))


def affine_supports(n):
    """All affine subspaces with a chosen origin and basis extension."""
    size = 1 << n
    for mask in range(1, 1 << size):
        root = (mask & -mask).bit_length()-1
        support = {v for v in range(size) if mask >> v & 1}
        diff = {v ^ root for v in support}
        if not all(x ^ y in diff for x in diff for y in diff):
            continue
        coord = linear_coordinates(n, sorted(diff))
        check({coord[t] for t in diff} == set(range(len(diff))), "linear support")
        yield root, coord, support


def stabilizers(n):
    for root, coord, supp in affine_supports(n):
        d = len(supp).bit_length()-1
        pairs = list(combinations(range(d), 2))
        for lin, quad in product(product(range(4), repeat=d),
                                 product(range(2), repeat=len(pairs))):
            def q(v):
                u = coord[v]
                w = [(u >> i) & 1 for i in range(d)]
                return (sum(a*x for a, x in zip(lin, w))
                        + 2*sum(a*w[i]*w[j] for a, (i, j) in zip(quad, pairs))) % 4

            yield root, coord, supp, [q(i) for i in range(1 << n)]


def check_denominators(n):
    D = 1 << n
    count = 0
    for root, coord, supp, q in stabilizers(n):
        count += 1
        # W. Move the translation to edge AB and use the same linear
        # change of variables on each edge. Remove all phases locally.
        d = len(supp).bit_length()-1
        for x, y, z in product(range(D), repeat=3):
            X = x ^ root
            parity = x ^ y ^ z
            free = (coord[X] ^ coord[y] ^ coord[z]) < 1 << d
            check(free == (parity in supp), "free coordinates")
            if free:
                at_a = q[X ^ y] - q[X]
                at_b = q[X ^ z] - q[z]
                at_c = q[y ^ z] - q[y]
                check((at_a + at_b + at_c - q[parity ^ root]) % 4 == 0,
                      "quadratic phase separation")
        # Pauli. Each translated ray is hit D times. Inner products
        # between distinct rays vanish (Gaussian integer arithmetic).
        rays = Counter()
        for a, b in product(range(D), repeat=2):
            exponents = {j ^ a: q[j ^ root]+2*dot(b, j) for j in supp}
            off = exponents[min(exponents)]
            v = tuple((exponents[j]-off) % 4 if j in exponents else -1
                      for j in range(D))
            rays[v] += 1
        check(len(rays) == D and set(rays.values()) == {D}, "Pauli multiplicities")
        for u, v in combinations(rays, 2):
            c = Counter((a-b) % 4 for a, b in zip(u, v) if min(a, b) >= 0)
            check(c[0] == c[2] and c[1] == c[3], "orthogonal rays")
    check(count == (0, 6, 60, 1080)[n], "complete stabilizer list")
    print("Stabilizer inputs", n, "qubits", count)


def cycle():
    # Apply the unnormalized Hadamard at both ends of the BC bit.
    # Compare the complete transformed support, including the two phases.
    tensor = Counter()
    for x, y, u, v in product(range(2), repeat=4):
        c = sum((-1)**(z*(x*y+u+v)) for z in range(2))
        if c:
            tensor[x ^ y, x, (-x-2*u) % 4, (-y-2*(v ^ y)) % 4] += c
    want = Counter({(a, b % 2, b, (b+a) % 4): 2
                    for a in range(2) for b in range(4)})
    check(tensor == want, "cycle representation")
    print("Cycle support", len(tensor))


def weights():
    # W(1,z) after phase changes and bit flips. The exponent identity
    # also holds for nonunit z, including sqrt(2)-1.
    for x, y, z in product(range(2), repeat=3):
        p = x ^ y ^ z
        q = x+y+z-2*(x*y+x*z+y*z)
        check(p == q+4*x*y*z, "single changed entry")
        check(((x ^ 1) ^ y ^ z) == 1-p, "inversion")
    # Bloch coordinates are in units of 1/sqrt(2).
    orbit = {(1, 1, 0)}
    while True:
        old = len(orbit)
        orbit |= {(z, -y, x) for x, y, z in orbit}  # H
        orbit |= {(-y, x, z) for x, y, z in orbit}  # S
        if len(orbit) == old:
            break
    check(len(orbit) == 12, "Clifford orbit")
    check(all(sorted(map(abs, v)) == [0, 1, 1] for v in orbit), "two orbits")
    print("T orbit", Counter(z for x, y, z in orbit))


if __name__ == "__main__":
    print("Largest table is a set of at most 128 coordinate tuples.")
    weights()
    cycle()
    compressed_forms()
    for n in (1, 2, 3):
        check_denominators(n)
    print("PASS")

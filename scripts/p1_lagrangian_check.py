r"""Verification for the sharp projection-separation lemma (writeup/wstate/main.tex).

Phase space is F_2^{2n} with the symplectic form omega((a,b),(a',b')) = a.b' + a'.b.
A Lagrangian is an n-dimensional isotropic subspace.  Write L_Z = {(0,b)} for the
Lagrangian of the computational basis and

    B = { (0,0), (1^n,0), (0,1^n), (1^n,1^n) }

for the four "uniform" phase-space points (the Paulis I, X^n, Z^n, Y^n), on which the
separating device of Section 7.3 of the paper can fail.

We check, by exhaustive enumeration of all Lagrangians for n = 2,3,4:

  (1) the number of Lagrangians is prod_{k<=n} (2^k + 1);
  (2) min over L != L_Z of |L \ L_Z| equals exactly 2^{n-1};
  (3) the number of Lagrangians L != L_Z with L \ L_Z contained in B is
      0 for n >= 3 and 1 for n = 2 (the GHZ Lagrangian).

(2) is the counting fact behind the corollary "a failure set is harmless whenever
|B \ L_0| < 2^{n-1}"; (3) is the statement that L_0 = L_Z suffices for phi^{tensor n}
exactly when n >= 3.

Run with:  uv run python scripts/p1_lagrangian_check.py
"""

from itertools import combinations


def bits(v, m):
    return [(v >> i) & 1 for i in range(m)]


def omega(u, v, n):
    """Symplectic form on F_2^{2n}, points encoded as integers with the low n bits
    carrying a (the X-part) and the high n bits carrying b (the Z-part)."""
    a, b = u & ((1 << n) - 1), u >> n
    ap, bp = v & ((1 << n) - 1), v >> n
    return (bin(a & bp).count("1") + bin(ap & b).count("1")) & 1


def subspaces_rref(dim, m):
    """All `dim`-dimensional subspaces of F_2^m, each as a tuple of basis vectors in
    reduced row echelon form (so each subspace is produced exactly once)."""
    for pivots in combinations(range(m), dim):
        free = [c for c in range(m) if c not in pivots]
        # free columns strictly to the right of pivot i and not themselves pivots
        slots = [[c for c in free if c > pivots[i]] for i in range(dim)]
        total = sum(len(s) for s in slots)
        for mask in range(1 << total):
            rows, k = [], 0
            for i in range(dim):
                r = 1 << pivots[i]
                for c in slots[i]:
                    if (mask >> k) & 1:
                        r |= 1 << c
                    k += 1
                rows.append(r)
            yield tuple(rows)


def span(basis):
    pts = {0}
    for r in basis:
        pts |= {p ^ r for p in pts}
    return pts


def lagrangians(n):
    m = 2 * n
    out = []
    for basis in subspaces_rref(n, m):
        if all(omega(basis[i], basis[j], n) == 0 for i in range(n) for j in range(i + 1, n)):
            out.append(frozenset(span(basis)))
    return out


def main():
    for n in (2, 3, 4):
        LZ = frozenset(b << n for b in range(1 << n))
        ones = (1 << n) - 1
        B = {0, ones, ones << n, ones | (ones << n)}
        Ls = lagrangians(n)

        expected = 1
        for k in range(1, n + 1):
            expected *= 2 ** k + 1
        assert len(Ls) == expected, (n, len(Ls), expected)
        assert LZ in Ls
        assert len(set(Ls)) == len(Ls)

        others = [L for L in Ls if L != LZ]
        gaps = [len(L - LZ) for L in others]
        hidden = [L for L in others if (L - LZ) <= B]

        print(f"n = {n}")
        print(f"  Lagrangians                     : {len(Ls)} (= prod (2^k+1) = {expected})")
        print(f"  min |L \\ L_Z| over L != L_Z     : {min(gaps)} (2^(n-1) = {2**(n-1)})")
        print(f"  |B \\ L_Z|                       : {len(B - LZ)}")
        print(f"  Lagrangians with L \\ L_Z <= B   : {len(hidden)}")
        for L in hidden:
            gen = sorted(L - LZ)
            print("     "
                  + ", ".join("(%s,%s)" % ("".join(map(str, bits(q & ones, n))),
                                           "".join(map(str, bits(q >> n, n))))
                              for q in gen))
        assert min(gaps) == 2 ** (n - 1)
        assert len(hidden) == (1 if n == 2 else 0)
    print("\nAll assertions passed.")


if __name__ == "__main__":
    main()

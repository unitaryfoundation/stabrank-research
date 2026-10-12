"""Route 39 (round 29), referee of route 38: the Gram examples of S1360 and S1365.

Usage: uv run --with numpy python scripts/r29_39_gram.py NMAX
  B1^{(x)n}, n<=NMAX: exact det S, det G, Smith exponents of B; lambda_min(Ghat) vs (1-2^-1/2)^n.
  Pauli-Z basis, n<=3: det G = 2^(n 2^n), l(B) = sum of Smith exponents = n 2^n.
  Sieve pairs {1_E, (-1)^q 1_E}, q = x0x1+..., d = 2,4,6: exact <.,.>, lambda_min, a_max (r26_04_amax).
  Sieve square (d=4 pair)^{(x)2} on 8 qubits: a_max and lambda_min.
"""
import sys, itertools
from fractions import Fraction as Fr
import numpy as np
import r26_04_amax as A


def det_int(mat):
    a = [[Fr(c) for c in r] for r in mat]; m = len(a); d = Fr(1)
    for c in range(m):
        p = next((r for r in range(c, m) if a[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            a[c], a[p] = a[p], a[c]; d = -d
        d *= a[c][c]
        for r in range(c + 1, m):
            f = a[r][c] / a[c][c]
            a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return d


def real_states_info(states, n):
    """states: lists of length 2^n with entries -1 (off) or 0/2 (+1/-1). Returns S, G, dims."""
    S = [[0 if s[x] < 0 else (1 if s[x] == 0 else -1) for s in states] for x in range(1 << n)]
    M = len(states)
    G = [[sum(S[x][l] * S[x][m] for x in range(1 << n)) for m in range(M)] for l in range(M)]
    dims = [G[l][l].bit_length() - 1 for l in range(M)]
    Gh = np.array([[G[l][m] / 2 ** ((dims[l] + dims[m]) / 2) for m in range(M)] for l in range(M)])
    return S, G, dims, float(np.linalg.eigvalsh(Gh)[0])


def smith_B(S):
    cols = [[(S[x][l], 0) for x in range(len(S))] for l in range(len(S[0]))]
    return A.smith_exponents(cols)


def main(nmax):
    for n in range(1, nmax + 1):
        sts = [[0 if (x & ~T) == 0 else -1 for x in range(1 << n)] for T in range(1 << n)]
        S, G, dims, lam = real_states_info(sts, n)
        ex = smith_B(S)
        print(f"B1^{n}: det S={det_int(S)}, det G={det_int(G)}, sum d={sum(dims)}, l(B)={sum(ex)}, "
              f"lam_min={lam:.12e}, (1-2^-.5)^n={(1 - 2 ** -0.5) ** n:.12e}, log_M lam={np.log2(lam) / n:.6f}")
    for n in (1, 2, 3):
        sts = [[2 * (bin(x & z).count('1') % 2) for x in range(1 << n)] for z in range(1 << n)]
        S, G, dims, lam = real_states_info(sts, n)
        ex = smith_B(S)
        print(f"Z-basis n={n}: det G={det_int(G)} = 2^{n * 2 ** n}? {det_int(G) == 2 ** (n * 2 ** n)}, "
              f"l(B)={sum(ex)}, sum d={sum(dims)}, lam_min={lam}")
    for d in (2, 4, 6):
        q = lambda x: sum(((x >> (2 * i)) & 1) * ((x >> (2 * i + 1)) & 1) for i in range(d // 2)) % 2
        sts = [[0] * (1 << d), [2 * q(x) for x in range(1 << d)]]
        S, G, dims, lam = real_states_info(sts, d)
        out = A.sigma_and_amax(sts)
        print(f"sieve pair d={d}: <1_E,(-1)^q 1_E>={G[0][1]}, lam_min={lam:.12f} vs 1-2^-d/2={1 - 2 ** (-d / 2):.12f}, "
              f"rays={out['nsigma']}, exps={out['exps']}, exps_B={out['exps_B']}, a_max={out['amax']}")
    q4 = lambda x: (((x >> 0) & (x >> 1)) ^ ((x >> 2) & (x >> 3))) & 1
    sts = []
    for e1, e2 in itertools.product((0, 1), repeat=2):
        sts.append([2 * ((e1 * q4(x & 15) + e2 * q4(x >> 4)) % 2) for x in range(256)])
    S, G, dims, lam = real_states_info(sts, 8)
    out = A.sigma_and_amax(sts)
    print(f"sieve square d=4: lam_min={lam:.12f} vs (3/4)^2={0.5625}, rays={out['nsigma']}, "
          f"exps={out['exps']}, a_max={out['amax']}")


if __name__ == "__main__":
    main(int(sys.argv[1]))

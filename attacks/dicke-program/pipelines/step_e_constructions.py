"""Explicit constructions with exact verification, the recursive
(block) identity, and structure statistics of the lifted decomposition
lists (recomputed after the normalisation fix in describe_term).

Constructions. With A_k = sum_{|x| = k mod 2} |x> and B_k = sum_{|x| = k mod 2}
i^{|x|} |x> (both stabilizer states: A_k = |+>^n + (-1)^k |->^n up to
scale, B_k = S^{(x) n} A_k), Sym_k = (A_k + (-i)^k B_k) / 2 is the indicator
of |x| = k mod 4. So D(n, k) is a combination of two stabilizer states
whenever k is the only weight in 0..n congruent to k mod 4, and otherwise
Sym_k minus the other weights in that class.
"""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402

OUT = os.path.join(dl.HERE, "data")


def parity_states(n, k):
    w = dl.weights(n)
    A = ((w % 2) == (k % 2)).astype(complex)
    B = A * (1j ** w)
    return A, B


def basis_string(n, bits):
    v = np.zeros(1 << n, dtype=complex)
    v[int("".join(map(str, bits)), 2)] = 1
    return v


def w_pairs(n):
    """W_n as ceil(n/2) stabilizer terms: Bell pairs on (2j, 2j+1), and a
    singleton |0..01> when n is odd."""
    terms = []
    for j in range(n // 2):
        v = np.zeros(1 << n, dtype=complex)
        for pos in (2 * j, 2 * j + 1):
            bits = [0] * n
            bits[pos] = 1
            v += basis_string(n, bits)
        terms.append(v)
    if n % 2:
        bits = [0] * n
        bits[-1] = 1
        terms.append(basis_string(n, bits))
    return terms


def check(name, n, k, terms):
    psi = dl.dicke(n, k)
    c, res = dl.fit(np.column_stack(terms), psi)
    params = [dl.term_from_vector(v, 2, n) for v in terms]
    coeffs = dl.exact_verify(params, n, k)
    info = dl.describe_decomposition(terms, psi, n)
    print(f"{name}: {len(terms)} terms, numerical residual {res:.1e}, exact coefficients "
          f"{coeffs}; real {info['real']}, CSS {info['css']}, every term symmetric "
          f"{info['term_symmetric']}, set symmetric {info['set_symmetric']}, "
          f"supports {info['supports']}")
    assert coeffs is not None and res < 1e-9
    return params, [str(x) for x in coeffs]


def kron_all(vs):
    out = vs[0]
    for v in vs[1:]:
        out = np.kron(out, v)
    return out


results = {}
A, B = parity_states(4, 1)
results["W_4"] = check("W_4 = Sym_1(4)", 4, 1, [A, B])
A, B = parity_states(4, 2)
results["D(4,2)"] = check("D(4,2) = Sym_2(4) - GHZ", 4, 2,
                          [A, basis_string(4, [0] * 4) + basis_string(4, [1] * 4)])
A, B = parity_states(5, 2)
results["D(5,2)"] = check("D(5,2) = Sym_2(5)", 5, 2, [A, B])
A, B = parity_states(5, 1)
results["W_5_sym"] = check("W_5 = Sym_1(5) - |11111>", 5, 1, [A, B, basis_string(5, [1] * 5)])
results["W_5_pairs"] = check("W_5 by Bell pairs", 5, 1, w_pairs(5))
results["W_6_pairs"] = check("W_6 by Bell pairs", 6, 1, w_pairs(6))
results["W_7_pairs"] = check("W_7 by Bell pairs", 7, 1, w_pairs(7))
A, B = parity_states(6, 2)
results["D(6,2)"] = check("D(6,2) = Sym_2(6) - |1^6>", 6, 2, [A, B, basis_string(6, [1] * 6)])
A, B = parity_states(6, 3)
results["D(6,3)"] = check("D(6,3) = Sym_3(6)", 6, 3, [A, B])
A, B = parity_states(7, 3)
results["D(7,3)"] = check("D(7,3) = Sym_3(7) - |1^7>", 7, 3, [A, B, basis_string(7, [1] * 7)])
# D(7,2) = |0> D(6,2) + |1> W_6 with the 3 + 3 terms above
e0, e1 = np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)
A6, B6 = parity_states(6, 2)
terms72 = [np.kron(e0, t) for t in (A6, B6, basis_string(6, [1] * 6))]
terms72 += [np.kron(e1, t) for t in w_pairs(6)]
results["D(7,2)_6"] = check("D(7,2) = |0> D(6,2) + |1> W_6", 7, 2, terms72)
A, B = parity_states(8, 4)
results["D(8,4)"] = check("D(8,4) = Sym_0(8) - |0^8> - |1^8>", 8, 4,
                          [A, B, basis_string(8, [0] * 8), basis_string(8, [1] * 8)])
A, B = parity_states(8, 3)
X8 = [v[::-1] for v in w_pairs(8)]      # D(8,7) = X^8 W_8
results["D(8,3)"] = check("D(8,3) = Sym_3(8) - D(8,7)", 8, 3, [A, B] + X8)
with open(os.path.join(OUT, "constructions.json"), "w") as f:
    json.dump(results, f, indent=1)

# ---- recursive identity D(a+b, k) = sum_j sqrt(C(a,j) C(b,k-j) / C(a+b,k)) D(a,j) (x) D(b,k-j)
print("\nblock identity residuals:")
worst = 0.0
for n in range(2, 9):
    for a in range(1, n):
        b = n - a
        for k in range(0, n + 1):
            s = np.zeros(1 << n, dtype=complex)
            for j in range(max(0, k - b), min(a, k) + 1):
                s += math.sqrt(math.comb(a, j) * math.comb(b, k - j) / math.comb(n, k)) * \
                    np.kron(dl.dicke(a, j), dl.dicke(b, k - j))
            worst = max(worst, float(np.linalg.norm(s - dl.dicke(n, k))))
print(f"  every (a, b, k) with a + b <= 8: largest residual {worst:.1e}")

# implied upper bounds from the exact values established here
chi = {}
for n in range(1, 8):
    chi[(n, 0)] = chi[(n, n)] = 1
    chi[(n, 1)] = chi[(n, n - 1)] = math.ceil(n / 2) if n >= 2 else 1
chi[(4, 2)] = 2
chi[(5, 2)] = chi[(5, 3)] = 2
chi[(6, 2)] = chi[(6, 4)] = 3
chi[(6, 3)] = 2
chi[(7, 3)] = chi[(7, 4)] = 3
chi[(7, 2)] = chi[(7, 5)] = None    # open: 4 <= chi <= 6
print("\nbest block bound sum_j chi(D(a,j)) chi(D(b,k-j)) over splits a + b = n, versus the exact value:")
for (n, k) in [(4, 2), (5, 2), (6, 2), (6, 3), (7, 2), (7, 3), (6, 1), (7, 1)]:
    best = None
    for a in range(1, n):
        b = n - a
        tot = 0
        ok = True
        for j in range(max(0, k - b), min(a, k) + 1):
            x, y = chi.get((a, j)), chi.get((b, k - j))
            if x is None or y is None:
                ok = False
                break
            tot += x * y
        if ok and (best is None or tot < best[0]):
            best = (tot, a, b)
    print(f"  D({n},{k}): block bound {best[0]} (split {best[1]}+{best[2]}), exact {chi[(n, k)]}")

# ---- structure of the lifted lists, recomputed
for name, n, k in (("W_6", 6, 1), ("D(6,2)", 6, 2)):
    path = os.path.join(OUT, f"decs_D{n}_{k}_rank3_lifted.npz")
    z = np.load(path)
    psi = dl.dicke(n, k)
    stats = {"real": 0, "css": 0, "term_symmetric": 0, "set_symmetric": 0}
    supports = {}
    cnt = 0
    for key in z.files:
        M = z[key]
        terms = [M[:, j] for j in range(M.shape[1])]
        info = dl.describe_decomposition(terms, psi, n)
        for s in stats:
            stats[s] += int(info[s])
        sp = tuple(sorted(info["supports"]))
        supports[sp] = supports.get(sp, 0) + 1
        cnt += 1
    print(f"\n{name}: {cnt} rank-3 decompositions (representatives): {stats}, supports {supports}")

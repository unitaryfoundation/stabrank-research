"""Sanity checks for all_states_transfer.tex.

Numerics only; the proofs are in the note.  Run with a Python that has
numpy, for example the stabrank virtual environment:

    nice -n 19 ../../stabrank/.venv/bin/python all_states_transfer_checks.py

Runs in a few seconds and well under 2 GB.  Every check prints one line and
raises AssertionError on failure.

Checked:
  1. the generalized Dicke expansion psi^{(x) m} = sum_mu psi^mu delta_mu,
     the count binom(m + 2^d - 1, 2^d - 1) <= (m + 1)^(2^d - 1);
  2. the parity weights P_U determine the count vector (Lemma on parity
     weights), and the Walsh family {1} u {pi_U} is a basis;
  3. the counting circuit, simulated as a classical reversible circuit on
     every input: digits correct, Toffoli count (2^d - 1)(m - h(m));
  4. the Pauli test for stabilizer states (random states versus random
     stabilizer states);
  5. the stabilizer 3-design identity at n = 1, 2 and the moment identity of
     the lemma on 3-design moments at n = 1, 2, 3, including kappa_n;
  6. the reduction lemma on random 2- and 3-qubit states, the CCZ state, and
     the orthogonal-slices family alpha|0>|s0> + beta|1>|s1>.
"""

import itertools
import math
import sys
import time

import numpy as np

rng = np.random.default_rng(20260930)
TOL = 1e-9

# ---------------------------------------------------------------------------
# gates and stabilizer states

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
S = np.diag([1, 1j]).astype(complex)
PAULI1 = {"I": I2, "X": X, "Y": Y, "Z": Z}


def kron(*ops):
    out = np.array([[1.0 + 0j]])
    for o in ops:
        out = np.kron(out, o)
    return out


def single(n, i, g):
    return kron(*[g if k == i else I2 for k in range(n)])


def cnot(n, c, t):
    dim = 2**n
    U = np.zeros((dim, dim), dtype=complex)
    for x in range(dim):
        bits = [(x >> (n - 1 - k)) & 1 for k in range(n)]
        if bits[c]:
            bits[t] ^= 1
        y = sum(b << (n - 1 - k) for k, b in enumerate(bits))
        U[y, x] = 1
    return U


def swap(n, i, j):
    return cnot(n, i, j) @ cnot(n, j, i) @ cnot(n, i, j)


def pauli_string(n, label):
    return kron(*[PAULI1[c] for c in label])


def all_paulis(n):
    return ["".join(p) for p in itertools.product("IXYZ", repeat=n)]


def canonical(v):
    """Phase-normalize and round, for hashing states up to phase."""
    idx = np.flatnonzero(np.abs(v) > 1e-7)[0]
    w = v / (v[idx] / abs(v[idx]))
    return tuple(np.round(w, 6).view(np.float64))


STAB_COUNT = {1: 6, 2: 60, 3: 1080}


def stabilizer_states(n):
    """All unit stabilizer states on n qubits, one per ray, by a random
    Clifford walk with deduplication.  N_1 = 6, N_2 = 60, N_3 = 1080."""
    gates = [single(n, i, H) for i in range(n)]
    gates += [single(n, i, S) for i in range(n)]
    gates += [cnot(n, c, t) for c in range(n) for t in range(n) if c != t]
    found = {}
    v = np.zeros(2**n, dtype=complex)
    v[0] = 1
    found[canonical(v)] = v.copy()
    target = STAB_COUNT[n]
    steps = 0
    while len(found) < target:
        v = gates[rng.integers(len(gates))] @ v
        key = canonical(v)
        if key not in found:
            found[key] = v.copy()
        steps += 1
        assert steps < 2_000_000
    return list(found.values())


def random_state(n):
    v = rng.normal(size=2**n) + 1j * rng.normal(size=2**n)
    return v / np.linalg.norm(v)


def is_stab1(v):
    """Single-qubit vector is zero or a stabilizer state iff f(v) = 0."""
    v0, v1 = v
    f = v0 * v1 * (v0**4 - v1**4)
    return abs(f) <= TOL * max(np.linalg.norm(v), 1e-300) ** 6


# ---------------------------------------------------------------------------
# 1. generalized Dicke expansion


def letters(d):
    return list(itertools.product((0, 1), repeat=d))


def count_vector(x, d):
    mu = {y: 0 for y in letters(d)}
    for blk in x:
        mu[blk] += 1
    return tuple(mu[y] for y in letters(d))


def check_dicke_expansion(d, m):
    q = 2**d
    psi = rng.normal(size=q) + 1j * rng.normal(size=q)
    strings = list(itertools.product(letters(d), repeat=m))
    lam = {}
    for x in strings:
        lam.setdefault(count_vector(x, d), []).append(x)
    n_lam = math.comb(m + q - 1, q - 1)
    assert len(lam) == n_lam <= (m + 1) ** (q - 1)
    # psi^{(x) m} as a function of x versus the expansion
    idx = {x: k for k, x in enumerate(strings)}
    lhs = np.array([np.prod([psi[int("".join(map(str, b)), 2)] for b in x])
                    for x in strings])
    rhs = np.zeros(len(strings), dtype=complex)
    for mu, L in lam.items():
        coeff = np.prod([psi[int("".join(map(str, y)), 2)] ** mu[k]
                        for k, y in enumerate(letters(d))])
        for x in L:
            rhs[idx[x]] += coeff
    assert np.allclose(lhs, rhs)
    print(f"  Dicke expansion d={d} m={m}: {n_lam} letter counts, "
          f"bound (m+1)^(q-1) = {(m + 1) ** (q - 1)}")


# ---------------------------------------------------------------------------
# 2. parity weights determine the count vector


def parity(y, U):
    return sum(y[i] for i in U) % 2


def subsets(d):
    return [U for r in range(1, d + 1)
            for U in itertools.combinations(range(d), r)]


def p_vector(mu, d):
    return tuple(sum(mu[k] * parity(y, U) for k, y in enumerate(letters(d)))
                 for U in subsets(d))


def check_parity_injective(d, m):
    q = 2**d
    strings = list(itertools.product(letters(d), repeat=m))
    lam = {}
    for x in strings:
        lam.setdefault(count_vector(x, d), []).append(x)
    pv = {mu: p_vector(mu, d) for mu in lam}
    assert len(set(pv.values())) == len(pv), "parity weights not injective"
    for x in strings:
        P = tuple(sum(parity(blk, U) for blk in x) for U in subsets(d))
        assert P == pv[count_vector(x, d)]
    # Walsh family {1} u {pi_U : U nonempty} is a basis of Q^{F_2^d}
    M = np.array([[1] * q] + [[parity(y, U) for y in letters(d)]
                              for U in subsets(d)], dtype=float)
    assert np.linalg.matrix_rank(M) == q
    print(f"  parity weights d={d} m={m}: injective on {len(lam)} counts, "
          f"Walsh family of rank {q}")


# ---------------------------------------------------------------------------
# 3. the counting circuit as a classical reversible circuit


class Reversible:
    """Bit-vector simulation of a CNOT/Toffoli circuit on all inputs at
    once: each wire is a numpy bool array over the inputs."""

    def __init__(self, n_inputs_bits):
        self.n = n_inputs_bits
        N = 2**n_inputs_bits
        xs = np.arange(N)
        self.wires = [((xs >> (n_inputs_bits - 1 - k)) & 1).astype(bool)
                      for k in range(n_inputs_bits)]
        self.toffolis = 0

    def fresh(self):
        self.wires.append(np.zeros(2**self.n, dtype=bool))
        return len(self.wires) - 1

    def cnot(self, c, t):
        self.wires[t] = self.wires[t] ^ self.wires[c]

    def toffoli(self, a, b, t):
        self.wires[t] = self.wires[t] ^ (self.wires[a] & self.wires[b])
        self.toffolis += 1


def carry_save_weight(circ, data):
    """Note 1, Lemma 7: returns the digit wires (least significant first)."""
    bags = {0: []}
    for w in data:  # copy the data into fresh wires
        f = circ.fresh()
        circ.cnot(w, f)
        bags[0].append(f)
    digits = []
    j = 0
    while j in bags and bags[j]:
        B = bags[j]
        bags.setdefault(j + 1, [])
        while len(B) >= 3:
            a, b, c = B.pop(), B.pop(), B.pop()
            dd = circ.fresh()
            circ.cnot(c, a)
            circ.cnot(c, b)
            circ.toffoli(a, b, dd)
            circ.cnot(c, dd)
            circ.cnot(a, c)
            circ.cnot(b, c)
            B.append(c)
            bags[j + 1].append(dd)
        if len(B) == 2:
            a, b = B.pop(), B.pop()
            dd = circ.fresh()
            circ.toffoli(a, b, dd)
            circ.cnot(a, b)
            B.append(b)
            bags[j + 1].append(dd)
        digits.append(B[0])
        j += 1
    return digits


def popcount(k):
    return bin(k).count("1")


def check_counting_circuit(d, m):
    circ = Reversible(m * d)
    N = 2 ** (m * d)
    xs = np.arange(N)
    for U in subsets(d):
        reg = []
        for j in range(m):
            f = circ.fresh()
            for i in U:
                circ.cnot(j * d + i, f)
            reg.append(f)
        digits = carry_save_weight(circ, reg)
        value = sum((circ.wires[w].astype(int) << k)
                    for k, w in enumerate(digits))
        expected = np.zeros(N, dtype=int)
        for j in range(m):
            par = np.zeros(N, dtype=int)
            for i in U:
                par ^= (xs >> (m * d - 1 - (j * d + i))) & 1
            expected += par
        assert np.array_equal(value, expected)
        assert len(digits) == math.ceil(math.log2(m + 1))
    want = (2**d - 1) * (m - popcount(m))
    assert circ.toffolis == want, (circ.toffolis, want)
    print(f"  counting circuit d={d} m={m}: {circ.toffolis} Toffolis "
          f"= (2^d - 1)(m - h(m)), T count {4 * want}, all {N} inputs")


# ---------------------------------------------------------------------------
# 4. the Pauli test


def pauli_expectations(psi, n):
    return {P: (psi.conj() @ pauli_string(n, P) @ psi).real
            for P in all_paulis(n)}


def in_012(x):
    return min(abs(x), abs(abs(x) - 1)) < 1e-7


def check_pauli_test(n, stabs):
    for _ in range(20):
        e = pauli_expectations(random_state(n), n)
        assert any(not in_012(v) for v in e.values())
    for s in stabs[: min(len(stabs), 200)]:
        e = pauli_expectations(s, n)
        assert all(in_012(v) for v in e.values())
        assert sum(1 for v in e.values() if abs(abs(v) - 1) < 1e-7) == 2**n
    print(f"  Pauli test n={n}: random states fail it, "
          f"{min(len(stabs), 200)} stabilizer states pass it")


# ---------------------------------------------------------------------------
# 5. the 3-design identity and the moment identity


def sym3_projector(D):
    dim = D**3
    P = np.zeros((dim, dim))
    for perm in itertools.permutations(range(3)):
        W = np.zeros((dim, dim))
        for idx in itertools.product(range(D), repeat=3):
            src = idx[perm[0]] * D * D + idx[perm[1]] * D + idx[perm[2]]
            dst = idx[0] * D * D + idx[1] * D + idx[2]
            W[dst, src] = 1
        P += W
    return P / 6


def check_design(n, stabs):
    D = 2**n
    N = len(stabs)
    D3 = math.comb(D + 2, 3)
    if n <= 2:
        acc = np.zeros((D**3, D**3), dtype=complex)
        for s in stabs:
            s3 = kron(s[:, None], s[:, None], s[:, None])[:, 0]
            acc += np.outer(s3, s3.conj())
        assert np.allclose(acc, (N / D3) * sym3_projector(D))
        design = "full projector identity"
    else:
        design = "moment identity only"
    kappa = 2 * N / (D * (D + 1) * (D + 2))
    for _ in range(5):
        a = rng.normal(size=D) + 1j * rng.normal(size=D)
        b = rng.normal(size=D) + 1j * rng.normal(size=D)
        a *= rng.uniform(0.3, 1.5)
        b *= rng.uniform(0.3, 1.5)
        moment_diff(stabs, a, b, kappa)
    print(f"  3-design n={n}: N={N}, {design}, "
          f"kappa_n = {kappa:.6f} verified on random a, b")


def moment_diff(stabs, a, b, kappa):
    oa = np.array([abs(s.conj() @ a) ** 2 for s in stabs])
    ob = np.array([abs(s.conj() @ b) ** 2 for s in stabs])
    lhs = np.sum(oa**2 * ob - oa * ob**2)
    pa, pb, g = np.vdot(a, a).real, np.vdot(b, b).real, abs(np.vdot(a, b)) ** 2
    rhs = kappa * (pa - pb) * (pa * pb + 2 * g)
    assert abs(lhs - rhs) <= 1e-8 * max(1.0, abs(rhs)), (lhs, rhs)
    return lhs


# ---------------------------------------------------------------------------
# 6. the reduction lemma


def clifford_to_Z1(n, label):
    """Explicit Clifford C with C P C^dagger = Z_1 for P != I (the
    transitivity lemma): single-qubit gates X -> Z by H, Y -> Z by H S^dag,
    then CNOTs with control i and target i_0 collapse Z_A to Z_{i_0}, then a
    swap moves i_0 to the first qubit."""
    C = np.eye(2**n, dtype=complex)
    for i, c in enumerate(label):
        if c == "X":
            C = single(n, i, H) @ C
        elif c == "Y":
            C = single(n, i, H @ S.conj().T) @ C
    A = [i for i, c in enumerate(label) if c != "I"]
    i0 = A[0]
    for i in A[1:]:
        C = cnot(n, i, i0) @ C
    if i0 != 0:
        C = swap(n, 0, i0) @ C
    P = pauli_string(n, label)
    assert np.allclose(C @ P @ C.conj().T, pauli_string(n, "Z" + "I" * (n - 1)))
    return C


def check_reduction(psi, n, stabs_rest, name):
    psi = psi / np.linalg.norm(psi)
    e = pauli_expectations(psi, n)
    cands = [P for P, v in e.items() if not in_012(v)]
    assert cands, f"{name}: stabilizer state?"
    P = cands[0]
    C = clifford_to_Z1(n, P)
    phi = C @ psi
    a, b = phi[: 2 ** (n - 1)], phi[2 ** (n - 1):]
    pa, pb = np.vdot(a, a).real, np.vdot(b, b).real
    assert abs(pa - pb - e[P]) < 1e-9 and pa > 1e-9 and pb > 1e-9
    D = 2 ** (n - 1)
    kappa = 2 * len(stabs_rest) / (D * (D + 1) * (D + 2))
    diff = moment_diff(stabs_rest, a, b, kappa)
    good = 0
    for s in stabs_rest:
        v = np.array([s.conj() @ a, s.conj() @ b])
        if not is_stab1(v):
            good += 1
    assert good > 0, f"{name}: no stabilizer s gives a non-stabilizer slice"
    print(f"  reduction [{name}]: P={P}, <P>={e[P]:+.4f}, moment sum "
          f"{diff:+.4f} != 0, {good}/{len(stabs_rest)} stabilizer "
          f"projections give a non-stabilizer qubit")


def ccz_state():
    v = np.array([(-1) ** (x1 * x2 * x3)
                  for x1, x2, x3 in itertools.product((0, 1), repeat=3)],
                 dtype=complex)
    return v


def orthogonal_slices_state(n, stabs_rest, alpha, beta):
    """alpha |0> s0 + beta |1> s1 with s0, s1 orthogonal stabilizer states
    on the last n - 1 qubits; every computational slice is stabilizer."""
    while True:
        s0, s1 = stabs_rest[rng.integers(len(stabs_rest))], \
            stabs_rest[rng.integers(len(stabs_rest))]
        if abs(np.vdot(s0, s1)) < 1e-9:
            break
    return np.concatenate([alpha * s0, beta * s1])


def main():
    t0 = time.time()
    print("1. generalized Dicke expansion")
    for d, m in [(1, 6), (2, 3), (2, 4), (3, 2)]:
        check_dicke_expansion(d, m)
    print("2. parity weights determine the count vector")
    for d, m in [(1, 5), (2, 3), (2, 4), (3, 2), (3, 3)]:
        check_parity_injective(d, m)
    for d in (4, 5):
        q = 2**d
        M = np.array([[1] * q] + [[parity(y, U) for y in letters(d)]
                                  for U in subsets(d)], dtype=float)
        assert np.linalg.matrix_rank(M) == q
        print(f"  Walsh family is a basis at d={d}")
    print("3. counting circuit")
    for d, m in [(1, 1), (1, 2), (1, 3), (1, 5), (1, 8), (2, 2), (2, 3),
                 (2, 4), (3, 2), (3, 3)]:
        check_counting_circuit(d, m)
    print("4. stabilizer states and the Pauli test")
    stabs = {n: stabilizer_states(n) for n in (1, 2, 3)}
    for n in (1, 2, 3):
        assert len(stabs[n]) == STAB_COUNT[n]
        check_pauli_test(n, stabs[n])
    print("5. 3-design and moment identity")
    for n in (1, 2, 3):
        check_design(n, stabs[n])
    print("6. reduction lemma")
    for k in range(3):
        check_reduction(random_state(2), 2, stabs[1], f"random 2-qubit #{k}")
    for k in range(3):
        check_reduction(random_state(3), 3, stabs[2], f"random 3-qubit #{k}")
    ccz = ccz_state()
    plus2 = np.ones(4) / 2
    v = np.array([plus2 @ ccz[:4], plus2 @ ccz[4:]])
    assert np.allclose(v / v[1], [2, 1]) and not is_stab1(v)
    print("  CCZ with qubits 2, 3 projected on |++>: proportional to "
          "2|0> + |1>, non-stabilizer")
    check_reduction(ccz, 3, stabs[2], "CCZ")
    check_reduction(kron(H, H, H) @ ccz, 3, stabs[2], "H^3 CCZ")
    for k in range(3):
        psi = orthogonal_slices_state(3, stabs[2], 2.0, 1.0 * np.exp(0.3j))
        check_reduction(psi, 3, stabs[2], f"orthogonal slices 3-qubit #{k}")
    psi = orthogonal_slices_state(2, stabs[1], 1.0, 2.0)
    check_reduction(psi, 2, stabs[1], "orthogonal slices 2-qubit")
    # a product of a non-stabilizer qubit with a stabilizer pair
    t = np.array([1, np.exp(1j * np.pi / 4)]) / np.sqrt(2)
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    check_reduction(cnot(3, 0, 1) @ kron(t[:, None], bell[:, None])[:, 0], 3,
                    stabs[2], "CNOT (T x Bell)")
    print(f"all checks passed in {time.time() - t0:.1f} s")




# ---------------------------------------------------------------------------
# 7. added for Note 1c: degree-two design averages cannot replace the
#    third moment.  For a non-stabilizer state whose two Z_1-slices are
#    orthogonal, every degree-2 average of a quantity that vanishes on all
#    single-qubit stabilizer vectors is zero, while the cubic moment sum of
#    the lemma on third moments is not.


def check_degree_two_blind(n, stabs_rest):
    D = 2 ** (n - 1)
    kappa = 2 * len(stabs_rest) / (D * (D + 1) * (D + 2))
    for k in range(3):
        psi = orthogonal_slices_state(n, stabs_rest, 2.0, np.exp(0.7j))
        psi = psi / np.linalg.norm(psi)
        a, b = psi[:D], psi[D:]
        assert abs(np.vdot(a, b)) < 1e-12          # orthogonal slices
        # Bloch-type coordinates of v_s = (<s|a>, <s|b>): u_x + i u_y = 2 w,
        # w = conj(<s|a>) <s|b>, u_z = |<s|a>|^2 - |<s|b>|^2.  The degree-2
        # detectors vanishing on all stabilizer qubit vectors are spanned by
        # u_x u_y, u_x u_z, u_y u_z (and the trivial t^2 - |u|^2).
        sxy = sxz = syz = 0.0
        for s in stabs_rest:
            w = np.conj(s.conj() @ a) * (s.conj() @ b)
            ux, uy = 2 * w.real, 2 * w.imag
            uz = abs(s.conj() @ a) ** 2 - abs(s.conj() @ b) ** 2
            sxy += ux * uy
            sxz += ux * uz
            syz += uy * uz
        assert max(abs(sxy), abs(sxz), abs(syz)) < 1e-9, (sxy, sxz, syz)
        cubic = moment_diff(stabs_rest, a, b, kappa)
        assert abs(cubic) > 1e-6
        e = pauli_expectations(psi, n)
        assert any(not in_012(v) for v in e.values())   # non-stabilizer
        print(f"  degree-two blindness n={n} #{k}: all three quadratic "
              f"averages vanish ({sxy:+.1e}, {sxz:+.1e}, {syz:+.1e}), "
              f"cubic moment sum {cubic:+.4f}")


def extra():
    stabs = {n: stabilizer_states(n) for n in (1, 2)}
    print("7. degree-two averages are blind where the third moment is not")
    check_degree_two_blind(2, stabs[1])
    check_degree_two_blind(3, stabs[2])
    print("all extra checks passed")


if __name__ == "__main__":
    main()
    extra()

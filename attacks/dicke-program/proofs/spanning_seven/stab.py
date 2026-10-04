"""Dense-vector tools for block identities: Paulis, stabilizer test,
symmetric stabilizer states, block terms, and the C(x)-span test.

Conventions: n qubits, basis index y in [0, 2^n), bit b of y is qubit b
(qubit 0 is the low bit), |y| its Hamming weight.  phi_x = |0> + x|1>,
Phi_n(x) = phi_x^{(x) n} = sum_k x^k delta_{n,k}.
"""
import itertools
import numpy as np

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
S = np.array([[1, 0], [0, 1j]], dtype=complex)
PAULI1 = [I2, X, Y, Z]


def popcount(n):
    y = np.arange(1 << n)
    return sum((y >> b) & 1 for b in range(n))


def delta(n, k):
    return (popcount(n) == k).astype(complex)


def phi_pow(n, x):
    return x ** popcount(n).astype(complex)


def apply_pauli(n, code, v):
    """Apply the Pauli with base-4 digits code (qubit b = digit b) to v.
    Phase convention: 0=I,1=X,2=Y,3=Z, no global phase."""
    y = np.arange(1 << n)
    xmask = 0
    phase = np.ones(1 << n, dtype=complex)
    for b in range(n):
        d = (code >> (2 * b)) & 3
        bit = (y >> b) & 1
        if d == 1:
            xmask |= 1 << b
        elif d == 2:
            xmask |= 1 << b
            phase = phase * np.where(bit == 1, -1j, 1j)  # Y|0>=i|1>, Y|1>=-i|0>
        elif d == 3:
            phase = phase * np.where(bit == 1, -1, 1)
    # (P v)[y ^ xmask] = phase(y) v[y]
    out = np.zeros_like(v)
    out[y ^ xmask] = phase * v
    return out


def pauli_matrix(n, code):
    m = np.array([[1]], dtype=complex)
    for b in reversed(range(n)):
        m = np.kron(m, PAULI1[(code >> (2 * b)) & 3])
    return m


def paulis_commute(n, c1, c2):
    s = 0
    for b in range(n):
        d1, d2 = (c1 >> (2 * b)) & 3, (c2 >> (2 * b)) & 3
        if d1 and d2 and d1 != d2:
            s ^= 1
    return s == 0


def pauli_mul(n, c1, c2):
    """Return (code, phase) with P_{c1} P_{c2} = phase * P_code."""
    code = 0
    ph = 1
    tab = {(1, 2): (3, 1j), (2, 3): (1, 1j), (3, 1): (2, 1j),
           (2, 1): (3, -1j), (3, 2): (1, -1j), (1, 3): (2, -1j)}
    for b in range(n):
        d1, d2 = (c1 >> (2 * b)) & 3, (c2 >> (2 * b)) & 3
        if d1 == 0:
            d = d2
        elif d2 == 0:
            d = d1
        elif d1 == d2:
            d = 0
        else:
            d, p = tab[(d1, d2)]
            ph *= p
        code |= d << (2 * b)
    return code, ph


def stabilizer_group(n, v, tol=1e-9):
    """Return the list of (code, eigenvalue) of Paulis P with P v = lam v."""
    nv = np.vdot(v, v).real
    out = []
    for code in range(4 ** n):
        w = apply_pauli(n, code, v)
        lam = np.vdot(v, w) / nv
        if abs(lam) > 1 - tol and np.linalg.norm(w - lam * v) < tol * np.sqrt(nv):
            out.append((code, lam))
    return out


def is_stabilizer(n, v, tol=1e-9):
    return len(stabilizer_group(n, v, tol)) == 2 ** n


def stabilizer_codes(n, v, tol=1e-9):
    return {c for c, _ in stabilizer_group(n, v, tol)}


def symmetric_stabilizer_states(n):
    """The eighteen permutation-symmetric stabilizer states on n >= 3 qubits
    (Note 4), as a dict name -> vector."""
    w = popcount(n)
    out = {}
    out["0^n"] = delta(n, 0)
    out["1^n"] = delta(n, n)
    for c in range(4):
        out[f"0^n+i^{c}1^n"] = delta(n, 0) + (1j) ** c * delta(n, n)
    for c in range(4):
        for d in range(2):
            out[f"i^{c}w(-1)^{d}C(w,2)"] = (1j) ** (c * w) * (-1.0) ** (d * (w * (w - 1) // 2))
    even = (w % 2 == 0).astype(complex)
    odd = (w % 2 == 1).astype(complex)
    tw = (-1.0) ** (w * (w - 1) // 2)
    out["even"] = even
    out["odd"] = odd
    out["even_tw"] = even * tw
    out["odd_tw"] = odd * tw
    return out


def cx_rank_test(vectors, target, trials=3, rng=None, tol=1e-8):
    """Decide whether target(x) lies in the C(x)-span of vectors(x).
    vectors, target: callables x -> array.  Uses random complex x (generic
    points) and a numerical rank test; followed by exact confirmation
    elsewhere when positive."""
    rng = rng or np.random.default_rng(0)
    for _ in range(trials):
        x = complex(rng.normal(), rng.normal())
        G = np.column_stack([g(x) for g in vectors])
        r0 = np.linalg.matrix_rank(G, tol)
        r1 = np.linalg.matrix_rank(np.column_stack([G, target(x)]), tol)
        if r1 > r0:
            return False
    return True

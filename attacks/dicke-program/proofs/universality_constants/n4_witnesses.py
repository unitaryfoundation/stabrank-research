"""Verify the two n = 4 witnesses found by one_loss_search.py.

(1) W_4 = d_{4,1}: the odd-parity projection (I - Z^{x4})/2 of T^{x4} equals
    H^{x4} (S^{x4} Gamma_4)^{-1} H^{x4} d_{4,1} up to a nonzero scalar, where
    Gamma_4 = prod_{i<j} CZ_ij; checked exactly.
(2) d_{4,2}: the projection (I + X_3 X_4)/2 (I + Z^{x4})/2 T^{x4} is
    Clifford-equivalent to d_{4,2}; the Clifford is found by compressing
    both states to two qubits with the explicit gates derived in the note
    and then searching the two-qubit Clifford group by breadth-first
    search over the orbit of the compressed state.

Run: nice -n 19 uv run --with numpy --with sympy python n4_witnesses.py
"""
import numpy as np
import sympy as sp

w = sp.exp(sp.I * sp.pi / 4)


def bits(x, n):
    return [(x >> (n - 1 - i)) & 1 for i in range(n)]


def dicke(n, k):
    return sp.Matrix([1 if sum(bits(x, n)) == k else 0 for x in range(1 << n)])


def kron(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = sp.kronecker_product(out, m)
    return out


H = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
S = sp.diag(1, sp.I)
I2 = sp.eye(2)


def diag_phase(n, f):
    return sp.diag(*[f(bits(x, n)) for x in range(1 << n)])


def check_w4():
    n = 4
    T4 = kron(*[sp.Matrix([1, w])] * 4)
    Z4 = diag_phase(n, lambda b: (-1) ** sum(b))
    odd = (sp.eye(16) - Z4) / 2 * T4
    H4 = kron(H, H, H, H)
    # D = (S^{x4} Gamma_4)^{-1}, with S^{x4} Gamma_4 |y> = i^{|y|} (-1)^{C(|y|,2)} |y> = i^{|y| mod 2} |y>
    Dinv = diag_phase(n, lambda b: sp.I ** (-(sum(b) % 2)))
    cand = H4 * Dinv * H4 * dicke(4, 1)
    # proportional?
    ratios = set()
    exact = None
    for i in range(16):
        if cand[i] != 0 or odd[i] != 0:
            r = sp.simplify(odd[i] / cand[i])
            exact = exact or r
            c = complex(sp.N(r, 30)); ratios.add((round(c.real, 10), round(c.imag, 10)))
    assert len(ratios) == 1, ratios
    # exact confirmation: odd - lambda * cand vanishes identically
    diff = (odd - exact * cand).applyfunc(lambda e: sp.simplify(sp.expand_complex(e)))
    assert diff == sp.zeros(16, 1), diff
    print("W_4: (I - Z^4)/2 T^4 = lambda H^4 D H^4 d_{4,1} with lambda =", sp.simplify(exact))


def check_d42():
    n = 4
    T4 = kron(*[sp.Matrix([1, w])] * 4)
    Z4 = diag_phase(n, lambda b: (-1) ** sum(b))
    even = (sp.eye(16) + Z4) / 2 * T4
    # X_3 X_4
    X34 = sp.zeros(16, 16)
    for x in range(16):
        X34[x ^ 0b0011, x] = 1
    xi = (sp.eye(16) + X34) / 2 * even
    xi = xi.applyfunc(sp.simplify)
    d42 = dicke(4, 2)
    # Explicit compression: CNOT(1,2) CNOT(3,4) CNOT(2,4) then CNOT(1,3) H_1 for d42,
    # and the same first three gates for xi; then compare on the remaining qubits by BFS.
    def cnot(ctrl, tgt):
        M = sp.zeros(16, 16)
        for x in range(16):
            b = bits(x, 4)
            if b[ctrl]:
                b[tgt] ^= 1
            y = int("".join(map(str, b)), 2)
            M[y, x] = 1
        return M

    pre = cnot(1, 3) * cnot(2, 3) * cnot(0, 1)  # CNOT(2,4) CNOT(3,4) CNOT(1,2), 0-indexed
    xi2 = (pre * xi).applyfunc(sp.simplify)
    d2 = (pre * d42).applyfunc(sp.simplify)
    # Both should now have qubit 4 (index 3) in |0>.
    for v in (xi2, d2):
        for x in range(16):
            if bits(x, 4)[3] == 1:
                assert v[x] == 0
    # Drop qubit 4: three-qubit vectors on qubits 1,2,3.
    xi3 = sp.Matrix([xi2[x * 2] for x in range(8)])
    d3 = sp.Matrix([d2[x * 2] for x in range(8)])
    print("compressed xi (qubits 1,2,3):", list(xi3.T))
    print("compressed d42 (qubits 1,2,3):", list(d3.T))
    # Numeric BFS over the three-qubit Clifford orbit is too large; instead search
    # for a Clifford on three qubits by the two-qubit route: both states have one
    # nontrivial Pauli stabilizer; find it, rotate it to Z_3, drop qubit 3, BFS on 2 qubits.
    xi3n = np.array([complex(sp.N(v)) for v in xi3])
    d3n = np.array([complex(sp.N(v)) for v in d3])
    xi3n /= np.linalg.norm(xi3n)
    d3n /= np.linalg.norm(d3n)
    xi2q = compress_one_stabilizer(xi3n, 3)
    d2q = compress_one_stabilizer(d3n, 3)
    print("compressed to two qubits:", np.round(xi2q, 4), np.round(d2q, 4))
    print("Clifford-equivalent (two-qubit orbit BFS):", clifford_equivalent_bfs(xi2q, d2q, 2))


def apply_xz(v, a, b, n):
    xs = np.arange(1 << n)
    pc = np.array([bin(t).count("1") for t in range(1 << n)])
    return v[xs ^ a] * ((-1.0) ** pc[b & (xs ^ a)])


def compress_one_stabilizer(v, n):
    """v has exactly one nontrivial Pauli stabilizer (up to sign); map it to +-Z_n
    by a Clifford, check the last qubit is in a basis state, and drop it."""
    I = np.eye(2, dtype=complex)
    Hm = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
    Sm = np.diag([1, 1j])
    found = None
    for a in range(1 << n):
        for b in range(1 << n):
            if (a, b) == (0, 0):
                continue
            pv = apply_xz(v, a, b, n)
            ov = np.vdot(v, pv)
            if abs(abs(ov) - 1) < 1e-9 and np.linalg.norm(pv - ov * v) < 1e-9:
                found = (a, b)
                break
        if found:
            break
    assert found, "no stabilizer"
    a, b = found
    # single-qubit rotations: X -> Z by H, Y -> Z by H S^dagger
    def place(single, i):
        ops = [I] * n
        ops[i] = single
        M = ops[0]
        for o in ops[1:]:
            M = np.kron(M, o)
        return M
    C = np.eye(1 << n, dtype=complex)
    support = []
    for i in range(n):
        ai = (a >> (n - 1 - i)) & 1
        bi = (b >> (n - 1 - i)) & 1
        if ai and not bi:
            C = place(Hm, i) @ C
        elif ai and bi:
            C = place(Hm @ Sm.conj().T, i) @ C
        if ai or bi:
            support.append(i)
    # now the stabilizer is Z on `support`; CNOTs from the other support qubits into the last one
    def cnot(c, t):
        M = np.zeros((1 << n, 1 << n), dtype=complex)
        for x in range(1 << n):
            bb = [(x >> (n - 1 - k)) & 1 for k in range(n)]
            if bb[c]:
                bb[t] ^= 1
            y = int("".join(map(str, bb)), 2)
            M[y, x] = 1
        return M
    tgt = support[-1]
    for i in support[:-1]:
        C = cnot(i, tgt) @ C
    # swap tgt to the last qubit
    if tgt != n - 1:
        C = cnot(tgt, n - 1) @ cnot(n - 1, tgt) @ cnot(tgt, n - 1) @ C
    u = C @ v
    u2 = u.reshape(1 << (n - 1), 2)
    col = 0 if np.linalg.norm(u2[:, 1]) < 1e-9 else 1
    assert np.linalg.norm(u2[:, 1 - col]) < 1e-9, "last qubit not in a basis state"
    out = u2[:, col]
    return out / np.linalg.norm(out)


def pauli_mats():
    I = np.eye(2)
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Z = np.diag([1, -1]).astype(complex)
    return I, X, Z


def gens(n):
    """Generators of the n-qubit Clifford group as matrices: H_i, S_i, CNOT_ij."""
    I = np.eye(2, dtype=complex)
    Hm = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
    Sm = np.diag([1, 1j])
    out = []

    def place(single, i):
        ops = [I] * n
        ops[i] = single
        M = ops[0]
        for o in ops[1:]:
            M = np.kron(M, o)
        return M

    for i in range(n):
        out.append(place(Hm, i))
        out.append(place(Sm, i))
    for c in range(n):
        for t in range(n):
            if c == t:
                continue
            M = np.zeros((1 << n, 1 << n), dtype=complex)
            for x in range(1 << n):
                b = [(x >> (n - 1 - k)) & 1 for k in range(n)]
                if b[c]:
                    b[t] ^= 1
                y = int("".join(map(str, b)), 2)
                M[y, x] = 1
            out.append(M)
    return out


def canon(v):
    """Phase-fixed, rounded key for a unit vector."""
    idx = np.argmax(np.abs(v) > 1e-9)
    ph = v[idx] / abs(v[idx])
    u = v / ph
    return tuple(np.round(u.real, 6)) + tuple(np.round(u.imag, 6))


def clifford_equivalent_bfs(v, target, n, max_orbit=3_000_000):
    """BFS over the Clifford orbit of v (mod phase); True if target is reached."""
    G = gens(n)
    seen = {canon(v)}
    frontier = [v]
    tkey = canon(target)
    if tkey in seen:
        return True
    while frontier:
        new = []
        for u in frontier:
            for g in G:
                x = g @ u
                k = canon(x)
                if k in seen:
                    continue
                if k == tkey:
                    return True
                seen.add(k)
                new.append(x)
                if len(seen) > max_orbit:
                    print("orbit too large, giving up at", len(seen))
                    return None
        frontier = new
    print("orbit size", len(seen))
    return False


if __name__ == "__main__":
    check_w4()
    check_d42()

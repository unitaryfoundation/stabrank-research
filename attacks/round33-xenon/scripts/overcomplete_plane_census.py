"""Census of 2-dimensional subspaces of C^4 spanned by two-qubit stabilizer states.

For every plane spanned by two of the 60 two-qubit stabilizer rays: count the
stabilizer rays it contains, and find every symmetric product vector psi (x) psi
in it.  Reports which single-qubit psi (by Bloch vector) occur in planes with at
least three stabilizer rays.  Expected (wiki page of 2026-10-16, Section 2.2):
only the eight face-centre states (+-1,+-1,+-1)/sqrt3.
"""
import itertools
import numpy as np

H = np.array([[1, 1], [1, -1]], complex) / np.sqrt(2)
S = np.diag([1, 1j]).astype(complex)
I2 = np.eye(2, dtype=complex)
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], complex)
GENS = [np.kron(H, I2), np.kron(I2, H), np.kron(S, I2), np.kron(I2, S), CNOT]
PAULI = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def canon(v):
    v = v / np.linalg.norm(v)
    k = next(i for i in range(len(v)) if abs(v[i]) > 1e-9)
    v = v * (abs(v[k]) / v[k])
    return tuple(np.round(v, 7))


def stabilizer_states():
    start = np.array([1, 0, 0, 0], complex)
    seen = {canon(start): start}
    frontier = [start]
    while frontier:
        new = []
        for v in frontier:
            for g in GENS:
                w = g @ v
                c = canon(w)
                if c not in seen:
                    seen[c] = w / np.linalg.norm(w)
                    new.append(w)
        frontier = new
    return list(seen.values())


def in_span(basis, v, tol=1e-8):
    Q, _ = np.linalg.qr(basis)
    r = v - Q @ (Q.conj().T @ v)
    return np.linalg.norm(r) < tol


def bloch(psi):
    psi = psi / np.linalg.norm(psi)
    return tuple(np.round([np.real(psi.conj() @ P @ psi) for P in PAULI], 6))


def symmetric_rank1_in_plane(u0, u1):
    """All psi with psi(x)psi in span(u0,u1), as a list of psi."""
    U0, U1 = u0.reshape(2, 2), u1.reshape(2, 2)
    a0, a1 = U0[0, 1] - U0[1, 0], U1[0, 1] - U1[1, 0]
    cands = []
    if abs(a0) < 1e-9 and abs(a1) < 1e-9:          # whole plane symmetric
        # det(alpha U0 + beta U1) = 0, quadratic in (alpha, beta)
        A = np.linalg.det(U0)
        C = np.linalg.det(U1)
        B = np.linalg.det(U0 + U1) - A - C          # det(U0+U1) = A + B + C
        for alpha, beta in ([1, t] for t in np.roots([C, B, A])) if abs(C) > 1e-12 else []:
            cands.append(alpha * U0 + beta * U1)
        if abs(C) <= 1e-12:
            cands.append(U1)
            if abs(B) > 1e-12:
                cands.append(U0 - (A / B) * U1)
    else:
        M = -a1 * U0 + a0 * U1                        # the unique symmetric ray
        if abs(np.linalg.det(M)) < 1e-9:
            cands.append(M)
    out = []
    for M in cands:
        M = (M + M.T) / 2
        k = int(np.argmax(np.abs(np.diag(M))))
        if abs(M[k, k]) < 1e-9:
            continue
        psi = M[:, k] / np.sqrt(M[k, k])
        if np.linalg.norm(np.outer(psi, psi) - M) < 1e-7:
            out.append(psi)
    return out


def main():
    states = stabilizer_states()
    print("two-qubit stabilizer rays:", len(states))
    n = len(states)
    planes = {}
    for i, j in itertools.combinations(range(n), 2):
        basis = np.stack([states[i], states[j]], 1)
        rays = frozenset(k for k in range(n) if in_span(basis, states[k]))
        planes.setdefault(rays, (i, j))
    hist = {}
    for rays in planes:
        hist[len(rays)] = hist.get(len(rays), 0) + 1
    print("planes by number of stabilizer rays they contain:", dict(sorted(hist.items())))
    single_stab = {bloch(np.array(v, complex)) for v in ([1, 0], [0, 1], [1, 1], [1, -1], [1, 1j], [1, -1j])}
    found = {}
    for rays, (i, j) in planes.items():
        if len(rays) < 3:
            continue
        for psi in symmetric_rank1_in_plane(states[i], states[j]):
            b = bloch(psi)
            if b in single_stab:
                continue
            found.setdefault(b, 0)
            found[b] += 1
    print("non-stabilizer psi with psi(x)psi inside a plane holding >= 3 stabilizer rays (Bloch vector: #planes):")
    for b, c in sorted(found.items()):
        print("  ", b, c)
    # controls
    w8 = np.exp(1j * np.pi / 4)
    u = np.array([1, w8], complex)
    E2 = np.array([1, 0, 0, 1j], complex)
    O2 = np.array([0, 1, 1, 0], complex)
    basis = np.stack([E2, O2], 1)
    assert in_span(basis, np.kron(u, u))
    print("stabilizer rays in the plane of the pi/8 state's two copies, span(E_2, O_2):",
          sum(in_span(basis, s) for s in states))
    F = np.array([1 + np.sqrt(3), 1 + 1j], complex)
    FF = np.kron(F, F)
    best = 0
    for rays, (i, j) in planes.items():
        if in_span(np.stack([states[i], states[j]], 1), FF):
            best = max(best, len(rays))
    print("max number of stabilizer rays in a plane containing the face-centre state's two copies:", best)


if __name__ == "__main__":
    main()

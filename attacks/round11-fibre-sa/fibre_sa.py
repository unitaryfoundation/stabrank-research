"""Fibre annealer (prototype).

Search for rank-r stabilizer decompositions of an n-qubit target psi in the
slice picture of writeup/tclass/note.tex:

  U psi = A (x) |beta> + B (x) |beta-bar>,      U Q U^dag = Z_last,

given a decomposition A = sum_{i<p} d_i t_i on n-1 qubits.  The state of the
annealer is one fibre element f_i in {0} u {lam * P t_i} per term (4*2^(n-1)+1
options) plus k = r-p free (n-1)-qubit stabilizer states u_j; the cost is

  min_c || B - sum_i d_i f_i - sum_j c_j u_j ||^2 .

The kept slice is exact throughout.  Fibre moves are heat-bath moves over the
whole fibre of one term (one small matmul); residual-state moves are Metropolis.
"""
import itertools
import numpy as np

SQ2 = np.sqrt(2.0)
LAMS = np.array([1, 1j, -1, -1j])


# ---------------------------------------------------------------- basics
def kron(*a):
    r = np.ones(1, dtype=complex)
    for m in a:
        r = np.kron(r, m)
    return r


def t_state(n):
    T = np.array([1, np.exp(1j * np.pi / 4)]) / SQ2
    return kron(*[T] * n)


I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1.0, -1.0]).astype(complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / SQ2
PM = {'I': I2, 'X': X, 'Y': Y, 'Z': Z}


def pauli_matrix(name):
    r = np.eye(1, dtype=complex)
    for c in name:
        r = np.kron(r, PM[c])
    return r


def slicing_clifford(name):
    """Clifford U with U Q U^dag = +Z_last, for Q a Pauli string."""
    n = len(name)
    assert set(name) <= set('IXYZ') and set(name) != {'I'}
    U = np.eye(2 ** n, dtype=complex)
    Sdg = np.diag([1, -1j])
    for q, c in enumerate(name):
        if c == 'X':
            U = kron_op(H, q, n) @ U
        if c == 'Y':
            U = kron_op(H @ Sdg, q, n) @ U
    supp = [q for q, c in enumerate(name) if c != 'I']
    idx = np.arange(2 ** n)
    bit = lambda y, q: (y >> (n - 1 - q)) & 1
    perm = idx.copy()
    for a, b in zip(supp[:-1], supp[1:]):          # CNOT a -> b
        perm = perm ^ (bit(perm, a) << (n - 1 - b))
    last = supp[-1]
    if last != n - 1:                               # swap last <-> n-1
        d = bit(perm, last) ^ bit(perm, n - 1)
        perm = perm ^ (d << (n - 1 - last)) ^ d
    Pm = np.zeros((2 ** n, 2 ** n), dtype=complex)
    Pm[perm, idx] = 1
    U = Pm @ U
    assert np.allclose(U @ pauli_matrix(name) @ U.conj().T, kron_op(Z, n - 1, n))
    return U


def kron_op(G, q, n):
    return np.kron(np.kron(np.eye(2 ** q), G), np.eye(2 ** (n - 1 - q)))


def slices(psi, name, eps):
    """(A, B, U, beta): A is the eps-slice of psi along Q=name, B the other one."""
    U = slicing_clifford(name)
    v = (U @ psi).reshape(-1, 2)
    beta = 0 if eps == 1 else 1
    return v[:, beta].copy(), v[:, 1 - beta].copy(), U, beta


def unslice(a, b, U, beta):
    v = np.zeros((len(a), 2), dtype=complex)
    v[:, beta] = a
    v[:, 1 - beta] = b
    return U.conj().T @ v.reshape(-1)


def t_classes(n):
    """Representatives (name, eps) of the signed-Pauli classes under the symmetry of T^n."""
    out = []
    for w in range(1, n + 1):
        for a in range(w, -1, -1):
            name = 'X' * a + 'Z' * (w - a) + 'I' * (n - w)
            out.append((name, 1))
            if a == w:
                out.append((name, -1))
    return out


# ---------------------------------------------------------------- stabilizer-state tools
class Tools:
    """Pauli / Clifford action on vectors of m qubits."""

    def __init__(self, m):
        self.m = m
        self.D = D = 2 ** m
        idx = np.arange(D)
        pc = np.array([bin(i).count('1') for i in range(D)])
        self.pc = pc
        self.sgn = (1 - 2 * (pc[idx[:, None] & idx[None, :]] & 1)).astype(float)   # sgn[z, y]
        self.perm = idx[None, :] ^ idx[:, None]                                       # perm[x, y]
        self.cz = {}
        for a in range(m):
            for b in range(a + 1, m):
                ya = (idx >> (m - 1 - a)) & 1
                yb = (idx >> (m - 1 - b)) & 1
                self.cz[(a, b)] = (1 - 2 * (ya & yb)).astype(float)

    def pauli(self, v, x, z):
        """Hermitian Pauli i^{x.z} X^x Z^z applied to v."""
        return (1j ** (self.pc[x & z] & 3)) * (self.sgn[z] * v)[self.perm[x]]

    def hadamard(self, v, q):
        w = v.reshape(2 ** q, 2, -1)
        out = np.empty_like(w)
        out[:, 0] = (w[:, 0] + w[:, 1]) / SQ2
        out[:, 1] = (w[:, 0] - w[:, 1]) / SQ2
        return out.reshape(-1)

    def phase(self, v, q):
        w = v.reshape(2 ** q, 2, -1).copy()
        w[:, 1] *= 1j
        return w.reshape(-1)

    def random_state(self, rng):
        m = self.m
        v = np.zeros(self.D, dtype=complex)
        v[rng.integers(self.D)] = 1
        for q in range(m):
            if rng.random() < 0.6:
                v = self.hadamard(v, q)
        for _ in range(2):
            for (a, b), s in self.cz.items():
                if rng.random() < 0.5:
                    v = v * s
            for q in range(m):
                c = rng.integers(4)
                for _ in range(c):
                    v = self.phase(v, q)
            if m > 1 and rng.random() < 0.5:
                for q in range(m):
                    if rng.random() < 0.3:
                        v = self.hadamard(v, q)
        return v

    def mutate(self, v, rng):
        """Random neighbour of a stabilizer state (always a stabilizer state, or None)."""
        c = rng.random()
        if c < 0.55:                       # (1 + lam P) v, P Hermitian Pauli
            x, z = rng.integers(self.D), rng.integers(self.D)
            if x == 0 and z == 0:
                return None
            w = v + LAMS[rng.integers(4)] * self.pauli(v, x, z)
        elif c < 0.70:
            w = self.hadamard(v, rng.integers(self.m))
        elif c < 0.85:
            w = self.phase(v, rng.integers(self.m))
        elif self.m > 1:
            keys = list(self.cz)
            w = v * self.cz[keys[rng.integers(len(keys))]]
        else:
            return None
        nw = np.linalg.norm(w)
        if nw < 1e-9:
            return None
        return w / nw

    def all_paulis(self, t):
        """(D*D) x D array of P t over all Hermitian Paulis P = i^{x.z} X^x Z^z (row z*D + x)."""
        D = self.D
        zt = self.sgn * t[None, :]                        # all Z^z t
        allv = zt[:, self.perm].reshape(D * D, D)         # [z, x, y] = (Z^z t)[y ^ x]
        if not hasattr(self, '_herm'):
            self._herm = (1j ** (self.pc[np.arange(D)[:, None] & np.arange(D)[None, :]] & 3)).reshape(D * D)
        return self._herm[:, None] * allv

    def clifford_neighbours(self, v):
        out = [self.hadamard(v, q) for q in range(self.m)] + [self.phase(v, q) for q in range(self.m)]
        out += [v * s for s in self.cz.values()]
        return np.array(out)

    def fibre(self, t):
        """(4D+1) x D array: row 0 is zero, then lam * u for the D rays u of the eigenbasis of L_t."""
        D = self.D
        # the relative phase between the slices is a fourth root of unity only for P t with P
        # Hermitian, so keep the vectors P t themselves (global phase of t included)
        allv = self.all_paulis(t)
        first = np.argmax(np.abs(allv) > 1e-9 * np.linalg.norm(t), axis=1)
        ph = allv[np.arange(D * D), first]
        canon = allv / ph[:, None]
        key = np.round(canon * 1e6).astype(np.complex128)
        _, keep = np.unique(key.view(np.float64).reshape(D * D, 2 * D), axis=0, return_index=True)
        rays = allv[np.sort(keep)]
        assert len(rays) == D, len(rays)
        return np.concatenate([np.zeros((1, D), dtype=complex)] + [lam * rays for lam in LAMS])


def is_stabilizer(v, tol=1e-7):
    """Exact test via the support / quadratic-phase normal form."""
    v = np.asarray(v, dtype=complex)
    D = len(v)
    supp = np.nonzero(np.abs(v) > tol * np.linalg.norm(v))[0]
    s = len(supp)
    if s & (s - 1):
        return False
    a = np.abs(v[supp])
    if np.max(np.abs(a - a[0])) > 1e-6 * a[0]:
        return False
    h = supp[0]
    rel = supp ^ h
    # rel must be a linear subspace: build a basis greedily
    basis = []
    span = {0}
    for e in rel:
        if int(e) not in span:
            basis.append(int(e))
            span |= {x ^ int(e) for x in span}
    if len(span) != s or set(int(e) for e in rel) != span:
        return False
    k = len(basis)
    amp = {int(e): v[int(e) ^ h] / v[h] for e in rel}
    ang = lambda c: int(np.round(np.angle(c) / (np.pi / 2))) & 3
    for c in amp.values():
        if abs(c - 1j ** ang(c)) > 1e-5:
            return False
    lin = [ang(amp[b]) for b in basis]
    quad = {}
    for i in range(k):
        for j in range(i + 1, k):
            e = ang(amp[basis[i] ^ basis[j]]) - lin[i] - lin[j]
            if e & 1:
                return False
            quad[(i, j)] = (e & 3) // 2
    for bits in range(1 << k):
        e = 0
        ph = 0
        on = [i for i in range(k) if bits >> i & 1]
        for i in on:
            e ^= basis[i]
            ph += lin[i]
        for i, j in itertools.combinations(on, 2):
            ph += 2 * quad[(i, j)]
        if ang(amp[e]) != ph & 3:
            return False
    return True


# ---------------------------------------------------------------- the annealer
def fibre_anneal(B, ts, d, k, tools, rng, iters=3000, T0=0.1, T1=1e-3,
                 p_fibre=0.15, p_reset=0.02, tol=1e-18, fibres=None, sqrt_energy=True):
    """Anneal fibre indices (one per term) and k residual stabilizer states.

    Returns dict(cost, idx, us, its).  cost is the squared norm of the part of
    R = B - sum_i d_i f_i outside span(u_1..u_k).
    """
    p = len(ts)
    D = tools.D
    if fibres is None:
        fibres = [tools.fibre(t) for t in ts]
    dF = [d[i] * fibres[i] for i in range(p)]             # contributions d_i f
    idx = np.zeros(p, dtype=int)                           # start at the pure point f = 0
    R = B.copy()
    us = [tools.random_state(rng) for _ in range(k)]

    def qmat(us_):
        if not us_:
            return np.zeros((D, 0), dtype=complex)
        q, r = np.linalg.qr(np.array(us_).T)
        good = np.abs(np.diag(r)) > 1e-9
        return q[:, good]

    def cost_of(Rv, Qc):
        c = np.vdot(Rv, Rv).real
        if Qc.shape[1]:
            o = Qc.conj().T @ Rv
            c -= np.vdot(o, o).real
        return max(c, 0.0)

    Q = qmat(us)
    cost = cost_of(R, Q)
    best = (cost, idx.copy(), [u.copy() for u in us])
    lT0, lT1 = np.log(T0), np.log(T1)
    it = 0
    for it in range(iters):
        T = np.exp(lT0 + (lT1 - lT0) * it / iters)
        if k == 0 or rng.random() < p_fibre:
            i = rng.integers(p)
            Rm = R + dF[i][idx[i]]
            cand = Rm[None, :] - dF[i]
            cs = np.einsum('ij,ij->i', cand.conj(), cand).real
            if Q.shape[1]:
                o = cand @ Q.conj()
                cs -= np.einsum('ij,ij->i', o.conj(), o).real
            en = np.sqrt(np.maximum(cs, 0.0)) if sqrt_energy else cs
            w = np.exp(-(en - en.min()) / T)
            j = rng.choice(len(w), p=w / w.sum())
            idx[i] = j
            R = cand[j]
            cost = max(cs[j], 0.0)
        else:
            j = rng.integers(k)
            if rng.random() < p_reset:
                new = tools.random_state(rng)
                old = us[j]
                us[j] = new
                Qn = qmat(us)
                cn = cost_of(R, Qn)
                de = (np.sqrt(cn) - np.sqrt(cost)) if sqrt_energy else (cn - cost)
                if de <= 0 or rng.random() < np.exp(-de / T):
                    Q, cost = Qn, cn
                else:
                    us[j] = old
            else:
                # heat bath over the whole neighbourhood {u + lam P u, P u, Clifford gates on u}
                u = us[j]
                Qm = qmat(us[:j] + us[j + 1:])
                perp = lambda V: V - (V @ Qm.conj()) @ Qm.T if Qm.shape[1] else V
                Rp = perp(R[None, :])[0]
                base = np.vdot(Rp, Rp).real
                PU = tools.all_paulis(u)
                PUp = perp(PU)
                up = perp(u[None, :])[0]
                a = np.vdot(up, Rp)
                b = PUp.conj() @ Rp
                nu = np.vdot(up, up).real
                nP = np.einsum('ij,ij->i', PUp.conj(), PUp).real
                c = PUp @ up.conj()                         # <u_perp, (Pu)_perp>
                ov = PU @ u.conj()                          # <u, Pu>
                gains = [np.abs(b) ** 2 / np.maximum(nP, 1e-12) * (nP > 1e-9)]
                for lam in LAMS:
                    den = nu + nP + 2 * (lam * c).real
                    num = np.abs(a + np.conj(lam) * b) ** 2
                    alive = (2 + 2 * (lam * ov).real > 1e-9) & (den > 1e-9)
                    gains.append(num / np.maximum(den, 1e-12) * alive)
                CN = tools.clifford_neighbours(u)
                CNp = perp(CN)
                nC = np.einsum('ij,ij->i', CNp.conj(), CNp).real
                gains.append(np.abs(CNp.conj() @ Rp) ** 2 / np.maximum(nC, 1e-12) * (nC > 1e-9))
                g = np.concatenate(gains)
                cs = np.maximum(base - g, 0.0)
                en = np.sqrt(cs) if sqrt_energy else cs
                w = np.exp(-(en - en.min()) / T)
                pick = rng.choice(len(w), p=w / w.sum())
                nPl = len(PU)
                if pick < nPl:
                    new = PU[pick]
                elif pick < 5 * nPl:
                    new = u + LAMS[pick // nPl - 1] * PU[pick % nPl]
                else:
                    new = CN[pick - 5 * nPl]
                nn = np.linalg.norm(new)
                if nn > 1e-9:
                    us[j] = new / nn
                    Q = qmat(us)
                    cost = cost_of(R, Q)
        if cost < best[0]:
            best = (cost, idx.copy(), [u.copy() for u in us])
            if cost < tol:
                break
    return dict(cost=best[0], idx=best[1], us=best[2], its=it + 1, fibres=fibres)


def assemble(ts, d, res, U, beta):
    """The n-qubit terms of the decomposition found by fibre_anneal."""
    terms = []
    for i, t in enumerate(ts):
        f = res['fibres'][i][res['idx'][i]]
        terms.append(unslice(t, f, U, beta))
    for u in res['us']:
        terms.append(unslice(np.zeros_like(u), u, U, beta))
    return [t / np.linalg.norm(t) for t in terms]


def verify(psi, terms, tol=1e-9):
    M = np.array(terms).T
    c = np.linalg.lstsq(M, psi, rcond=None)[0]
    err = np.linalg.norm(M @ c - psi)
    stab = all(is_stabilizer(t) for t in terms)
    return err < tol and stab, err, c

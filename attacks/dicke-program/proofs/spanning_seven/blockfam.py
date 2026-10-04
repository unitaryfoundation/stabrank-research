"""Exhaustive search for block identities inside a block-symmetric family.

Family: all stabilizer states on n qubits that are symmetric on each block of
a profile (dictionary of ../spanning_search/block_atoms.py, complex phases),
expanded to dense vectors.  Within the family the search is exhaustive for

  (d = 1)  Phi_n(x) in span_{C(x)} { u_p + x w_p : p } (+ single states v_p),
           w_p = P_p u_p for a Pauli P_p, r terms in all;
  (d = 2)  Phi_n(x) in span_{C(x)} { u_p + x (P_p + Q_p) u_p + x^2 P_p Q_p u_p },
           [P_p, Q_p] = 0, each term a Clifford image of Sym_2.

Structure used (REPORT.md, Section 3): the states of a solution span
W = Sym_n (+) U_ex with e = dim U_ex = (#states) - (n + 1) - (dependencies);
the non-symmetric parts nu_s = s - Pi_sym s of all states lie in U_ex, so for
e = 1 they are pairwise proportional and for e = 2 they lie in a plane
spanned by the nu's of two of the states.
"""
import itertools, sys, time, json, hashlib
import numpy as np
sys.path.insert(0, "../spanning_search")
from block_atoms import dictionary, weight_rows
from stab import popcount, delta, phi_pow, apply_pauli, pauli_mul, paulis_commute, stabilizer_codes, H, S, I2


def family(profile):
    n = sum(profile)
    codes, terms, rows = dictionary(profile, complex_phases=True)
    rows_index = {r: i for i, r in enumerate(rows)}
    y = np.arange(1 << n)
    offs = np.cumsum([0] + list(profile))
    bw = []
    for j, b in enumerate(profile):
        acc = np.zeros(1 << n, dtype=np.int64)
        for q in range(offs[j], offs[j + 1]):
            acc += (y >> q) & 1
        bw.append(acc)
    row_of_y = np.array([rows_index[tuple(int(bw[j][yy]) for j in range(len(profile)))] for yy in y])
    C = codes[row_of_y, :]           # 2^n x R
    V = np.zeros(C.shape, dtype=complex)
    for k, val in enumerate((1, 1j, -1, -1j)):
        V[C == k] = val
    return V.T.copy(), terms           # states as rows


def canon_key(v, tol=1e-9):
    """Canonical byte key of the ray of v, for v with entries in {0} u units."""
    nz = np.flatnonzero(np.abs(v) > tol)
    c = v / v[nz[0]]
    k = np.full(len(v), -1, dtype=np.int8)
    for j, val in enumerate((1, 1j, -1, -1j)):
        k[np.abs(c - val) < 1e-6] = j
    assert (k >= 0).sum() == len(nz)
    return k.tobytes()


class Family:
    def __init__(self, profile):
        self.profile = list(profile)
        self.n = n = sum(profile)
        self.N = 1 << n
        t0 = time.time()
        self.V, self.terms = family(profile)
        self.index = {canon_key(v): i for i, v in enumerate(self.V)}
        assert len(self.index) == len(self.V)
        # symmetric projector and non-symmetric parts
        pc = popcount(n)
        self.pc = pc
        layer = np.stack([delta(n, k) for k in range(n + 1)])          # (n+1) x N
        means = (self.V @ layer.T) / layer.sum(axis=1)                  # states x (n+1)
        self.nu = self.V - means @ layer
        self.symmetric = np.linalg.norm(self.nu, axis=1) < 1e-9
        # Pauli tables are built per chunk (4^n x 2^n would not fit for n = 9)
        self.chunk = 4096
        yy = np.arange(self.N)
        self.bits = ((yy[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int8)   # N x n
        print(f"family {self.profile}: {len(self.V)} states, {int(self.symmetric.sum())} symmetric, "
              f"built in {time.time()-t0:.1f}s", flush=True)

    def pauli_chunk(self, codes, v):
        """Images P_c v for the Pauli codes in `codes` (array), as a len(codes) x N array."""
        n, N = self.n, self.N
        digits = (codes[:, None] >> (2 * np.arange(n))[None, :]) & 3          # C x n
        xm = ((digits == 1) | (digits == 2)).astype(np.int64) @ (1 << np.arange(n))   # C
        # phase(y) = prod over qubits: Y: (i if bit 0 else -i); Z: (-1)^bit
        isY = (digits == 2).astype(np.int8)                                   # C x n
        isZ = (digits == 3).astype(np.int8)
        # log phase in units of i: Y contributes 1 if bit 0 else 3; Z contributes 2*bit
        bits = self.bits                                                      # N x n
        ph = (isY @ (1 - 2 * bits.T).astype(np.int64) + 4 * 0) % 4            # C x N: sum over qubits of isY*(1-2bit) = +1 / -1
        ph = (ph + 2 * (isZ @ bits.T.astype(np.int64))) % 4
        phase = (1j) ** ph
        out = np.zeros((len(codes), N), dtype=complex)
        tgt = np.arange(N)[None, :] ^ xm[:, None]
        np.put_along_axis(out, tgt, phase * v[None, :], axis=1)
        return out

    def pauli_images_iter(self, v):
        P = 4 ** self.n
        for s in range(0, P, self.chunk):
            codes = np.arange(s, min(P, s + self.chunk))
            yield codes, self.pauli_chunk(codes, v)

    def pauli_images(self, i_or_v):
        v = self.V[i_or_v] if isinstance(i_or_v, (int, np.integer)) else i_or_v
        return np.vstack([img for _, img in self.pauli_images_iter(v)])

    def lookup(self, v):
        if np.all(np.abs(v) < 1e-9):
            return None
        return self.index.get(canon_key(v))

    def pauli_pairs(self, i, allowed=None):
        """(code, j, scalar) with P_code V[i] = scalar * V[j], j != i, j in allowed."""
        img = self.pauli_images(i)
        out = []
        for code in range(4 ** self.n):
            j = self.lookup(img[code])
            if j is None or j == i or (allowed is not None and j not in allowed):
                continue
            nz = np.flatnonzero(np.abs(self.V[j]) > 1e-9)[0]
            out.append((code, j, img[code][nz] / self.V[j][nz]))
        return out

    # ---- symmetry: the 24 single-qubit Cliffords acting as U^{(x) n}
    def clifford_perms(self):
        gens = [H, S]
        group = [I2]
        keys = {self._ukey(I2)}
        todo = [I2]
        while todo:
            U = todo.pop()
            for g in gens:
                W = g @ U
                k = self._ukey(W)
                if k not in keys:
                    keys.add(k)
                    group.append(W)
                    todo.append(W)
        assert len(group) == 24, len(group)
        perms = []
        for U in group:
            Un = np.array([[1.0]], dtype=complex)
            for _ in range(self.n):
                Un = np.kron(Un, U)
            img = self.V @ Un.T
            perm = np.array([self.lookup(w) for w in img])
            assert all(p is not None for p in perm), "family not Clifford-closed"
            perms.append(perm)
        return perms

    @staticmethod
    def _ukey(U):
        # key of U up to global phase
        nz = np.flatnonzero(np.abs(U.ravel()) > 1e-9)[0]
        c = U / U.ravel()[nz]
        return tuple(np.round(c.ravel(), 6))

    def orbit_reps(self, mask):
        perms = self.clifford_perms()
        seen = np.zeros(len(self.V), dtype=bool)
        reps = []
        for i in np.flatnonzero(mask):
            if seen[i]:
                continue
            reps.append(i)
            orbit = {i}
            frontier = [i]
            while frontier:
                a = frontier.pop()
                for p in perms:
                    b = int(p[a])
                    if b not in orbit:
                        orbit.add(b)
                        frontier.append(b)
            for b in orbit:
                seen[b] = True
        return reps


def batched_rank_test(G_list, target, tol=1e-7):
    """G_list: array B x N x k (pencil vectors at a fixed x); target: N. Return
    boolean B: target in column span."""
    B, N, k = G_list.shape
    aug = np.concatenate([G_list, np.broadcast_to(target[None, :, None], (B, N, 1))], axis=2)
    s0 = np.linalg.svd(G_list, compute_uv=False)
    s1 = np.linalg.svd(aug, compute_uv=False)
    r0 = (s0 > tol * s0[:, :1]).sum(axis=1)
    r1 = (s1 > tol * s1[:, :1]).sum(axis=1)
    return r1 == r0

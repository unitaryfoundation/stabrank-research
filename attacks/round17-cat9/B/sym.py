"""Symmetry action of Gamma = Z_2^t x| S_t (A-twists per block, block permutations) on the S_3^t dictionary.
A = (X+Y)/sqrt2 fixes |T>;  on grid functions (A^{x3} F)(w) = omega^{2w-3} F(3-w)."""
import itertools, numpy as np, lib
w8 = lib.w8
RA = np.zeros((4, 4), complex)
for wv in range(4): RA[wv, 3 - wv] = w8 ** (2 * wv - 3)


def ray_keys(V):
    nz = (np.abs(V) > 1e-9).argmax(1); W = V / V[np.arange(len(V)), nz][:, None]
    return [r.tobytes() for r in (np.round(W, 5) + (0.0 + 0.0j))]


class Model:
    def __init__(self, t, blocks=None):
        self.blocks = blocks = list(blocks) if blocks else [3] * t; self.t = t = len(blocks)
        lib.ENC['I'] = np.eye(2, dtype=complex); self.shape = tuple(4 if b == 3 else 2 for b in blocks)
        self.S = lib.stab_states(t); self.NS = len(self.S); self.PAT = list(itertools.product(*[('ZXY' if b == 3 else 'I') for b in blocks])); self.NP = len(self.PAT)
        self.pidx = {P: i for i, P in enumerate(self.PAT)}; self.key = {k: i for i, k in enumerate(ray_keys(self.S))}
        self.E = np.array([lib.enc(P) for P in self.PAT]); self.N = self.NP * self.NS
        # one-block action of A on codes: RA @ ENC[p] = ENC[p'] @ C
        self.Acode = {}
        for p in 'ZXY':
            for q in 'ZXY':
                C = np.linalg.lstsq(lib.ENC[q], RA @ lib.ENC[p], rcond=None)[0]
                if np.linalg.norm(lib.ENC[q] @ C - RA @ lib.ENC[p]) < 1e-9: self.Acode[p] = (q, C)
        assert len(self.Acode) == 3
        self.Acode['I'] = ('I', np.array([[0, w8 ** -1], [w8, 0]]))
        self.target = (w8 ** np.indices(self.shape).sum(0)).ravel()
        self.tabs = {}

    def table(self, U):
        """permutation of stabilizer indices induced by the Clifford (2^t x 2^t matrix) U."""
        return np.array([self.key[k] for k in ray_keys(self.S @ U.T)], dtype=np.int64)

    def gen_twist(self, j):
        """A on block j, as a permutation of dictionary ids and as a grid matrix."""
        t = self.t; perm = np.empty(self.N, np.int64)
        for pi, P in enumerate(self.PAT):
            q, C = self.Acode[P[j]]; U = np.ones((1, 1), complex)
            for i in range(t): U = np.kron(U, C if i == j else np.eye(2))
            k = (j, P[j])
            if k not in self.tabs: self.tabs[k] = self.table(U)
            P2 = P[:j] + (q,) + P[j + 1:]
            perm[pi * self.NS:(pi + 1) * self.NS] = self.pidx[P2] * self.NS + self.tabs[k]
        M = np.ones((1, 1), complex)
        for i in range(t): M = np.kron(M, (RA if self.blocks[i] == 3 else self.Acode['I'][1]) if i == j else np.eye(self.shape[i]))
        return perm, M

    def gen_perm(self, sigma):
        """block permutation: new block i = old block sigma[i]."""
        t = self.t
        def mat(d):
            shp = (2,) * t if d == 2 else self.shape; n = int(np.prod(shp))
            idx = np.arange(n).reshape(shp).transpose(sigma).ravel()
            M = np.zeros((n, n)); M[np.arange(n), idx] = 1; return M
        k = ('perm', tuple(sigma))
        if k not in self.tabs: self.tabs[k] = self.table(mat(2))
        perm = np.empty(self.N, np.int64)
        for pi, P in enumerate(self.PAT):
            P2 = tuple(P[sigma[i]] for i in range(t))
            perm[pi * self.NS:(pi + 1) * self.NS] = self.pidx[P2] * self.NS + self.tabs[k]
        return perm, mat(4).astype(complex)

    def vec(self, i): return self.E[i // self.NS] @ self.S[i % self.NS]

    def check(self, perm, M, n=30, rng=np.random.default_rng(0)):
        for i in rng.integers(0, self.N, n):
            a = M @ self.vec(i); b = self.vec(perm[i]); c = np.vdot(b, a) / np.vdot(b, b)
            assert np.linalg.norm(a - c * b) < 1e-9, i
        return True


def orbits(N, perms):
    lab = np.arange(N)
    while True:
        old = lab.copy()
        for p in perms:
            m = np.minimum(lab, lab[p]); lab = m; np.minimum.at(lab, p, m)   # lab[p[i]] = min(lab[p[i]], m[i])
        if np.array_equal(old, lab): break
    return lab


def group_mats(gens, maxsize=5000):
    """closure of matrix generators modulo nothing (exact matrices); returns list."""
    d = gens[0].shape[0]; els = {(np.round(np.eye(d, dtype=complex), 6) + (0.0 + 0.0j)).tobytes(): np.eye(d, dtype=complex)}; frontier = [np.eye(d, dtype=complex)]
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                x = h @ g; k = (np.round(x, 6) + (0.0 + 0.0j)).tobytes()
                if k not in els: els[k] = x; new.append(x)
        frontier = new; assert len(els) <= maxsize
    return list(els.values())

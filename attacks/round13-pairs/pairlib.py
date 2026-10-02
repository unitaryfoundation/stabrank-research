"""Exact decision procedure for "psi is a sum of at most k Pauli pairs".

A Pauli pair on n qubits is a ray  v = t + conj(w) * lam * u  with t a stabilizer state, u = P t for a Hermitian
Pauli P (so t, u share a Lagrangian and u is in the eigenbasis B(t)), lam^4 = 1, w = exp(i pi/4); a singleton is a
stabilizer ray.  psi is "<= k pairs" iff psi lies in the span of k such rays.  Prop. (Pauli pairs) of
writeup/tclass/note.tex: T^{b+1} as r pairs  =>  chi(T^{n+b}) <= r chi(T^n).

Lemma (pair projection).  If psi = sum_{i<=k} c_i v_i with v_i pairs/singletons, then for every pair i and every
signed Pauli (Q,sigma) in the agreement subgroup G_i = {Q in L_i : Q t_i = sigma t_i, Q u_i = sigma u_i}
(index 2 in L_i), and for every singleton i and every signed (Q,sigma) in its full signed Lagrangian,
Pi_{-sigma Q} psi is a sum of <= k-1 pairs/singletons in the (n-1)-qubit picture.
Proof: psi = (<T| x I) B with B = sum c_i s_i on n+1 qubits (second form of the proposition), Pi_{-sigma Q}
kills s_i, commutes with the contraction, and maps the other s_j to stabilizer states or 0, whose contractions
are pairs/singletons/0 by the three-types lemma.

Algorithm le_pairs(psi, n, k):
  k = 1: hash lookup in the table of all pair rays and stabilizer rays on n qubits (built for n <= 4).
  k >= 2: cheap set C = {(Q,sigma) term-side : le_pairs(Pi_{-sigma Q} psi, n-1, k-1)}; vocabulary V = all pair
  rays whose agreement subgroup lies in C (signed isotropic subgroups of dim n-1 inside C, each extended to its
  3 Lagrangians, 4 values of lam) plus all stabilizer rays whose signed Lagrangian lies in C; then an exact
  search for psi in the span of k elements of V (k = 2: collision of rays after projecting out psi; k = 3: the
  same for every v_1, over orbit representatives of a symmetry group when given).
Conventions: qubit i of n is bit (n-1-i); Hermitian Pauli (x,z) = i^{|x&z|} X^x Z^z; signed Pauli (x,z,s).
"""
import os, sys, time, itertools, hashlib, collections
import numpy as np
from scipy.spatial import cKDTree

SC = os.environ.get('RANK_DATA_DIR', '/private/tmp/claude-501/-Users-farrokhlabib-Documents-github-analytic-rank/a0fdd138-3c5a-4081-8338-86f29236c486/scratchpad').rstrip('/') + '/'
os.environ['RANK_DATA_DIR'] = SC
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'round10-nonpauli'))
from rank4lib import clifford_to_Zlast, slices, kron, I, X, Y, Z, S, H  # noqa: E402

w = np.exp(1j * np.pi / 4)
LAMS = [1, 1j, -1, -1j]
TOL = 1e-7
pc = lambda v: bin(v).count('1')


def Tn(n):
    return np.array([w ** pc(x) for x in range(2 ** n)]) / np.sqrt(2 ** n)


# ---------------------------------------------------------------- Paulis
def pauli_name(x, z, n):
    return ''.join('IXZY'[((x >> (n - 1 - i)) & 1) + 2 * ((z >> (n - 1 - i)) & 1)] for i in range(n))


def pauli_from_name(nm):
    n = len(nm); x = z = 0
    for i, c in enumerate(nm):
        if c in 'XY': x |= 1 << (n - 1 - i)
        if c in 'ZY': z |= 1 << (n - 1 - i)
    return x, z


def mul(p, q):
    """product of signed Hermitian Paulis p q = i^e r; returns ((x,z,s_p s_q), e mod 4)."""
    x1, z1, s1 = p; x2, z2, s2 = q
    e = (pc(x1 & z1) + pc(x2 & z2) + 2 * pc(z1 & x2) - pc((x1 ^ x2) & (z1 ^ z2))) % 4
    return (x1 ^ x2, z1 ^ z2, s1 * s2), e


def commute(p, q):
    return (pc(p[0] & q[1]) + pc(p[1] & q[0])) % 2 == 0


def pauli_apply(x, z, v, n):
    """Hermitian Pauli (x,z) applied to v in C^{2^n}."""
    y = np.arange(2 ** n)
    ph = (1j) ** pc(x & z)
    sg = 1 - 2 * (np.array([pc(z & yy) for yy in y]) & 1)
    out = np.zeros_like(v)
    out[y ^ x] = ph * sg * v[y]
    return out


class PauliTables:
    """all 4^n Hermitian Paulis as index arrays for fast batch application."""
    def __init__(self, n):
        self.n = n; d = 2 ** n
        xs, zs = np.meshgrid(np.arange(d), np.arange(d), indexing='ij')
        self.x = xs.reshape(-1); self.z = zs.reshape(-1)
        y = np.arange(d)
        popz = np.array([[pc(zz & yy) for yy in y] for zz in range(d)])  # d x d
        self.sign = 1 - 2 * (popz & 1)                                    # sign[z, y]
        self.phase = np.array([(1j) ** pc(xx & zz) for xx, zz in zip(self.x, self.z)])

    def apply_all(self, v):
        """returns array (4^n, 2^n): row P = P v."""
        d = 2 ** self.n
        y = np.arange(d)
        src = v[y[None, :] ^ self.x[:, None]]           # (P, y) -> v[y ^ x]  gives (P v)[y] = ph*sign[z,y^x]... careful
        # (P v)[y'] with y' = y ^ x : (P v)[y ^ x] = ph * sign[z, y] * v[y]  =>  (P v)[y] = ph * sign[z, y ^ x] * v[y ^ x]
        sg = self.sign[self.z[:, None], y[None, :] ^ self.x[:, None]]
        return self.phase[:, None] * sg * src


# ---------------------------------------------------------------- canonical forms and hashing
def canon(v, tol=1e-8):
    """ray representative: first entry of modulus > tol scaled to 1, rounded; None for the zero vector."""
    nz = np.flatnonzero(np.abs(v) > tol)
    if len(nz) == 0:
        return None
    v = v / v[nz[0]]
    v = np.round(v, 5)
    v = (v.real + 0.0) + 1j * (v.imag + 0.0)
    return v


def key(v):
    c = canon(v)
    if c is None:
        return 0
    return int.from_bytes(hashlib.blake2b(c.tobytes(), digest_size=8).digest(), 'little')


def exact_stab(v):
    """normalise a stabilizer state to entries in {0,+-1,+-i}; asserts it is one up to phase."""
    c = canon(v)
    r = np.round(c)
    assert np.allclose(c, r, atol=1e-6), 'not a {0,+-1,+-i} vector'
    return r.astype(complex)


def unit_ray(W):
    """rows of W (complex) -> unit-norm rows with the largest-modulus entry made real positive (for collision search)."""
    nrm = np.linalg.norm(W, axis=1)
    ok = nrm > TOL
    Wn = np.zeros_like(W)
    Wn[ok] = W[ok] / nrm[ok, None]
    # phase reference: the FIRST entry whose modulus is within 1e-6 of the maximum (argmax alone is not stable
    # under float noise when several entries tie, which is the generic case for these vectors)
    absW = np.abs(Wn)
    am = np.argmax(absW >= absW.max(axis=1, keepdims=True) - 1e-6, axis=1)
    ph = Wn[np.arange(len(W)), am]
    ph = np.where(np.abs(ph) > 0, ph / np.maximum(np.abs(ph), 1e-300), 1)
    Wn = Wn / ph[:, None]
    return Wn, ok


def real_embed(Wn):
    return np.concatenate([Wn.real, Wn.imag], axis=1)


# ---------------------------------------------------------------- stabilizer states from signed groups
def state_from_gens(n, gens, rng=np.random.default_rng(0)):
    """stabilizer state (entries in {0,+-1,+-i}) of the signed abelian group generated by gens = [(x,z,s)]."""
    v = rng.standard_normal(2 ** n) + 1j * rng.standard_normal(2 ** n)
    for x, z, s in gens:
        v = v + s * pauli_apply(x, z, v, n)
    assert np.linalg.norm(v) > 1e-6, 'inconsistent generators'
    return exact_stab(v)


def signed_group_elements(gens):
    """all elements of the signed abelian group generated by gens (commuting Hermitian signed Paulis)."""
    elems = {(0, 0, 1)}
    for g in gens:
        new = set()
        for h in elems:
            r, e = mul(h, g)
            assert e % 2 == 0
            new.add((r[0], r[1], r[2] * (1 if e == 0 else -1)))
        elems |= new
    return elems


def lagrangian_signed(t, n, PT):
    """signed Lagrangian of a stabilizer state t: set of (x,z,s) with P t = s t (s = +-1), identity included."""
    allv = PT.apply_all(t)
    ip = allv @ t.conj() / (t @ t.conj())
    res = set()
    for P in range(4 ** n):
        if abs(abs(ip[P]) - 1) < 1e-6 and np.allclose(allv[P], ip[P] * t, atol=1e-6):
            s = int(np.round(ip[P].real)); assert s in (1, -1)
            res.add((int(PT.x[P]), int(PT.z[P]), s))
    assert len(res) == 2 ** n
    return res


# ---------------------------------------------------------------- k = 1 tables
def build_pair_table(n, stab_file, verbose=True):
    """set (as sorted int64 array) of keys of all pair rays and stabilizer rays on n qubits; 0 = zero vector."""
    t0 = time.time()
    S = np.load(stab_file)
    PT = PauliTables(n)
    keys = [0]
    for idx, s in enumerate(S):
        t = exact_stab(s)
        keys.append(key(t))
        allv = PT.apply_all(t)
        # eigenbasis B(t): distinct rays among P t
        seen = {}
        for P in range(4 ** n):
            k = key(allv[P])
            if k not in seen:
                seen[k] = allv[P]
        assert len(seen) == 2 ** n, (len(seen), idx)
        kt = key(t)
        for k, u in seen.items():
            if k == kt:
                continue
            for lam in LAMS:
                keys.append(key(t + np.conj(w) * lam * u))
        if verbose and idx % 5000 == 0:
            print(f'  pair table n={n}: {idx}/{len(S)} ({time.time()-t0:.0f}s)', flush=True)
    arr = np.unique(np.array(keys, dtype=np.uint64))
    if verbose:
        print(f'  pair table n={n}: {len(arr)} distinct keys ({time.time()-t0:.0f}s)', flush=True)
    return arr


def in_table(arr, k):
    i = np.searchsorted(arr, np.uint64(k))
    return i < len(arr) and arr[i] == np.uint64(k)


# ---------------------------------------------------------------- projections
class Projector:
    """for every Hermitian non-identity Pauli Q on n qubits: Clifford U with U Q U^dag = sigma Z_last."""
    def __init__(self, n, paulis=None):
        self.n = n; self.U = {}
        names = paulis if paulis is not None else [pauli_name(x, z, n) for x in range(2 ** n) for z in range(2 ** n) if (x, z) != (0, 0)]
        for nm in names:
            U, sigma = clifford_to_Zlast(nm)
            self.U[pauli_from_name(nm)] = (U, sigma)

    def project(self, psi, x, z, eps):
        """eps-slice of psi w.r.t. Q=(x,z), as an (n-1)-qubit vector (its own U-picture), and the other slice."""
        U, sigma = self.U[(x, z)]
        A, B, beta = slices(psi, self.n, U, eps, sigma)
        return A, B


# ---------------------------------------------------------------- subgroup enumeration (canonical augmentation)
def isotropic_subgroups(allowed, dims):
    """all signed abelian subgroups (Hermitian signed Paulis, closed under product with induced signs) all of whose
    non-identity elements lie in `allowed` (a set of (x,z,s)), of dimension in `dims`; each subgroup exactly once.
    Returned as lists of generators (in canonical order) together with the element set."""
    allowed = sorted(allowed)
    index = {p: i for i, p in enumerate(allowed)}
    out = []
    maxdim = max(dims)

    def extend(group, gens, start, dim):
        if dim in dims:
            out.append((list(gens), set(group)))
        if dim == maxdim:
            return
        for i in range(start, len(allowed)):
            g = allowed[i]
            if g in group:
                continue
            ok = True; new = []
            for h in group:
                if not commute(g, h):
                    ok = False; break
                r, e = mul(h, g)
                if e % 2:
                    ok = False; break
                r = (r[0], r[1], r[2] * (1 if e == 0 else -1))
                j = index.get(r)
                if j is None or j < i:      # canonical: g must be the smallest element of the new coset g*group
                    ok = False; break
                new.append(r)
            if not ok:
                continue
            extend(group | set(new), gens + [g], i + 1, dim + 1)

    extend({(0, 0, 1)}, [], 0, 0)
    return out


def lagrangian_extensions(gens, elems, n):
    """signed isotropic group of dim n-1 -> its 3 Lagrangians: representatives g (Hermitian, sign +) of the
    non-trivial cosets of G in its centraliser."""
    unsigned = {(x, z) for x, z, s in elems}
    reps = []
    for x in range(2 ** n):
        for z in range(2 ** n):
            if (x, z) in unsigned:
                continue
            if all(commute((x, z, 1), g) for g in gens):
                # coset (x,z) G : take the lexicographically smallest member as representative
                coset = min(((x ^ gx, z ^ gz) for gx, gz, _ in elems))
                if coset == (x, z):
                    reps.append((x, z))
    assert len(reps) == 3, len(reps)
    return reps


# ---------------------------------------------------------------- the decision procedure
class PairSolver:
    def __init__(self, tables, projectors, verbose=True):
        self.tables = tables            # n -> sorted key array (k=1 test)
        self.proj = projectors          # n -> Projector
        self.verbose = verbose
        self.PT = {}

    def pt(self, n):
        if n not in self.PT:
            self.PT[n] = PauliTables(n)
        return self.PT[n]

    def cheap_set(self, psi, n, k):
        """term-side signed Paulis (Q,sigma) with le_pairs(Pi_{-sigma Q} psi, n-1, k-1)."""
        C = set()
        for (x, z), _ in self.proj[n].U.items():
            for sigma in (1, -1):
                A, _ = self.proj[n].project(psi, x, z, -sigma)
                if self.le_pairs(A, n - 1, k - 1)[0]:
                    C.add((x, z, sigma))
        return C

    def vocabulary(self, C, n):
        """pair rays and stabilizer rays compatible with the cheap set C. Returns (array V, info list)."""
        groups = isotropic_subgroups(C, {n - 1, n})
        vecs = []; info = []; seen = set()
        for gens, elems in groups:
            if len(elems) == 2 ** n:
                t = state_from_gens(n, gens)
                kt = key(t)
                if kt not in seen:
                    seen.add(kt); vecs.append(t); info.append(('single', tuple(gens)))
            else:
                for gx, gz in lagrangian_extensions(gens, elems, n):
                    t = state_from_gens(n, gens + [(gx, gz, 1)])
                    u = state_from_gens(n, gens + [(gx, gz, -1)])
                    for lam in LAMS:
                        v = t + np.conj(w) * lam * u
                        kv = key(v)
                        if kv not in seen:
                            seen.add(kv); vecs.append(v); info.append(('pair', tuple(gens), (gx, gz), lam))
        if not vecs:
            return np.zeros((0, 2 ** n), dtype=complex), info
        return np.array(vecs), info

    def le_pairs(self, psi, n, k, symmetry=None):
        """returns (bool, witness). witness: None, or list of (coefficient, vector) with sum = psi."""
        if np.linalg.norm(psi) < TOL:
            return True, []
        if k == 1:
            return in_table(self.tables[n], key(psi)), None
        t0 = time.time()
        C = self.cheap_set(psi, n, k)
        V, info = self.vocabulary(C, n)
        if self.verbose:
            print(f'    [n={n} k={k}] cheap set {len(C)} signed Paulis, vocabulary {len(V)} rays '
                  f'({sum(1 for i in info if i[0]=="single")} singletons) ({time.time()-t0:.1f}s)', flush=True)
        if len(V) == 0:
            return False, None
        psi_n = psi / np.linalg.norm(psi)
        M = np.eye(2 ** n) - np.outer(psi_n, psi_n.conj())
        if k == 2:
            return self.span2(psi, V, M, info)
        assert k == 3
        return self.span3(psi, V, M, info, symmetry)

    def span2(self, psi, V, M, info):
        W = V @ M.T
        Wn, ok = unit_ray(W)
        for j in np.flatnonzero(~ok):
            c = (V[j].conj() @ psi) / (V[j].conj() @ V[j])
            if np.linalg.norm(psi - c * V[j]) < 1e-6:
                return True, [(c, V[j])]
        E = real_embed(Wn[ok]); idx = np.flatnonzero(ok)
        tree = cKDTree(E)
        for a, b in tree.query_pairs(1e-5):
            ja, jb = idx[a], idx[b]
            c, res, *_ = np.linalg.lstsq(np.stack([V[ja], V[jb]], axis=1), psi, rcond=None)
            if np.linalg.norm(np.stack([V[ja], V[jb]], axis=1) @ c - psi) < 1e-6:
                return True, [(c[0], V[ja]), (c[1], V[jb])]
        return False, None

    def span3(self, psi, V, M, info, symmetry):
        N = len(V)
        reps = range(N) if symmetry is None else symmetry(V)
        reps = list(reps)
        if self.verbose:
            print(f'    [k=3] {len(reps)} choices of v_1 out of {N}', flush=True)
        t0 = time.time()
        for cnt, j1 in enumerate(reps):
            v1 = M @ V[j1]
            if np.linalg.norm(v1) < TOL:
                continue
            v1 = v1 / np.linalg.norm(v1)
            M1 = M - np.outer(v1, v1.conj())
            W = V @ M1.T
            Wn, ok = unit_ray(W)
            zero = np.flatnonzero(~ok)
            for j in zero:
                if j == j1:
                    continue
                A = np.stack([V[j1], V[j]], axis=1)
                c, *_ = np.linalg.lstsq(A, psi, rcond=None)
                if np.linalg.norm(A @ c - psi) < 1e-6:
                    return True, [(c[0], V[j1]), (c[1], V[j])]
            idx = np.flatnonzero(ok)
            tree = cKDTree(real_embed(Wn[ok]))
            for a, b in tree.query_pairs(1e-5):
                ja, jb = idx[a], idx[b]
                A = np.stack([V[j1], V[ja], V[jb]], axis=1)
                c, *_ = np.linalg.lstsq(A, psi, rcond=None)
                if np.linalg.norm(A @ c - psi) < 1e-6:
                    return True, [(c[0], V[j1]), (c[1], V[ja]), (c[2], V[jb])]
            if self.verbose and (cnt + 1) % 200 == 0:
                print(f'    [k=3] {cnt+1}/{len(reps)} ({time.time()-t0:.0f}s)', flush=True)
        return False, None


# ---------------------------------------------------------------- symmetry of T^n
def local_mat(U, i, n):
    ops = [I] * n; ops[i] = U
    return kron(*ops)


def perm_mat(i, j, n):
    d = 2 ** n; M = np.zeros((d, d))
    for x in range(d):
        bits = [(x >> (n - 1 - k)) & 1 for k in range(n)]; bits[i], bits[j] = bits[j], bits[i]
        M[sum(b << (n - 1 - k) for k, b in enumerate(bits)), x] = 1
    return M


def conj_table(U):
    """single-qubit Clifford U: dict 'X'/'Y'/'Z' -> (letter, sign) with U P U^dag = sign * letter."""
    tab = {}
    for nm, P in (('X', X), ('Y', Y), ('Z', Z)):
        Q = U @ P @ U.conj().T
        for nm2, P2 in (('X', X), ('Y', Y), ('Z', Z)):
            for s in (1, -1):
                if np.allclose(Q, s * P2):
                    tab[nm] = (nm2, s)
    assert len(tab) == 3
    return tab


class TSymmetry:
    """generators of the symmetry group of T^n acting on signed Paulis and on vectors:
    transpositions (i,i+1), local C_i = X S^dag, and the antiunitary K = S^{(x)n} o conj."""
    def __init__(self, n):
        self.n = n
        C = X @ S.conj().T
        self.Ctab = conj_table(C)
        self.gens_vec = [('u', perm_mat(i, i + 1, n)) for i in range(n - 1)] + \
                        [('u', local_mat(C, i, n)) for i in range(n)]
        Sall = np.eye(2 ** n, dtype=complex)
        for i in range(n):
            Sall = Sall @ local_mat(S, i, n)
        self.gens_vec.append(('a', Sall))
        # self-test: every generator fixes T^n up to phase
        T = Tn(n)
        for kind, Mx in self.gens_vec:
            img = Mx @ (T.conj() if kind == 'a' else T)
            assert abs(abs(img.conj() @ T) - 1) < 1e-9, 'generator does not fix T^n'

    def act_vec(self, g, v):
        kind, Mx = g
        return Mx @ (v.conj() if kind == 'a' else v)

    def act_pauli(self, gi, p):
        """image of the signed Pauli p under generator number gi (same order as gens_vec)."""
        n = self.n; x, z, s = p
        if gi < n - 1:                      # transposition (i, i+1)
            i = gi; a, b = n - 1 - i, n - 2 - i
            def sw(v):
                va, vb = (v >> a) & 1, (v >> b) & 1
                return v ^ (((va ^ vb) << a) | ((va ^ vb) << b)) if va != vb else v
            return (sw(x), sw(z), s)
        if gi < 2 * n - 1:                  # C_i
            i = gi - (n - 1); bit = n - 1 - i
            xi, zi = (x >> bit) & 1, (z >> bit) & 1
            if (xi, zi) == (0, 0):
                return p
            letter = {(1, 0): 'X', (0, 1): 'Z', (1, 1): 'Y'}[(xi, zi)]
            nl, sg = self.Ctab[letter]
            nx, nz = {'X': (1, 0), 'Z': (0, 1), 'Y': (1, 1)}[nl]
            x2 = (x & ~(1 << bit)) | (nx << bit); z2 = (z & ~(1 << bit)) | (nz << bit)
            return (x2, z2, s * sg)
        # K: X <-> Y, Z fixed, sign unchanged (S conj(Y) S^dag = X, S X S^dag = Y)
        x2 = x; z2 = z ^ x          # X (1,0) -> Y (1,1); Y (1,1) -> X (1,0); Z (0,1) -> Z
        return (x2, z2, s)

    def pauli_orbits(self):
        n = self.n
        allp = [(x, z, s) for x in range(2 ** n) for z in range(2 ** n) if (x, z) != (0, 0) for s in (1, -1)]
        seen = set(); orbits = []
        for p in allp:
            if p in seen:
                continue
            orb = {p}; fr = [p]
            while fr:
                q = fr.pop()
                for gi in range(len(self.gens_vec)):
                    r = self.act_pauli(gi, q)
                    if r not in orb:
                        orb.add(r); fr.append(r)
            seen |= orb; orbits.append(sorted(orb))
        return orbits

    def self_test(self, rng=np.random.default_rng(1)):
        """check act_pauli against act_vec on random stabilizer states: Q s = sigma s => g(Q) g(s) = sigma g(s)."""
        n = self.n; PT = PauliTables(n)
        for _ in range(5):
            # random signed Lagrangian: take a random stabilizer state from a random Clifford circuit is costly;
            # instead use a random computational basis state's group Z_i with random signs, then a random gen.
            gens = [(0, 1 << i, int(rng.choice([1, -1]))) for i in range(n)]
            s = state_from_gens(n, gens)
            for step in range(3):
                # apply a random generator to the state and its group; check eigen-equations
                gi = int(rng.integers(len(self.gens_vec)))
                s2 = self.act_vec(self.gens_vec[gi], s)
                gens2 = [self.act_pauli(gi, g) for g in gens]
                for x, z, sg in gens2:
                    assert np.allclose(pauli_apply(x, z, s2, n), sg * s2, atol=1e-8), 'act_pauli inconsistent'
                s, gens = exact_stab(s2), gens2
        return True

    def orbit_reps_on_rays(self, V):
        """indices of orbit representatives of the group acting on the set of rays V (must be closed)."""
        N = len(V); kidx = {key(v): i for i, v in enumerate(V)}
        parent = list(range(N))
        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]; a = parent[a]
            return a
        missing = 0
        for g in self.gens_vec:
            for i in range(N):
                j = kidx.get(key(self.act_vec(g, V[i])))
                if j is None:
                    missing += 1; continue
                ra, rb = find(i), find(j)
                if ra != rb:
                    parent[ra] = rb
        if missing:
            print(f'    WARNING: vocabulary not closed under symmetry ({missing} images missing); using all v_1', flush=True)
            return list(range(N))
        reps = sorted({find(i) for i in range(N)})
        return reps

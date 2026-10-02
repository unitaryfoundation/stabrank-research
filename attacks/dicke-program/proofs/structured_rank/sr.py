"""Structured rank of W_a (x) W_b: conventions, the parity compression, the lemma
checks on stored decompositions, dictionary counts, and separability drops.

Conventions (uncompressed picture). psi_{a,b} = delta_{a,1} (x) delta_{b,1} lives on
n = a + b qubits; a string x is an integer whose low a bits are x_L and whose high b
bits are x_R, so psi_{a,b} = kron(w_b, w_a) with w_m the W indicator on m qubits. The
Pauli symmetries of psi_{a,b} are Z_L and Z_R (eigenvalue -1 each). The structured
dictionary D(a,b) is the set of n-qubit stabilizer states, up to scalar, that are
eigenvectors of Z_L and Z_R with eigenvalues (-1, -1), that is, supported on strings of
bidegree (odd, odd).

Compression. U_m = prod_{l=1}^{m-1} CNOT(l -> 0) on an m-qubit block replaces bit 0 by
the parity of the block and leaves bits 1..m-1 alone. For a vector supported on
(odd, odd) strings, (U_a (x) U_b) psi = c (x) |1>_{L,0} (x) |1>_{R,0}, where c lives on
the a + b - 2 remaining qubits (low a-1 bits from L, high b-1 bits from R). Then
compress(psi_{a,b}) = kron(g_{b-1}, g_{a-1}) = g3b's target gg_{a-1}_{b-1}, with
g_m the indicator of weight <= 1. The map is a linear bijection between the vectors
supported on (odd, odd) and all vectors on a + b - 2 qubits, and it restricts to a
bijection between D(a,b) and the full dictionary Stab_{a+b-2} (Clifford invariance plus
removal of the stabilizer tensor factor |11>, Note 0). Hence |D(a,b)| = N_{a+b-2}.

Interpreter: the stabrank .venv (numpy). Imports stabdict/rank3 from
../w_product_additive_data and g3b from ../gamma_3b_data.
"""
import sys, os, json, hashlib, itertools, math
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "w_product_additive_data"))
sys.path.insert(0, os.path.join(HERE, "..", "gamma_3b_data"))
sys.path.insert(0, os.path.join(HERE, "..", "quadratic_weight2_data"))
from stabdict import StabDict, encode_codes, TOL, bits  # noqa: E402
from rank3 import Paulis, gvec, wvec  # noqa: E402

ROOTS = np.array([1, 1j, -1, -1j])
RESULTS = os.path.join(HERE, "results")


def popcount(x):
    return bin(int(x)).count("1")


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


# ----------------------------------------------------------------------------- counts

def N_stab(n):
    """Number of n-qubit stabilizer states up to phase, 2^n prod_{j<=n} (2^j + 1)."""
    return (2 ** n) * math.prod(2 ** j + 1 for j in range(1, n + 1))


# ----------------------------------------------------------------------------- targets

def psi_uncompressed(a, b):
    return np.kron(wvec(b), wvec(a))


def target_compressed(a, b):
    """g_{a-1} on the low a-1 bits, g_{b-1} on the high b-1 bits (g3b's gg_{a-1}_{b-1})."""
    return np.kron(gvec(b - 1), gvec(a - 1))


def gg_name(a, b):
    return f"gg_{a - 1}_{b - 1}"


# ----------------------------------------------------------------------------- bit helpers

def xL(x, a):
    return x & ((1 << a) - 1)


def xR(x, a):
    return x >> a


def bidegree(x, a):
    return popcount(xL(x, a)), popcount(xR(x, a))


def odd_odd_indices(a, b):
    """Strings of bidegree (odd, odd), in increasing order."""
    n = a + b
    return np.array([x for x in range(1 << n) if popcount(xL(x, a)) % 2 == 1 and popcount(xR(x, a)) % 2 == 1])


def compressed_index(x, a):
    """x on a+b bits (odd, odd) -> y on a+b-2 bits: drop bit 0 of each block."""
    yl = xL(x, a) >> 1
    yr = xR(x, a) >> 1
    return yl | (yr << (a - 1))


def uncompressed_index(y, a, b):
    """y on a+b-2 bits -> the (odd, odd) string x with compressed_index(x) = y."""
    yl = y & ((1 << (a - 1)) - 1)
    yr = y >> (a - 1)
    xl = (yl << 1) | ((popcount(yl) + 1) & 1)
    xr = (yr << 1) | ((popcount(yr) + 1) & 1)
    return xl | (xr << a)


def compress(v, a, b):
    """Vector on a+b qubits supported on (odd, odd) -> vector on a+b-2 qubits."""
    n = a + b
    m = n - 2
    out = np.zeros(1 << m, dtype=complex)
    for y in range(1 << m):
        out[y] = v[uncompressed_index(y, a, b)]
    # every other entry must vanish
    idx = odd_odd_indices(a, b)
    mask = np.ones(1 << n, dtype=bool)
    mask[idx] = False
    assert np.max(np.abs(v[mask])) < TOL if mask.any() else True, "vector not supported on (odd, odd)"
    return out


def decompress(c, a, b):
    """Vector on a+b-2 qubits -> vector on a+b qubits supported on (odd, odd)."""
    n = a + b
    out = np.zeros(1 << n, dtype=complex)
    for y in range(1 << (n - 2)):
        out[uncompressed_index(y, a, b)] = c[y]
    return out


def block_permutation_index(pi_L, pi_R, a, b):
    """Index map of the qubit permutation (pi_L on L bits, pi_R on R bits):
    returns idx with (P v)[idx[x]] = v[x], i.e. P v = v[inv]."""
    n = a + b
    N = 1 << n
    idx = np.zeros(N, dtype=np.int64)
    for x in range(N):
        y = 0
        for i in range(a):
            if (x >> i) & 1:
                y |= 1 << pi_L[i]
        for j in range(b):
            if (x >> (a + j)) & 1:
                y |= 1 << (a + pi_R[j])
        idx[x] = y
    return idx


# ----------------------------------------------------------------------------- exact stabilizer test

def is_stabilizer_vector(v):
    """Direct exact test: support an affine flat, equal moduli, phases a Z_4-quadratic
    function on the flat (Note 0). v != 0."""
    supp = np.flatnonzero(np.abs(v) > TOL)
    if len(supp) == 0:
        return False
    mods = np.abs(v[supp])
    if np.max(np.abs(mods - mods[0])) > 1e-7:
        return False
    x0 = int(supp[0])
    S = set(int(x) for x in supp)
    k = len(S).bit_length() - 1
    if (1 << k) != len(S):
        return False
    dirs = [x ^ x0 for x in S]
    for d1 in dirs:
        for d2 in dirs:
            if (x0 ^ d1 ^ d2) not in S:
                return False
    ph = v[supp] / v[x0]
    q = np.rint(np.angle(ph) / (np.pi / 2)).astype(int) % 4
    if np.max(np.abs(ph - (1j) ** q)) > 1e-7:
        return False
    f = {int(x): int(qq) for x, qq in zip(supp, q)}

    def B(d1, d2):
        return (f[x0 ^ d1 ^ d2] - f[x0 ^ d1] - f[x0 ^ d2] + f[x0]) % 4
    for d1 in dirs:
        for d2 in dirs:
            if B(d1, d2) % 2:
                return False
            for d3 in dirs:
                if (B(d1 ^ d2, d3) - B(d1, d3) - B(d2, d3)) % 4:
                    return False
    return True


def lagrangian(v, n):
    """All (u, z) with X^u Z^z v proportional to v, for a stabilizer vector v; returns
    a list of (u, z, eigenvalue exponent k with X^u Z^z v = i^k v)."""
    P = Paulis(n)
    N = 1 << n
    out = []
    supp = np.flatnonzero(np.abs(v) > TOL)
    f = int(supp[0])
    for u in range(N):
        # support must be invariant
        if np.abs(v[f ^ u]) < TOL:
            continue
        for z in range(N):
            w = P.H[z] * v[P.x ^ u]            # X^u Z^z v up to the convention i^{u.z}
            lam = w[f] / v[f]
            if np.max(np.abs(w - lam * v)) < 1e-7:
                k = int(np.rint(np.angle(lam) / (np.pi / 2))) % 4
                out.append((u, z, k))
    return out


# ----------------------------------------------------------------------------- lemma checks

def check_term_structured(t, a, b):
    """The three consequences of the Pauli-symmetry lemma for one term t of an optimal
    decomposition of psi_{a,b}: (1) t is a stabilizer vector; (2) its support lies in
    the (odd, odd) strings, equivalently Z_L t = -t and Z_R t = -t; (3) every X-part u
    of its Lagrangian has even weight on L and on R. Returns a dict of booleans and the
    support bidegrees."""
    n = a + b
    N = 1 << n
    ok_stab = is_stabilizer_vector(t)
    supp = np.flatnonzero(np.abs(t) > TOL)
    bidegs = sorted(set(bidegree(int(x), a) for x in supp))
    oddodd = all(k % 2 == 1 and l % 2 == 1 for k, l in bidegs)
    zl = np.array([(-1) ** popcount(xL(x, a)) for x in range(N)])
    zr = np.array([(-1) ** popcount(xR(x, a)) for x in range(N)])
    eig_L = np.max(np.abs(zl * t + t)) < 1e-9
    eig_R = np.max(np.abs(zr * t + t)) < 1e-9
    lag = lagrangian(t, n) if ok_stab else []
    xeven = all(popcount(xL(u, a)) % 2 == 0 and popcount(xR(u, a)) % 2 == 0 for u, z, k in lag)
    return {"stabilizer": bool(ok_stab), "odd_odd_support": bool(oddodd), "ZL_eigen_minus": bool(eig_L),
            "ZR_eigen_minus": bool(eig_R), "lagrangian_size": len(lag), "xparts_even": bool(xeven),
            "bidegrees": bidegs, "dim": int(len(supp)).bit_length() - 1}


def fit_coeffs_exact_complex(terms, psi):
    """Solve sum c_k terms_k = psi exactly over Q(i) by Gaussian elimination on Fractions;
    terms and psi are Gaussian-integer arrays (psi may be complex). Returns a list of
    (re, im) Fractions or None. Adapted from stabtools.fit_coeffs_exact, which assumes a
    real psi."""
    r = len(terms)
    N = len(psi)
    rows, rhs = [], []
    for x in range(N):
        if all(terms[k][x] == 0 for k in range(r)) and psi[x] == 0:
            continue
        re, im = [], []
        for k in range(r):
            tr, ti = int(terms[k][x].real), int(terms[k][x].imag)
            re += [Fraction(tr), Fraction(-ti)]
            im += [Fraction(ti), Fraction(tr)]
        rows.append(re); rhs.append(Fraction(int(round(psi[x].real))))
        rows.append(im); rhs.append(Fraction(int(round(psi[x].imag))))
    m = len(rows)
    ncol = 2 * r
    A = [rows[i] + [rhs[i]] for i in range(m)]
    piv = []
    rr = 0
    for c in range(ncol):
        s_ = next((i for i in range(rr, m) if A[i][c] != 0), None)
        if s_ is None:
            continue
        A[rr], A[s_] = A[s_], A[rr]
        pv = A[rr][c]
        A[rr] = [v / pv for v in A[rr]]
        for i in range(m):
            if i != rr and A[i][c] != 0:
                f = A[i][c]
                A[i] = [u - f * v for u, v in zip(A[i], A[rr])]
        piv.append(c)
        rr += 1
        if rr == m:
            break
    for i in range(rr, m):
        if A[i][ncol] != 0:
            return None
    sol = [Fraction(0)] * ncol
    for i, c in enumerate(piv):
        sol[c] = A[i][ncol]
    return [(sol[2 * k], sol[2 * k + 1]) for k in range(r)]


def exact_coefficients(terms, psi):
    """Coefficients over Q(i) of psi = sum c_j t_j for Gaussian-integer terms t_j
    (normalized by their first nonzero entry); None if psi is not in the span. psi must
    have Gaussian-integer entries."""
    T = []
    for t in terms:
        f = int(np.flatnonzero(np.abs(t) > TOL)[0])
        g = t / t[f]
        gi = np.rint(g.real).astype(np.int64) + 1j * np.rint(g.imag).astype(np.int64)
        assert np.max(np.abs(gi - g)) < 1e-7
        T.append(gi)
    pi_ = np.rint(psi.real) + 1j * np.rint(psi.imag)
    assert np.max(np.abs(pi_ - psi)) < 1e-7, "target is not a Gaussian-integer vector"
    co = fit_coeffs_exact_complex(T, pi_)
    return T, co


# ----------------------------------------------------------------------------- separability drops

def separability_drops(terms, a, b):
    """For a decomposition of psi_{a,b} (uncompressed terms, any scaling), the drops
    r - dim span{Pi^eps_Q s_k} over Hermitian Q = theta X^u Z^v with u of even weight on
    both sides, split by |u_L| >= 2 (type L) and |u_R| >= 2 (type R), and the numbers of
    annihilated terms; the largest c for which the decomposition is c-separable is
    max(drop_L / b, drop_R / a) (Definition 1 of proofs/quadratic_weight2.tex). Rank by
    SVD with tolerance 1e-8 on vectors with entries in Q(i) of small height."""
    n = a + b
    N = 1 << n
    M = np.stack([t / t[np.flatnonzero(np.abs(t) > TOL)[0]] for t in terms], axis=1)
    r = M.shape[1]
    B = bits(n)
    maskL = (1 << a) - 1
    bestL = (0, 0, None)
    bestR = (0, 0, None)
    idx = np.arange(N)
    for u in range(1, N):
        if popcount(u & maskL) % 2 or popcount(u >> a) % 2:
            continue
        shifted = M[idx ^ u, :]
        for v in range(N):
            sign = 1 - 2 * ((B @ B[v]) & 1)
            QM = sign[:, None] * shifted          # X^u Z^v M up to a global unit scalar
            for eps in (1, -1):
                Pm = (M + eps * QM) / 2
                pn = np.sum(np.abs(Pm) ** 2, axis=0)
                killed = int(np.sum(pn < 1e-9))
                rk = np.linalg.matrix_rank(Pm, tol=1e-8)
                drop = r - rk
                if popcount(u & maskL) >= 2 and (drop > bestL[0] or (drop == bestL[0] and killed > bestL[1])):
                    bestL = (drop, killed, (u, v, eps))
                if popcount(u >> a) >= 2 and (drop > bestR[0] or (drop == bestR[0] and killed > bestR[1])):
                    bestR = (drop, killed, (u, v, eps))
    c = max(Fraction(int(bestL[0]), b), Fraction(int(bestR[0]), a))
    return {"r": int(r), "drop_L": int(bestL[0]), "killed_L": int(bestL[1]), "at_L": bestL[2],
            "drop_R": int(bestR[0]), "killed_R": int(bestR[1]), "at_R": bestR[2], "largest_c": str(c)}


# ----------------------------------------------------------------------------- stored decompositions

def load_stored_ww(path):
    """Stored W_a (x) W_b decomposition (proofs/w_tensor_w_data, kron(w_a, w_b) with L on the
    high a bits) converted to this module's layout (L on the low a bits)."""
    z = np.load(path)
    keys = sorted(z.files, key=lambda s: int(s.split("_")[-1]))
    terms = [np.asarray(z[k], dtype=complex) for k in keys]
    name = os.path.basename(path)
    _, a, b = name.split("_")[:3]
    a, b = int(a), int(b)
    n = a + b
    # stored: x = xL * 2^b + xR  ->  ours: x' = xL + xR * 2^a
    perm = np.array([(x >> b) | ((x & ((1 << b) - 1)) << a) for x in range(1 << n)])
    out = []
    for t in terms:
        t2 = np.zeros_like(t)
        t2[perm] = t
        out.append(t2)
    return a, b, out


def vec_from_record(r):
    return (np.array(r["re"], dtype=float) + 1j * np.array(r["im"], dtype=float)) / 4096.0


def normalize_ray(t):
    f = int(np.flatnonzero(np.abs(t) > TOL)[0])
    g = t / t[f]
    return np.rint(g.real).astype(np.int64) + 1j * np.rint(g.imag).astype(np.int64)


def gg_terms_to_uncompressed(terms, a, b):
    """Terms of a decomposition of gg_{a-1}_{b-1} (compressed layout) -> terms of
    psi_{a,b}."""
    return [decompress(t, a, b) for t in terms]


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "counts"
    if cmd == "counts":
        print("cell  |D(a,b)| = N_{a+b-2}      full N_{a+b}        ratio N_{a+b}/N_{a+b-2}")
        for a, b in [(3, 3), (3, 4), (4, 4), (3, 5), (4, 5), (3, 6), (5, 5), (5, 6), (6, 6)]:
            n = a + b
            print(f"({a},{b})  {N_stab(n - 2):>22,}  {N_stab(n):>24,}  {N_stab(n) // N_stab(n - 2):>12,}"
                  f"  = 4 (2^{n - 1} + 1)(2^{n} + 1) = {4 * (2 ** (n - 1) + 1) * (2 ** n + 1)}")

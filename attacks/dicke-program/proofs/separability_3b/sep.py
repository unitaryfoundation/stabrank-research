"""Shared routines for the separability analysis at the cells (3,b).

Conventions are those of ../structured_rank/sr.py: psi_{a,b} lives on n = a + b qubits
with L on the low a bits; the compressed picture drops the parity bit of each block and
lives on m = a + b - 2 qubits (low a-1 bits from L, high b-1 bits from R). A
decomposition is a list of complex vectors with the coefficients baked in.

drops_compressed computes the same quantities as sr.separability_drops (drop (L),
drop (R), annihilation counts, largest c) from the Gram matrices of the projected terms
in the compressed picture. The parity compression is a Clifford map, so a Pauli
projection with X-part of even weight on each side corresponds to a Pauli projection of
the compressed terms, of type (L) exactly when its compressed X-part is nonzero on the
L bits and of type (R) exactly when it is nonzero on the R bits.
"""
import sys, os, json, itertools, hashlib
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRDIR = os.path.join(HERE, "..", "structured_rank")
sys.path.insert(0, SRDIR)
import sr  # noqa: E402
from oneup import slice_bit, unslice, dec_key, record_dec  # noqa: E402
from avlift import load_list, exact_scaled, lifts_int  # noqa: E402
from rank3 import Paulis  # noqa: E402

TOL = 1e-9
PC = np.array([bin(k).count("1") for k in range(1 << 12)])


def normalize(t):
    f = int(np.flatnonzero(np.abs(t) > TOL)[0])
    return t / t[f]


def hadamard_signs(m):
    x = np.arange(1 << m)
    return 1 - 2 * (PC[x[:, None] & x[None, :]] & 1)


def drops_compressed(terms_c, a, b, full=False):
    """Drops over all compressed Paulis with nonzero X-part and both signs."""
    m = a + b - 2
    N = 1 << m
    M = np.stack([normalize(t) for t in terms_c], axis=1)
    r = M.shape[1]
    G = M.conj().T @ M
    Hm = hadamard_signs(m).astype(complex)
    idx = np.arange(N)
    maskL = (1 << (a - 1)) - 1
    bestL = (0, 0, None)
    bestR = (0, 0, None)
    hist = {}
    for u in range(1, N):
        Mu = M[idx ^ u, :]
        A = (M.conj()[:, :, None] * Mu[:, None, :]).reshape(N, r * r)
        K = (Hm @ A).reshape(N, r, r)
        ph = (1j) ** (PC[u & idx] % 4)
        K = ph[:, None, None] * K
        isL = (u & maskL) != 0
        isR = (u >> (a - 1)) != 0
        for eps in (1, -1):
            Pg = (G[None, :, :] + eps * K) / 2
            ev = np.linalg.eigvalsh(Pg)
            rk = np.sum(ev > 1e-7, axis=1)
            killed = np.sum(np.abs(np.einsum("vjj->vj", Pg)) < 1e-9, axis=1)
            drop = r - rk
            # best by (drop, killed)
            score = drop * 100 + killed
            v = int(np.argmax(score))
            cand = (int(drop[v]), int(killed[v]), (int(u), v, eps))
            if isL and (cand[0], cand[1]) > (bestL[0], bestL[1]):
                bestL = cand
            if isR and (cand[0], cand[1]) > (bestR[0], bestR[1]):
                bestR = cand
            if full:
                for d, k in zip(drop, killed):
                    key = ("L" if isL else "") + ("R" if isR else ""), int(d), int(k)
                    hist[key] = hist.get(key, 0) + 1
    c = max(Fraction(bestL[0], b), Fraction(bestR[0], a))
    out = {"r": int(r), "drop_L": bestL[0], "killed_L": bestL[1], "at_L_compressed": bestL[2],
           "drop_R": bestR[0], "killed_R": bestR[1], "at_R_compressed": bestR[2], "largest_c": str(c)}
    if full:
        out["histogram"] = {f"{k[0]}:{k[1]}:{k[2]}": v for k, v in sorted(hist.items())}
    return out


def local_stats(t, a, b):
    """Structure of one compressed term across the cut L | R."""
    m = a + b - 2
    N = 1 << m
    mL = a - 1
    maskL = (1 << mL) - 1
    t = normalize(t)
    supp = np.flatnonzero(np.abs(t) > TOL)
    Lpts = sorted(set(int(x) & maskL for x in supp))
    Rpts = sorted(set(int(x) >> mL for x in supp))
    mat = t.reshape(1 << (b - 1), 1 << mL)
    product = bool(np.linalg.matrix_rank(mat, tol=1e-8) == 1)
    idx = np.arange(N)

    def has_local_x(us, vs):
        for u in us:
            if u == 0:
                continue
            tu = t[idx ^ u]
            for v in vs:
                w = (1 - 2 * (PC[v & idx] & 1)) * tu
                lam = w[supp[0]] / t[supp[0]]
                if np.max(np.abs(w - lam * t)) < 1e-8:
                    return True
        return False
    Lops = list(range(1 << mL))
    Rops = [y << mL for y in range(1 << (b - 1))]
    return {"dim": int(len(supp)).bit_length() - 1, "L_points": len(Lpts), "R_points": len(Rpts),
            "product": product, "L_local_X": has_local_x(Lops, Lops), "R_local_X": has_local_x(Rops, Rops)}


# ----------------------------------------------------------------------------- orbits

_PERM = {}


def perm_tables(a, b):
    if (a, b) not in _PERM:
        n = a + b
        inv = []
        for pl in itertools.permutations(range(a)):
            for pr in itertools.permutations(range(b)):
                idx = sr.block_permutation_index(pl, pr, a, b)
                iv = np.empty_like(idx)
                iv[idx] = np.arange(1 << n)
                inv.append(iv)
        rng = np.random.default_rng(20261003)
        rv = rng.integers(-(1 << 62), 1 << 62, size=1 << n, dtype=np.int64)
        _PERM[(a, b)] = (np.array(inv, dtype=np.int32), rv)
    return _PERM[(a, b)]


def codes_of(t):
    t = normalize(t)
    q = np.rint(np.angle(np.where(np.abs(t) > TOL, t, 1)) / (np.pi / 2)).astype(np.int64) % 4
    assert np.max(np.abs(np.where(np.abs(t) > TOL, t - (1j) ** q, 0))) < 1e-7
    return np.where(np.abs(t) > TOL, q + 1, 0)


def canon(terms_u, a, b):
    """Canonical key of a decomposition (set of rays, uncompressed) under S_a x S_b and
    the orbit size."""
    INV, rv = perm_tables(a, b)
    P = len(INV)
    rows = np.arange(P)
    H = np.empty((P, len(terms_u)), dtype=np.int64)
    for j, t in enumerate(terms_u):
        C = codes_of(t)[INV]
        f = np.argmax(C > 0, axis=1)
        k0 = C[rows, f] - 1
        Cn = np.where(C > 0, ((C - 1 - k0[:, None]) % 4) + 1, 0)
        H[:, j] = Cn @ rv
    H.sort(axis=1)
    w = np.array([3, 5, 7, 11, 13, 17, 19, 23][:H.shape[1]], dtype=np.int64)
    keys = (H * w[None, :]).sum(axis=1)
    return int(keys.min()), int(len(np.unique(keys)))


def to_uncompressed(terms_c, a, b):
    return [sr.decompress(t, a, b) for t in terms_c]


def to_compressed(terms_u, a, b):
    return [sr.compress(t, a, b) for t in terms_u]


def check_dec(terms_u, a, b):
    psi = sr.psi_uncompressed(a, b)
    assert np.max(np.abs(sum(terms_u) - psi)) < 1e-8
    assert all(sr.is_stabilizer_vector(t) for t in terms_u)
    assert np.linalg.matrix_rank(np.array(terms_u).T, tol=1e-7) == len(terms_u)


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

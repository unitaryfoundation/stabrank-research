"""Lemma P check. (a) QPG 9-term glued decomposition of cat_9 (full 9-qubit picture), mu_8 test, conjugation lift to cat_10.
(b) functions to test any decomposition given in the parity picture (8-qubit terms)."""
import sys, numpy as np
from common import *

def wt(x): return bin(x).count('1')
def E(m): return np.array([1 if wt(x) % 2 == 0 else 0 for x in range(2 ** m)], complex)
def K(m): return np.array([(-1) ** (wt(x) // 2) if wt(x) % 2 == 0 else 0 for x in range(2 ** m)], complex)
def ghz6():
    v = np.zeros(64, complex); v[0] = 1; v[63] = -1j; return v
def cat6_terms(): return [(-1 + 1j) / 2 * E(6), (-1 - 1j) / 2 * K(6), 2 * ghz6()]
def glue(u, a, v, b):
    """contract last qubit of u (a qubits) and first qubit of v (b qubits) with <00| - i<11|."""
    U = u.reshape(-1, 2); V = v.reshape(2, -1)
    return (np.outer(U[:, 0], V[0]) - 1j * np.outer(U[:, 1], V[1])).reshape(-1)

def mu8_phase(v, tol=1e-9):
    """v = rho*zeta*t with t a mu_4 stabilizer vector: returns (is_stab, is_mu8, arg/(pi/4) of first nonzero amp)."""
    nz = v[np.abs(v) > tol]; a = np.angle(nz) / (np.pi / 4)
    return is_stabilizer(v), bool(np.max(np.abs(a - np.round(a))) < 1e-7), a[0]

def to_full(t8):
    """parity picture (n qubits) -> cat picture (n+1 qubits): |y> -> |y, p(y)>."""
    n = int(np.log2(len(t8))); out = np.zeros(2 ** (n + 1), complex)
    for y in range(2 ** n): out[(y << 1) | (wt(y) & 1)] = t8[y]
    return out

def lift(v, m):
    """L v = v|0> + i^{(m+1)/2} X^m conj(v) |1>  (m odd)."""
    w = np.conj(v)[::-1] * 1j ** ((m + 1) // 2)
    return np.stack([v, w], axis=1).reshape(-1)

def check_decomposition(terms_full, m, label):
    """terms_full: stabilizer vectors (any scale) on m qubits spanning cat_m. Solve coefficients, test mu_8, lift."""
    psi = cat_full(m); M = np.array(terms_full).T
    c, *_ = np.linalg.lstsq(M, psi, rcond=None); err = np.linalg.norm(M @ c - psi)
    vs = [ck * t for ck, t in zip(c, terms_full)]
    info = [mu8_phase(v) for v in vs]
    print(f"[{label}] {len(vs)} terms, rank {np.linalg.matrix_rank(M, 1e-9)}, lstsq err {err:.2e}; all stabilizer {all(i[0] for i in info)}; mu_8-phased terms {sum(i[1] for i in info)}/{len(vs)}")
    print(f"[{label}] coefficient args / (pi/4) (first nonzero amplitude): {[round(float(i[2]), 4) for i in info]}")
    if all(i[1] for i in info) and m % 2 == 1:
        Ls = [lift(v, m) for v in vs]; tgt = cat_full(m + 1)
        e2 = np.linalg.norm(sum(Ls) - tgt); st = all(is_stabilizer(l) for l in Ls)
        print(f"[{label}] lifted: all stabilizer {st}; |sum - cat_{m+1}| = {e2:.2e}  => chi(cat_{m+1}) <= {len(Ls)}: {st and e2 < 1e-10}")
        return Ls
    return None

if __name__ == '__main__':
    c6 = cat6_terms(); assert np.allclose(sum(c6), cat_full(6))
    c5 = [t.reshape(-1, 2)[:, 0] for t in c6]; assert np.allclose(sum(c5), cat_full(5))
    for (a, ta, b, tb) in [(6, c6, 5, c5), (6, c6, 6, c6)]:
        terms = [glue(u, a, v, b) for u in ta for v in tb]; m = a + b - 2
        assert np.allclose(sum(terms), cat_full(m)); print(f"glue(cat_{a},cat_{b}) = cat_{m}: 9 terms sum exactly")
        Ls = check_decomposition(terms, m, f"QPG cat_{m}")
        if Ls: np.save(os.path.join(HERE, f"lifted_QPG_cat{m+1}_r9.npy"), np.array(Ls))
    # negative sanity of the mu_8 test: T^3 rank-3 known to be non-mu_8 (Lemma P' of route 23) -- any generic complex coefficient fails
    if len(sys.argv) > 1:
        H = np.load(sys.argv[1], allow_pickle=True)
        for j, h in enumerate(H): check_decomposition([to_full(t) for t in h], int(np.log2(len(h[0]))) + 1, f"{os.path.basename(sys.argv[1])}#{j}")

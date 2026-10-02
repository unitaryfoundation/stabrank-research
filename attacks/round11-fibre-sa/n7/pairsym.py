"""Pauli-pair ansatz with symmetric vocabulary.

B on N qubits, qubit 0 = fold qubit; G = block permutation group acting on qubits 1..N-1 (the target qubits).
Vocabulary = G-invariant N-qubit stabilizer states with the character of T (WLOG, by the isotypic argument).
Fold: s -> s_0 + conj(omega) s_1  (7-qubit vector).  Search k folded vocabulary vectors whose span contains T^{N-1}.
A hit gives chi(T^{n+N-2}) <= k chi(T^n).

usage: pairsym.py N k GROUP restarts kicks seed        e.g. pairsym.py 8 5 S4xS3 2000 20 1
       pairsym.py N k GROUP survey                      -> vocabulary sizes only
GROUP: blocks separated by x, e.g. S4xS3 (blocks are consecutive qubits 1..N-1; trailing qubits singletons).
"""
import numpy as np, itertools, sys, time
from collections import deque

n = None; D = None; IDX = None; BITS = None; POPC = None; TN = None
W8 = np.exp(1j * np.pi / 4)

def init(N):
    global n, D, IDX, BITS, POPC, TN
    n = N; D = 2 ** n; IDX = np.arange(D)
    BITS = np.array([[(x >> (n - 1 - q)) & 1 for q in range(n)] for x in range(D)])
    POPC = np.array([bin(i).count('1') for i in range(1 << (2 * n))])
    TN = np.array([W8 ** POPC[x] for x in range(D)]) / np.sqrt(D)

def pauli_apply(v, x, z):
    ph = (1j ** POPC[x & z]) * np.where(POPC[z & IDX] & 1, -1, 1)
    return (ph * v)[IDX ^ x]

def perm_index(p):
    return np.array([sum(BITS[x, p[q]] << (n - 1 - q) for q in range(n)) for x in range(D)])

def apply_elem(v, p, cmask):
    w = np.zeros(D, complex); w[perm_index(p)] = v
    for q in range(n):
        if (cmask >> (n - 1 - q)) & 1:
            w = w * np.where(BITS[:, q] == 1, -1j, 1); w = w[IDX ^ (1 << (n - 1 - q))]
    return w

def symp_elem(p, cmask):
    XS = np.arange(1 << n)
    pb = np.array([sum(((x >> (n - 1 - p[q])) & 1) << (n - 1 - q) for q in range(n)) for x in range(1 << n)])
    tab = np.empty(1 << (2 * n), dtype=np.int64)
    for x in range(1 << n):
        px = pb[x]; zs = pb[XS] ^ (px & cmask)
        tab[(x << n) | XS] = (px << n) | zs
    return tab

def character(p, cmask):
    w = apply_elem(TN, p, cmask); j = np.argmax(np.abs(TN) > 1e-9); c = w[j] / TN[j]
    assert np.linalg.norm(w - c * TN) < 1e-9
    return c

def eigenspace(gens):
    Q = np.eye(D, dtype=complex)
    for (p, cm) in gens:
        chi = character(p, cm)
        M = np.array([apply_elem(Q[:, j], p, cm) for j in range(Q.shape[1])]).T - chi * Q
        u, s, vh = np.linalg.svd(M, full_matrices=True); r = int(np.sum(s > 1e-9))
        Q = Q @ vh[r:].conj().T
        if Q.shape[1] == 0: break
    return Q

def orbits(tabs):
    Nn = 1 << (2 * n); seen = np.zeros(Nn, bool); orbs = []
    for s0 in range(1, Nn):
        if seen[s0]: continue
        orb = [s0]; seen[s0] = True; dq = deque([s0])
        while dq:
            a = dq.popleft()
            for t in tabs:
                b = int(t[a])
                if not seen[b]: seen[b] = True; orb.append(b); dq.append(b)
        orbs.append(orb)
    return orbs

def symp(a, b):
    xa, za = a >> n, a & (D - 1); xb, zb = b >> n, b & (D - 1)
    return (POPC[xa & zb] + POPC[za & xb]) & 1

def invariant_lagrangians(orbs):
    m = len(orbs); results = []; orb_of = {}
    for i, o in enumerate(orbs):
        for a in o: orb_of[a] = i
    self_iso = [all(symp(o[0], b) == 0 for b in o) for o in orbs]
    def rec(start, span, basis, forbidden):
        if len(span) == D: results.append(sorted(span)); return
        for i in range(start, m):
            o = orbs[i]
            if o[0] in span or not self_iso[i]: continue
            if any(symp(o[0], b) for b in basis): continue
            newspan = set(span); newbasis = list(basis); good = True
            for a in o:
                if a in newspan: continue
                if any(symp(a, b) for b in newbasis): good = False; break
                newspan = newspan | {t ^ a for t in newspan}; newbasis.append(a)
                if len(newspan) > D: good = False; break
            if not good: continue
            forb = forbidden | {j for j in range(start, i) if orbs[j][0] not in span}
            if any(orb_of[t] in forb for t in newspan if t): continue
            rec(i + 1, newspan, newbasis, forb)
    rec(0, {0}, [], frozenset())
    return results

def lagrangian_basis(L):
    basis = []; span = {0}
    for a in L:
        if a in span: continue
        basis.append(a); span = span | {s ^ a for s in span}
    return basis

def eigenbasis_states(basis):
    states = []; rng = np.random.default_rng(0); v0 = rng.normal(size=D) + 1j * rng.normal(size=D)
    for signs in itertools.product([1, -1], repeat=len(basis)):
        v = v0.copy()
        for a, sg in zip(basis, signs): v = (v + sg * pauli_apply(v, a >> n, a & (D - 1))) / 2
        nv = np.linalg.norm(v)
        if nv > 1e-9: states.append(v / nv)
    return states

def in_space(v, Q): return np.linalg.norm(v - Q @ (Q.conj().T @ v)) < 1e-8

def vocabulary(gens, verbose=True):
    t0 = time.time(); Q = eigenspace(gens)
    tabs = [symp_elem(p, cm) for p, cm in gens]; orbs = orbits(tabs)
    Ls = invariant_lagrangians(orbs)
    voc = [s for L in Ls for s in eigenbasis_states(lagrangian_basis(L)) if in_space(s, Q)]
    if verbose: print(f"  dim V_T = {Q.shape[1]}, orbits {len(orbs)}, invariant Lagrangians {len(Ls)}, vocabulary {len(voc)} ({time.time()-t0:.0f}s)", flush=True)
    return Q, voc

FOLD = 1
def fold(v):  # <T|^{FOLD} on the leading qubits, up to a constant
    h = D >> FOLD; out = np.zeros(h, complex)
    for y in range(1 << FOLD): out += np.conj(W8) ** bin(y).count('1') * v[y * h:(y + 1) * h]
    return out

def transposition(i, j):
    p = list(range(n)); p[i], p[j] = j, i; return (tuple(p), 0)

def parse_group(spec):
    sizes = [int(t[1:]) for t in spec.split('x')]; gens = []; q = FOLD
    for sz in sizes:
        for i in range(sz - 1): gens.append(transposition(q + i, q + i + 1))
        q += sz
    assert q <= n
    return gens

def best_swap(Wm, tau, S):
    m, d = Wm.shape; r = len(S)
    A = Wm[S]; x = np.linalg.lstsq(A.T, tau, rcond=None)[0]; Ecur = np.linalg.norm(A.T @ x - tau) ** 2
    bestE, bi, bj = np.inf, -1, -1
    for i in range(r):
        rest = [S[k] for k in range(r) if k != i]
        if rest:
            Qi, _ = np.linalg.qr(Wm[rest].T); rho = tau - Qi @ (Qi.conj().T @ tau); P = Wm - (Wm @ Qi.conj()) @ Qi.T
        else:
            rho = tau.copy(); P = Wm
        nr2 = np.vdot(rho, rho).real
        pn2 = np.einsum('ij,ij->i', P.conj(), P).real; ip = np.abs(P @ rho.conj()) ** 2
        with np.errstate(divide='ignore', invalid='ignore'):
            gain = np.where(pn2 > 1e-12, ip / pn2, 0.0)
        E = nr2 - gain; E[S] = np.inf
        j = int(np.argmin(E))
        if E[j] < bestE: bestE, bi, bj = E[j], i, j
    return bestE, bi, bj, Ecur

def local_search(Wm, tau, r, restarts, kicks, seed):
    rng = np.random.default_rng(seed); m = Wm.shape[0]; best = (np.inf, None)
    for rs in range(restarts):
        S = list(rng.choice(m, r, replace=False))
        for kick in range(kicks + 1):
            steps = 0
            while True:
                bestE, i, j, Ecur = best_swap(Wm, tau, S); E = Ecur
                steps += 1
                if bestE < Ecur - 1e-9 * max(1.0, Ecur) and steps < 200:
                    S[i] = j; E = bestE
                    if E < 1e-12: break
                else: break
            if E < best[0]: best = (E, list(S))
            if E < 1e-12: return best, True
            for i in rng.choice(r, 2, replace=False):
                while True:
                    j = int(rng.integers(m))
                    if j not in S: S[i] = j; break
    return best, False

if __name__ == "__main__":
    N, k, spec = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    import os; FOLD = int(os.environ.get("FOLD", "1")); globals()['FOLD'] = FOLD
    init(N); gens = parse_group(spec)
    print(f"[{spec}] B on {N} qubits, fold {FOLD} -> T^{N-FOLD}, k={k}: would give chi(T^(n+{N-2*FOLD})) <= {k} chi(T^n), exponent {np.log2(k)/(N-2*FOLD):.4f}", flush=True)
    Q, voc = vocabulary(gens)
    if not voc: print("  empty vocabulary"); sys.exit()
    F = np.array([fold(s) for s in voc]); tau = np.array([W8 ** POPC[x] for x in range(D >> FOLD)]) / np.sqrt(D >> FOLD)
    # coordinates in the span of the folded vocabulary
    U, sv, Vh = np.linalg.svd(F, full_matrices=False); rk = int(np.sum(sv > 1e-8)); Bas = Vh[:rk]   # rk x (D/2), orthonormal rows
    Wm = F @ Bas.conj().T; tau_c = Bas.conj() @ tau            # coordinates: v -> v @ Bas^H ; reconstruction c @ Bas
    inspan = np.linalg.norm(tau_c @ Bas - tau) < 1e-8
    print(f"  folded vocabulary spans {rk} dims; T^{N-FOLD} in span: {inspan}", flush=True)
    if sys.argv[4] == "survey" or not inspan: sys.exit()
    restarts, kicks, seed = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    t0 = time.time(); (E, S), hit = local_search(Wm, tau_c, k, restarts, kicks, seed)
    print(f"  [{spec}] k={k}: {'HIT' if hit else 'no hit'}; best residual^2 {E:.3e} ({time.time()-t0:.0f}s)", flush=True)
    if hit:
        np.save(f"pairsym_hit_N{N}_f{FOLD}_k{k}_{spec}.npy", np.array([voc[i] for i in S]))
        print(f"  *** saved pairsym_hit_N{N}_f{FOLD}_k{k}_{spec}.npy", flush=True)

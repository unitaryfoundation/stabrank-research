"""Joint fibre annealer: the decomposition of the kept slice is free to move.

Every term is a pair of slices (a, b) in the U-picture, of one of the three types of the fibre
lemma.  Moves (all heat-bath over a full neighbourhood, cost = full least-squares residual):
  F  fibre move: keep one slice of a term, redraw the other from its fibre (or 0)
  G  slice-preserving move: (a, b) -> (g a, g b), g in {P, 1 + lam P, H_q, S_q, CZ} on n-1 qubits
p and k are not fixed: fibre moves turn killed / kept / mixed terms into each other.
"""
import sys, time
import numpy as np
from multiprocessing import Pool
from fibre_sa import *


def joint_anneal(A, B, r, tools, rng, iters=6000, T0=0.1, T1=1e-3, p_fibre=0.4, p_reset=0.02, init=None, tol=1e-9):
    D = tools.D
    psi = np.concatenate([A, B])
    psi = psi / np.linalg.norm(psi)
    Z0 = np.zeros(D, dtype=complex)

    def random_term():
        t = tools.random_state(rng)
        c = rng.integers(3)
        if c == 0:
            return np.concatenate([t, Z0])
        if c == 1:
            return np.concatenate([Z0, t])
        F = tools.fibre(t)
        return np.concatenate([t, F[rng.integers(1, len(F))]])

    terms = [random_term() for _ in range(r)] if init is None else [t.copy() for t in init]

    def qmat(cols):
        if not cols:
            return np.zeros((2 * D, 0), dtype=complex)
        q, rr = np.linalg.qr(np.array(cols).T)
        return q[:, np.abs(np.diag(rr)) > 1e-9]

    def resid(cols):
        Q = qmat(cols)
        v = psi - Q @ (Q.conj().T @ psi)
        return np.linalg.norm(v)

    cost = resid(terms)
    best = (cost, [t.copy() for t in terms])
    lT0, lT1 = np.log(T0), np.log(T1)
    it = 0
    for it in range(iters):
        T = np.exp(lT0 + (lT1 - lT0) * it / iters)
        j = rng.integers(r)
        s = terms[j]
        if rng.random() < p_reset:
            new = random_term()
            cn = resid(terms[:j] + [new] + terms[j + 1:])
            if cn <= cost or rng.random() < np.exp(-(cn - cost) / T):
                terms[j], cost = new, cn
        else:
            Qm = qmat(terms[:j] + terms[j + 1:])
            perp = lambda V: V - (V @ Qm.conj()) @ Qm.T if Qm.shape[1] else V
            psip = perp(psi[None, :])[0]
            base = np.vdot(psip, psip).real
            a, b = s[:D], s[D:]
            na, nb = np.linalg.norm(a) > 1e-9, np.linalg.norm(b) > 1e-9
            if rng.random() < p_fibre:
                keep_a = na and (not nb or rng.random() < 0.5)
                F = tools.fibre(a if keep_a else b)
                keep = np.broadcast_to(a if keep_a else b, F.shape)
                cand = np.concatenate([keep, F], axis=1) if keep_a else np.concatenate([F, keep], axis=1)
            else:
                PU = np.concatenate([tools.all_paulis(a), tools.all_paulis(b)], axis=1)[1:]
                CN = np.concatenate([tools.clifford_neighbours(a), tools.clifford_neighbours(b)], axis=1)
                cand = np.concatenate([PU] + [s[None, :] + lam * PU for lam in LAMS] + [CN])
            nrm = np.linalg.norm(cand, axis=1)
            cp = perp(cand)
            den = np.einsum('ij,ij->i', cp.conj(), cp).real
            gain = np.abs(cp.conj() @ psip) ** 2 / np.maximum(den, 1e-12) * (den > 1e-9 * np.maximum(nrm, 1e-12) ** 2) * (nrm > 1e-9)
            en = np.sqrt(np.maximum(base - gain, 0.0))
            en[nrm <= 1e-9] = np.inf
            w = np.exp(-(en - en.min()) / T)
            pick = rng.choice(len(w), p=w / w.sum())
            terms[j] = cand[pick] / nrm[pick]
            cost = en[pick]
        if cost < best[0]:
            best = (cost, [t.copy() for t in terms])
            if cost < tol:
                break
    return dict(cost=best[0], terms=best[1], its=it + 1)


def to_n_qubits(term, U, beta):
    D = len(term) // 2
    return unslice(term[:D], term[D:], U, beta)


def work(a):
    n, r, name, eps, iters, seed, pf = a
    psi = t_state(n)
    A, B, U, beta = slices(psi, name, eps)
    t0 = time.time()
    res = joint_anneal(A, B, r, Tools(n - 1), np.random.default_rng(seed), iters=iters, p_fibre=pf)
    ok, types = False, None
    if res['cost'] < 1e-8:
        full = [to_n_qubits(t, U, beta) for t in res['terms']]
        ok = verify(psi, [f / np.linalg.norm(f) for f in full])[0]
        D = 2 ** (n - 1)
        ka = [np.linalg.norm(t[:D]) > 1e-9 for t in res['terms']]
        kb = [np.linalg.norm(t[D:]) > 1e-9 for t in res['terms']]
        types = (sum(x and not y for x, y in zip(ka, kb)), sum(x and y for x, y in zip(ka, kb)), sum(y and not x for x, y in zip(ka, kb)))
    return ok, res['cost'], res['its'], types, time.time() - t0


if __name__ == '__main__':
    n, r = int(sys.argv[1]), int(sys.argv[2])
    name, eps, iters, ns = sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    pf = float(sys.argv[7]) if len(sys.argv) > 7 else 0.4
    with Pool(10) as pool:
        out = pool.map(work, [(n, r, name, eps, iters, s, pf) for s in range(ns)])
    hits = [o for o in out if o[0]]
    print(f"T^{n} rank {r} slice {'+' if eps == 1 else '-'}{name} p_fibre={pf}: {len(hits)}/{ns} hits; (pure kept, mixed, killed) = {sorted(set(o[3] for o in hits))}; "
          f"median its {int(np.median([o[2] for o in hits])) if hits else 0}; misses at {np.round(sorted(o[1] for o in out if not o[0])[:5], 3)}; {np.mean([o[4] for o in out]):.0f}s/run", flush=True)

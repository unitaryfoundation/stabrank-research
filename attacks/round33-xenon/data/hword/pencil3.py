"""Exact decision of  exists lambda: rank(A0 - lambda * t0) <= 3  (t0 a word),
used for the coincident-tail sub-case of the 10-word search.

Let q0 be the first letter of t0 and t0' its tail.  Write A(l) = A0 - l t0
and suppose A(l) = c1 w1 + c2 w2 + c3 w3.  Let n be the number of w_i whose
first letter is q0.  Killing q0 removes lambda: f_{q0}(A(l)) = f_{q0}(A0).

  n = 3: A0 = d_{q0} (x) A0' and we recurse on (A0', t0').
  n = 2, third letter q': f_{q'}(A(l)) / f_{q'}(d_{q0}) is a pencil of rank
         <= 2: enumerate its candidate lambdas (pencil2_candidates), test.
  n = 1, other two share letter q:  A_q = f_{q0}(A0)/f_{q0}(d_q) is forced
         (rank <= 2, lambda-free); remainder d_{q0} (x) (B0 - l t0') must be
         a word: lambda from the 2-word expansions of B0 containing t0'.
  n = 1, other letters q' != q'', tails t' != t'': f_{q0}(A0) has a genuine
         2-word expansion (enumerate all), lift, remainder as above.
  n = 1, tails equal: f_{q0}(A0) = e (x) t; e = gamma u + mu d_{q0};
         remainder d_{q0} (x) (B0 - mu t - l t0') must be a word: B0 in
         span(t, t0', w) for some word w -- a projected rank-1 scan.
  n = 0: kill the most frequent first letter q (multiplicity m):
         m = 3: lambda forced by f_q(A0) = l f_q(t0);
         m = 2: pencil f_{q'}(A(l)) of rank <= 2 -> candidates;
         m = 1: pencil f_{q1}(A(l)) of rank <= 2 -> candidates.
         Every candidate is verified with the exact rank <= 3 test on A(l).

pencil2_candidates returns a finite superset of the lambdas with
rank(A0 - l t) <= 2, or all_flag = True when the pencil has rank <= 2 for
every lambda (only possible by recursing into 1-qubit tails); the latter is
reported, never silently skipped.
"""

from __future__ import annotations

import itertools

import numpy as np

import extend_search as X
import hword as H
import rank3 as R

LET = H.LETTERS
RAYV = X.RAYV
TOL = 1e-8


def pencil2_candidates(A0: np.ndarray, t0: str) -> tuple[set[complex], bool]:
    """Candidate lambdas for rank(A0 - lambda t0) <= 2 (superset), all_flag."""
    n = A0.shape[0]
    cands: set[complex] = {0.0}
    if n <= 2:
        return cands, True
    t0v = H.word_vector(t0)
    q0 = t0[0]
    t0tail = t0[1:]
    allflag = False
    for q in LET:
        fq = X.kill_functional(q)
        fA = X.apply_qubit0(fq, A0)
        if q == q0:
            if float(np.max(np.abs(fA))) < TOL:
                A0p = X.factor_qubit0(A0, q0, TOL)
                if A0p is not None:
                    c2, fl = pencil2_candidates(A0p, t0tail)
                    cands |= c2
                    allflag |= fl
        else:
            ft = fq @ RAYV[q0]
            r1 = X.rank1_word(fA, TOL)
            if r1 is not None and r1[0] == t0tail:
                cands.add(complex(r1[1] / ft))
    for q1 in LET:
        f = X.kill_functional(q1)
        v0 = X.apply_qubit0(f, A0)
        if q1 != q0:
            ft = f @ RAYV[q0]
            for e in R.all_expansions_2(v0, TOL):
                for w, c in e:
                    if w == t0tail:
                        cands.add(complex(c / ft))
        else:
            r = X.rank1_word(v0, TOL)
            if r is None:
                continue
            w2, gamma = r
            w2v = H.word_vector(w2)
            for q2 in LET:
                if q2 == q0:
                    continue
                c2 = gamma / (f @ RAYV[q2])
                B = A0 - c2 * X.tensor_qubit0(RAYV[q2], w2v)
                Bp = X.factor_qubit0(B, q0, TOL)
                if Bp is None:
                    continue
                for e in R.all_expansions_2(Bp, TOL):
                    for w, c in e:
                        if w == t0tail:
                            cands.add(complex(c))
    return cands, allflag


def lambdas_word_pencil(B0: np.ndarray, t: str) -> set[complex]:
    """All lambda with B0 - lambda * t a single word (B0 not prop. to t)."""
    out: set[complex] = set()
    if X.rank1_word(B0, TOL) is not None:
        out.add(0.0)
    for e in R.all_expansions_2(B0, TOL):
        for w, c in e:
            if w == t:
                out.add(complex(c))
    return out


def projected_rank1_scan(B0: np.ndarray, fixed: list[np.ndarray], Wm: np.ndarray) -> bool:
    """Is B0 in span(fixed..., w) for some word w (columns of Wm)?"""
    F = np.stack(fixed, axis=1)
    Qf, _ = np.linalg.qr(F)
    P = lambda v: v - Qf @ (np.conj(Qf.T) @ v)  # noqa: E731
    b = P(B0)
    if np.linalg.norm(b) < TOL:
        return True
    Wp = Wm - Qf @ (np.conj(Qf.T) @ Wm)
    nrm = np.real(np.einsum("ij,ij->j", np.conj(Wp), Wp))
    ip = np.conj(Wp.T) @ b
    with np.errstate(divide="ignore", invalid="ignore"):
        res2 = np.real(np.vdot(b, b)) - np.where(nrm > 1e-12, np.abs(ip) ** 2 / nrm, 0.0)
    return bool(np.min(res2) < TOL)


_WM_CACHE: dict[int, np.ndarray] = {}


def word_matrix_dense(m: int) -> np.ndarray:
    if m not in _WM_CACHE:
        _WM_CACHE[m] = H.word_matrix(m).toarray()
    return _WM_CACHE[m]


def pencil_rank_le3(A0: np.ndarray, t0: str) -> tuple[str, complex | None]:
    """Returns ("yes", lambda), ("no", None) or ("undecided", None)."""
    t0v = H.word_vector(t0)
    n = A0.shape[0]

    def ok(lam: complex) -> bool:
        return R.expand_rank_le3(A0 - lam * t0v, TOL) is not None

    if ok(0.0):
        return "yes", 0.0
    if n <= 4:
        # 2 qubits: rank <= 3 always for a 4-dim vector? Not in general (dim 4
        # needs up to 4 words), so fall through to the general cases.
        pass
    q0 = t0[0]
    t0tail = t0[1:]
    f0 = X.kill_functional(q0)
    fA0 = X.apply_qubit0(f0, A0)
    undecided = False
    # n = 3
    if float(np.max(np.abs(fA0))) < TOL:
        A0p = X.factor_qubit0(A0, q0, TOL)
        if A0p is not None and len(t0tail) >= 1:
            st, lam = pencil_rank_le3(A0p, t0tail)
            if st == "yes":
                return "yes", lam
            if st == "undecided":
                undecided = True
    # n = 2: letters {q0, q0, q'}
    for qp in LET:
        if qp == q0:
            continue
        fp = X.kill_functional(qp)
        scale = fp @ RAYV[q0]
        base = X.apply_qubit0(fp, A0) / scale
        ft = (fp @ RAYV[q0]) / scale  # = 1: f_{q'}(t0) = f(d_q0) t0tail
        cands, fl = pencil2_candidates(base, t0tail)
        if fl:
            undecided = True
        for lp in cands:
            lam = lp / ft
            if ok(lam):
                return "yes", lam
    # n = 1, the other two share letter q
    for q in LET:
        if q == q0:
            continue
        Aq = fA0 / (f0 @ RAYV[q])
        e2 = X.expand_rank_le2(Aq, TOL)
        if e2 is None:
            continue
        Rm = A0 - X.tensor_qubit0(RAYV[q], Aq)
        B0 = X.factor_qubit0(Rm, q0, TOL)
        if B0 is None:
            continue
        for lam in lambdas_word_pencil(B0, t0tail):
            if ok(lam):
                return "yes", lam
    # n = 1, other letters distinct, tails distinct
    for e in R.all_expansions_2(fA0, TOL):
        (t2, g2), (t3, g3) = e
        for q2, q3 in itertools.permutations([q for q in LET if q != q0], 2):
            c2 = g2 / (f0 @ RAYV[q2])
            c3 = g3 / (f0 @ RAYV[q3])
            Rm = A0 - c2 * X.tensor_qubit0(RAYV[q2], H.word_vector(t2)) - c3 * X.tensor_qubit0(RAYV[q3], H.word_vector(t3))
            B0 = X.factor_qubit0(Rm, q0, TOL)
            if B0 is None:
                continue
            for lam in lambdas_word_pencil(B0, t0tail):
                if ok(lam):
                    return "yes", lam
    # n = 1, other two with equal tails t: f_{q0}(A0) = gamma t
    r1 = X.rank1_word(fA0, TOL)
    if r1 is not None:
        t, gamma = r1
        Rm = A0 - gamma * X.tensor_qubit0(H.U, H.word_vector(t))
        B0 = X.factor_qubit0(Rm, q0, TOL)
        if B0 is not None:
            Wm = word_matrix_dense(len(t))
            if projected_rank1_scan(B0, [H.word_vector(t), H.word_vector(t0tail)], Wm):
                # B0 = mu t + lam t0' + c1 w1: recover lambda by least squares on the found word
                F = np.stack([H.word_vector(t), H.word_vector(t0tail)], axis=1)
                Qf, _ = np.linalg.qr(F)
                b = B0 - Qf @ (np.conj(Qf.T) @ B0)
                Wp = Wm - Qf @ (np.conj(Qf.T) @ Wm)
                nrm = np.real(np.einsum("ij,ij->j", np.conj(Wp), Wp))
                ip = np.conj(Wp.T) @ b
                with np.errstate(divide="ignore", invalid="ignore"):
                    res2 = np.real(np.vdot(b, b)) - np.where(nrm > 1e-12, np.abs(ip) ** 2 / nrm, 0.0)
                j = int(np.argmin(res2))
                M = np.stack([H.word_vector(t), H.word_vector(t0tail), Wm[:, j]], axis=1)
                c, *_ = np.linalg.lstsq(M, B0, rcond=None)
                lam = complex(c[1])
                if ok(lam):
                    return "yes", lam
                undecided = True
    # n = 0: kill the most frequent letter q != q0
    for q in LET:
        if q == q0:
            continue
        fq = X.kill_functional(q)
        v0 = X.apply_qubit0(fq, A0)
        ft = fq @ RAYV[q0]
        # m = 3: v0 - lam ft t0tail = 0
        r = X.rank1_word(v0, TOL)
        if r is not None and r[0] == t0tail:
            if ok(r[1] / ft):
                return "yes", r[1] / ft
        # m = 2 or 1: pencil of rank <= 2 (kill q' or q1 resp.): both are
        # "some kill of a letter != q0 leaves rank <= 2", covered by scanning q
        cands, fl = pencil2_candidates(v0 / ft, t0tail)
        if fl:
            undecided = True
        for lp in cands:
            if ok(lp):
                return "yes", lp
    return ("undecided" if undecided else "no"), None


if __name__ == "__main__":
    import random
    import sys

    random.seed(5)
    rng = np.random.default_rng(5)
    m = 5
    words = H.all_words(m)
    t0 = time_start = __import__("time").time()
    yes = 0
    for trial in range(60):
        ws = random.sample(words, 3)
        t0w = random.choice([w for w in words if w not in ws])
        if trial % 3 == 0:
            t0w = random.choice(LET) * m  # pure power, as in the application
        cs = rng.normal(size=3) + 1j * rng.normal(size=3)
        A0 = sum(c * H.word_vector(w) for w, c in zip(ws, cs)) + (0.3 + 0.7j) * H.word_vector(t0w)
        st, lam = pencil_rank_le3(A0, t0w)
        assert st == "yes", (ws, t0w, st)
        assert R.expand_rank_le3(A0 - lam * H.word_vector(t0w)) is not None
        yes += 1
    neg = 0
    for trial in range(30):
        ws = random.sample(words, 5)
        cs = rng.normal(size=5) + 1j * rng.normal(size=5)
        A0 = sum(c * H.word_vector(w) for w, c in zip(ws, cs))
        st, _ = pencil_rank_le3(A0, random.choice(LET) * m)
        neg += st == "no"
    print(f"positive controls {yes}/60, negative controls reported 'no': {neg}/30, {__import__('time').time()-time_start:.0f}s")

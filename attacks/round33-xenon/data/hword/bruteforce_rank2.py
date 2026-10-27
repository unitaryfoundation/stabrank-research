"""Independent brute-force check of the rank <= 2 decisions used in the
k = 6 '+2 extension' search: for a few forced remainder vectors A (5 qubits)
test every pair of the 7776 five-qubit words by least squares.

Usage: uv run python bruteforce_rank2.py [n_samples] [seed]
"""

from __future__ import annotations

import itertools
import random
import sys
import time

import numpy as np

import extend_search as X
import hword as H

VAND5 = ("+++++", "-----", "00000", "11111", "iiiii", "jjjjj")


def remainder(T: tuple[str, ...], p: str, assign: tuple[int, ...]) -> np.ndarray:
    k1 = len(T[0])
    c, _ = H.exact_coefs(T, H.u_power(k1))
    f = X.kill_functional(p)
    others = [l for l in H.LETTERS if l != p]
    g = np.array([0.0, 1.0]) if p == "1" else np.array([1.0, 0.0])
    D = H.u_power(k1 + 1).copy()
    for i, a in enumerate(assign):
        l = others[a]
        D -= (c[i] / (f @ X.RAYV[l])) * X.tensor_qubit0(X.RAYV[l], H.word_vector(T[i]))
    return X.apply_qubit0(g, D)


def brute_rank_le2(A: np.ndarray, Wm: np.ndarray, tol: float = 1e-7) -> tuple[int, int] | None:
    """Wm: (2^m, N) word matrix.  Returns a spanning pair or None."""
    N = Wm.shape[1]
    WhA = np.conj(Wm.T) @ A  # <w_j, A>
    nrm = np.real(np.einsum("ij,ij->j", np.conj(Wm), Wm))
    A2 = float(np.real(np.vdot(A, A)))
    for i in range(N):
        gij = np.conj(Wm[:, i]) @ Wm  # <w_i, w_j>
        gii = nrm[i]
        gjj = nrm
        det = gii * gjj - np.abs(gij) ** 2
        bi = WhA[i]
        bj = WhA
        # b^H G^{-1} b with G = [[gii, gij],[conj(gij), gjj]]
        num = gjj * np.abs(bi) ** 2 - 2 * np.real(np.conj(bi) * gij * bj) + gii * np.abs(bj) ** 2
        with np.errstate(divide="ignore", invalid="ignore"):
            proj = np.where(det > 1e-9, num / det, np.abs(bi) ** 2 / gii)
        res2 = A2 - proj
        j = int(np.argmin(res2))
        if res2[j] < tol:
            if j == i:
                continue
            return (i, j)
    return None


def _check_one(args: tuple[str, tuple[int, ...]]) -> tuple[str, tuple[int, ...], bool, bool]:
    p, assign = args
    A = remainder(VAND5, p, assign)
    fast = X.expand_rank_le2(A) is not None
    brute = brute_rank_le2(A, _WM) is not None
    return (p, assign, fast, brute)


_WM = None


def _init() -> None:
    global _WM
    _WM = H.word_matrix(5).toarray()


def run_all(nproc: int) -> None:
    """Brute-force every forced remainder of the k=6 '+2 extension' search."""
    import multiprocessing as mp
    import os

    jobs = []
    for p in "0+-":
        for assign in itertools.product(range(5), repeat=6):
            if max(assign.count(a) for a in range(5)) <= 2:
                jobs.append((p, assign))
    print(f"{len(jobs)} remainders to brute-force with {nproc} processes", flush=True)
    t0 = time.time()
    n_fast = n_brute = n_disagree = 0
    with mp.Pool(nproc, initializer=_init) as pool:
        for i, (p, assign, fast, brute) in enumerate(pool.imap_unordered(_check_one, jobs, chunksize=16)):
            n_fast += fast
            n_brute += brute
            if fast != brute:
                n_disagree += 1
                print("DISAGREE", p, assign, fast, brute, flush=True)
            if brute:
                print("BRUTE FOUND rank<=2 remainder:", p, assign, flush=True)
            if i % 2000 == 0:
                print(f"  {i}/{len(jobs)} done, {time.time()-t0:.0f}s", flush=True)
    summary = {
        "n_remainders": len(jobs),
        "fast_rank_le2": n_fast,
        "brute_rank_le2": n_brute,
        "disagreements": n_disagree,
        "wall": time.time() - t0,
    }
    print(summary, flush=True)
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(here, "results"), exist_ok=True)
    import json

    json.dump(summary, open(os.path.join(here, "results", "bruteforce_k6_plus2.json"), "w"), indent=1)


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "--all":
        run_all(int(sys.argv[2]) if len(sys.argv) > 2 else 4)
        return
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    Wm = H.word_matrix(5).toarray()
    words = H.all_words(5)
    for s in range(n):
        p = random.choice("0+-")
        while True:
            assign = tuple(random.randrange(5) for _ in range(6))
            if max(assign.count(a) for a in range(5)) <= 2:
                break
        A = remainder(VAND5, p, assign)
        t0 = time.time()
        fast = X.expand_rank_le2(A)
        brute = brute_rank_le2(A, Wm)
        print(
            f"p={p} assign={assign}: fast={'rank<=2' if fast is not None else 'rank>2'} "
            f"brute={'pair ' + str((words[brute[0]], words[brute[1]])) if brute else 'no pair'} "
            f"({time.time()-t0:.0f}s)",
            flush=True,
        )
        assert (fast is None) == (brute is None)
    # positive control: a 2-word vector
    ws = random.sample(words, 2)
    A = 0.7 * H.word_vector(ws[0]) - 1.3j * H.word_vector(ws[1])
    br = brute_rank_le2(A, Wm)
    print("control:", ws, "brute pair:", (words[br[0]], words[br[1]]) if br else None)
    assert br is not None


if __name__ == "__main__":
    main()

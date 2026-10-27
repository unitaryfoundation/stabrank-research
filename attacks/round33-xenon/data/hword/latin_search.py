"""Structured enumeration of minimal word decompositions of u^{(x)k}.

Restriction lemma: if S is a set of words with u^{(x)k} in span(S), and the
letter p occurs n_p times in position j, then killing p (functional f on
qubit j with f(d_p) = 0, f(u) = 1) leaves |S| - n_p words that span
u^{(x)(k-1)}.  Hence n_p <= |S| - W_{k-1} for every position and letter.

For k <= 5 and |S| = k+1 = W_k this forces every column of S to consist of
pairwise distinct letters ("Latin" solutions).  Killing any single word of a
Latin solution leaves a Latin solution of size k, so Latin solutions can be
built bottom-up: extend every word of a size-k solution by one new letter
(injectively per column) and append one new word.

For k = 6 and |S| = 8 every column has multiplicity <= 2 and killing a doubled
letter leaves a 6-word Latin k=5 solution; see extend_to_k6() for the
resulting constrained search.

All candidates are checked by a batched least-squares residual test.
"""

from __future__ import annotations

import itertools
import sys
import time

import numpy as np

import hword as H

LET = H.LETTERS


def batched_residual(mats: np.ndarray, target: np.ndarray) -> np.ndarray:
    """mats: (B, m, r) complex; returns max-abs residual of projecting target."""
    Sh = np.conj(np.transpose(mats, (0, 2, 1)))
    G = Sh @ mats  # (B, r, r)
    rhs = Sh @ target[None, :, None]  # (B, r, 1)
    # Tikhonov guard for the (rare) rank-deficient candidates: we only need
    # "residual == 0" decisions, which a tiny ridge does not change at 1e-8.
    r = mats.shape[2]
    G = G + 1e-12 * np.eye(r)[None]
    c = np.linalg.solve(G, rhs)
    res = mats @ c - target[None, :, None]
    return np.max(np.abs(res), axis=(1, 2))


def word_mats(word_sets: list[tuple[str, ...]]) -> np.ndarray:
    k = len(word_sets[0][0])
    out = np.empty((len(word_sets), 2**k, len(word_sets[0])), dtype=complex)
    cache: dict[str, np.ndarray] = {}
    for b, ws in enumerate(word_sets):
        for c, w in enumerate(ws):
            v = cache.get(w)
            if v is None:
                v = H.word_vector(w)
                cache[w] = v
            out[b, :, c] = v
    return out


def filter_solutions(cands: list[tuple[str, ...]], k: int, tol: float = 1e-8, batch: int = 20000) -> list[tuple[str, ...]]:
    tgt = H.u_power(k)
    good: list[tuple[str, ...]] = []
    for s in range(0, len(cands), batch):
        chunk = cands[s : s + batch]
        res = batched_residual(word_mats(chunk), tgt)
        for ws, r in zip(chunk, res):
            if r < tol:
                good.append(ws)
    return good


# ----------------------------------------------------------------------------
# symmetry canonicalisation
# ----------------------------------------------------------------------------

# per-qubit symmetry SX: 0<->1, +<->i, -<->j (maps u to w u, permutes rays)
SX_PERM = {"0": "1", "1": "0", "+": "i", "i": "+", "-": "j", "j": "-"}
# global antiunitary symmetry S * conj: fixes 0, 1; +<->i, -<->j on every qubit
SC_PERM = {"0": "0", "1": "1", "+": "i", "i": "+", "-": "j", "j": "-"}


def canonical(words: tuple[str, ...]) -> tuple[str, ...]:
    k = len(words[0])
    best = None
    for conj in (False, True):
        base = [("".join(SC_PERM[c] for c in w) if conj else w) for w in words]
        for perm in itertools.permutations(range(k)):
            permed = ["".join(w[p] for p in perm) for w in base]
            for e in range(2**k):
                cur = tuple(
                    sorted(
                        "".join(SX_PERM[c] if (e >> j) & 1 else c for j, c in enumerate(w)) for w in permed
                    )
                )
                if best is None or cur < best:
                    best = cur
    assert best is not None
    return best


def dedup(sols: list[tuple[str, ...]]) -> list[tuple[str, ...]]:
    seen = set()
    out = []
    for s in sols:
        c = canonical(s)
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


# ----------------------------------------------------------------------------
# Latin enumeration k = 2 .. 5
# ----------------------------------------------------------------------------


def latin_k2() -> list[tuple[str, ...]]:
    words = H.all_words(2)
    cands = []
    for trip in itertools.combinations(words, 3):
        if len({w[0] for w in trip}) == 3 and len({w[1] for w in trip}) == 3:
            cands.append(tuple(sorted(trip)))
    return filter_solutions(cands, 2)


def extend_latin(sols: list[tuple[str, ...]], k_new: int) -> list[tuple[str, ...]]:
    """Each solution has k_new words of length k_new-1; produce k_new+1 words of length k_new."""
    r = k_new  # current number of words
    cands: list[tuple[str, ...]] = []
    seen = set()
    for T in sols:
        for new_letters in itertools.permutations(LET, r):
            ext = [w + c for w, c in zip(T, new_letters)]
            free_last = [c for c in LET if c not in new_letters]
            free_cols = [[c for c in LET if c not in {w[j] for w in T}] for j in range(k_new - 1)]
            for prefix in itertools.product(*free_cols):
                for c in free_last:
                    cand = tuple(sorted(ext + ["".join(prefix) + c]))
                    if cand not in seen:
                        seen.add(cand)
                        cands.append(cand)
    return filter_solutions(cands, k_new)


def run_latin(kmax: int = 5) -> dict[int, list[tuple[str, ...]]]:
    out: dict[int, list[tuple[str, ...]]] = {}
    t0 = time.time()
    s2 = latin_k2()
    out[2] = s2
    print(f"k=2: {len(s2)} Latin solutions, {len(dedup(s2))} up to symmetry, {time.time()-t0:.1f}s", flush=True)
    prev = dedup(s2)
    for k in range(3, kmax + 1):
        t0 = time.time()
        sols = extend_latin(prev, k)
        can = dedup(sols)
        out[k] = sols
        print(
            f"k={k}: {len(sols)} Latin solutions generated from canonical k={k-1} reps, "
            f"{len(can)} up to symmetry, {time.time()-t0:.1f}s",
            flush=True,
        )
        prev = can
    return out


# ----------------------------------------------------------------------------
# k = 6 with 8 words from Latin k = 5 solutions
# ----------------------------------------------------------------------------


def extend_to_k6(latin5: list[tuple[str, ...]], first_letter: str = "0") -> list[tuple[str, ...]]:
    """Search 8-word solutions for k = 6 that restrict to a given Latin k=5
    solution when the doubled first letter `first_letter` is killed.

    Structure forced by the restriction lemma (see module docstring): column 1
    has multiplicity pattern (2,2,1,1,1,1) with p and one other letter `dbl`
    doubled; `dbl` sits on two words t1, t2 of T.  In every column j >= 2 the
    two extra words e1, e2 (first letter p) must have different letters, and
    killing e1[j] must leave T minus one of {t1, t2}, so {e1[j], e2[j]} =
    {t1[j], t2[j]}: e2 is the complement of e1 (16 choices per pair).

    By the per-qubit SX symmetry on qubit 1 alone, p can be taken in
    {0, +, -} while T stays a canonical representative.
    """
    p = first_letter
    others = [c for c in LET if c != p]
    cands: list[tuple[str, ...]] = []
    seen = set()
    for T in latin5:
        for dbl in others:
            singles = [c for c in others if c != dbl]
            for pair in itertools.combinations(range(6), 2):
                rest = [i for i in range(6) if i not in pair]
                t1, t2 = T[pair[0]], T[pair[1]]
                extra_pairs = []
                for bits in itertools.product((0, 1), repeat=5):
                    e1 = p + "".join((t1[j], t2[j])[b] for j, b in enumerate(bits))
                    e2 = p + "".join((t2[j], t1[j])[b] for j, b in enumerate(bits))
                    extra_pairs.append((e1, e2))
                for assign in itertools.permutations(singles, 4):
                    ext = [dbl + t1, dbl + t2] + [assign[i] + T[rest[i]] for i in range(4)]
                    for e1, e2 in extra_pairs:
                        cand = tuple(sorted(ext + [e1, e2]))
                        if cand not in seen:
                            seen.add(cand)
                            cands.append(cand)
    print(f"k=6 (p={p}): {len(cands)} candidates", flush=True)
    return filter_solutions(cands, 6)


if __name__ == "__main__":
    import json
    import os

    here = os.path.dirname(os.path.abspath(__file__))
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    sols = run_latin(kmax)
    with open(os.path.join(here, "results", "latin_solutions.json"), "w") as f:
        json.dump({str(k): [list(s) for s in dedup(v)] for k, v in sols.items()}, f, indent=1)
    if kmax >= 5 and len(sys.argv) > 2 and sys.argv[2] == "k6":
        t0 = time.time()
        s6 = extend_to_k6(dedup(sols[5]))
        print(f"k=6: {len(s6)} eight-word solutions ({time.time()-t0:.1f}s)", flush=True)
        with open(os.path.join(here, "results", "latin_k6_bruteforce.json"), "w") as f:
            json.dump([list(s) for s in dedup(s6)], f, indent=1)

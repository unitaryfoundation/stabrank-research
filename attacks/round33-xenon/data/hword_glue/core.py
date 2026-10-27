"""Core objects for the H-word gluing experiments.

Single qubit, basis a = |0>, b = |1>; six stabilizer rays with letters

    '0' = a, '1' = b, '+' = a+b, '-' = a-b, 'i' = a+ib, 'j' = a-ib.

Target u = a + w b, w = exp(i pi/4); u^{(x)k} = E_k + w O_k (Galois split).
A word is a tensor product of k rays, written as a length-k string.  A
decomposition is a set of words (the support) together with complex
coefficients such that the weighted sum equals u^{(x)k}.

Symmetry group acting on supports (target fixed up to phase or Galois
conjugation, so spanning sets map to spanning sets):

  * K = SX on any subset of qubits: letters 0<->1, +<->i, -<->j there.
  * qubit permutations.
  * global A = complex conjugation followed by X on every qubit:
    letters 0<->1 on every qubit (the others fixed up to phase).
  * global B = Z on every qubit: sends u^{(x)k} to E_k - w O_k, the Galois
    conjugate target; letters +<->-, i<->j on every qubit.  A Q(i)-rational
    word set spans u^{(x)k} iff it spans E_k and O_k iff it spans E_k - w O_k,
    so B maps spanning supports to spanning supports.

Coefficients are never transported; they are re-fitted by least squares from
the support, which is all we need (dependent supports have a whole affine
space of coefficient vectors anyway).
"""

from __future__ import annotations

import itertools
import json
import random
from typing import Any, Iterable, Sequence

import numpy as np

LETTERS = "01+-ij"
LIDX = {c: n for n, c in enumerate(LETTERS)}
RAY = {
    "0": np.array([1, 0], dtype=complex),
    "1": np.array([0, 1], dtype=complex),
    "+": np.array([1, 1], dtype=complex),
    "-": np.array([1, -1], dtype=complex),
    "i": np.array([1, 1j], dtype=complex),
    "j": np.array([1, -1j], dtype=complex),
}
RAYS = np.stack([RAY[c] for c in LETTERS], axis=1)  # 2 x 6
W8 = np.exp(1j * np.pi / 4)
U = np.array([1, W8], dtype=complex)

# letter maps of the generators
K_MAP = {"0": "1", "1": "0", "+": "i", "i": "+", "-": "j", "j": "-"}
A_MAP = {"0": "1", "1": "0", "+": "+", "-": "-", "i": "i", "j": "j"}
B_MAP = {"0": "0", "1": "1", "+": "-", "-": "+", "i": "j", "j": "i"}


# ----------------------------------------------------------------------------
# vectors
# ----------------------------------------------------------------------------


def word_vector(word: str) -> np.ndarray:
    v = np.array([1.0 + 0j])
    for ch in word:
        v = np.kron(v, RAY[ch])
    return v


def words_matrix(words: Sequence[str]) -> np.ndarray:
    """Dense 2^k x n complex matrix of word vectors."""
    if not words:
        return np.zeros((1, 0), dtype=complex)
    return np.stack([word_vector(w) for w in words], axis=1)


def u_power(k: int) -> np.ndarray:
    v = np.array([1.0 + 0j])
    for _ in range(k):
        v = np.kron(v, U)
    return v


def galois_targets(k: int) -> tuple[np.ndarray, np.ndarray]:
    n = 2**k
    E = np.zeros(n, dtype=complex)
    O = np.zeros(n, dtype=complex)
    for x in range(n):
        h = bin(x).count("1")
        if h % 2 == 0:
            E[x] = 1j ** (h // 2)
        else:
            O[x] = 1j ** ((h - 1) // 2)
    return E, O


def all_words(k: int) -> list[str]:
    return ["".join(t) for t in itertools.product(LETTERS, repeat=k)]


# ----------------------------------------------------------------------------
# fitting / verification
# ----------------------------------------------------------------------------


def fit(words: Sequence[str], target: np.ndarray) -> tuple[np.ndarray, float]:
    """Least-squares coefficients and max-abs residual for target in span(words)."""
    if not words:
        return np.zeros(0, dtype=complex), float(np.max(np.abs(target)))
    A = words_matrix(words)
    c, *_ = np.linalg.lstsq(A, target, rcond=None)
    return c, float(np.max(np.abs(A @ c - target)))


def spans(words: Sequence[str], target: np.ndarray, tol: float = 1e-8) -> bool:
    return fit(words, target)[1] < tol


def residual_norm(A: np.ndarray, target: np.ndarray) -> float:
    """2-norm distance from target to the column span of A."""
    if A.shape[1] == 0:
        return float(np.linalg.norm(target))
    q, _ = np.linalg.qr(A)
    r = target - q @ (q.conj().T @ target)
    return float(np.linalg.norm(r))


def check_decomposition(words: Sequence[str], coefs: Sequence[complex], k: int) -> float:
    acc = np.zeros(2**k, dtype=complex)
    for w, c in zip(words, coefs):
        acc += c * word_vector(w)
    return float(np.max(np.abs(acc - u_power(k))))


# ----------------------------------------------------------------------------
# symmetry group
# ----------------------------------------------------------------------------


def apply_letter_maps(words: Iterable[str], maps: Sequence[dict[str, str]]) -> list[str]:
    """Apply a per-position letter map (one dict per qubit)."""
    return ["".join(m[ch] for ch, m in zip(w, maps)) for w in words]


def act_K(words: Iterable[str], qubits: Iterable[int], k: int) -> list[str]:
    qs = set(qubits)
    ident = {c: c for c in LETTERS}
    maps = [K_MAP if j in qs else ident for j in range(k)]
    return apply_letter_maps(words, maps)


def act_global(words: Iterable[str], which: str, k: int) -> list[str]:
    m = {"A": A_MAP, "B": B_MAP}[which]
    return apply_letter_maps(words, [m] * k)


def act_perm(words: Iterable[str], perm: Sequence[int]) -> list[str]:
    """New word position j takes old position perm[j]."""
    return ["".join(w[p] for p in perm) for w in words]


def random_group_element(k: int, rng: random.Random) -> tuple[list[int], list[int], str]:
    perm = list(range(k))
    rng.shuffle(perm)
    flips = [j for j in range(k) if rng.random() < 0.5]
    glob = rng.choice(["", "A", "B", "AB"])
    return perm, flips, glob


def act(words: Iterable[str], k: int, perm: Sequence[int], flips: Iterable[int], glob: str) -> list[str]:
    out = list(words)
    out = act_perm(out, perm)
    out = act_K(out, flips, k)
    for g in glob:
        out = act_global(out, g, k)
    return out


def canonical_key(words: Iterable[str]) -> tuple[str, ...]:
    return tuple(sorted(set(words)))


def orbit_sample(words: Sequence[str], k: int, n: int, rng: random.Random, include_small: bool = True) -> list[list[str]]:
    """A sample of the symmetry orbit of a support (always includes the small
    structured elements: single K flips, globals, transpositions)."""
    seen: dict[tuple[str, ...], list[str]] = {}

    def add(ws: list[str]) -> None:
        key = canonical_key(ws)
        if key not in seen:
            seen[key] = sorted(set(ws))

    add(list(words))
    ident = list(range(k))
    if include_small:
        for g in ("A", "B", "AB"):
            add(act(words, k, ident, [], g))
        for j in range(k):
            for g in ("", "A", "B", "AB"):
                add(act(words, k, ident, [j], g))
        add(act(words, k, ident, list(range(k)), ""))
        for j1 in range(k):
            for j2 in range(j1 + 1, k):
                p = list(ident)
                p[j1], p[j2] = p[j2], p[j1]
                add(act(words, k, p, [], ""))
                add(act(words, k, ident, [j1, j2], ""))
    tries = 0
    while len(seen) < n and tries < 20 * n:
        perm, flips, glob = random_group_element(k, rng)
        add(act(words, k, perm, flips, glob))
        tries += 1
    return list(seen.values())


def sym_invariant(words: Sequence[str]) -> tuple[Any, ...]:
    """Cheap invariant of the symmetry orbit (used to spot duplicates).

    Per column, count letters in the K-orbit classes {0,1}, {+,i}, {-,j};
    sort the two counts inside each class; globals A and B permute the classes
    {+,i} <-> {-,j} (B) and fix them (A), so sort those two classes too.
    """
    k = len(words[0])
    cols = []
    for j in range(k):
        cnt = [0] * 6
        for w in words:
            cnt[LIDX[w[j]]] += 1
        c01 = tuple(sorted((cnt[0], cnt[1])))
        cpi = tuple(sorted((cnt[2], cnt[4])))
        cmj = tuple(sorted((cnt[3], cnt[5])))
        cols.append((c01, tuple(sorted((cpi, cmj)))))
    return (len(words), tuple(sorted(cols)))


# ----------------------------------------------------------------------------
# ray relations
# ----------------------------------------------------------------------------


def ray_combination(d1: str, d2: str, v: np.ndarray) -> tuple[complex, complex]:
    """alpha, beta with v = alpha d1 + beta d2 (d1 != d2)."""
    M = np.stack([RAY[d1], RAY[d2]], axis=1)
    sol = np.linalg.solve(M, v)
    return complex(sol[0]), complex(sol[1])


def three_term_relations() -> list[tuple[str, str, str, complex, complex]]:
    """All (d1, d2, d3, alpha, beta) with d3 = alpha d1 + beta d2, three distinct rays."""
    out = []
    for d1 in LETTERS:
        for d2 in LETTERS:
            if d1 == d2:
                continue
            for d3 in LETTERS:
                if d3 in (d1, d2):
                    continue
                al, be = ray_combination(d1, d2, RAY[d3])
                out.append((d1, d2, d3, al, be))
    return out


def u_in_rays(d1: str, d2: str) -> tuple[complex, complex]:
    """p, q with u = p d1 + q d2."""
    return ray_combination(d1, d2, U)


def ray_of_vector(v: np.ndarray, tol: float = 1e-9) -> str | None:
    """Letter of the ray proportional to v (None if v is zero or not a ray)."""
    nv = np.linalg.norm(v)
    if nv < tol:
        return "zero"
    for c in LETTERS:
        r = RAY[c]
        # v parallel r iff v0 r1 - v1 r0 = 0
        if abs(v[0] * r[1] - v[1] * r[0]) < tol * nv:
            return c
    return None


# ----------------------------------------------------------------------------
# JSON
# ----------------------------------------------------------------------------


def decomposition_record(k: int, words: Sequence[str], extra: dict[str, Any] | None = None) -> dict[str, Any]:
    words = sorted(set(words))
    tgt = u_power(k)
    E, O = galois_targets(k)
    c, res = fit(words, tgt)
    cE, resE = fit(words, E)
    cO, resO = fit(words, O)
    rec: dict[str, Any] = {
        "k": k,
        "n_words": len(words),
        "words": list(words),
        "coefs": [[float(z.real), float(z.imag)] for z in c],
        "coefs_E": [[float(z.real), float(z.imag)] for z in cE],
        "coefs_O": [[float(z.real), float(z.imag)] for z in cO],
        "residual": res,
        "residual_E": resE,
        "residual_O": resO,
        "max_abs_coef": float(np.max(np.abs(c))) if len(c) else 0.0,
        "letters": "0=|0> 1=|1> +=|+> -=|-> i=|+i> j=|-i>; coefficients are [re, im]",
        "target": "u^{(x)k}, u = |0> + exp(i pi/4)|1> unnormalized; u^{(x)k} = E_k + w O_k",
    }
    if extra:
        rec.update(extra)
    return rec


def save_json(path: str, rec: dict[str, Any]) -> None:
    with open(path, "w") as f:
        json.dump(rec, f, indent=1)


def load_json(path: str) -> dict[str, Any]:
    with open(path) as f:
        return json.load(f)


def multiplicity_profile(words: Sequence[str]) -> list[list[int]]:
    k = len(words[0])
    return [[sum(1 for w in words if w[j] == l) for l in LETTERS] for j in range(k)]


def vandermonde(k: int) -> list[str]:
    """The pure-power solution: k+1 distinct rays to the k-th tensor power (k <= 5)."""
    assert 1 <= k <= 5
    return [c * k for c in LETTERS[: k + 1]]

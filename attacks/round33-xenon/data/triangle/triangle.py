"""Core definitions for the 15-letter triangle word dictionary.

V_3 = span(|00>, |10>, |11>) with coordinates (x, y, z).  The letters are the
15 two-qubit stabilizer states inside V_3: the 3 vertices e1, e2, e3 and the
12 edge states e_a + eta e_b (a < b, eta in {1, -1, i, -i}).

A word of length k is the tensor product of k letters, a vector in
V_3^{(x)k} = C^{3^k}.  The word rank R_k(v) is the minimum number of words
whose span contains v^{(x)k}.  It is computed exactly by a mixed-integer
program (big-M formulation, HiGHS via scipy.optimize.milp).

Targets are stored in Galois-split form v = P0 + sqrt(2) * P1 where P0, P1 have
Gaussian-rational entries.  Because every word has Gaussian-integer entries, the
span of a set of words is defined over Q(i), hence stable under
sqrt(2) -> -sqrt(2); so the span contains v^{(x)k} = A_k + sqrt(2) B_k iff it
contains both A_k and B_k.  The MIP therefore asks for one binary support that
spans both parts (a single part when P1 = 0).
"""

from __future__ import annotations


import json
import time
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import scipy.sparse as sp
from scipy.optimize import Bounds, LinearConstraint, milp

SQRT2 = float(np.sqrt(2.0))
W8 = (1.0 + 1.0j) / SQRT2  # exp(i pi / 4)

ETA_SYMBOLS: dict[str, complex] = {"+1": 1.0, "-1": -1.0, "+i": 1.0j, "-i": -1.0j}


def build_letters() -> tuple[list[str], np.ndarray]:
    """Return (names, L) with L a 3 x 15 complex matrix, column j = letter j.

    Names: "1", "2", "3" for the vertices e1, e2, e3 and "ab<eta>" for
    e_a + eta e_b, e.g. "13+i" is e1 + i e3.
    """
    names: list[str] = []
    cols: list[np.ndarray] = []
    for a in range(3):
        v = np.zeros(3, dtype=complex)
        v[a] = 1.0
        names.append(str(a + 1))
        cols.append(v)
    for a, b in ((0, 1), (0, 2), (1, 2)):
        for sym, eta in ETA_SYMBOLS.items():
            v = np.zeros(3, dtype=complex)
            v[a] = 1.0
            v[b] = eta
            names.append(f"{a + 1}{b + 1}{sym}")
            cols.append(v)
    return names, np.stack(cols, axis=1)


LETTER_NAMES, LETTERS = build_letters()
LETTER_INDEX = {n: j for j, n in enumerate(LETTER_NAMES)}


def edge_letter_names(a: int, b: int) -> list[str]:
    """The six letters of the six-ray line through vertices a and b (1-based)."""
    return [str(a), str(b)] + [f"{a}{b}{sym}" for sym in ETA_SYMBOLS]


@dataclass
class Target:
    """A target v = parts[0] + sqrt(2) * parts[1] in V_3 (parts[1] may be absent)."""

    name: str
    description: str
    parts: list[np.ndarray]
    letter_names: list[str] = field(default_factory=lambda: list(LETTER_NAMES))

    @property
    def vector(self) -> np.ndarray:
        v = self.parts[0].astype(complex)
        if len(self.parts) > 1:
            v = v + SQRT2 * self.parts[1]
        return v

    def tensor_power_parts(self, k: int) -> list[np.ndarray]:
        """Galois-split parts (A_k, B_k) of v^{(x)k}, computed exactly.

        (A + sB)(x)(A' + sB') = (A(x)A' + 2 B(x)B') + s (A(x)B' + B(x)A')
        with s = sqrt(2), s^2 = 2.
        """
        if len(self.parts) == 1:
            out = self.parts[0].astype(complex)
            for _ in range(k - 1):
                out = np.kron(self.parts[0], out)
            return [out]
        a, b = (p.astype(complex) for p in self.parts)
        ak, bk = a.copy(), b.copy()
        for _ in range(k - 1):
            ak, bk = np.kron(a, ak) + 2.0 * np.kron(b, bk), np.kron(a, bk) + np.kron(b, ak)
        return [ak, bk]

    def to_json(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "parts": [[[float(z.real), float(z.imag)] for z in p] for p in self.parts],
            "letter_names": list(self.letter_names),
        }

    @staticmethod
    def from_json(d: dict[str, Any]) -> "Target":
        parts = [np.array([complex(re, im) for re, im in p], dtype=complex) for p in d["parts"]]
        return Target(d["name"], d["description"], parts, list(d["letter_names"]))


def _vec(x: complex, y: complex, z: complex) -> np.ndarray:
    return np.array([x, y, z], dtype=complex)


def make_targets() -> dict[str, Target]:
    """The measured targets.  Coordinates (x, y, z) = coefficients of |00>, |10>, |11>."""
    half = 0.5 + 0.5j  # w = (1+i)/sqrt2 = sqrt2 * (1+i)/2
    t: dict[str, Target] = {}
    t["T1"] = Target("T1", "edge target |00> + w|11>, w = exp(i pi/4), 15 letters",
                     [_vec(1, 0, 0), _vec(0, 0, half)])
    t["T1line"] = Target("T1line", "edge target |00> + w|11>, only the 6 letters of edge {1,3}",
                         [_vec(1, 0, 0), _vec(0, 0, half)], edge_letter_names(1, 3))
    t["T1p"] = Target("T1p", "edge target |00> + w|10> on edge {1,2}, 15 letters",
                      [_vec(1, 0, 0), _vec(0, half, 0)])
    t["T1pline"] = Target("T1pline", "edge target |00> + w|10>, only the 6 letters of edge {1,2}",
                          [_vec(1, 0, 0), _vec(0, half, 0)], edge_letter_names(1, 2))
    t["T2"] = Target("T2", "Gaussian full-triangle target |00> + i|10> + (1+i)|11>",
                     [_vec(1, 1j, 1 + 1j)])
    t["T3"] = Target("T3", "irrational full-triangle target |00> + i|10> + sqrt2 i|11>",
                     [_vec(1, 1j, 0), _vec(0, 0, 1j)])
    return t


TARGETS = make_targets()


def letter_matrix(letter_names: list[str]) -> np.ndarray:
    return LETTERS[:, [LETTER_INDEX[n] for n in letter_names]]


def word_matrix(letter_names: list[str], k: int) -> sp.csc_matrix:
    """Sparse 3^k x n^k matrix whose column j is the word with digits of j in base n
    (first letter = most significant digit)."""
    L = sp.csc_matrix(letter_matrix(letter_names))
    W = L
    for _ in range(k - 1):
        W = sp.kron(L, W, format="csc")
    return sp.csc_matrix(W)


def word_index_to_names(idx: int, letter_names: list[str], k: int) -> list[str]:
    n = len(letter_names)
    digits = []
    for _ in range(k):
        digits.append(letter_names[idx % n])
        idx //= n
    return digits[::-1]


def word_names_to_index(names: list[str], letter_names: list[str]) -> int:
    n = len(letter_names)
    pos = {nm: j for j, nm in enumerate(letter_names)}
    idx = 0
    for nm in names:
        idx = idx * n + pos[nm]
    return idx


def word_vector(names: list[str]) -> np.ndarray:
    v = LETTERS[:, LETTER_INDEX[names[0]]]
    for nm in names[1:]:
        v = np.kron(v, LETTERS[:, LETTER_INDEX[nm]])
    return v


def build_mip(
    W: sp.csc_matrix, parts: list[np.ndarray], big_m: float, lower_bound: int = 0
) -> tuple[np.ndarray, list[LinearConstraint], Bounds, np.ndarray]:
    """Big-M MIP: minimise sum s_w subject to W c_p = parts[p] for each part p and
    |Re c_p,w|, |Im c_p,w| <= M s_w.  Variables: [s, a_0, b_0, (a_1, b_1)]."""
    D, n = W.shape
    P = len(parts)
    # W.real / W.imag share index arrays with W, and eliminate_zeros() mutates
    # them in place, so build fully independent copies before pruning.
    Wr = sp.csc_matrix((W.data.real.copy(), W.indices.copy(), W.indptr.copy()), shape=W.shape)
    Wi = sp.csc_matrix((W.data.imag.copy(), W.indices.copy(), W.indptr.copy()), shape=W.shape)
    Wr.eliminate_zeros()
    Wi.eliminate_zeros()
    Z = sp.csc_matrix((D, n))
    blocks: list[list[Any]] = []
    rhs: list[np.ndarray] = []
    for p in range(P):
        row_re: list[Any] = [Z] + [None] * (2 * P)
        row_im: list[Any] = [Z] + [None] * (2 * P)
        row_re[1 + 2 * p] = Wr
        row_re[2 + 2 * p] = -Wi
        row_im[1 + 2 * p] = Wi
        row_im[2 + 2 * p] = Wr
        blocks.append(row_re)
        blocks.append(row_im)
        rhs.append(parts[p].real)
        rhs.append(parts[p].imag)
    A_eq = sp.bmat(blocks, format="csc")
    b_eq = np.concatenate(rhs)

    I = sp.identity(n, format="csc")
    MI = -big_m * I
    ineq_blocks: list[list[Any]] = []
    for q in range(2 * P):
        row_pos: list[Any] = [MI] + [None] * (2 * P)
        row_neg: list[Any] = [MI] + [None] * (2 * P)
        row_pos[1 + q] = I
        row_neg[1 + q] = -I
        ineq_blocks.append(row_pos)
        ineq_blocks.append(row_neg)
    A_ineq = sp.bmat(ineq_blocks, format="csc")

    nvar = n * (1 + 2 * P)
    cost = np.zeros(nvar)
    cost[:n] = 1.0
    integrality = np.zeros(nvar)
    integrality[:n] = 1.0
    lo = np.full(nvar, -big_m)
    hi = np.full(nvar, big_m)
    lo[:n] = 0.0
    hi[:n] = 1.0
    cons = [
        LinearConstraint(A_eq, b_eq, b_eq),
        LinearConstraint(A_ineq, -np.inf, np.zeros(A_ineq.shape[0])),
    ]
    if lower_bound > 0:
        row = sp.csc_matrix((np.ones(n), (np.zeros(n, dtype=int), np.arange(n))), shape=(1, nvar))
        cons.append(LinearConstraint(row, float(lower_bound), np.inf))
    return cost, cons, Bounds(lo, hi), integrality


def exact_coefficients(
    Wsel: np.ndarray, parts: list[np.ndarray]
) -> tuple[list[np.ndarray], float]:
    """Least-squares coefficients of each part on the selected words; returns
    (coefficient vectors, max residual norm)."""
    coefs: list[np.ndarray] = []
    worst = 0.0
    for p in parts:
        c, *_ = np.linalg.lstsq(Wsel, p, rcond=None)
        worst = max(worst, float(np.linalg.norm(Wsel @ c - p)))
        coefs.append(c)
    return coefs, worst


def solve_word_rank(
    target: Target,
    k: int,
    big_m: float = 8.0,
    time_limit: float | None = None,
    lower_bound: int = 0,
    disp: bool = False,
) -> dict[str, Any]:
    """Compute R_k(target) by MIP.  Returns a JSON-serialisable record including
    the decomposition (word strings and complex coefficients)."""
    t0 = time.time()
    W = word_matrix(target.letter_names, k)
    parts = target.tensor_power_parts(k)
    cost, cons, bounds, integrality = build_mip(W, parts, big_m, lower_bound)
    t_build = time.time() - t0
    options: dict[str, Any] = {"disp": disp, "mip_rel_gap": 1e-6, "presolve": True}
    if time_limit is not None:
        options["time_limit"] = float(time_limit)
    t1 = time.time()
    res = milp(cost, constraints=cons, bounds=bounds, integrality=integrality, options=options)
    t_solve = time.time() - t1
    n = W.shape[1]
    rec: dict[str, Any] = {
        "target": target.to_json(),
        "k": k,
        "n_words": int(n),
        "dim": int(W.shape[0]),
        "big_m": big_m,
        "milp_status": int(res.status),
        "milp_message": str(res.message),
        "mip_gap": None if res.mip_gap is None else float(res.mip_gap),
        "mip_dual_bound": None if res.mip_dual_bound is None else float(res.mip_dual_bound),
        "build_seconds": t_build,
        "solve_seconds": t_solve,
        "wall_seconds": time.time() - t0,
        "proven_optimal": bool(res.status == 0),
    }
    if res.x is None:
        rec["rank"] = None
        return rec
    sel = np.flatnonzero(res.x[:n] > 0.5)
    Wsel = W[:, sel].toarray()
    coefs, resid = exact_coefficients(Wsel, parts)
    rec["rank"] = int(len(sel))
    rec["objective"] = float(res.fun)
    rec["lstsq_residual"] = resid
    rec["max_abs_coef"] = float(max(max(np.abs(c.real).max(), np.abs(c.imag).max()) for c in coefs))
    words = [word_index_to_names(int(j), target.letter_names, k) for j in sel]
    combined = coefs[0].copy()
    if len(coefs) > 1:
        combined = combined + SQRT2 * coefs[1]
    rec["words"] = [",".join(wn) for wn in words]
    rec["part_coefs"] = [[[float(z.real), float(z.imag)] for z in c] for c in coefs]
    rec["coefs"] = [[float(z.real), float(z.imag)] for z in combined]
    # Which words leave the edge {1,3} (or {1,2}) support: letters touching a vertex
    # outside the target's support.
    supp = set(np.flatnonzero(np.abs(target.vector) > 0).tolist())
    cross = []
    for wn in words:
        off = [nm for nm in wn if not set(np.flatnonzero(np.abs(LETTERS[:, LETTER_INDEX[nm]]) > 0).tolist()) <= supp]
        if off:
            cross.append(",".join(wn))
    rec["words_outside_target_support"] = cross
    return rec


def verify_record(rec: dict[str, Any], tol: float = 1e-10) -> tuple[bool, float]:
    """Recompute the decomposition from the stored word strings and coefficients."""
    target = Target.from_json(rec["target"])
    k = int(rec["k"])
    words = [w.split(",") for w in rec["words"]]
    cols = np.stack([word_vector(w) for w in words], axis=1)
    coefs = np.array([complex(re, im) for re, im in rec["coefs"]])
    v = target.vector
    vk = v.copy()
    for _ in range(k - 1):
        vk = np.kron(v, vk)
    err = float(np.linalg.norm(cols @ coefs - vk))
    parts = target.tensor_power_parts(k)
    for p, pc in zip(parts, rec["part_coefs"]):
        c = np.array([complex(re, im) for re, im in pc])
        err = max(err, float(np.linalg.norm(cols @ c - p)))
    return err < tol, err


def save_record(rec: dict[str, Any], path: str) -> None:
    with open(path, "w") as f:
        json.dump(rec, f, indent=1)


def load_record(path: str) -> dict[str, Any]:
    with open(path) as f:
        return json.load(f)


__all__ = [
    "LETTER_NAMES", "LETTERS", "LETTER_INDEX", "TARGETS", "Target", "SQRT2", "W8",
    "edge_letter_names", "word_matrix", "solve_word_rank", "verify_record", "save_record",
    "load_record", "word_vector", "word_index_to_names", "word_names_to_index",
]

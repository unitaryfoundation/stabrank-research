"""Product-stabilizer word rank of |H>^{(x)k}.

Definitions (unnormalized vectors in C^2 with basis a = |0>, b = |1>):

  six stabilizer rays  d_0 = a, d_1 = b, d_+ = a+b, d_- = a-b,
                       d_i = a+ib, d_j = a-ib   (letters '0','1','+','-','i','j')
  target               u = a + w b,  w = exp(i pi/4)
  word                 d_{s_1} (x) ... (x) d_{s_k}, a string over the six letters
  W_k                  minimum number of words whose C-span contains u^{(x)k}

Galois split: u^{(x)k} = E_k + w O_k with E_k, O_k Gaussian-integer vectors
(E_k = sum over even-weight x of i^{|x|/2} |x>, O_k = sum over odd-weight x of
i^{(|x|-1)/2} |x>).  Words have entries in {0, +-1, +-i}, and {1, w} is a basis
of Q(w) over Q(i), so a set of words spans u^{(x)k} over C iff it spans both
E_k and O_k over Q(i).  The MILP below uses this two-target formulation.

Everything here is plain numpy / scipy.sparse plus HiGHS (highspy if present,
else scipy.optimize.milp).
"""

from __future__ import annotations

import itertools
import json
import math
import time
from dataclasses import dataclass, field
from typing import Any, Iterable, Sequence

import numpy as np
import scipy.sparse as sp

LETTERS = "01+-ij"
RAY = {
    "0": np.array([1, 0], dtype=complex),
    "1": np.array([0, 1], dtype=complex),
    "+": np.array([1, 1], dtype=complex),
    "-": np.array([1, -1], dtype=complex),
    "i": np.array([1, 1j], dtype=complex),
    "j": np.array([1, -1j], dtype=complex),
}
# slope m of the ray a + m b; None means b itself (slope infinity)
SLOPE = {"0": 0, "1": None, "+": 1, "-": -1, "i": 1j, "j": -1j}
W8 = np.exp(1j * np.pi / 4)
U = np.array([1, W8], dtype=complex)


# ----------------------------------------------------------------------------
# words and targets
# ----------------------------------------------------------------------------


def all_words(k: int) -> list[str]:
    return ["".join(t) for t in itertools.product(LETTERS, repeat=k)]


def word_vector(word: str) -> np.ndarray:
    v = np.array([1.0 + 0j])
    for ch in word:
        v = np.kron(v, RAY[ch])
    return v


def word_matrix(k: int, words: Sequence[str] | None = None) -> sp.csc_matrix:
    """Complex sparse 2^k x N matrix whose columns are the word vectors.

    Built column-block-wise by Kronecker products so that the 6^k columns are
    in the order of all_words(k) (first letter is the most significant one).
    """
    if words is None:
        single = sp.csc_matrix(np.stack([RAY[c] for c in LETTERS], axis=1))
        mat = sp.csc_matrix(np.ones((1, 1), dtype=complex))
        for _ in range(k):
            mat = sp.kron(mat, single, format="csc")
        return mat
    cols = [sp.csc_matrix(word_vector(w).reshape(-1, 1)) for w in words]
    return sp.hstack(cols, format="csc")


def u_power(k: int) -> np.ndarray:
    v = np.array([1.0 + 0j])
    for _ in range(k):
        v = np.kron(v, U)
    return v


def galois_targets(k: int) -> tuple[np.ndarray, np.ndarray]:
    """E_k, O_k with u^{(x)k} = E_k + w O_k, both with entries in {0,+-1,+-i}."""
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


# ----------------------------------------------------------------------------
# combinatorial lower bound  W_k >= W_{k-1} + ceil(W_k / 6)
# ----------------------------------------------------------------------------


def restriction_lower_bounds(kmax: int, base: dict[int, int] | None = None) -> list[int]:
    """L_k with L_1 = 2 and L_k = min{ W : W - ceil(W/6) >= L_{k-1} }.

    Proof sketch: if u^{(x)k} = sum_{s in S} c_s word_s, pick the letter p that
    occurs most often in position 1 (at least ceil(|S|/6) times) and apply the
    functional f on qubit 1 with f(d_p) = 0, f(u) = 1.  The surviving words
    (those whose first letter is not p) span u^{(x)(k-1)}, so
    |S| - ceil(|S|/6) >= W_{k-1}.  `base` may pin known exact values.
    """
    L = [0, 2]
    for k in range(2, kmax + 1):
        prev = L[k - 1]
        if base and (k - 1) in base:
            prev = max(prev, base[k - 1])
        W = prev
        while W - math.ceil(W / 6) < prev:
            W += 1
        L.append(W)
    return L


# ----------------------------------------------------------------------------
# min-support MILP: find the fewest columns of a sparse complex matrix A whose
# span contains all given targets (shared support, separate coefficients)
# ----------------------------------------------------------------------------


@dataclass
class MinSupportResult:
    status: str
    objective: float | None
    lower_bound: float | None
    support: list[int]
    coefs: list[np.ndarray]  # one complex vector (len = |support|) per target
    wall: float
    max_abs_coef: float
    info: dict[str, Any] = field(default_factory=dict)


def _real_split(A: sp.csc_matrix) -> tuple[sp.csc_matrix, sp.csc_matrix]:
    Ar = sp.csc_matrix(A.real)
    Ai = sp.csc_matrix(A.imag)
    Ar.eliminate_zeros()
    Ai.eliminate_zeros()
    return Ar, Ai


def build_min_support_milp(
    A: sp.csc_matrix,
    targets: Sequence[np.ndarray],
    M: float = 8.0,
    cuts: Sequence[tuple[np.ndarray, float]] = (),
    fixed_zero: Iterable[int] = (),
    upper_bound: float | None = None,
) -> dict[str, Any]:
    """Return a dict with the sparse MILP data (HiGHS row-form).

    Variables: z (N binaries), then for each target t: cr_t (N), ci_t (N).
    Constraints:
      Ar cr - Ai ci = Re(target),  Ai cr + Ar ci = Im(target)   (per target)
      +-cr - M z <= 0,  +-ci - M z <= 0                        (per target)
      cuts: coeff . z >= rhs
      optional: sum z <= upper_bound
    """
    m, N = A.shape
    T = len(targets)
    nvar = N * (1 + 2 * T)
    Ar, Ai = _real_split(A)
    I = sp.identity(N, format="csc")
    minusM = -M * I

    blocks_rows: list[list[Any]] = []
    lo: list[np.ndarray] = []
    hi: list[np.ndarray] = []
    for t, tgt in enumerate(targets):
        # equalities
        row_re: list[Any] = [None] * (1 + 2 * T)
        row_im: list[Any] = [None] * (1 + 2 * T)
        row_re[1 + 2 * t] = Ar
        row_re[2 + 2 * t] = -Ai
        row_im[1 + 2 * t] = Ai
        row_im[2 + 2 * t] = Ar
        blocks_rows.append(row_re)
        blocks_rows.append(row_im)
        lo.append(np.asarray(tgt.real, dtype=float))
        hi.append(np.asarray(tgt.real, dtype=float))
        lo.append(np.asarray(tgt.imag, dtype=float))
        hi.append(np.asarray(tgt.imag, dtype=float))
        # big-M links
        for sgn in (1.0, -1.0):
            for part in (1, 2):
                row: list[Any] = [None] * (1 + 2 * T)
                row[0] = minusM
                row[part + 2 * t] = sgn * I
                blocks_rows.append(row)
                lo.append(np.full(N, -np.inf))
                hi.append(np.zeros(N))
    cut_rows = []
    for coeff, rhs in cuts:
        row = [None] * (1 + 2 * T)
        row[0] = sp.csr_matrix(np.asarray(coeff, dtype=float).reshape(1, -1))
        cut_rows.append(row)
        lo.append(np.array([rhs]))
        hi.append(np.array([np.inf]))
    if upper_bound is not None:
        row = [None] * (1 + 2 * T)
        row[0] = sp.csr_matrix(np.ones((1, N)))
        cut_rows.append(row)
        lo.append(np.array([-np.inf]))
        hi.append(np.array([upper_bound]))
    Amat = sp.bmat(blocks_rows + cut_rows, format="csr")
    row_lo = np.concatenate(lo)
    row_hi = np.concatenate(hi)
    col_lo = np.concatenate([np.zeros(N), np.full(2 * T * N, -M)])
    col_hi = np.concatenate([np.ones(N), np.full(2 * T * N, M)])
    fz = list(fixed_zero)
    if fz:
        col_hi[np.asarray(fz, dtype=int)] = 0.0
    cost = np.concatenate([np.ones(N), np.zeros(2 * T * N)])
    integrality = np.concatenate([np.ones(N, dtype=int), np.zeros(2 * T * N, dtype=int)])
    return dict(
        N=N,
        T=T,
        nvar=nvar,
        A=Amat,
        row_lo=row_lo,
        row_hi=row_hi,
        col_lo=col_lo,
        col_hi=col_hi,
        cost=cost,
        integrality=integrality,
    )


def set_highs_solution(h: Any, sol: np.ndarray) -> None:
    """Hand a primal starting point to HiGHS (API differs between versions)."""
    import highspy

    hs = highspy.HighsSolution()
    hs.col_value = [float(v) for v in sol]
    hs.value_valid = True
    try:
        h.setSolution(hs)
    except TypeError:
        h.setSolution([float(v) for v in sol])


def solve_min_support(
    A: sp.csc_matrix,
    targets: Sequence[np.ndarray],
    M: float = 8.0,
    cuts: Sequence[tuple[np.ndarray, float]] = (),
    time_limit: float | None = None,
    warm_support: Sequence[int] | None = None,
    upper_bound: float | None = None,
    fixed_zero: Iterable[int] = (),
    threads: int = 0,
    verbose: bool = False,
    mip_rel_gap: float = 0.0,
    objective_bound: float | None = None,
    extra_options: dict[str, Any] | None = None,
) -> MinSupportResult:
    """Solve the min-support MILP with HiGHS (highspy).

    `warm_support` is a list of column indices known to work; the coefficients
    are recomputed by least squares and handed to HiGHS as a starting point.
    """
    import highspy

    t0 = time.time()
    data = build_min_support_milp(A, targets, M=M, cuts=cuts, fixed_zero=fixed_zero, upper_bound=upper_bound)
    N, T = data["N"], data["T"]
    h = highspy.Highs()
    h.setOptionValue("output_flag", bool(verbose))
    h.setOptionValue("log_to_console", bool(verbose))
    if threads:
        h.setOptionValue("threads", int(threads))
    if time_limit is not None:
        h.setOptionValue("time_limit", float(time_limit))
    h.setOptionValue("mip_rel_gap", float(mip_rel_gap))
    h.setOptionValue("mip_abs_gap", 0.0)
    h.setOptionValue("mip_feasibility_tolerance", 1e-9)
    h.setOptionValue("primal_feasibility_tolerance", 1e-9)
    if objective_bound is not None:
        h.setOptionValue("objective_bound", float(objective_bound))
    for key, val in (extra_options or {}).items():
        h.setOptionValue(key, val)

    lp = highspy.HighsLp()
    lp.num_col_ = data["nvar"]
    lp.num_row_ = data["A"].shape[0]
    lp.col_cost_ = data["cost"]
    lp.col_lower_ = data["col_lo"]
    lp.col_upper_ = data["col_hi"]
    lp.row_lower_ = data["row_lo"]
    lp.row_upper_ = data["row_hi"]
    Acsc = sp.csc_matrix(data["A"])
    lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_ = Acsc.indptr.astype(np.int32)
    lp.a_matrix_.index_ = Acsc.indices.astype(np.int32)
    lp.a_matrix_.value_ = Acsc.data.astype(float)
    lp.integrality_ = [
        highspy.HighsVarType.kInteger if v else highspy.HighsVarType.kContinuous for v in data["integrality"]
    ]
    h.passModel(lp)

    if warm_support is not None:
        sol = np.zeros(data["nvar"])
        supp = np.asarray(sorted(set(int(s) for s in warm_support)), dtype=int)
        sol[supp] = 1.0
        sub = A[:, supp].toarray()
        ok = True
        for t, tgt in enumerate(targets):
            c, *_ = np.linalg.lstsq(sub, tgt, rcond=None)
            if np.linalg.norm(sub @ c - tgt) > 1e-8 or np.max(np.abs(c)) > M:
                ok = False
            sol[N * (1 + 2 * t) + supp] = c.real
            sol[N * (2 + 2 * t) + supp] = c.imag
        if ok:
            set_highs_solution(h, sol)
    h.run()
    status = h.modelStatusToString(h.getModelStatus())
    info = h.getInfo()
    wall = time.time() - t0
    sol = h.getSolution()
    x = np.asarray(sol.col_value)
    have_sol = info.primal_solution_status == 2 if hasattr(info, "primal_solution_status") else len(x) > 0
    support: list[int] = []
    coefs: list[np.ndarray] = []
    maxc = 0.0
    obj = None
    if have_sol and len(x) == data["nvar"]:
        z = x[:N]
        support = [int(i) for i in np.where(z > 0.5)[0]]
        if support:
            sub = A[:, support].toarray()
            for t, tgt in enumerate(targets):
                c, *_ = np.linalg.lstsq(sub, tgt, rcond=None)
                coefs.append(c)
                maxc = max(maxc, float(np.max(np.abs(c))) if len(c) else 0.0)
            obj = float(len(support))
    lb = None
    try:
        lb = float(info.mip_dual_bound)
    except Exception:  # pragma: no cover
        pass
    return MinSupportResult(
        status=status,
        objective=obj,
        lower_bound=lb,
        support=support,
        coefs=coefs,
        wall=wall,
        max_abs_coef=maxc,
        info={"mip_gap": getattr(info, "mip_gap", None), "nodes": getattr(info, "mip_node_count", None)},
    )


# ----------------------------------------------------------------------------
# cuts for the W_k problem
# ----------------------------------------------------------------------------


def letter_masks(k: int) -> np.ndarray:
    """mask[j, l, n] = 1 if word n has letter l at position j (shape k x 6 x 6^k)."""
    N = 6**k
    idx = np.arange(N)
    masks = np.zeros((k, 6, N), dtype=np.int8)
    for j in range(k):
        digit = (idx // 6 ** (k - 1 - j)) % 6
        for l in range(6):
            masks[j, l] = digit == l
    return masks


def restriction_cuts(k: int, lower: Sequence[int], pairs: bool = True) -> list[tuple[np.ndarray, float]]:
    """Valid inequalities from the restriction argument.

    For every position j and letter p:  sum_{n: w_n[j] != p} z_n >= lower[k-1].
    For every pair of positions and letters:  ... >= lower[k-2].
    """
    masks = letter_masks(k)
    cuts: list[tuple[np.ndarray, float]] = []
    if k >= 2 and lower[k - 1] > 0:
        for j in range(k):
            for p in range(6):
                cuts.append(((1 - masks[j, p]).astype(float), float(lower[k - 1])))
    if pairs and k >= 3 and lower[k - 2] > 0:
        for j1 in range(k):
            for j2 in range(j1 + 1, k):
                for p in range(6):
                    for q in range(6):
                        keep = (1 - masks[j1, p]) * (1 - masks[j2, q])
                        cuts.append((keep.astype(float), float(lower[k - 2])))
    return cuts


# ----------------------------------------------------------------------------
# verification and JSON
# ----------------------------------------------------------------------------


def check_identity(words: Sequence[str], coefs: Sequence[complex], target: np.ndarray) -> float:
    acc = np.zeros_like(target)
    for w, c in zip(words, coefs):
        acc = acc + c * word_vector(w)
    return float(np.max(np.abs(acc - target)))


def exact_coefs(words: Sequence[str], target: np.ndarray) -> tuple[np.ndarray, float]:
    sub = np.stack([word_vector(w) for w in words], axis=1)
    c, *_ = np.linalg.lstsq(sub, target, rcond=None)
    return c, float(np.max(np.abs(sub @ c - target)))


def decomposition_json(k: int, words: Sequence[str], extra: dict[str, Any] | None = None) -> dict[str, Any]:
    """Build a JSON-able record with coefficients for u^{(x)k} and for E_k, O_k."""
    tgt = u_power(k)
    E, O = galois_targets(k)
    c, res = exact_coefs(words, tgt)
    cE, resE = exact_coefs(words, E)
    cO, resO = exact_coefs(words, O)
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
        "letters": "0=|0> 1=|1> +=|+> -=|-> i=|+i> j=|-i>; coefficients are [re, im]",
        "target": "u^{(x)k} with u = |0> + exp(i pi/4) |1> (unnormalized); u^{(x)k} = E_k + w O_k",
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


def words_from_support(k: int, support: Sequence[int]) -> list[str]:
    out = []
    for n in support:
        s = ""
        m = int(n)
        for _ in range(k):
            s = LETTERS[m % 6] + s
            m //= 6
        out.append(s)
    return out


def support_from_words(words: Sequence[str]) -> list[int]:
    out = []
    for w in words:
        n = 0
        for ch in w:
            n = 6 * n + LETTERS.index(ch)
        out.append(n)
    return out

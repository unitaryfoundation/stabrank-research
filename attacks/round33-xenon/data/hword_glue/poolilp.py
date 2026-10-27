"""Min-support MILP restricted to a pool of words.

Variables per pool word n: binary z_n, and for each target t (E_k, O_k)
real/imag coefficient parts bounded by +-M z_n.  Equalities: the weighted
sum of word vectors equals the target (real and imaginary rows).  Optional
restriction cuts: for every position j and letter p,
sum_{n: w_n[j] != p} z_n >= L_{k-1} (valid because killing letter p at
position j leaves a decomposition of u^{(x)(k-1)}).

Backends: highspy (warm start supported) if importable, else scipy milp.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass, field
from typing import Any, Sequence

import numpy as np
import scipy.sparse as sp

import core

# lemma chain L_k (exact k <= 5, lemma afterwards with W_6 >= 10)
LOWER = {1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 10, 7: 12, 8: 15, 9: 18, 10: 22, 11: 27, 12: 33}


def lower_bound(k: int) -> int:
    if k in LOWER:
        return LOWER[k]
    L = LOWER[max(LOWER)]
    for kk in range(max(LOWER) + 1, k + 1):
        W = L
        while W - math.ceil(W / 6) < L:
            W += 1
        L = W
    return L


@dataclass
class ILPResult:
    status: str
    words: list[str]
    wall: float
    lower: float | None
    max_abs_coef: float
    info: dict[str, Any] = field(default_factory=dict)


def _build(pool: Sequence[str], k: int, M: float, cuts: bool, upper: int | None, min_count: int | None) -> dict[str, Any]:
    N = len(pool)
    Adense = core.words_matrix(pool)
    A = sp.csc_matrix(Adense)
    # build the real/imag blocks from the dense array: a sparse .real/.imag
    # shares index arrays with A, and eliminate_zeros() would corrupt A
    Ar = sp.csc_matrix(np.ascontiguousarray(Adense.real))
    Ai = sp.csc_matrix(np.ascontiguousarray(Adense.imag))
    E, O = core.galois_targets(k)
    targets = [E, O]
    T = 2
    nvar = N * (1 + 2 * T)
    I = sp.identity(N, format="csc")
    rows: list[list[Any]] = []
    lo: list[np.ndarray] = []
    hi: list[np.ndarray] = []
    for t, tgt in enumerate(targets):
        row_re: list[Any] = [None] * (1 + 2 * T)
        row_im: list[Any] = [None] * (1 + 2 * T)
        row_re[1 + 2 * t] = Ar
        row_re[2 + 2 * t] = -Ai
        row_im[1 + 2 * t] = Ai
        row_im[2 + 2 * t] = Ar
        rows += [row_re, row_im]
        lo += [tgt.real.astype(float), tgt.imag.astype(float)]
        hi += [tgt.real.astype(float), tgt.imag.astype(float)]
        for sgn in (1.0, -1.0):
            for part in (1, 2):
                row: list[Any] = [None] * (1 + 2 * T)
                row[0] = -M * I
                row[part + 2 * t] = sgn * I
                rows.append(row)
                lo.append(np.full(N, -np.inf))
                hi.append(np.zeros(N))
    if cuts and k >= 2:
        Lprev = lower_bound(k - 1)
        for j in range(k):
            for p in core.LETTERS:
                coeff = np.array([1.0 if w[j] != p else 0.0 for w in pool])
                row = [None] * (1 + 2 * T)
                row[0] = sp.csr_matrix(coeff.reshape(1, -1))
                rows.append(row)
                lo.append(np.array([float(Lprev)]))
                hi.append(np.array([np.inf]))
    if upper is not None or min_count is not None:
        row = [None] * (1 + 2 * T)
        row[0] = sp.csr_matrix(np.ones((1, N)))
        rows.append(row)
        lo.append(np.array([float(min_count) if min_count is not None else -np.inf]))
        hi.append(np.array([float(upper) if upper is not None else np.inf]))
    Amat = sp.csc_matrix(sp.bmat(rows, format="csr"))
    return dict(
        N=N,
        nvar=nvar,
        A=Amat,
        row_lo=np.concatenate(lo),
        row_hi=np.concatenate(hi),
        col_lo=np.concatenate([np.zeros(N), np.full(2 * T * N, -M)]),
        col_hi=np.concatenate([np.ones(N), np.full(2 * T * N, M)]),
        cost=np.concatenate([np.ones(N), np.zeros(2 * T * N)]),
        integrality=np.concatenate([np.ones(N, dtype=int), np.zeros(2 * T * N, dtype=int)]),
        targets=targets,
        Acomplex=A,
    )


def _warm(data: dict[str, Any], pool: Sequence[str], warm: Sequence[str], M: float) -> np.ndarray | None:
    idx = {w: n for n, w in enumerate(pool)}
    supp = sorted(idx[w] for w in warm if w in idx)
    if len(supp) < len(set(warm)):
        return None
    N = data["N"]
    sol = np.zeros(data["nvar"])
    sol[supp] = 1.0
    sub = data["Acomplex"][:, supp].toarray()
    for t, tgt in enumerate(data["targets"]):
        c, *_ = np.linalg.lstsq(sub, tgt, rcond=None)
        if np.linalg.norm(sub @ c - tgt) > 1e-7 or np.max(np.abs(c)) > M:
            return None
        sol[N * (1 + 2 * t) + np.asarray(supp)] = c.real
        sol[N * (2 + 2 * t) + np.asarray(supp)] = c.imag
    return sol


def solve_pool(
    pool: Sequence[str],
    k: int,
    M: float = 8.0,
    time_limit: float | None = None,
    threads: int = 4,
    warm: Sequence[str] | None = None,
    cuts: bool = True,
    upper: int | None = None,
    min_count: int | None = None,
    verbose: bool = False,
    objective_bound: float | None = None,
) -> ILPResult:
    t0 = time.time()
    pool = list(dict.fromkeys(pool))
    data = _build(pool, k, M, cuts, upper, min_count)
    N = data["N"]
    try:
        import highspy  # type: ignore
    except ImportError:
        highspy = None
    x: np.ndarray | None = None
    status = "unknown"
    lower: float | None = None
    info: dict[str, Any] = {}
    if highspy is not None:
        h = highspy.Highs()
        h.setOptionValue("output_flag", bool(verbose))
        h.setOptionValue("log_to_console", bool(verbose))
        h.setOptionValue("threads", int(threads))
        if time_limit is not None:
            h.setOptionValue("time_limit", float(time_limit))
        h.setOptionValue("mip_rel_gap", 0.0)
        h.setOptionValue("mip_abs_gap", 0.0)
        h.setOptionValue("mip_feasibility_tolerance", 1e-9)
        h.setOptionValue("primal_feasibility_tolerance", 1e-9)
        if objective_bound is not None:
            h.setOptionValue("objective_bound", float(objective_bound))
        lp = highspy.HighsLp()
        lp.num_col_ = data["nvar"]
        lp.num_row_ = data["A"].shape[0]
        lp.col_cost_ = data["cost"]
        lp.col_lower_ = data["col_lo"]
        lp.col_upper_ = data["col_hi"]
        lp.row_lower_ = data["row_lo"]
        lp.row_upper_ = data["row_hi"]
        Acsc = data["A"]
        lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
        lp.a_matrix_.start_ = Acsc.indptr.astype(np.int32)
        lp.a_matrix_.index_ = Acsc.indices.astype(np.int32)
        lp.a_matrix_.value_ = Acsc.data.astype(float)
        lp.integrality_ = [
            highspy.HighsVarType.kInteger if v else highspy.HighsVarType.kContinuous for v in data["integrality"]
        ]
        h.passModel(lp)
        if warm is not None:
            sol = _warm(data, pool, warm, M)
            if sol is not None:
                hs = highspy.HighsSolution()
                hs.col_value = [float(v) for v in sol]
                hs.value_valid = True
                try:
                    h.setSolution(hs)
                except TypeError:
                    h.setSolution([float(v) for v in sol])
        h.run()
        status = h.modelStatusToString(h.getModelStatus())
        hinfo = h.getInfo()
        sol = h.getSolution()
        xx = np.asarray(sol.col_value)
        if len(xx) == data["nvar"] and getattr(hinfo, "primal_solution_status", 2) == 2:
            x = xx
        try:
            lower = float(hinfo.mip_dual_bound)
        except Exception:
            lower = None
        info = {"nodes": getattr(hinfo, "mip_node_count", None), "gap": getattr(hinfo, "mip_gap", None)}
    else:
        from scipy.optimize import Bounds, LinearConstraint, milp

        opts: dict[str, Any] = {"disp": bool(verbose)}
        if time_limit is not None:
            opts["time_limit"] = float(time_limit)
        res = milp(
            c=data["cost"],
            constraints=LinearConstraint(data["A"], data["row_lo"], data["row_hi"]),
            integrality=data["integrality"],
            bounds=Bounds(data["col_lo"], data["col_hi"]),
            options=opts,
        )
        status = str(res.message)
        if res.x is not None:
            x = np.asarray(res.x)
        lower = float(res.mip_dual_bound) if hasattr(res, "mip_dual_bound") else None
        info = {"nodes": getattr(res, "mip_node_count", None)}
    words: list[str] = []
    maxc = 0.0
    if x is not None:
        z = x[:N]
        words = [pool[n] for n in np.where(z > 0.5)[0]]
        if words:
            c, res_ = core.fit(words, core.u_power(k))
            if res_ > 1e-7:
                words = []
            else:
                maxc = float(np.max(np.abs(c)))
    return ILPResult(status, words, time.time() - t0, lower, maxc, info)

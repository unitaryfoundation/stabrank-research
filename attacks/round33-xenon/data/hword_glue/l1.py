"""Iteratively reweighted group-L1 basis pursuit for sparse word expansions.

LP over a pool of N words (default: all 6^k):

    min sum_n w_n s_n   s.t.  sum_n c_n word_n = u^{(x)k},
                              |Re c_n| <= s_n, |Im c_n| <= s_n.

One slack per word (max-norm over the real/imag parts) promotes a shared
support.  Weights are updated as w_n = 1 / (s_n + eps) (Candes-Wakin-Boyd);
random initial weights give different sparse solutions on restarts.  The
support of the final LP solution is then polished by the pool MILP / local
search in the drivers.
"""

from __future__ import annotations

import time
from typing import Any, Sequence

import numpy as np
import scipy.sparse as sp

import core


class GroupL1:
    def __init__(self, pool: Sequence[str], k: int, threads: int = 4, verbose: bool = False) -> None:
        import highspy  # type: ignore

        self.pool = list(pool)
        self.k = k
        N = len(self.pool)
        self.N = N
        Adense = core.words_matrix(self.pool)
        Ar = sp.csc_matrix(np.ascontiguousarray(Adense.real))
        Ai = sp.csc_matrix(np.ascontiguousarray(Adense.imag))
        tgt = core.u_power(k)
        I = sp.identity(N, format="csc")
        # columns: cr (N), ci (N), s (N)
        rows = [
            [Ar, -Ai, None],
            [Ai, Ar, None],
            [I, None, -I],
            [-I, None, -I],
            [None, I, -I],
            [None, -I, -I],
        ]
        A = sp.csc_matrix(sp.bmat(rows, format="csr"))
        m = 2 ** k
        row_lo = np.concatenate([tgt.real, tgt.imag, np.full(4 * N, -np.inf)])
        row_hi = np.concatenate([tgt.real, tgt.imag, np.zeros(4 * N)])
        h = highspy.Highs()
        h.setOptionValue("output_flag", bool(verbose))
        h.setOptionValue("log_to_console", bool(verbose))
        h.setOptionValue("threads", int(threads))
        lp = highspy.HighsLp()
        lp.num_col_ = 3 * N
        lp.num_row_ = A.shape[0]
        lp.col_cost_ = np.concatenate([np.zeros(2 * N), np.ones(N)])
        lp.col_lower_ = np.concatenate([np.full(2 * N, -np.inf), np.zeros(N)])
        lp.col_upper_ = np.full(3 * N, np.inf)
        lp.row_lower_ = row_lo
        lp.row_upper_ = row_hi
        lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
        lp.a_matrix_.start_ = A.indptr.astype(np.int32)
        lp.a_matrix_.index_ = A.indices.astype(np.int32)
        lp.a_matrix_.value_ = A.data.astype(float)
        h.passModel(lp)
        self.h = h
        self.m = m

    def solve(self, weights: np.ndarray) -> tuple[np.ndarray, np.ndarray, str]:
        N = self.N
        idx = np.arange(2 * N, 3 * N, dtype=np.int32)
        self.h.changeColsCost(N, idx, np.asarray(weights, dtype=float))
        self.h.run()
        status = self.h.modelStatusToString(self.h.getModelStatus())
        x = np.asarray(self.h.getSolution().col_value)
        c = x[:N] + 1j * x[N : 2 * N]
        s = x[2 * N :]
        return c, s, status

    def irls(
        self,
        iters: int = 12,
        eps: float = 1e-3,
        seed: int | None = None,
        init_spread: float = 0.0,
        log: Any = None,
    ) -> tuple[list[str], list[int]]:
        rng = np.random.default_rng(seed)
        w = np.ones(self.N)
        if init_spread > 0:
            w = np.exp(init_spread * rng.standard_normal(self.N))
        history = []
        support: list[int] = []
        for it in range(iters):
            t0 = time.time()
            c, s, status = self.solve(w)
            support = [int(n) for n in np.where(s > 1e-7)[0]]
            history.append(len(support))
            if log:
                log(f"  irls it {it}: {status}, support {len(support)}, max s {s.max():.3f}, {time.time()-t0:.1f}s")
            if it >= 2 and history[-1] == history[-2] == history[-3]:
                break
            w = 1.0 / (s + eps)
        words = [self.pool[n] for n in support]
        return words, history

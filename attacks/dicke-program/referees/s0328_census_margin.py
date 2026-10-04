"""Float margin of the 4-cover census decision (dicke_cover.decide_batch).

    s0328_census_margin.py PIVOT [PIVOT ...]

decide_batch keeps a modular candidate (i, j, a, b) when the least-squares
residual of D(4,2) against the four states is below 1e-9 and no
coefficient is dead (below 1e-9); singular values count above 1e-8. A true
cover dropped here would be a false negative of stage A. For the given
pivot indices (positions in the orbit list) this script recomputes the
three quantities for every modular candidate and reports how many fall in
the gray zone 1e-12 .. 1e-3, and it compares the covers found with the
stored sample census files data/census_D72_4_<p>_<p+1>.json when present.
"""
import json
import os
import sys

import s0328_env
import numpy as np

import dicke_lib as dl
import dicke_cover as dc

STATS = {"candidates": 0, "res_gray": 0, "sv_gray": 0, "coef_gray": 0,
         "res_max_accept": 0.0, "res_min_reject": float("inf"), "sv_min_nonzero": float("inf"),
         "coef_min_nonzero": float("inf")}
_orig = dc.DickeCoverEnumerator.decide_batch


def decide(self, cands, chunk=100_000):
    if cands:
        Cm = np.array(sorted(set(cands)), dtype=np.int64)
        for s in range(0, len(Cm), chunk):
            blk = Cm[s:s + chunk]
            A = np.transpose(self.C[:, blk], (1, 0, 2))
            U, sv, Vh = np.linalg.svd(A, full_matrices=False)
            inv = np.where(sv > 1e-8, 1.0 / np.where(sv > 1e-8, sv, 1.0), 0.0)
            coef = np.einsum("mji,mj->mi", U.conj(), self.psi[None, :] * np.ones((len(blk), 1)))
            d = np.einsum("mij,mj->mi", Vh.conj().transpose(0, 2, 1), inv * coef)
            res = np.linalg.norm(np.einsum("mij,mj->mi", A, d) - self.psi[None, :], axis=1)
            STATS["candidates"] += len(blk)
            STATS["res_gray"] += int(np.sum((res > 1e-12) & (res < 1e-3)))
            STATS["sv_gray"] += int(np.sum((sv > 1e-12) & (sv < 1e-3)))
            acc = res < 1e-9
            if acc.any():
                STATS["res_max_accept"] = max(STATS["res_max_accept"], float(res[acc].max()))
                full_rank = acc & (sv > 1e-8).all(axis=1)
                dd = np.abs(d[full_rank])
                STATS["coef_gray"] += int(np.sum((dd > 1e-12) & (dd < 1e-3)))
                if (dd > 1e-12).any():
                    STATS["coef_min_nonzero"] = min(STATS["coef_min_nonzero"], float(dd[dd > 1e-12].min()))
            if (~acc).any():
                STATS["res_min_reject"] = min(STATS["res_min_reject"], float(res[~acc].min()))
            STATS["sv_min_nonzero"] = min(STATS["sv_min_nonzero"], float(sv[sv > 1e-12].min()))
    return _orig(self, cands, chunk)


dc.DickeCoverEnumerator.decide_batch = decide


def main():
    pivots = [int(v) for v in sys.argv[1:]]
    geom = dc.Geometry(7, 2, 3)
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    for p in pivots:
        covers, ncand = E.covers(4, pivots=[E.reps[p]])
        line = f"pivot {p} (state {int(E.reps[p])}): {len(covers)} covers, {ncand} candidates"
        path = os.path.join(s0328_env.PIPE, "data", f"census_D72_4_{p}_{p + 1}.json")
        if os.path.exists(path):
            stored = sorted(tuple(c) for c in json.load(open(path))["covers"])
            line += f"; stored sample file has {len(stored)} covers, equal: {stored == [tuple(c) for c in covers]}"
        print(line, flush=True)
    print(f"margins: {STATS}")


if __name__ == "__main__":
    main()

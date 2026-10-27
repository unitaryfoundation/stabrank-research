"""Write an (unproven) record for target T3, k = 2 from the product decomposition
R_2 <= R_1^2 = 4, for use when the MIP did not close its gap in the allotted time.

usage: python product_record.py --dual-bound 2.98 --solve-seconds 1200
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from triangle import SQRT2, TARGETS, exact_coefficients, save_record, verify_record, word_vector  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dual-bound", type=float, required=True)
    ap.add_argument("--solve-seconds", type=float, required=True)
    ap.add_argument("--incumbent", type=int, required=True, help="best MIP objective when stopped")
    args = ap.parse_args()
    target = TARGETS["T3"]
    k = 2
    words = [["12+i", "12+i"], ["3", "3"], ["12+i", "3"], ["3", "12+i"]]
    W = np.stack([word_vector(w) for w in words], axis=1)
    parts = target.tensor_power_parts(k)
    coefs, resid = exact_coefficients(W, parts)
    combined = coefs[0] + SQRT2 * coefs[1]
    rec = {
        "target": target.to_json(),
        "k": k,
        "n_words": 225,
        "dim": 9,
        "big_m": 8.0,
        "milp_status": 1,
        "milp_message": f"MIP stopped by hand: incumbent {args.incumbent}, dual bound {args.dual_bound}; "
                        "record holds the product decomposition R_1 x R_1 = 4 instead",
        "mip_gap": None,
        "mip_dual_bound": args.dual_bound,
        "build_seconds": 0.0,
        "solve_seconds": args.solve_seconds,
        "wall_seconds": args.solve_seconds,
        "proven_optimal": False,
        "rank": len(words),
        "objective": float(len(words)),
        "lstsq_residual": resid,
        "max_abs_coef": float(max(max(abs(c.real).max(), abs(c.imag).max()) for c in coefs)),
        "words": [",".join(w) for w in words],
        "part_coefs": [[[float(z.real), float(z.imag)] for z in c] for c in coefs],
        "coefs": [[float(z.real), float(z.imag)] for z in combined],
        "words_outside_target_support": [],
    }
    ok, err = verify_record(rec, 1e-10)
    rec["verified_1e-10"] = bool(ok)
    rec["verify_error"] = err
    out = Path(__file__).resolve().parent / "results" / "T3_k2.json"
    save_record(rec, str(out))
    print("wrote", out, "verified", ok, err)


if __name__ == "__main__":
    main()

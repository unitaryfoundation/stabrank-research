"""Compute R_k(target) by exact MIP for one (target, k) and save the record.

usage: python run_ranks.py --target T1 --k 3 [--big-m 8] [--time-limit SEC]
                           [--lower-bound LB] [--out results/T1_k3.json]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from triangle import TARGETS, save_record, solve_word_rank, verify_record  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True, choices=sorted(TARGETS))
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--big-m", type=float, default=8.0)
    ap.add_argument("--time-limit", type=float, default=None)
    ap.add_argument("--lower-bound", type=int, default=0)
    ap.add_argument("--out", default=None)
    ap.add_argument("--disp", action="store_true")
    args = ap.parse_args()
    target = TARGETS[args.target]
    out = args.out or str(Path(__file__).resolve().parent / "results" / f"{args.target}_k{args.k}.json")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    rec = solve_word_rank(target, args.k, big_m=args.big_m, time_limit=args.time_limit,
                          lower_bound=args.lower_bound, disp=args.disp)
    if rec.get("rank") is not None:
        ok, err = verify_record(rec, 1e-10)
        rec["verified_1e-10"] = bool(ok)
        rec["verify_error"] = err
    save_record(rec, out)
    print(f"{args.target} k={args.k}: R_k={rec.get('rank')} status={rec['milp_status']} "
          f"({rec['milp_message']}) dual_bound={rec.get('mip_dual_bound')} gap={rec.get('mip_gap')} "
          f"build={rec['build_seconds']:.1f}s solve={rec['solve_seconds']:.1f}s "
          f"maxcoef={rec.get('max_abs_coef')} resid={rec.get('lstsq_residual')} "
          f"verified={rec.get('verified_1e-10')}")
    if rec.get("words_outside_target_support"):
        print("  words outside target support:", rec["words_outside_target_support"])
    print("  words:", rec.get("words"))
    print("  wrote", out)


if __name__ == "__main__":
    main()

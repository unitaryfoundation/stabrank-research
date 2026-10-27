"""Run several (target, k) MIP jobs as separate niced subprocesses.

usage: python run_all.py --jobs T1:1,T1:2,T2:3 --workers 12 [--time-limit SEC] [--big-m 8]
Each job writes results/<target>_k<k>.json and logs/<target>_k<k>.log.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run_job(spec: str, args: argparse.Namespace) -> str:
    target, k = spec.split(":")
    out = HERE / "results" / f"{target}_k{k}.json"
    log = HERE / "logs" / f"{target}_k{k}.log"
    log.parent.mkdir(exist_ok=True)
    if out.exists() and not args.force:
        return f"{spec}: exists, skipped"
    cmd = ["nice", "-n", str(args.nice), sys.executable, "-u", str(HERE / "run_ranks.py"),
           "--target", target, "--k", k, "--big-m", str(args.big_m), "--out", str(out), "--disp"]
    if args.time_limit is not None:
        cmd += ["--time-limit", str(args.time_limit)]
    with open(log, "w") as f:
        proc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT)
    tail = log.read_text().strip().splitlines()
    summary = [ln for ln in tail if ln.startswith(f"{target} k=")]
    return f"{spec}: rc={proc.returncode} " + (summary[-1] if summary else "(no summary)")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--nice", type=int, default=10)
    ap.add_argument("--big-m", type=float, default=8.0)
    ap.add_argument("--time-limit", type=float, default=None)
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    jobs = [j.strip() for j in args.jobs.split(",") if j.strip()]
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        for line in ex.map(lambda j: run_job(j, args), jobs):
            print(line, flush=True)


if __name__ == "__main__":
    main()

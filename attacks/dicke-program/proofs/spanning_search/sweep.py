#!/usr/bin/env python3
"""Run search.py over every block profile of m with parts at most `maxpart`,
sequentially, for a fixed time each, and tabulate the best size found.

Usage: sweep.py --m 8 9 10 --minutes 0.5 [--complex] [--maxpart 5] [--minparts 2]
Appends one JSON line per profile to sweep_results.jsonl.
"""
import argparse
import json
import subprocess
import sys
from math import log2
from pathlib import Path

HERE = Path(__file__).resolve().parent


def partitions(n, maxpart, minpart=1):
    if n == 0:
        yield []
        return
    for p in range(min(n, maxpart), minpart - 1, -1):
        for rest in partitions(n - p, p, minpart):
            yield [p] + rest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, nargs="+", required=True)
    ap.add_argument("--minutes", type=float, default=0.5)
    ap.add_argument("--complex", action="store_true")
    ap.add_argument("--maxpart", type=int, default=5)
    ap.add_argument("--minpart", type=int, default=1)
    ap.add_argument("--maxblocks", type=int, default=4)
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()
    out = HERE / "sweep_results.jsonl"
    for m in args.m:
        for prof in partitions(m, args.maxpart, args.minpart):
            if len(prof) > args.maxblocks or len(prof) < 2:
                continue
            cmd = [sys.executable, str(HERE / "search.py"), "--profile", *map(str, prof),
                   "--minutes", str(args.minutes), "--seed", str(args.seed), "--tag", "sweep"]
            if args.complex:
                cmd.append("--complex")
            proc = subprocess.run(["nice", "-n", "19", *cmd], capture_output=True, text=True)
            lines = [json.loads(ln) for ln in proc.stdout.splitlines() if ln.startswith("{")]
            fin = next((d for d in lines if d.get("finished")), None)
            head = lines[0] if lines else {}
            rec = dict(m=m, profile=prof, complex=args.complex, dictionary=head.get("dictionary"),
                       best=fin.get("best") if fin else None, rounds=fin.get("rounds") if fin else None,
                       minutes=args.minutes, seed=args.seed)
            rec["ratio"] = round(log2(rec["best"]) / m, 5) if rec["best"] else None
            if proc.returncode != 0:
                rec["error"] = proc.stderr[-300:]
            with out.open("a") as fh:
                fh.write(json.dumps(rec) + "\n")
            print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()

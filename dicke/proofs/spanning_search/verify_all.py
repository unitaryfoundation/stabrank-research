#!/usr/bin/env python3
"""Run the independent verifier on the best candidate per m and profile and
write verified.json plus a Markdown table.

Usage: verify_all.py [--all] [--max-m 20]
Without --all only the smallest candidate per (m, profile) is verified.
"""
import argparse
import json
import re
import subprocess
import sys
import time
from math import log2
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERIFIER = HERE.parent / "spanning_vetting" / "verify_independent.py"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--max-m", type=int, default=20)
    ap.add_argument("--files", nargs="*")
    args = ap.parse_args()
    files = [Path(f) for f in args.files] if args.files else sorted((HERE / "candidates").glob("candidate_m*_r*_*.json"))
    best = {}
    for f in files:
        obj = json.loads(f.read_text())
        key = (obj["n"], tuple(obj["profile"]), f.name.split("_")[3].split(".")[0])
        r = len(obj["terms"])
        if obj["n"] > args.max_m:
            continue
        if args.all:
            best[(key, f.name)] = (r, f)
        elif key not in best or r < best[key][0]:
            best[key] = (r, f)
    results = []
    for key, (r, f) in sorted(best.items(), key=lambda kv: (kv[1][0], str(kv[1][1]))):
        t0 = time.time()
        proc = subprocess.run([sys.executable, str(VERIFIER), str(f)], capture_output=True, text=True)
        line = [ln for ln in proc.stdout.splitlines() if ln.startswith("{")]
        res = json.loads(line[-1]) if line else dict(verdict="NO OUTPUT", stderr=proc.stderr[-500:])
        res["candidate"] = f.name
        res["seconds_wall"] = round(time.time() - t0, 1)
        results.append(res)
        print(json.dumps({k: res.get(k) for k in ("candidate", "n", "profile", "r", "rank", "verdict", "seconds")}), flush=True)
    out = HERE / "verified.json"
    out.write_text(json.dumps(results, indent=1) + "\n")
    print("wrote", out)


if __name__ == "__main__":
    main()

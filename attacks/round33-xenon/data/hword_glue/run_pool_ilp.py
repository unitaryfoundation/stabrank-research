"""Pool MILP on structured word pools (ansatz searches).

Pool specs (letters fall into the K-orbit classes c0={0,1}, c1={+,i},
c2={-,j}; the Vandermonde orbit consists of the class-constant words):

  classconst        all class-constant words (3 * 2^k)
  free1             class-constant on positions 0..k-2, free letter at k-1
  free2             class-constant on 0..k-3, free letters at k-2, k-1
  lift:<poolfile>   every word of every support in the pool file, with one
                    extra letter appended (6 x union of the level-(k-1) pool)
  file:<json>       explicit {"words": [...]} list
  union:<a>,<b>     union of specs

Usage: run_pool_ilp.py --k 6 --spec free1 --time 1800 --threads 8 [--warm results/best_k6.json]
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402
import localsearch  # noqa: E402
import poolilp  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
CLASSES = ["01", "+i", "-j"]


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def class_constant(positions: int) -> list[str]:
    out = []
    for cls in CLASSES:
        out += ["".join(t) for t in itertools.product(cls, repeat=positions)]
    return out


def build_pool(spec: str, k: int) -> list[str]:
    if spec.startswith("union:"):
        words: set[str] = set()
        for s in spec[6:].split(","):
            words |= set(build_pool(s, k))
        return sorted(words)
    if spec == "classconst":
        return class_constant(k)
    if spec == "free1":
        return [p + l for p in class_constant(k - 1) for l in core.LETTERS]
    if spec == "free2":
        return [p + a + b for p in class_constant(k - 2) for a in core.LETTERS for b in core.LETTERS]
    if spec.startswith("lift:"):
        with open(spec[5:]) as f:
            data = json.load(f)
        tails = sorted({w for s in data["supports"] for w in s})
        return [t + l for t in tails for l in core.LETTERS]
    if spec.startswith("file:"):
        with open(spec[5:]) as f:
            return json.load(f)["words"]
    if spec.startswith("neighbors:"):
        with open(spec[10:]) as f:
            ws = json.load(f)["words"]
        return sorted(set(ws) | set(localsearch.neighbors(ws)))
    raise ValueError(spec)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--spec", type=str, required=True)
    ap.add_argument("--time", type=float, default=1800.0)
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--warm", type=str, default=None, help="decomposition JSON used as warm start if inside the pool")
    ap.add_argument("--upper", type=int, default=None, help="restrict to at most this many words")
    ap.add_argument("--M", type=float, default=8.0)
    ap.add_argument("--tag", type=str, default="")
    args = ap.parse_args()
    k = args.k
    os.makedirs(RESULTS, exist_ok=True)
    pool = build_pool(args.spec, k)
    warm = None
    if args.warm:
        with open(args.warm) as f:
            warm = json.load(f)["words"]
        if not set(warm) <= set(pool):
            log("warm start not inside the pool; ignored")
            warm = None
    log(f"k={k} spec={args.spec}: pool {len(pool)} words, warm {len(warm) if warm else None}, time {args.time}s")
    r = poolilp.solve_pool(pool, k, M=args.M, time_limit=args.time, threads=args.threads, warm=warm, upper=args.upper, verbose=False)
    log(f"status {r.status}; {len(r.words)} words; dual bound {r.lower}; nodes {r.info.get('nodes')}; max|coef| {r.max_abs_coef:.3f}; {r.wall:.0f}s")
    tag = f"_{args.tag}" if args.tag else ""
    out = {
        "k": k,
        "spec": args.spec,
        "pool_size": len(pool),
        "status": r.status,
        "n_words": len(r.words) if r.words else None,
        "dual_bound": r.lower,
        "wall": r.wall,
        "info": r.info,
    }
    if r.words:
        rec = core.decomposition_record(k, r.words, {"method": f"pool ILP {args.spec}", "status": r.status, "dual_bound": r.lower, "wall": r.wall})
        core.save_json(os.path.join(RESULTS, f"ilp_k{k}_{args.spec.split(':')[0]}{tag}.json"), rec)
        log(f"words: {' '.join(sorted(r.words))}; profile {core.multiplicity_profile(r.words)}")
    with open(os.path.join(RESULTS, f"ilp_k{k}_{args.spec.split(':')[0]}{tag}_summary.json"), "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()

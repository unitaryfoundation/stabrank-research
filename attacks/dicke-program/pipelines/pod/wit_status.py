"""Summarize the witness-search run records: per (target, rank, strategy, tag)
the number of seeds, CPU hours, best and median residual, the distinct
plateau residuals (rounded to 1e-4) with their multiplicities, and hits.

    wit_status.py [DIR]   (default results/witnesses/search next to this file)
"""
import collections
import glob
import json
import os
import sys

d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results", "witnesses", "search")
groups = collections.defaultdict(list)
seen = set()  # the 14:12 launch started every worker twice for a minute
for path in sorted(glob.glob(os.path.join(d, "runs_*.jsonl"))):
    for line in open(path):
        r = json.loads(line)
        key = (r["tag"], r["worker"], r["seed"])
        if key in seen:
            continue
        seen.add(key)
        groups[(r["target"], r["rank"], r["strategy"], r["tag"])].append(r)
tot_cpu = 0.0
print(f"{'target':8} {'r':>2} {'strategy':8} {'tag':14} {'seeds':>6} {'cpu_h':>7} {'s/seed':>7} "
      f"{'best':>8} {'median':>8} hits  plateaus (value x count, top 4)")
for key in sorted(groups):
    rs = groups[key]
    res = sorted(r["residual"] for r in rs if r["residual"] == r["residual"])
    cpu = sum(r["cpu_s"] for r in rs)
    tot_cpu += cpu
    hits = sum(1 for r in rs if r.get("exact"))
    plat = collections.Counter(round(x, 4) for x in res).most_common(4)
    med = res[len(res) // 2] if res else float("nan")
    print(f"{key[0]:8} {key[1]:>2} {key[2]:8} {key[3]:14} {len(rs):>6} {cpu / 3600:>7.2f} "
          f"{cpu / max(len(rs), 1):>7.0f} {res[0] if res else float('nan'):>8.4f} {med:>8.4f} "
          f"{hits:>4}  " + ", ".join(f"{v:.4f}x{c}" for v, c in plat))
print(f"total CPU hours {tot_cpu / 3600:.1f}, seeds {sum(len(v) for v in groups.values())}, "
      f"hits {sum(1 for v in groups.values() for r in v if r.get('exact'))}")

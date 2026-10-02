"""Summarize the free-weight search logs (free_weights_alt_runs.jsonl,
free_weights_hits.jsonl) per cell: trials, wall time, best and median
plateau of 1 - sigma^2, exactly verified partial hits with their largest
layer support, and full-support hits.  Prints markdown and a LaTeX table
body (free_weights_table.tex)."""
import collections
import json
import os
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    runs = [json.loads(l) for l in open(os.path.join(HERE, "free_weights_alt_runs.jsonl"))]
    hits = [json.loads(l) for l in open(os.path.join(HERE, "free_weights_hits.jsonl"))]
    hits = [h for h in hits if h.get("method") == "alternate"]
    cells = collections.OrderedDict()
    for d in runs:
        cells.setdefault((d["n"], d["k"], d["r"]), []).append(d)
    hb = collections.defaultdict(list)
    for h in hits:
        hb[(h["n"], h["k"], h["r"])].append(h)
    print("| (n,k) | r | trials | seconds | best 1-sigma^2 | median | partial hits (distinct) | largest layer support | full-support hits |")
    print("|---|---|---|---|---|---|---|---|---|")
    rows = []
    for key, L in cells.items():
        n, k, r = key
        m = comb(n, k)
        b = sorted(d["best_one_minus_sigma"] for d in L)
        best, med = max(b[0], 0.0), b[len(b) // 2]
        H = hb.get(key, [])
        partial = [h for h in H if not h["full_support"]]
        full = [h for h in H if h["full_support"]]
        largest = max((m - h["forced_zero_layer_coords"] for h in partial if isinstance(h["forced_zero_layer_coords"], int)), default=0)
        secs = sum(d["secs"] for d in L)
        print(f"| ({n},{k}) | {r} | {len(L)} | {secs:.0f} | {best:.2e} | {med:.4f} | {len(partial)} | {largest}/{m} | {len(full)} |")
        rows.append((n, k, r, len(L), secs, best, med, len(partial), largest, m, len(full)))
    with open(os.path.join(HERE, "free_weights_table.tex"), "w") as f:
        for n, k, r, t, secs, best, med, p, largest, m, full in rows:
            bs = "$< 10^{-9}$" if best < 1e-9 else f"{best:.3f}"
            f.write(f"$({n},{k})$ & {r} & {t} & {secs:.0f} & {bs} & {med:.3f} & {p} & {largest}/{m} & {full} \\\\\n")


if __name__ == "__main__":
    main()

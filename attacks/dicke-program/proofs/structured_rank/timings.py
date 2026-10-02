"""Collect the per-item timings that feed the cost model of DESIGN.md: the chain's
rank-4 items on g_2 (x) g_3 (excess 0, five qubits) and the AllDec items on g_2 (x) g_2
(excess 1, four qubits), split by precheck class. Usage: timings.py CHAIN_ITEM_DIR
ALLDEC_ITEM_DIR; writes results/timings.json."""
import sys, os, json, glob, statistics
import sr


def collect(d, label):
    rs = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(d, "item_*.json")))]
    out = {"label": label, "items": len(rs), "by_class": {}}
    for c in sorted(set(str(r["v_class"]) for r in rs)):
        sub = [r for r in rs if str(r["v_class"]) == c]
        ws = [r["wall_seconds"] for r in sub]
        nd = [len(r["four_term_decompositions"]) for r in sub]
        out["by_class"][c] = {"items": len(sub), "seconds_min": min(ws), "seconds_median": statistics.median(ws),
                              "seconds_max": max(ws), "seconds_total": sum(ws),
                              "decompositions_min": min(nd), "decompositions_median": statistics.median(nd),
                              "decompositions_max": max(nd), "decompositions_total": sum(nd)}
    out["cpu_hours"] = sum(r["wall_seconds"] for r in rs) / 3600
    print(f"{label}: {len(rs)} items, {out['cpu_hours']:.2f} CPU-h")
    for c, v in out["by_class"].items():
        print(f"  class {c}: {v['items']} items, seconds min/median/max {v['seconds_min']:.0f}/{v['seconds_median']:.0f}/"
              f"{v['seconds_max']:.0f}, decompositions per item min/median/max {v['decompositions_min']}/"
              f"{v['decompositions_median']}/{v['decompositions_max']} (total {v['decompositions_total']})")
    return out


if __name__ == "__main__":
    recs = [collect(sys.argv[1], "chain rank-4 items, gg_2_3, excess 0, m = 5"),
            collect(sys.argv[2], "AllDec rank-4 items, gg_2_2, excess 1, m = 4")]
    os.makedirs(sr.RESULTS, exist_ok=True)
    with open(os.path.join(sr.RESULTS, "timings.json"), "w") as f:
        json.dump(recs, f, indent=1)

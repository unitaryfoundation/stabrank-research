"""The complete 4-cover census of the D(4,2) base slice in the format of the
rank-4 pipeline (deep_common.merge_census), written from the kernel census
data/census5_D72_4.json (census5.py D72 4, min_depth -1, every pivot).

    python census4_from_kernel.py D72 [--write]

The pod's own census files (step_l_census.py, eleven files tiling the 355
pivots) were never committed and the pod is gone (H2_SOUNDNESS.md,
section 10); the kernel census has the same 626,041 independent full
4-covers (NOTES 8.14, the three sample pivots agree file by file). The
output data/census_D72_4_0_355.json carries the covers sorted, the pivot
range [0, 355), the kernel census's content hash as provenance, and zero
per-pivot seconds (not measured per pivot by the kernel driver). The three
sample files census_D72_4_{0_1,240_241,340_341}.json must be moved out of
data/ before partition.py, since merge_census requires the files present
to tile the pivots exactly once.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=["D72"])
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv[1:])
    src = os.path.join(cm.DATA, f"census5_{a.which}_4.json")
    k = json.load(open(src))
    assert k["which"] == a.which and k["r"] == 4 and k["pivots"] == [0, k["n_pivots_total"]] and k["min_depth"] == -1
    covers = sorted(tuple(int(x) for x in c) for c in k["covers"])
    assert len(covers) == len(set(covers)) == 626041, len(covers)
    rec = {"which": a.which, "r": 4, "pivots": [0, k["n_pivots_total"]], "n_pivots_total": k["n_pivots_total"],
           "covers": [list(c) for c in covers], "independent": len(covers), "dependent_found_by_kernel": 0,
           "candidates": k.get("candidates", 0), "seconds": k.get("seconds", 0.0),
           "seconds_per_pivot": [0.0] * k["n_pivots_total"],
           "source": {"file": os.path.basename(src), "content_sha256": k["content_sha256"], "kernel": k.get("kernel"),
                      "note": "kernel census (census5.py D72 4) in the format of step_l_census.py; 2026-10-04"}}
    print(f"{len(covers)} covers from {os.path.basename(src)} (content {k['content_sha256'][:16]}), pivots 0..{k['n_pivots_total']}")
    if a.write:
        out = os.path.join(cm.DATA, f"census_{a.which}_4_0_{k['n_pivots_total']}.json")
        json.dump(rec, open(out, "w"))
        print(f"wrote {out} (sha256 {cm.sha256_file(out)[:16]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

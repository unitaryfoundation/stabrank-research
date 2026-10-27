"""Reload every saved decomposition in results/ and verify it to 1e-10.

For each record the word strings are re-expanded into tensor products of the
letters of triangle.py and the stored complex coefficients are checked against
v^{(x)k} (and, for Galois-split targets, each part against its coefficients).
Also re-checks the restriction-lemma ratios R_k >= (t/(t-1)) R_{k-1}.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from triangle import load_record, verify_record  # noqa: E402


def main() -> None:
    res_dir = Path(__file__).resolve().parent / "results"
    ranks: dict[str, dict[int, int]] = defaultdict(dict)
    ok_all = True
    for path in sorted(res_dir.glob("*_k*.json")):
        rec = load_record(str(path))
        if rec.get("rank") is None:
            print(f"{path.name}: no solution stored")
            continue
        ok, err = verify_record(rec, 1e-10)
        ok_all &= ok
        status = "proven optimal" if rec["proven_optimal"] else f"NOT proven (status {rec['milp_status']})"
        print(f"{path.name:18s} R_{rec['k']} = {rec['rank']:3d}  {status:28s} err={err:.2e} {'OK' if ok else 'FAIL'}")
        ranks[rec["target"]["name"]][int(rec["k"])] = int(rec["rank"])
    cover_path = res_dir / "hyperplane_cover.json"
    cover = json.load(open(cover_path)) if cover_path.exists() else {}
    print("\nrestriction-lemma ratios R_k / R_{k-1} (bound t/(t-1)):")
    for name, rk in sorted(ranks.items()):
        t = cover.get(name, {}).get("t")
        bound = t / (t - 1) if t else None
        for k in sorted(rk):
            if k - 1 in rk:
                ratio = rk[k] / rk[k - 1]
                flag = "" if bound is None else ("  ok" if ratio >= bound - 1e-12 else "  VIOLATED")
                print(f"  {name:8s} R_{k}/R_{k-1} = {rk[k]}/{rk[k-1]} = {ratio:.4f}  bound {bound}{flag}")
    print("\nALL DECOMPOSITIONS VERIFIED" if ok_all else "\nSOME DECOMPOSITIONS FAILED")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()

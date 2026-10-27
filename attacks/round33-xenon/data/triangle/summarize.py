"""Print a Markdown summary of results/: R_k tables, decompositions, ratios."""

from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from triangle import load_record  # noqa: E402


def fmt_c(re: float, im: float) -> str:
    return f"{re:+.6f}{im:+.6f}i"


def main() -> None:
    res_dir = Path(__file__).resolve().parent / "results"
    recs: dict[str, dict[int, dict]] = defaultdict(dict)
    for path in sorted(res_dir.glob("*_k*.json")):
        rec = load_record(str(path))
        recs[rec["target"]["name"]][int(rec["k"])] = rec
    print("| target | k | words | dim | R_k | status | dual bound | solve s | max coef | cross-edge words |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for name in ["T1", "T1line", "T1p", "T1pline", "T2", "T3"]:
        for k in sorted(recs.get(name, {})):
            r = recs[name][k]
            st = "optimal (proven)" if r["proven_optimal"] else f"status {r['milp_status']}"
            print(f"| {name} | {k} | {r['n_words']} | {r['dim']} | {r['rank']} | {st} | "
                  f"{r['mip_dual_bound']:.4f} | {r['solve_seconds']:.1f} | {r['max_abs_coef']:.3f} | "
                  f"{len(r['words_outside_target_support'])} |")
    print()
    for name in ["T1", "T1line", "T1p", "T1pline", "T2", "T3"]:
        for k in sorted(recs.get(name, {})):
            r = recs[name][k]
            print(f"**{name}, k={k}, R_k={r['rank']}**  (file `results/{name}_k{k}.json`)")
            print()
            for w, (re, im) in zip(r["words"], r["coefs"]):
                print(f"- `{w}` : {fmt_c(re, im)}")
            print()


if __name__ == "__main__":
    main()

"""Joint rank of |H>^n from enumerated E- and O-supports.

Input: eo_enum.py outputs for the same letter set, one for E and one for O
(if the O file is missing and a class-swapping symmetry exists, the
O-supports are the images of the E-supports under it). For every pair
(S_E, S_O) the union spans both E_n and O_n, hence |H>^n, so
min |S_E cup S_O| is an upper bound on the rank over the letter set; it is
below rank(E) + rank(O) only when the two supports share letters. The best
unions are re-fitted exactly (sympy, repository frame) and exported in the
bounds/ schema under witnesses/ when they beat the threshold.

A second, direct attempt: the joint MILP of rank_ilp.py restricted to the
letters that occur in any enumerated E- or O-support, which is a far
smaller instance than the whole set.

Usage (from the repository root):

    uv run --extra challenge python experiments/crossletters/joint.py --case 8 --set sym \
        --e-file results/eo_8_sym_E_s0.json --o-file results/eo_8_sym_O_s0.json \
        --threshold 12 [--restricted-time-limit 7200]
"""

from __future__ import annotations

import argparse
import datetime
import itertools
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from census import CASES, galois_split  # noqa: E402
from eo_enum import symmetry_generators  # noqa: E402
from rank_ilp import exact_check, load_census_letters, min_rank  # noqa: E402

RESULTS = os.path.join(HERE, "results")


def load_solutions(path):
    with open(os.path.join(HERE, path) if not os.path.isabs(path) else path) as f:
        d = json.load(f)
    return d, [frozenset(S) for S in d["solutions"]]


def export(witness, n, rank, tag, letters, note):
    sub = {
        "schema_version": "0.1", "orbit": "qubit_H", "m": n, "direction": "upper",
        "rank": rank, "witness": witness,
        "provenance": {"author": "experiments/crossletters (cross-letter census)",
                       "reference": "", "method": note,
                       "date": datetime.date.today().isoformat(), "github": []},
        "notes": f"Letters: {letters}.",
    }
    out = os.path.join(HERE, "witnesses", f"qubit_H-m{n}-upper-{rank}-{tag}.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(json.dumps(sub, indent=2) + "\n")
    print(f"  exported {out}")
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--set", default="sym")
    ap.add_argument("--e-file", required=True)
    ap.add_argument("--o-file", default=None)
    ap.add_argument("--threshold", type=int, default=None, help="export witnesses below this rank")
    ap.add_argument("--restricted-time-limit", type=float, default=7200.0)
    ap.add_argument("--no-restricted", action="store_true")
    ap.add_argument("--max-exact", type=int, default=5, help="exact re-fits of best pairs")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv[1:])
    n, V, names = load_census_letters(a.case, a.set)
    n1 = len(CASES[a.case]["blocks"][0])
    E, O = galois_split(n)
    thr = a.threshold or {8: 12, 10: 18}[n]
    dE, solsE = load_solutions(a.e_file)
    if a.o_file:
        dO, solsO = load_solutions(a.o_file)
    else:
        gens = symmetry_generators(V, n, n1)
        sw = next(((nm, p) for nm, p, cls in gens if cls["E"] == "O"), None)
        if sw is None:
            print("no O file and no class-swapping symmetry")
            return 1
        print(f"  O-supports as images of the E-supports under {sw[0]}")
        solsO = [frozenset(int(sw[1][j]) for j in S) for S in solsE]
        dO = {"rank": dE["rank"], "complete": dE["complete"]}
        for S in solsO[:5]:
            A = V[sorted(S)].T
            c, *_ = np.linalg.lstsq(A, O, rcond=None)
            assert np.linalg.norm(A @ c - O) < 1e-6, "swapped support does not span O"
    print(f"case {a.case} set {a.set}: {len(solsE)} E-supports (rank {dE['rank']}, "
          f"complete={dE.get('complete')}), {len(solsO)} O-supports (rank {dO['rank']}, "
          f"complete={dO.get('complete')})")
    t0 = time.time()
    best, hist, best_pairs = None, {}, []
    setsO = [set(S) for S in solsO]
    for SE in solsE:
        for SO in setsO:
            u = len(SE | SO)
            hist[u] = hist.get(u, 0) + 1
            if best is None or u < best:
                best, best_pairs = u, []
            if u == best and len(best_pairs) < 50:
                best_pairs.append((sorted(SE), sorted(SO)))
    print(f"  pair search over {len(solsE) * len(solsO)} pairs in {time.time() - t0:.1f}s: "
          f"best union {best}, histogram {dict(sorted(hist.items()))}")
    rec = {"case": a.case, "set": a.set, "rankE": dE["rank"], "rankO": dO["rank"],
           "n_E": len(solsE), "n_O": len(solsO), "best_union": best,
           "union_histogram": {str(k): v for k, v in sorted(hist.items())},
           "best_pairs": best_pairs[:20], "exact": []}
    for SE, SO in best_pairs[:a.max_exact]:
        U = sorted(set(SE) | set(SO))
        t1 = time.time()
        w = exact_check([V[j] for j in U], n)
        ok = w is not None
        rec["exact"].append({"union": U, "letters": [names[j] for j in U], "exact": ok,
                             "wall_s": round(time.time() - t1, 1)})
        print(f"  union of size {len(U)}: exact re-fit {'PASS' if ok else 'FAIL'}")
        if ok and len(U) < thr:
            export(w, n, len(U), f"{a.set}-pair", [names[j] for j in U],
                   f"union of an optimal E_{n}-support and an optimal O_{n}-support over the "
                   f"letter set {a.set} ({V.shape[0]} letters); exact re-fit")
    if not a.no_restricted:
        used = sorted(set(itertools.chain.from_iterable(solsE)) | set(itertools.chain.from_iterable(solsO)))
        print(f"  restricted joint MILP over the {len(used)} letters used by any support ...", flush=True)
        r = min_rank(V[used], [E, O], M=16.0, time_limit=a.restricted_time_limit)
        r["letters"] = [names[used[j]] for j in r.get("support", [])]
        print(f"  restricted MILP: rank {r.get('rank')} {'proved over the restricted set' if r['proved'] else r['message']} "
              f"(dual bound {r.get('dual_bound')}), {r['wall_s']}s", flush=True)
        if "support" in r:
            U = [used[j] for j in r["support"]]
            w = exact_check([V[j] for j in U], n)
            r["exact"] = w is not None
            print(f"  restricted MILP solution: exact re-fit {'PASS' if w is not None else 'FAIL'}")
            if w is not None and len(U) < thr:
                export(w, n, len(U), f"{a.set}-restricted", [names[j] for j in U],
                       f"joint MILP restricted to the {len(used)} letters of the enumerated E/O "
                       f"supports over {a.set}; {r['message']}")
            r.pop("coefs", None)
        rec["restricted"] = r
    out = a.out or os.path.join(RESULTS, f"joint_{a.case}_{a.set}.json")
    if not os.path.isabs(out):
        out = os.path.join(HERE, out)
    with open(out, "w") as f:
        json.dump(rec, f, indent=1, default=str)
    print(f"  written {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

"""Analysis of a complete list of decompositions of gg_{a-1}_{b-1}, read as optimal
decompositions of psi_{a,b}: structured-dictionary check of every term (Lemma), orbit
classes under S_a x S_b (acting on the uncompressed qubits), term dimensions and
bidegrees, and the separability drops of proofs/quadratic_weight2.tex (drop (L), drop (R),
largest c) for one representative per orbit (the drops are S_a x S_b invariant).
Writes results/analysis_<label>.json and prints a table.
"""
import sys, os, json, time, itertools
from fractions import Fraction
import numpy as np
import sr
from avlift import load_list
from oneup import dec_key

RESULTS = os.path.join(sr.HERE, "results")


def analyze(list_file, a, b, label, max_drops=None):
    rec, decs = load_list(list_file)
    n = a + b
    psi = sr.psi_uncompressed(a, b)
    tgt = sr.target_compressed(a, b)
    t0 = time.time()
    # uncompressed decompositions
    full = []
    for terms in decs:
        assert np.max(np.abs(sum(terms) - tgt)) < 1e-7
        full.append([sr.decompress(t, a, b) for t in terms])
    # orbits under S_a x S_b
    perms = []
    for pl in itertools.permutations(range(a)):
        for pr in itertools.permutations(range(b)):
            perms.append(sr.block_permutation_index(pl, pr, a, b))
    keys = {dec_key(f): i for i, f in enumerate(full)}
    seen = set()
    orbits = []
    for i, f in enumerate(full):
        if i in seen:
            continue
        orb = set()
        for idx in perms:
            g = [np.zeros_like(t) for t in f]
            for t, gt in zip(f, g):
                gt[idx] = t
            k = dec_key(g)
            assert k in keys, "the list is not closed under S_a x S_b"
            orb.add(keys[k])
        seen |= orb
        orbits.append(sorted(orb))
    print(f"{label}: {len(decs)} decompositions of psi_{a},{b} with {len(decs[0]) if decs else 0} terms, "
          f"{len(orbits)} orbits under S_{a} x S_{b} (sizes {sorted(len(o) for o in orbits)}) ({time.time() - t0:.0f}s)")
    rows = []
    for oi, orb in enumerate(orbits):
        f = full[orb[0]]
        chk = [sr.check_term_structured(t, a, b) for t in f]
        assert all(c["stabilizer"] and c["odd_odd_support"] and c["xparts_even"] for c in chk)
        dims = sorted(c["dim"] for c in chk)
        bid = sorted(set(sum((c["bidegrees"] for c in chk), [])))
        T, co = sr.exact_coefficients(f, psi)
        drops = sr.separability_drops(f, a, b) if (max_drops is None or oi < max_drops) else None
        row = {"orbit": oi, "size": len(orb), "representative": orb[0], "dims": dims,
               "bidegrees": [list(x) for x in bid],
               "coefficients": sorted(f"{x}{'+' if y >= 0 else ''}{y}i" if y != 0 else str(x) for x, y in co),
               "drops": drops}
        rows.append(row)
        d = drops or {}
        print(f"  orbit {oi}: size {len(orb)}, dims {dims}, bidegrees {bid}, coefficients {row['coefficients']}"
              + (f", drop L {d['drop_L']} (killed {d['killed_L']}), drop R {d['drop_R']} (killed {d['killed_R']}), "
                 f"largest c {d['largest_c']}" if drops else ""), flush=True)
    out = {"source": os.path.basename(list_file), "source_sha256": rec.get("sha256"), "cell": [a, b],
           "count": len(decs), "orbits": len(orbits), "rows": rows, "all_terms_in_D": True,
           "seconds": round(time.time() - t0, 1)}
    out["sha256"] = sr.sha(out)
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, f"analysis_{label}.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    cs = sorted(set(r["drops"]["largest_c"] for r in rows if r["drops"]))
    print(f"{label}: largest-c values over orbits: {cs}; written analysis_{label}.json sha256 {out['sha256'][:16]}")
    return out


if __name__ == "__main__":
    analyze(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4],
            int(sys.argv[5]) if len(sys.argv) > 5 else None)

"""Separability analysis of a list of orbit representatives of five-term decompositions
of psi_{3,b} (list_psi35_partial.json, list_psi36_partial.json), in the format of
../structured_rank/results/analysis_psi34.json plus the structure of the terms across
the cut L | R. The drops are computed by sep.drops_compressed (validated against the
stored analyses of the complete lists by validate_and_stats.py); the best projections
are converted to uncompressed (u, v, eps) in the layout of sr.py and re-checked by a
direct rank computation on the uncompressed terms, and the first representatives are
compared with sr.separability_drops.

Usage: analyze_3b.py LIST A B LABEL [N_DIRECT]
"""
import sys, os, json, time
from collections import Counter
from fractions import Fraction
import numpy as np
import sep
from sep import sr

GAMMA = {(1, 5): 3, (1, 6): 3, (3, 3): 3, (3, 4): 4, (3, 5): 5, (3, 6): 5}


def uncompress_pauli(at, a, b):
    """Compressed (u', v', eps) -> uncompressed (u, v, eps): X-part of even weight on each
    side (the parity bit completes it), Z-part with zero parity bit."""
    u, v, eps = at
    mL = a - 1
    uL, uR = u & ((1 << mL) - 1), u >> mL
    vL, vR = v & ((1 << mL) - 1), v >> mL
    UL = (uL << 1) | (sep.PC[uL] & 1)
    UR = (uR << 1) | (sep.PC[uR] & 1)
    return [int(UL | (UR << a)), int((vL << 1) | ((vR << 1) << a)), int(eps)]


def direct_drop(full, a, b, at):
    """|T| - rank of the projected uncompressed terms and the number annihilated."""
    u, v, eps = at
    n = a + b
    x = np.arange(1 << n)
    M = np.stack([sep.normalize(t) for t in full], axis=1)
    sign = (1 - 2 * (sep.PC[x & v] & 1)) * (1j) ** (sep.PC[u & v] % 4)
    Pm = (M + eps * sign[:, None] * M[x ^ u, :]) / 2
    killed = int(np.sum(np.sum(np.abs(Pm) ** 2, axis=0) < 1e-9))
    return M.shape[1] - int(np.linalg.matrix_rank(Pm, tol=1e-8)), killed


def main():
    lst, a, b, label = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    ndirect = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    rec, decs = sep.load_list(lst)
    psi = sr.psi_uncompressed(a, b)
    capL = GAMMA[(a, b)] - GAMMA[(a - 2, b)]
    capR = GAMMA[(a, b)] - GAMMA[(a, b - 2)]
    t0 = time.time()
    rows = []
    for oi, (terms, d) in enumerate(zip(decs, rec["decompositions"])):
        full = sep.to_uncompressed(terms, a, b)
        sep.check_dec(full, a, b)
        dr = sep.drops_compressed(terms, a, b)
        for side in ("L", "R"):
            at = uncompress_pauli(dr.pop(f"at_{side}_compressed"), a, b)
            dd, kk = direct_drop(full, a, b, at)
            assert (dd, kk) == (dr[f"drop_{side}"], dr[f"killed_{side}"]), "conversion check failed"
            mask = (1 << a) - 1
            wt = sep.PC[at[0] & mask] if side == "L" else sep.PC[at[0] >> a]
            assert wt >= 2 and wt % 2 == 0
            dr[f"at_{side}"] = at
        if oi < ndirect:
            s2 = sr.separability_drops(full, a, b)
            assert (s2["drop_L"], s2["killed_L"], s2["drop_R"], s2["killed_R"], s2["largest_c"]) == \
                (dr["drop_L"], dr["killed_L"], dr["drop_R"], dr["killed_R"], dr["largest_c"])
        assert 1 <= dr["drop_L"] <= capL and 1 <= dr["drop_R"] <= capR, "Proposition 1 or 2 violated"
        ls = [sep.local_stats(t, a, b) for t in terms]
        supp = [np.flatnonzero(np.abs(t) > 1e-9) for t in full]
        bid = sorted(set(sr.bidegree(int(x), a) for s_ in supp for x in s_))
        T, co = sr.exact_coefficients(full, psi)
        row = {"orbit": oi, "size": d["orbit_size"], "origin": d.get("origin"),
               "dims": sorted(x["dim"] for x in ls), "bidegrees": [list(x) for x in bid],
               "coefficients": sorted(f"{x}{'+' if y >= 0 else ''}{y}i" if y != 0 else str(x) for x, y in co),
               "drops": dr,
               "structure": {"L_point": sum(x["L_points"] == 1 for x in ls),
                             "L_local_X": sum(x["L_local_X"] for x in ls),
                             "L_entangled_no_local_X": sum((x["L_points"] > 1 and not x["L_local_X"]) for x in ls),
                             "R_point": sum(x["R_points"] == 1 for x in ls),
                             "R_local_X": sum(x["R_local_X"] for x in ls),
                             "product": sum(x["product"] for x in ls)}}
        rows.append(row)
        if (oi + 1) % 50 == 0:
            print(f"  {oi + 1}/{len(decs)} ({time.time() - t0:.0f}s)", flush=True)
    out = {"source": os.path.basename(lst), "source_sha256": rec.get("sha256"), "cell": [a, b],
           "complete": False, "closure_reached": rec.get("closure_reached"),
           "count": sum(r["size"] for r in rows), "orbits": len(rows),
           "cap_drop_L": capL, "cap_drop_R": capR, "rows": rows, "seconds": round(time.time() - t0, 1)}
    out["sha256"] = sep.sha(out)
    json.dump(out, open(os.path.join(sep.HERE, f"analysis_{label}.json"), "w"), indent=1)
    print(f"{label}: PARTIAL list, {out['orbits']} orbits, {out['count']} decompositions of psi_{a},{b}; "
          f"caps drop_L <= {capL}, drop_R <= {capR}")
    for name, key in (("(drop_L, killed_L, drop_R, killed_R, largest c)",
                       lambda r: (r["drops"]["drop_L"], r["drops"]["killed_L"], r["drops"]["drop_R"],
                                  r["drops"]["killed_R"], r["drops"]["largest_c"])),
                      ("(L_point, L_local_X, L_entangled_no_local_X, product)",
                       lambda r: (r["structure"]["L_point"], r["structure"]["L_local_X"],
                                  r["structure"]["L_entangled_no_local_X"], r["structure"]["product"])),
                      ("origin", lambda r: r["origin"])):
        co_, cd_ = Counter(), Counter()
        for r in rows:
            co_[key(r)] += 1
            cd_[key(r)] += r["size"]
        print(f"  {name}: orbits / decompositions")
        for k in sorted(co_, key=str):
            print(f"    {k}: {co_[k]} / {cd_[k]}")
    print(f"written analysis_{label}.json sha256 {out['sha256'][:16]} ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()

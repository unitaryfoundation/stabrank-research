"""Checks of the structured-dictionary statement on stored decompositions, and the
dictionary counts at small cells by brute-force filtering.

1. Every term of the stored optimal decompositions of psi_{3,3} (the two three-term
   decompositions of g_2 (x) g_2, proofs/gamma_3b_data/results/exact_rank3_gg_2_3.json,
   and proofs/w_tensor_w_data/ww_3_3_r3_seed1.npz) and psi_{4,4}
   (proofs/w_tensor_w_data/ww_4_4_r4_seed1.npz) lies in D(a,b): it is a stabilizer
   vector supported on (odd, odd) strings, a (-1,-1) eigenvector of (Z_L, Z_R), and
   every X-part of its Lagrangian has even weight on each side. The compressed terms are
   stabilizer vectors summing to gg_{a-1}_{b-1}. The non-optimal stored decompositions at
   (3,6), (4,6), (5,5) are reported too (the lemma makes no claim about them).
2. |D(a,b)| = N_{a+b-2} by filtering the complete dictionary at (2,2), (2,3), (3,2) (four
   and five qubits); (3,3) on six qubits is checked by orbits.py on the pod.
Writes results/lemma_checks.json (hashed).
"""
import sys, os, json, time
import numpy as np
import sr
from sr import *  # noqa: F401,F403

W_DATA = os.path.join(sr.HERE, "..", "w_tensor_w_data")
G3B = os.path.join(sr.HERE, "..", "gamma_3b_data")


def check_decomposition(terms, a, b, label, optimal):
    psi = sr.psi_uncompressed(a, b)
    T, co = sr.exact_coefficients(terms, psi)
    assert co is not None, f"{label}: no exact identity"
    rec = {"label": label, "a": a, "b": b, "r": len(terms), "optimal_known": optimal,
           "coefficients": [[str(x), str(y)] for x, y in co], "terms": []}
    allok = True
    for k, t in enumerate(T):
        chk = sr.check_term_structured(t.astype(complex), a, b)
        comp = sr.compress(t.astype(complex), a, b) if chk["odd_odd_support"] else None
        chk["compressed_is_stabilizer"] = bool(comp is not None and sr.is_stabilizer_vector(comp))
        structured = chk["stabilizer"] and chk["odd_odd_support"] and chk["ZL_eigen_minus"] and \
            chk["ZR_eigen_minus"] and chk["xparts_even"] and chk["compressed_is_stabilizer"]
        chk["in_D"] = bool(structured)
        allok &= structured
        rec["terms"].append(chk)
    if allok:
        comp_terms = [sr.compress(t.astype(complex), a, b) for t in T]
        tgt = sr.target_compressed(a, b)
        s = sum(complex(x) + 1j * complex(y) if False else (float(x) + 1j * float(y)) * ct
                for (x, y), ct in zip(co, comp_terms))
        rec["compressed_sum_is_target"] = bool(np.max(np.abs(s - tgt)) < 1e-9)
    rec["all_terms_in_D"] = bool(allok)
    print(f"{label}: r={len(terms)} optimal_known={optimal} all terms in D(a,b): {allok}; "
          f"dims {[c['dim'] for c in rec['terms']]}, bidegrees {[c['bidegrees'] for c in rec['terms']]}")
    return rec


def main():
    out = {"decompositions": [], "counts": []}
    # (3,3) from the exact census of g_2 (x) g_2 (compressed), decompressed to psi_{3,3}
    rec = json.load(open(os.path.join(G3B, "results", "exact_rank3_gg_2_3.json")))
    D4 = StabDict(4)
    import g3b
    for d in rec["base_decompositions"]:
        comp = [g3b.decode_state(D4, idx) for idx in d["states"]]
        terms = [sr.decompress(c, 3, 3) for c in comp]
        out["decompositions"].append(check_decomposition(terms, 3, 3, f"(3,3) census states {d['states']}", True))
    for f, opt in [("ww_3_3_r3_seed1.npz", True), ("ww_4_4_r4_seed1.npz", True),
                   ("ww_3_6_r5_seed1.npz", False), ("ww_4_6_r6_seed1.npz", False), ("ww_5_5_r7.npz", False)]:
        a, b, terms = sr.load_stored_ww(os.path.join(W_DATA, f))
        out["decompositions"].append(check_decomposition(terms, a, b, f, opt))
    # counts by filtering
    for a, b in [(2, 2), (2, 3), (3, 2)]:
        n = a + b
        D = StabDict(n)
        idx = sr.odd_odd_indices(a, b)
        mask = np.ones(1 << n, dtype=bool)
        mask[idx] = False
        cnt = 0
        for lo_, hi_ in zip(D.lo, D.hi):
            # decode codes
            codes = np.zeros(1 << n, dtype=np.int64)
            for j in range(1 << n):
                codes[j] = (int(lo_) >> (3 * j)) & 7 if j < 16 else (int(hi_) >> (3 * (j - 16))) & 7
            if not codes[mask].any():
                cnt += 1
        res = {"cell": [a, b], "filtered": cnt, "formula": sr.N_stab(n - 2), "full": D.size}
        print(f"({a},{b}): {cnt} of {D.size} states supported on (odd, odd); N_{n - 2} = {sr.N_stab(n - 2)}")
        assert cnt == sr.N_stab(n - 2)
        out["counts"].append(res)
    out["sha256"] = sr.sha(out)
    os.makedirs(sr.RESULTS, exist_ok=True)
    with open(os.path.join(sr.RESULTS, "lemma_checks.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("sha256", out["sha256"])


if __name__ == "__main__":
    main()

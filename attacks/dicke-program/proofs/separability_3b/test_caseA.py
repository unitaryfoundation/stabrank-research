"""Controls for oneup_caseA_35.case_A.
1. One level down: from the two optimal decompositions of g_2 (x) g_2 the routine must
   return exactly the case-A decompositions of g_2 (x) g_3 recorded in
   ../structured_rank/results/oneup_gg_2_3.json (114 of them).
2. Planted: random lifts of a listed (3,4) decomposition plus a random invisible ray
   define a planted target; case_A on that target must recover the planted decomposition.
   Trials 3 and 4 use an invisible ray of full support (the phase-equation branch)."""
import os, json, time
import numpy as np
import sep
from sep import sr, slice_bit, unslice, dec_key
import oneup_caseA_35 as oa
import g3b

# planted: take a (3,4) decomposition, lift with random Paulis, add a random invisible ray,
# and check that case_A on the planted target recovers it.  case_A reads the target from
# g3b.target, so patch it.
rec3, d33 = sep.load_list(os.path.join(sr.RESULTS, "list_gg_2_2_rank3.json"))
got = {}
for i, terms in enumerate(d33):
    oi, k, cands, found, secs = oa.case_A((i, terms, "gg_2_3", 4))
    for f in found:
        got[dec_key(f)] = f
ref = json.load(open(os.path.join(sr.RESULTS, "oneup_gg_2_3.json")))
refA = set()
for d in ref["decompositions"]:
    if d["case"] == "A":
        refA.add(dec_key([np.array(re_, float) + 1j * np.array(im_, float) for re_, im_ in d["terms"]]))
print(f"one level down: {len(got)} case-A decompositions of gg_2_3, recorded {len(refA)}, "
      f"equal as sets: {set(got) == refA}", flush=True)
assert set(got) == refA and len(refA) == ref["stats"]["A_found"]

rec, decs = sep.load_list(os.path.join(sr.RESULTS, "oneup_gg_2_3.json"))
rng = np.random.default_rng(5)
P = sep.Paulis(5)
phi_true, n = g3b.target("gg_2_4")
ok_all = True
for trial in range(5):
    terms = decs[int(rng.integers(len(decs)))]
    lifts = []
    for t in terms:
        if rng.random() < 0.4:
            lifts.append(np.zeros(32, complex))
        else:
            lifts.append(sr.ROOTS[int(rng.integers(4))] * P.sigma(int(rng.integers(32)), int(rng.integers(32)), t))
    # invisible ray: a random Pauli image of a random term of another decomposition, times a unit
    w = decs[int(rng.integers(len(decs)))][int(rng.integers(4))]
    w = sep.normalize(P.sigma(int(rng.integers(32)), int(rng.integers(32)), w))
    if trial >= 3:
        full_terms = [t for d in decs[:400] for t in d if np.count_nonzero(np.abs(t) > 1e-9) == 32]
        w = sep.normalize(P.sigma(int(rng.integers(32)), int(rng.integers(32)), full_terms[int(rng.integers(len(full_terms)))]))
    planted = [unslice(t, L, 6, 5) for t, L in zip(terms, lifts)] + [unslice(np.zeros(32, complex), w, 6, 5)]
    if np.linalg.matrix_rank(np.array(planted).T, tol=1e-7) < 5:
        continue
    target = sum(planted)
    orig = g3b.target
    g3b.target = lambda name: (target, 6)
    oi, k, cands, found, secs = oa.case_A((0, terms))
    g3b.target = orig
    ok = dec_key(planted) in set(dec_key(f) for f in found)
    ok_all &= ok
    print(f"planted control {trial}: {cands[0]} candidates, {len(found)} decompositions, planted recovered: {ok} ({secs:.0f}s)", flush=True)
assert ok_all
print("controls passed")

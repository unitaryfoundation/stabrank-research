# Data for `gamma_3b_exact.tex`

Exact decision of chi(g_2 (x) g_4) <= 4 (gamma(3,5)) and chi(g_2 (x) g_5) <= 4
(gamma(3,6)) by an all-visible slice to the five-qubit base g_2 (x) g_3 and an
exhaustive enumeration of its optimal decompositions.

- `g3b.py`: the module and CLI.
  - `precheck gg_2_3 [lo hi]`: class of chi(Pi^eps_Q phi) for the items (Q, eps)
    with nonzero X-part (1,984 items; 62 have chi = 2, the rest chi = 3, none below 2).
  - `reps gg_2_3`: the 376 orbit representatives under the block permutations S_2 x S_3.
  - `item gg_2_3 K`: item K (regular path when chi(Pi phi) = 3, degenerate path with
    the three sub-cases when chi(Pi phi) = 2); writes `results/gg_2_3/item_K.json`
    with a content hash.
  - `aggregate gg_2_3 [RECHECK SEED]`: verifies the item records, applies the group,
    writes `results/decompositions_gg_2_3.json` (the complete list), re-runs RECHECK
    seeded representatives and compares content hashes.
  - `lift gg_2_3 gg_2_4`: lifts every optimal decomposition of g_2 (x) g_3 to
    g_2 (x) g_4 (129 lifts per term, meet in the middle); the certificate line.
  - `lift-direct results/lift_gg_2_4.json gg_2_5`: the same one qubit up, without a
    dictionary (direct stabilizer test); run unconditionally by the chain on the
    complete list of rank-4 decompositions of g_2 (x) g_4 (empty when gamma(3,5) = 5,
    then the exclusion is immediate since the base has rank 5). The chain's
    G3B_SUMMARY marker carries both values.
  - `planted NBASE SEED [all|planted [CAP]]`: planted rank-4 controls.
  - `selftest`: batch routines against their scalar originals, the direct stabilizer
    test against the dictionary, the rank-2 filter on planted rank-2 vectors.
- `ctrl_34.py`: the (3,4) exclusion by the same code (2 decompositions of g_2 (x) g_2,
  0 lifts to g_2 (x) g_3), as in `../w_product_additive_data/slicelift.py`.
- `test_degenerate.py`, `test_degenerate2.py`: controls of the degenerate path on
  planted and on constructed survivor structures (parts 2 and 3 alone).
- `pod_chain.sh`: the pod chain (setup lines in its header).
- `results/`: precheck records (laptop), control logs, and, after the pod run, the
  item records, the aggregate, and the lift records.

Imports `stabdict.py` and `rank3.py` from `../w_product_additive_data`.
Interpreter: `/Users/vincent.russo/Projects/genesis/stabrank/.venv/bin/python` (numpy).

## Exact certificate for gamma(3,4) = 4

- `exact_rank3_34.py`: no floating point in the decision path. Exactly verified
  dictionary (integer stabilizer test plus the count), base census of g_2 (x) g_2 by
  pivot reduction modulo span(s_1, T) over Z[i] with projective hashing mod
  p = 2013265921 (exact for entries of modulus <= 8), Gaussian elimination over Q(i)
  on the candidates, and an exact Z[i] lift to g_2 (x) g_3. Output
  `results/exact_rank3_gg_2_3.json` (hashed) and `.log`: 2 base decompositions,
  549,250 lift patterns, 0 solutions, 552 s on the laptop at nice 19.

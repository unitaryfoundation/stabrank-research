# Structured rank of W_a (x) W_b

Code and records for `structured_rank.tex` and `DESIGN.md`: the structured dictionary
D(a,b) (stabilizer states that are (-1,-1) eigenvectors of Z_L, Z_R), the proof that the
rank over D(a,b) is the rank, its identification with the full dictionary two qubits
down (parity compression), counts and orbit counts, and the slice-and-lift enumeration
of optimal decompositions (all-visible lifts and the one-up trichotomy).

Conventions: uncompressed psi_{a,b} = kron(w_b, w_a), L on the low a bits; compressed
targets are g3b's `gg_{a-1}_{b-1}` = kron(g_{b-1}, g_{a-1}). Imports `stabdict.py`,
`rank3.py` (../w_product_additive_data), `g3b.py` (../gamma_3b_data), and
`stabtools.py` (../quadratic_weight2_data). Interpreter: the stabrank `.venv` (numpy)
on the laptop, `/root/g3b/.venv/bin/python` on the pod.

- `sr.py`: conventions, compression maps, exact stabilizer test, Lagrangians, the
  per-term lemma check, separability drops, counts (`python sr.py counts`).
- `verify_lemma.py`: every term of the stored decompositions lies in D(a,b); counts at
  (2,2), (2,3), (3,2) by filtering the full dictionary. Record `results/lemma_checks.json`.
- `orbits.py A B [--check33]`: Burnside orbit counts of D(a,b) under S_a x S_b from a
  streaming pass over the compressed dictionary; `--check33` also counts the six-qubit
  states supported on (odd, odd) for (3,3). Records `results/orbits_A_B.json`.
- `alldec.py`: AllDec(phi, 4), all decompositions into four independent stabilizer rays
  (optimal or not) by the item method, for targets whose items have chi(Pi phi) >= 2
  (`precheck`, `reps`, `item NAME k`, `aggregate NAME [RECHECK SEED]`). Records
  `results/alldec4_NAME/item_k.json`, `results/alldec4_NAME.json`.
- `oneup.py run TARGET BIT [ALLDEC.json]`: the one-up lift (cases A, B2, B1) from a
  rank-3 slice; `compare` against the chain's list. Record `results/oneup_TARGET.json`.
- `avlift.py lift LIST TARGET BIT [label]`: all-visible lift with exact Gaussian-integer
  hashing; `control44`, `planted` controls. Records `results/avlift_TARGET.json`.
- `analyze.py LIST A B label`: orbits under S_a x S_b, term dimensions and bidegrees,
  separability drops per orbit. Records `results/analysis_label.json`.
- `vet_lists.py`: independent re-verification of the records without importing `sr.py`
  (re-hashing, analysis consistency, canonical-form stabilizer test on every term, exact
  identities, decompression to psi_{a,b}, distinctness, closure under S_a x S_b and the
  Clifford symmetries of Note 6h, orbit recount by union-find, lift-record provenance).
  Output `results/vet_lists.log`.
- `dict6.py`: six-qubit dictionary (3.15e8 states) and the timing of the rank-3
  enumerator on six qubits (`time-rank3 gg_3_3 k`).
- `pod_sr.sh`, `pod_sr_phase2.sh`: the pod drivers (phase 1: AllDec(gg_2_2, 4), the
  one-up list, orbit counts; phase 2: comparison with the chain, the pilot lifts to
  gg_3_3 and gg_3_4, analysis, the six-qubit timing).
- `results/`: records with sha256, logs under `results/logs/`.

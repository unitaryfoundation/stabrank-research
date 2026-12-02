# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s0332

## Referee report on S0332

Card: S0332, "S(7..14) <= 12, 15, 18, 24, 36, 45, 54, 81 by verified real stabilizer spanning sets" (computation, declared proved).
Date: 2026-12-02.
Worktree: `/Users/vincent.russo/Projects/genesis/stabrank-research-auto`, branch `auto/S0332-referee-spanning-sets`, head 7d43f390.

### What I read

- `ledger/cards/S0332-certified-spanning-sets-7-to-14.md` (the Statement under review), `ledger/cards/S0001-stabilizer-rank.md`, `ledger/cards/S0300-spanning-number-and-exponents.md`, and `ledger/README.md` (sections "A card", "Statuses", "Rules", and "Rounds").
- `attacks/dicke-program/proofs/spanning_vetting/RESULTS.md` and `attacks/dicke-program/proofs/spanning_vetting/verify_independent.py`.
- The eight files `attacks/dicke-program/proofs/spanning_certificates/certificate_m{m}_r{r}_real.json`: field layout, value ranges of every term field, the `canonical_stabilizers` descriptors, the `coefficients` matrices, and the `provenance` and `verification` metadata.
- `writeup/series/02d_spanning_verified.tex` in the main checkout (the worktree has no `writeup/` directory, see the remarks), section "The vectors" and the proof of its Theorem 1; the canonical form passage of `writeup/series/00_notation.tex` (equations `canonical` and `phase`); and the proof of Proposition 4 of `writeup/series/02_spanning_middle_layer.tex` (submultiplicativity of S and the limit-equals-infimum claim), all read-only.
- `attacks/auto-S0332-referee-spanning-sets/verify_spanning_s0332.py`, its log `logs/verify_spanning_s0332.log`, and the directory `README.md`.

### What I ran

All computation went through `scripts/run_capped.py --gib 2 --floor 10`, one job at a time.

1. `shasum -a 256` of the eight certificate files. All eight digests equal the values in the table of RESULTS.md (275b570e..., 5f9e2c3d..., 934ce787..., 9a11bf98..., 692003e0..., 0c0634df..., 6a97e35c..., 870596665...). The restored files are the files vetted on 2026-10-01.
2. `verify_spanning_s0332.py`. Output identical to the committed log apart from the timestamp line and the per-certificate timings: for every m, stabilizer r/r, real r/r, canonical-match r/r, rank r, all m+1 layers spanned, maximal denominator 8 (m <= 10) or 16 (m >= 11), nine controls behave, exit 0, peak RSS 0.10 GiB.
3. `verify_independent.py` on the eight files. It runs as is: every file reports `stabilizer_checks_passed` equal to r, `rank` equal to r over Q, `all_layers_spanned` true, `supplied_coefficients_valid` true, and distinct-row counts 14, 18, 22, 34, 48, 64, 80, 144, matching RESULTS.md.
4. A spot-check script of my own, written without reusing code from either verifier and kept outside the repository (scratchpad `referee_spotcheck.py`). It uses different criteria where possible. Results:

| m | r | descriptor and term expansions identical | rank mod 1000003 | stored coefficients satisfy A C = D | own exact Fraction solve, all m+1 layers (max denominator) | vectors whose removal keeps Sym_m spanned | Pauli count equal to 2^m |
|---|---|---|---|---|---|---|---|
| 7 | 12 | 12/12 | 12 | yes | yes (8) | none | 12/12 |
| 8 | 15 | 15/15 | 15 | yes | yes (8) | none | 15/15 |
| 9 | 18 | 18/18 | 18 | yes | yes (8) | none | 18/18 |
| 10 | 24 | 24/24 | 24 | yes | yes (8) | none | 24/24 |
| 11 | 36 | 36/36 | 36 | yes | yes (16) | none | not run |
| 12 | 45 | 45/45 | 45 | yes | yes (16) | none | not run |
| 13 | 54 | 54/54 | 54 | yes | yes (16) | none | not run |
| 14 | 81 | 81/81 | 81 | yes | yes (16) | none | not run |

   Details of the columns. The descriptor expansion enumerates the affine subspace offset + span(basis) with phase i^(global + l.t + 2 sum q_ij t_i t_j) and raises if two selections hit the same string (dependent basis); the term expansion follows the prose of Note 2d, section "The vectors", string by string. The Pauli count is the number of pairs (a, b) in F_2^m x F_2^m with |<v, X^a Z^b v>| = <v, v>, computed by a Walsh-Hadamard transform of x -> v(x) v(x xor a); a nonzero vector is a stabilizer state exactly when this number is 2^m, since the pairs form an isotropic subspace, of dimension m only for a stabilizer state. Controls at m = 7: the layer indicator delta_{7,1} gives 2, a cubic-phase vector gives 16, and |0^7> - |1^7> gives 128. The rank modulo a prime is at most the rank over Q, so the value r proves independence over Q. By hand, for m = 7: term 0 (both blocks free, no phase) is the all-ones vector, and term 1 (q = (1, 1), cross 1) is (-1)^(C(|x|, 2)), the complete-graph state on seven qubits; my code reproduces both from the descriptors, and the second has Pauli count 128.

### Findings, clause by clause

The Statement makes the following claims. For each, the evidence that establishes it.

1. The eight inequalities S(7) <= 12, ..., S(14) <= 81. By S0300, S(m) is the least number of stabilizer states whose span contains Sym_m, so each inequality follows from clauses 2, 4, and 5 below: a list of r stabilizer vectors whose span contains every delta_{m,k}. Established.

2. Lists of the stated sizes. Each certificate's `terms` list has exactly 12, 15, 18, 24, 36, 45, 54, or 81 entries, and the expanded vectors are pairwise distinct since they are linearly independent. Established.

3. Linear independence. Both verifiers find rank r by exact Fraction elimination on the distinct rows of [A | D], and removing duplicate rows does not change the row space of A. My modular rank equals r for all eight lists, which proves rank r over Q by a different computation. Independence over Q of integer vectors is independence over C. Established.

4. Real stabilizer vectors. Both verifiers accept a vector only if its nonzero entries have one modulus and pairwise ratios in {1, i, -1, -i}, its support is x_0 + V with V an F_2-subspace, and in pivot coordinates t of a reduced echelon basis of V the phase exponent relative to x_0 equals l.t + 2 sum_{i<j} q_ij t_i t_j modulo 4. A vector of this form is the image of |+>^d under S^{l_i} on each coordinate, CZ on each pair with q_ij = 1, an injective CNOT circuit realizing t -> Wt, and X^{x_0}, so it is a stabilizer state up to a scalar. This sufficiency direction is all the Statement needs, and both scripts have it. Realness is checked entry by entry (`n_real == r` in the second script; the first script works over Q(i) and reports field Q). For m <= 10 my Pauli count confirms the stabilizer property by an unrelated criterion for every vector. For 11 <= m <= 14 the property rests on the normal-form test in both scripts together with my own finding that each term expansion coincides exactly with the expansion of its canonical descriptor, which is of the form displayed in Note 0 by construction. Established.

5. Rational span contains Sym_m. For every k, both verifiers find rational coefficients and re-check the identity sum_j N_j v_j = L delta_{m,k} in integer arithmetic on all 2^m coordinates after clearing the denominator L; this identity, not the elimination, is the proof. My own exact solve and the certificate's stored coefficient matrices satisfy the same identities. I read the clause as: the Q-span of the list contains every delta_{m,k}, hence the C-span contains Sym_m as defined in S0300. Established.

6. Block profiles (5,2), (5,3), (5,4), (5,3,2), (5,5,1), (5,5,2), (5,5,3), (5,5,4). These are the `profile` fields of the eight files, they sum to m, and the term expansion defines every vector through blocks of these sizes. Established as a description of the witnesses.

7. Consequently c_sym <= log2(54)/13 = 0.44268... S0300 defines c_sym as lim_m m^{-1} log2 S(m) and states that the limit equals the infimum over m >= 1. I checked the argument in Note 2, Proposition 4: a symmetric function of x on a + b qubits depends only on (|x_{B_1}|, |x_{B_2}|), so Sym_{a+b} lies in Sym_a tensor Sym_b, which is spanned by S(a) S(b) products of stabilizer states, hence S(a + b) <= S(a) S(b); log2 S is then subadditive and nonnegative, and Fekete's lemma gives lim = inf. With S(13) <= 54 this gives c_sym <= log2(54)/13 = (1 + 3 log2 3)/13 = 0.4426836540..., which matches the digits in the Statement. Established.

### Critical reading of verify_spanning_s0332.py

- Soundness of the stabilizer test: argued in clause 4; the test accepts only stabilizer states. Completeness also holds, although the Statement does not need it: by the normal form of Dehaene and De Moor every stabilizer state has the displayed form in some affine coordinates on its support, and the class of phase functions l.t + 2 q(t) is closed under affine changes of F_2-coordinates because the xor of bits a_1, ..., a_k equals sum a_i - 2 sum_{i<j} a_i a_j modulo 4, so a Z_4-linear term in one coordinate system is linear plus twice a quadratic in another, and twice a quadratic stays twice a quadratic. The test's choice of the first support element as origin and of pivot coordinates is therefore immaterial. The affine check is correct: |V| = 2^d with d = dim span(V) forces V = span(V), and the reduced basis makes the pivot bits linear coordinates. Reading l from f(e_i) and q from f(e_i + e_j) and then checking all points is exactly membership in the class.
- Spanning and independence: the layer identities are proved by the integer re-check on all coordinates; the rank is an exact Fraction elimination on distinct rows. The script reports a layer as spanned only if also rank == r, which merges two clauses, but both are claimed by the Statement, so nothing is lost.
- Expansion of terms: the conventions in `expand_term` (z_j = w_j for a free block, z_j = w_j / b_j for a tied block with w_j in {0, b_j}, parity equations on z, phase i^(l_j z_j) (-1)^(q_j C(z_j, 2) + c z_j z_k) with l_j = 2 p_j) are those of Note 2d. The agreement with the canonical descriptors (r/r in all eight files) shows that the two encodings in each file describe the same vectors; my independent reimplementation from the note's prose gives identical vectors, not merely proportional ones. Even a convention mismatch would not have affected the truth of the Statement, because every test is applied to the expanded vectors themselves; it would only have affected the correspondence with the lists printed in Notes 2b and 2c, which I did not compare.
- Controls: C1 to C6 feed known non-stabilizer and stabilizer vectors to the stabilizer test, C7 to C9 perturb the m = 7 list. They exercise each branch once and behave as expected. Their scope is modest (one list, one vector), which is why I added the checks of the previous section.
- The two verifiers follow the same method: the same normal form, the same reduced-echelon construction of coordinates, and the same distinct-row Fraction elimination. Their agreement guards against implementation slips, not against a shared conceptual error; the Pauli count, the modular rank, the stored coefficients, and the hand expansion supply different criteria for that purpose.

### Reservations and minor remarks

None of these affects the verdict.

1. The first proof pointer, `writeup/series/02d_spanning_verified.tex`, does not resolve in this branch: commit 816e9c00 (2026-11-26) took `writeup/` out of the repository, the README says such pointers resolve only in a checkout that has the folder, and FRONTIER.md lists the unresolved pointer as a warning. The two pointers inside the repository, RESULTS.md and verify_independent.py, together with the restored certificates and the second verifier, carry the proof on their own. I read the note in the main checkout.
2. RESULTS.md describes `negative_controls.py`, `best_bound_bk.py`, `verify.py`, and `audit.py`; none is in the repository (pruned 2026-10-27), so its "Reproduce" section cannot be followed for them. The controls of the second verifier cover the same ground for the stabilizer test and for the m = 7 spanning sensitivity.
3. The committed log header names head 127b248d, the parent of the commit 7d43f390 that added the certificates, the script, and the log; the run predates the commit. My rerun on 7d43f390 reproduces the output.
4. The Description says "in every case the rank equals the list size, so no vector is redundant", and the note says "the ranks show that no list can be shortened by removing a vector". Linear independence alone does not imply this: a shorter sublist could have a smaller span that still contains Sym_m. The fact itself holds for all eight lists, since my check found no vector whose removal keeps every layer spanned. The Statement does not assert minimality, so this is a remark on the Description only.
5. The clause "rational span contains Sym_m" is read as in clause 5 above; a Q-span cannot literally contain a complex subspace.
6. The certificates were absent from the repository between the prune of 2026-10-27 and 2026-12-02. Their hashes match the record of 2026-10-01, so the vetting report applies to the restored files.

### What I did not check

- The Lean declarations named in the card's `lean:` field.
- The vector lists printed in Notes 2b and 2c against the JSON files.
- The corollary on layer constants and the uniform constant 1.625 in Note 2d, which are not part of the Statement.
- The Pauli-count criterion for m >= 11 (the normal-form test and the descriptor identity stand in for it there).
- `exponent_constants.py`, and the search that produced the lists; neither bears on the verdict.

Verdict: Correct

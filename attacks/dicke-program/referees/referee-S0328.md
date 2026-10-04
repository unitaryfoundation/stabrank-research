# Referee report on S0328 (rank-4 exclusion at D(7,2))

Status: DONE (2026-10-04). Verdict: Not established, by three named gaps, each closed by a computation or by committing artefacts (F7, F2, F1); F3 to F6 are fixes to the text and the ledger. I found no error in the result and no four-term configuration that the case split fails to cover. The reduction is exhaustive; what is short is the evidence that three parts of the search were complete. Two steps of the hidden matcher could discard a true solution silently: the cancelling hidden pair, repaired in `H2_SOUNDNESS.md` sections 1 to 8, and the candidate memo, repaired upstream in commit 9b74b78 while this report was being written (section 4.4). The second repair was applied to class H2 only; the old memo key also collides at H3 (measured here), so H3 is not yet covered by the repair (F7). The card stays at `proved` at most, and should not move to `refereed` until F1 is done (the stage A item list and the certificate logs are not in this repository) and F2 is closed (eight H3 items rest on the two-pass matcher alone, section 4.3) and F7 is closed (H3 under the corrected memo). The ledger was not edited.

Referee of [[S0328]]. Proof pointers read: `writeup/series/05b_d72_exclusion.tex`, `attacks/dicke-program/pipelines/NOTES.md` sections 5 to 8.11, `H2_SOUNDNESS.md`, the 429 records of `results/D72/`, `results/D72_h2_recheck/`, and the code (`hidden_match.py`, `dicke_cover.py`, `degenerate_lists.py`, `batch.py`, `deep_common.py`, `h2_recheck.py`, `step_o_planted.py`, and `slice_cover.py`, `to_witness.py` of the public stabrank repository, which the pipeline imports). `pauli_match.py` was not audited line by line; of its eleven load-bearing decisions three were re-run with another matcher and eight could not be (section 4.3). Referee scripts and logs: `attacks/dicke-program/referees/s0328_*.py`, `s0328_logs/`.

Notation: $\delta_{n,k}$ is the unnormalised Dicke vector, $L_4$ the dictionary of the 36,720 four-qubit stabilizer states up to scalar, $S=\{1,2,3\}$ the sliced qubits, $F_j\subseteq\mathbb F_2^3$ the set of points at which term $s_j$ has a nonzero slice, and a term is visible when $000\in F_j$, hidden otherwise. Points are written as integers with qubit 1 the most significant bit; the processing order is 4, 2, 6, 1, 5, 3, 7.

## 1. The reduction

### 1.1 What the proof needs

Let $\delta_{7,2}=\sum_{j\le4}c_js_j$. The argument uses four inputs.

1. $\chi(D^7_2)\ge4$ (Note 5, by lifting the unique three-term decomposition of $\delta_{6,2}$). It gives independent terms and nonzero $c_j$. It is used in earnest: the matchers drop states in which a coefficient vanishes on the whole coefficient family and block reconstructions with two identical copies, so a decomposition with a dependent term set is not searched. This input is not a card in `uses` (F3).
2. The slice structure lemma (Lemma 3 of the note). I re-derived it and the sign rule the code uses: with $c_i$ the code of the slice at basis offset $\tau_i$, the slice at $\tau_1+\tau_2+\tau_3$ is the class product with sign $q_{12}+q_{13}+q_{23}$, where $q_{ij}$ is the free sign at $\tau_i+\tau_j$. Correct.
3. $\chi(D^4_2)=2$ and completeness of $L_4$ (36,720 is the number of four-qubit stabilizer states).
4. The symmetry lemma (order 384). The corrections $D_g$ are checked at runtime by `dicke_cover.admissible`; my runs print the same five admissible generators and reject $CZ_{01}$.

Lemmas 4 and 5 of the note (no term supported in $\{x_q=1\}$; a hidden term is visible at a point of weight one) are not needed. `HiddenMatcher` births a hidden term at any of the seven points, `PauliMatcher` and `h2_recheck.py` range over all 35 flats missing 000, and nothing imposes a weight-one birth. The stage-0 computation therefore carries no weight in the theorem, which removes the dependence on its float prefilter and on the hits file whose absence is what `certificate.py` checks.

### 1.2 The case split

Let $V$ be the visible terms and $u_j\in L_4$ their base slices. Since $\sum_{j\in V}c_j(s_j)_{000}=\delta_{4,2}$ and $\delta_{4,2}$ is not a multiple of a stabilizer state, the possibilities are as follows; "merged coefficient" is the sum of the coefficients of the terms sharing a base slice.

| $\lvert V\rvert$ | distinct base slices | sub-case | class | items |
|---|---|---|---|---|
| 4 | 4, independent | coefficients determined, all nonzero | A | 626,041 |
| 4 | 4, rank 3 or 2 | one ratio $c_j/k_j$ isolated; ratios paired; rank 2 | B, three routes | 14,109 |
| 4 | 3, pattern (2,1,1), independent, merged nonzero | full 3-cover, one state doubled | C | 9,951 |
| 4 | 3, pattern (2,1,1), independent, merged zero | $T_2+(b,b)$, $b\notin\operatorname{span}T_2$ | C, 1,681 orbits | 1,681 |
| 4 | 3, pattern (2,1,1), dependent | the dependent 3-cover, one state doubled, merged coefficient free (zero included) | C | 3 |
| 4 | 2, patterns (2,2), (3,1) | a 2-cover with repeats | C | 6 + 12 |
| 4 | 1 | impossible | | |
| 3 | 3, independent / dependent | one hidden term | H3 | 3,317 + 1 |
| 3 | 2, pattern (2,1) | one hidden term | H3 | 12 |
| 3 | pair cancelling at 000, or 1 distinct | impossible (one term would equal $\delta_{4,2}$) | | |
| 2 | 2 | two hidden terms | H2 | 6 |
| 2 | 1; or $\lvert V\rvert\le1$ | impossible | | |

The counts add to 655,139 and agree with the regenerated lists (section 4.1).

Points I checked specifically.

- Terms whose support misses the weight-two layer. Nothing in the split uses the support of a term; base slices range over all of $L_4$ and hidden slices are looked up in all of $L_4$.
- "$b$ outside $T_2$ and its span" in the cancelling-pair list is stated in the note without reason. It is justified: if $b\in\operatorname{span}T_2$, then $T_2\cup\{b\}$ is the dependent 3-cover (167, 1285, 21746), the multiset is one of the three items "dependent 3-cover with one state doubled", and those are matched with the merged coefficient of the doubled state as a family parameter (`Family.has_zero_coefficient` exempts block positions), so the value zero is included. The 3 excluded pairs account for $220{,}305=6\times36{,}718-3$. My planted control `Cdep` case 2 has exactly this shape (coefficients $2i,-2i$ on the doubled state) and is recovered by both matchers.
- Class B. I re-derived the three routes. With rank 3 the dependency $k$ has support of size 3 or 4; an isolated ratio gives an independent full 3-cover plus a state of its span; support 4 with pattern (2,2) gives a full 2-cover with the killed pair parallel modulo it and both outside its span; equal ratios on the whole support are impossible. Rank 2 puts all four states in the span of a 2-cover. Complete.
- Orbit representatives. For a cover, map the member whose $G$-orbit has the least root to its representative $i$; the other members then lie in orbits at or above. In the pair kernel the partner $j$ is the least index of its orbit under the stabilizer of $i$, and the condition $a,b>j$ is met after choosing as partner the member whose stabilizer orbit has the least representative. The kernel drops zero residues modulo $\operatorname{span}(\delta_{4,2},u_i,u_j)$; for an independent cover the residues of $a$ and $b$ are nonzero. Complete.
- Hidden terms. One hidden term (H3): at the first point of its flat the residual of the true visible options is $c\,s(x)\ne0$ and the lookup finds it. Two hidden terms (H2): first points distinct, or common with non-parallel slices (pair kernel), or common with parallel slices and nonzero sum (the pair $(a,a)$ with a free split), or common and cancelling. The last case is the gap of 2026-09-30; cancellation forces both terms into one Pauli orbit, and `h2_recheck.py` decides every such pair without a birth rule. I read its stage 1: the test "at most two nonzero coordinates in the translate basis" is a necessary condition evaluated on the true visible options, the vectors are Gaussian half-integers so the threshold $10^{-6}$ is exact, and no visible pair survives the seven points for any of the six covers. The split of H2 into these four cases is exhaustive.
- A hidden pair cannot arise in H3, and a pair cancelling at 000 is visible by definition (class C). No other cancellation is invisible to the matchers: cancellations among visible terms at later points are ordinary option combinations.

I found no configuration outside the table.

## 2. Floating point and other lossy steps

The note and the card say that every decision is an integer equality or an exact solve over $\mathbb Q(i)$. That is not what the code does: several float tests run before the exact ones and can reject. Each is safe, by margin rather than by exactness (F5).

| step | test | why a true solution passes |
|---|---|---|
| census, `decide_batch` | least-squares residual $<10^{-9}$, singular values $>10^{-8}$, coefficients $>10^{-9}$ | integer $16\times4$ matrices; measured on 4,580,974 candidates of pivots 0, 240, 340: accepted residuals $\le3.2\times10^{-14}$, rejected $\ge0.55$, least singular value 0.31, least nonzero coefficient 0.25, nothing between $10^{-12}$ and $10^{-3}$ (`s0328_logs/census_margin.log`); the three stored sample files are reproduced exactly |
| `HiddenMatcher._numeric_filter` | residual $<10^{-6}$ before `Family.restrict` | Gaussian rationals of small height; in all referee runs no candidate changes verdict between tolerances $10^{-10}$ and $10^{-2}$ |
| `Family.restrict` over $\mathbb C$ (`_affine_solve_C`) | relative residual $\le10^{-7}$, rank at $10^{-8}$ | over 700,000 instrumented calls: accepted $\le1.4\times10^{-14}$, rejected $\ge0.7$; the family dimension over $\mathbb C$ must equal the one modulo $2{,}013{,}265{,}921$ or the run raises |
| `has_zero_coefficient`, `_join_blocks`, `_refine_split`, `reconstruct_block` | thresholds $10^{-9}$, $10^{-7}$ | pinned coefficients are ratios of minors of norm at most 256 |
| `_dense`, `_birth1_pencil` | float64 matrix products tested for $\equiv0$ | all partial sums are integers below $2^{53}$; exact |
| `h2_recheck.py` | $10^{-6}$ on half-integers | exact |
| stage 0 | prefilter and `term_from_vector` at $10^{-7}$ | dyadic rationals; and not needed (1.1) |
| `PauliMatcher` | sums decided at $10^{-7}$ | not audited; see 4.3 |

Timeouts, candidate caps, refused covers, `UnpinnedFamily`, and any exception are recorded as undecided and fail the batch; none is silent. The 429 records have 0 undecided and 0 refused.

Two modular steps are not of the form "hashing only groups candidates".

- `HiddenMatcher._birth2` classifies a dictionary state as parallel to the residual when three random functionals of its reduction vanish modulo 65,521, and then offers it only as the pair $(a,a)$. A true pair $(a,b)$ is lost if this happens by accident for $a$, probability about $65{,}521^{-3}\approx4\times10^{-15}$ per true solution. Used in H2 only. Negligible, but it is a probabilistic step and the note should say so, or the classification should be made on the full vectors.
- Zero tests modulo 65,521 of coefficients (`pinned_mod1`, the canonical form of a residual in `_birth1`). For pinned covers the quantities are Gaussian integers of norm below 65,521 after clearing a denominator of norm at most 256, so the reduction is faithful. After births in H2 I have no such bound; a failure needs a specific divisibility by a prime of norm 65,521.

Neither is a gap I would hold the card on.

Status of the $\gamma(3,4)$ concern (MINOR 4 of `REVIEW_2026-10-01.md`): discharged. The proof of record in `main.tex` (proof of the $W$-product theorem, item 3) is now `proofs/gamma_3b_data/exact_rank3_34.py`, whose base enumeration is its own (pivot reduction over $\mathbb Z[i]$, deterministic projective hashing, Gaussian elimination over $\mathbb Q(i)$) and whose lift is integer tuple hashing; I read the census and lift functions and found no float in a decision and no step that can drop a true triple. The record `results/exact_rank3_gg_2_3.json` has 2 base decompositions, 549,250 lift patterns, 0 solutions. The float search is cited only as an earlier confirming run. The item-method enumeration of commit 758aefc is a different matter: it confirms the list of 11,208 four-term decompositions of $g_2\otimes g_3$ used for $\gamma(3,5)$, $\gamma(3,6)$, $\gamma(4,5)$, not the rank-3 exclusion. The README of `gamma_3b_data` names a `.log` beside the JSON record; only the JSON is present.

## 3. Controls

Recorded by the authors (NOTES 6.2, 7.2, 8.5, 8.7; `results/D72_h2_recheck/control_planted.json`): planted recoveries for hidden 0, 1, 2 with the hidden matcher, the repeated patterns (2,2), (2,1,1), (3,1) with the slice and hidden matchers, the equal-modulus pair shape, the four cancelling-pair shapes for `h2_recheck.py`, and the W_7 decompositions for the two-pass matcher. No finished run missed a plant. Only the H2 recheck control has a stored record; the others exist as tables in NOTES.md.

Not covered at rank 4 before this report: a dependent base of four distinct states (class B, the largest class by CPU time), a pair cancelling at 000 (the 1,681 items; `step_o_planted.py` skips them), a hidden term born at a point of weight two or three (the plants use weight-one base points), and any positive control on a real Dicke target with a hidden term through `HiddenMatcher`.

Referee controls (`s0328_controls.py`, cap 150 s per run, logs in `s0328_logs/`):

| control | slice matcher | hidden matcher |
|---|---|---|
| `B`: real stage B cover, random terms | 3 of 3 recovered | 3 of 3 recovered |
| `Ccancel`: real cancelling-pair item, coefficients $c,-c$ | 2 recovered, 1 over cap | 1 recovered, 2 over cap |
| `Cdep`: dependent 3-cover with a doubled state (one case with merged coefficient zero) | 3 of 3 | 3 of 3 |
| `H3far`: hidden term on a flat with no weight-one point | | 2 recovered (flats {6, 3} and {6}), 1 over cap (point term at 7) |
| `H3dep`, `H3aab`: one-parameter family plus a hidden term (pencil path) | | 0 of 6 finished in 150 s |
| `d62`: $\delta_{6,2}$ along three qubits, the six 2-covers of $\delta_{3,2}$ plus one hidden term, rank 3 | | all six finish; exactly one decomposition, with $\lvert1^6\rangle$ born at 111 |

No finished run missed its plant. The `d62` run is a positive control on a real target: it finds the known decomposition through a birth at the last point and nothing else, consistent with the uniqueness claim of Note 5. It needed a copy of `Term.options` with the number of codes taken from the option table, since the pipeline hard-codes 64 (four-qubit slices).

What remains without a finished positive control: the pencil path (`_birth1_pencil` and the dense no-birth solve with a hidden term unborn), which decides 13 H3 items (the dependent 3-cover and the twelve $(a,a,b)$ multisets). The authors' runs of this path also ended at their caps (NOTES 6.5). I read the path and found no error; a control needs a cap of the order of the real items' run time (2,600 s for one of them) (F6).

## 4. Results integrity

### 4.1 What the records show

- 429 records, indices 0 to 428, none missing. The whole-record and deterministic sha256 of every record match its content.
- Item ids: the union over the records is exactly $\{0,\dots,655138\}$, each once. Per stage: A 626,041, B 14,109, C 11,653, H3 3,330, H2 6.
- Sums: covers 655,139, matched 655,139, refused 0, hits 0, undecided 0, decompositions 0.
- All records carry partition hash 6854a665… and degenerate-list hash 356b835a…. I regenerated the degenerate lists (`degenerate_lists.py D72`, 477 s): hash 356b835ac3f3b9ce, same counts.
- Matcher per item: A hidden 626,041; B slice 14,083, slice then hidden 26; C slice 11,448, slice then hidden 205; H3 hidden 3,182, hidden/two-pass/hidden 137, two-pass alone 11; H2 hidden 6.

### 4.2 What cannot be checked from this repository (F1)

- `data/partition_D72.json` is the partial partition of 2026-09-23 (37,670 items, 326 batches, hash 8bb3756e…, `census4_complete: false`), not the one the records name. The map from stage A item ids to covers is therefore absent.
- The 4-cover census is present for three sample pivots only (8,572 covers). The 626,041 covers of class A, their file hashes, and the tiling of the 355 pivots are not here; the completeness of class A rests on a count quoted in NOTES 8.11.
- `results/D72_logs/` holds only the override file. The aggregate and certificate logs (`dicke_cert4_D72.log`), with the re-run comparison of batches 25, 393, 423, are absent. I did not re-run those batches; 25 is a stage A batch and cannot be rebuilt without the census.
- The pipeline does not run from this repository: it imports `slice_cover`, `rank_exclusion`, `slice_lift`, `to_witness` from `<ROOT>/verify_challenge`, which is not here, and `ROOT` resolves to `attacks/`. I used the copies on `origin/main` (f92ac76) of the public stabrank repository. All records name one git commit (91ab076b) although NOTES 8.2 to 8.9 describe code changes synced to the pod between passes, so the commit field does not identify the code that produced a record.

The B, C, H3, and H2 item lists are reproducible here and match. For class A the three sample pivots reproduce (section 2).

### 4.3 The eleven items decided by the two-pass matcher alone (F2)

Eleven H3 records (batches 353, 354, 356, 365, 366, 371 to 376) each contain one item with `matcher_used: pauli` and `solution_hist` key "skeletons 0": the hidden matcher exceeded 60 s and `PauliMatcher` returned no skeleton. These are the only decisions of the run that rest on `pauli_match.py` alone, a matcher with float decisions at $10^{-7}$ and no second matcher behind it. The records do not name the items.

I identified them (`s0328_pauli_items.py`, logs `s0328_logs/pauli_items_*.log`): every item of the eleven batches not listed under `fallbacks` was run with the hidden matcher alone, 30 s cap, and the 61 items over that cap were run again with a long cap.

- 53 of the 61 have three distinct states; all were decided by the hidden matcher in 32 to 147 s with no hit. Three of them are slower than the rest and sit in the three first-pass batches: (2035, 2040, 3808) in batch 353 (147 s), (2035, 2042, 3913) in 354 (98 s), (2035, 2060, 2069) in 356 (95 s). These are the two-pass-only items of those batches, and they are now decided by a second matcher (repeated after the memo fix, section 4.4, with the same result).
- The other 8 are $(a,a,b)$ multisets, one in each of batches 365, 366, 371 to 376: (167, 167, 1285), (167, 167, 21746), (3744, 3744, 10472), (3744, 10472, 10472), (3745, 3745, 10503), (3745, 10503, 10503), (3808, 3808, 10469), (3808, 10469, 10469). These are the two-pass-only items of those batches. I could not re-decide them: the hidden matcher on (167, 167, 1285) reached the 2 GiB resident-set cap of `run_capped.py` and was killed (exit 137; the `--floor` guard reads `vm_stat` and is inactive on this Linux machine, so the kill is the `--gib` cap), and (3744, 3744, 10472) alone in a fresh process was killed the same way at 2.27 GiB ( the pencil path with a one-parameter family, the same path that took 7,777 s on the pod for (1285, 1285, 21746)).

Together with the 573 items decided under 30 s, every item of the eleven batches other than those 8 was decided again here by the hidden matcher, 0 hits.

So 8 of the 655,139 items rest on `PauliMatcher` alone, with the result "0 skeletons", on its one-parameter branch logic (`parameter_values`, the generic branch), which is the part of that matcher with the fewest controls: the authors' planted controls for the two-pass matcher use distinct independent covers, and no control plants an $(a,a,b)$ base with a hidden term. I read `Coefficients` and `parameter_values` and did not find an error, but I did not audit the skeleton pass, and I do not count these 8 items as independently confirmed. By the symmetry of NOTES 8.9 they may reduce to fewer searches (each pair $(a,a,b)$, $(a,b,b)$ is exchanged by a generator when one swaps $a$ and $b$).

### 4.4 The candidate memo of the hidden matcher (upstream commit 9b74b78, pulled 2026-10-04)

I missed this defect when reading `hidden_match.py`. `solve_point_group` memoizes the raw candidate lists of a point group under a key made of the points, each born term's position and option-code list, and the pinned coefficients modulo 65,521. Option codes index the phased translates of a term's own base state. A visible term's base state is fixed by its position, but a hidden term's is whatever was born, so two states of one run whose hidden terms are different dictionary states with equal coefficient and equal code lists shared one candidate list. The exact restriction then rejects the foreign candidates (no false hit), and the second state's true candidates are never generated: a silent false negative. The fix adds each born term's base state and base point to the key. It does not touch stages A, B, C (no hidden term, including the hidden-matcher fallback of B and C).

`H2_SOUNDNESS.md` section 9 re-runs the six H2 items with the fixed matcher (`results/D72_rank4_h2_rerun/item_{0..5}.json`, present, 0 hits in each, 397 to 5,227 s). With the orbit search of section 3 for the cancelling pair, H2 is closed.

Section 9 also says the defect can arise only at H2, since one visible history gives one birth at H3. That does not follow: two different visible histories give two different births, and their keys coincide whenever the visible terms' code lists at the later point do not record the difference (a visible term present at 4 and absent at 2 offers only "absent" at 6, whatever its code at 4; a term present at 4 and 2 offers at 6 a list that depends only on the product of its two codes). I measured it (`s0328_memo_collisions.py`, fixed matcher, 25 random H3 items, 24 finished): of 55,481 memo entries, 5,220 old keys are shared by entries that the new key separates. In every one of these the entries hold identical candidate lists, so on this sample the old matcher would have returned the same answer. That is evidence that the H3 results are unaffected, not a proof for the 3,319 H3 items the hidden matcher decided on the pod (F7).

Which code my runs used. Everything in `s0328_logs/` dated 2026-10-03 ran against the pipeline at 43fca27 (old memo): the regenerated lists, `d62`, the six planted kinds, the census margin, and the first re-decision of the 61 slow H3 items. The runs after the pull (96d66d6, which contains 9b74b78): `pauli_items_three_fixed_memo.log`, `pauli_items_aab_3744.log`, `memo_collisions.log`. Consequences: the planted kinds B, Ccancel, Cdep have no hidden term and are unaffected; `d62` and H3far recovered their plants, which the defect cannot fake; the runs that went over cap (one H3far, three H3dep, three H3aab, three Ccancel) carry no information under either version and were not repeated, since the fix changes a memo key and not the cost. The three two-pass-only items with distinct covers were repeated with the fixed matcher: 0 hits, same point-solution counts (86 to 91 s). The other 50 slow distinct-cover items were re-decided with the old memo only; they were decided by the hidden matcher on the pod as well, so they fall under F7 like the rest of H3.

## 5. Fixes

- F1 (blocking for `refereed`). Commit the pod's `partition_D72.json` (hash 6854a665…), the eleven 4-cover census files, and the aggregate and certificate logs; then run `aggregate.py D72` in this repository. Vendor or pin the four `verify_challenge` modules and fix `ROOT`.
- F2. Re-decide the 8 items of section 4.3 with the hidden matcher (`batch.py --overrides`, matcher `hidden`, a cover cap of several hours, on a machine where its memory fits), or add a finished planted control of the two-pass matcher on an $(a,a,b)$ base with one hidden term. Record per item which matcher decided it.
- F3. Ledger: make "$\chi(D^7_2)\ge4$" (Note 5) a card and add it to `uses` of S0328. Lemmas 4 and 5 of Note 5b can be dropped from the proof or marked as not used.
- F4. `main.tex`, last appendix (near line 6518): the sentence on hidden terms still has the birth rule without the cancelling-pair exception. Port the amendment of Note 5b and cite `results/D72_h2_recheck`.
- F5. Note 5b, the card description, and `main.tex`: replace "every decision is an integer equality or an exact linear solve" by a statement of what is done (modular candidate generation, a float filter with the margin of section 2, exact decision of survivors), and mention the $p^{-3}$ step of the pair kernel. Give the reason for "$b$ outside the span of $T_2$".
- F7. Re-run the H3 items that the hidden matcher decided (3,319 of 3,330) with the matcher at 9b74b78 or later, or run the collision audit of `s0328_memo_collisions.py` over all of them and re-run those with a collision whose candidate lists differ. Correct the sentence of `H2_SOUNDNESS.md` section 9 that confines the defect to H2. About 30 pod CPU-hours at the recorded rate.
- F6. Add the controls of section 3 to the repository's control set, with stored records, and run one pencil-path control to completion.

## 6. Verdict

Not established. The case split is exhaustive given $\chi(D^7_2)\ge4$, classes A, B, C, and H2 are decided by matchers in which I found no way to lose a solution silently (H2 after its two repairs), the float tests have ten orders of magnitude of margin on the inputs I measured, and the records are internally consistent and tile the item ids exactly once. Three things are missing.

1. H3 under the corrected memo (F7). 3,319 items were decided by a matcher with a known silent false-negative channel that is live at H3. Closed by re-running them with the fixed matcher, about 30 pod CPU-hours. My sample of 24 items shows no collision that changes a candidate list.
2. Eight $(a,a,b)$ items of H3 decided by the two-pass matcher alone (F2). Closed by running them with the fixed hidden matcher under a long cap with more than 2 GiB, or by a finished planted control of the two-pass matcher on that shape.
3. The stage A item list (F1). Closed by committing the pod partition, the census files, and the certificate logs, and running `aggregate.py D72` here.

I expect all three to close without a hit. Until they do, the statement is supported by a sound reduction and a search that is complete on 651,812 of 655,139 items by my reading, not by a finished certificate.

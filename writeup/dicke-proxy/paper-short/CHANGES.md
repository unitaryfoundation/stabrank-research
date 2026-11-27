# The short version: what was cut and where it went

Written 2026-11-27. `main.tex` here is built from `../paper/main.tex`
(50 pages) by the plan agreed that day: statements stay, proofs that the
Lean library under `../../../lean/` machine-checks become a dagger and a
row in Table 1 (`tab:lean`), exhaustive computations become one paragraph
each with a pointer to their certificates, and the introduction is
reframed after the exponential lower bound on chi(T^{(x)n}) of November
2026. The original is untouched. Lean names below are theorems of the
namespace `StabRank`; the module is the file under `lean/Dicke/`.

## Reframing

- Abstract and introduction rewritten. New facts: the OpenAI release of
  2026-11-24 (Euclidean spectral points), the two derivations of
  chi(T^{(x)n}) >= 2^{cn} (Liu and Zhou, Hexagon 2611.01073v1; Ryan's
  Lean 4 development), their status (Ryan's derivation is machine-checked
  together with OpenAI's Lean library; the Liu and Zhou route uses an
  extension theorem with no Lean counterpart; nothing refereed), and the
  two consequences for this paper: Theorem 3.1 turns the T-state bound
  into an explicit-constant dichotomy (Corollary 3.2), and the middle
  Dicke layer is an explicit permutation-symmetric family of exponential
  rank (Corollary 4.6), outside the reach of the tensor-power results.
- New bibliography entries: `strassen1988asymptotic`, `bravyi2006ghz`,
  `openai2026euclidean`, `liu2026exponential`, `ryan2026exponential`.
- Prior-work paragraph cut to a third. Citations no longer used and
  therefore absent from the bibliography: `kalra2025barnes`,
  `heimendahl2021extent`, `wei2026gaussian`, `bartschi2019dicke`,
  `yu2024efficient`, `luo2026constant`, `gidney2018halving`,
  `beverland2020lower`, `boyar2008tight` is kept.
- "Open questions" is no longer a section. Section 5 ends with
  Conjecture 5.10 (`conj:quarter`) and one sentence on the cells that
  would refute it.
- Both `\todo` items dropped: the running rank-5 exclusion is now one
  sentence at the end of Section 5; the request for Labib's input on the
  two-copy question is gone.
- Figure `figures/pascal.pdf` dropped (its content is Table 3 and
  Equation (29)).

## Fate of every numbered statement of the original

Main text of the original (Sections 2 to 7).

| Original | Fate in the short version |
|---|---|
| thm:universal | Kept as Theorem 3.1, marked machine-checked (upper inequality every d: `UpperD.Transfer.upper_d`; lower inequality at d = 1: `Converse.converse_transfer`). Proof: upper bound described in one paragraph (no separate thm:upper-d), lower bound proved from Lemma 3.7 and Theorem 3.3. |
| thm:equivalence | Dropped as a five-way equivalence; the chain c_T <= c_sym <= 4 c_T and c_T/3 <= c_psi <= c_sym for single-qubit psi survives as Corollary 4.6 (`cor:chain`) with its proof. |
| cor:quadratic | Replaced by Corollary 3.2 (`cor:dichotomy`): the exponential T-state bound as hypothesis instead of the quadratic one. |
| prop:ccz (CCZ form, halved gap) | Dropped. The CCZ state and chi(ccz) = 2 remain in Section 3.2 because Theorem 3.3 needs them. Candidate to restore if the halved constants matter. |
| thm:transfer | Kept as Theorem 4.1, machine-checked (`TransferCount.dicke_transfer`). Proof replaced by a one-paragraph description of the circuit. |
| cor:transfer (polynomial transfer) | Dropped; its one use (c*_3 > 0 gives Omega(m^3) for T) now cites Theorem 4.1 and monotonicity directly. |
| lem:circuit | Dropped; its content is the description under Theorem 4.1 (Lean: `Circuit`, `CarrySave`, `Toffoli`, `Erasure`, `Injection`). |
| thm:spanning | Kept as Theorem 4.2, machine-checked (`Span.Generic.thm_spanning_generic`). No proof. |
| prop:submult | Kept as Proposition 4.3, machine-checked (`Span.Submult.stabRankSub_symSpace_add_le`). |
| cor:middle | Kept as Corollary 4.4, machine-checked (`Span.Middle.middle_layer`), one sentence of justification. |
| lem:small (S(m) = m + 1 for m <= 5) | Dropped. Lean has it (`Span.Small.stabRankSub_symSpace_small`); restore if wanted. |
| lem:fiveblock | Kept as Lemma 4.7 with a compressed proof, machine-checked except Equation (eq:omegas) (`Lift.FiveBlock.fiveblock`). |
| thm:lift | Kept as Theorem 4.8 with a compressed proof, machine-checked (`Span.Bound.stabRankSub_symSpace_lift`). |
| cor:finite, cor:csym | Merged into Corollary 4.9, machine-checked (`Span.Bound.stabRankSub_symSpace_le_real`). |
| cor:pascal (slice monotonicity) | Statement kept as displayed Equation (eq:pascal) in Section 5.3, machine-checked (`DickeShared.stabRankP_dickeVec_ge_max`). |
| thm:layerconst | Kept as Theorem 4.10 with a compressed proof: limit argument in prose, tiling and product and copy inequalities machine-checked (`Layer.Hypergraph.dicke_tiling_le`, `dicke_packing_le`, `Layer.Copy.stabRankP_edgeInd_image_eq`). |
| prop:records | Kept as Proposition 4.11 with Equation (eq:tile36) and a paragraph of justification, machine-checked (`Layer.Tile36.tile36_stabRankP_eq_three`, `Layer.Records`). |
| lem:projsep, lem:pairing, lem:oddhyper, lem:xsparse | Absorbed into the proof sketch under Theorem 5.1 (Lean: `W.ProjSep.projsep`, `W.Pairing`, `W.Slice`). |
| thm:W | Kept as Theorem 5.1 with a proof sketch, machine-checked (`W.Pairing.w_theorem`, `W.Lower.w_weighted_lower`). |
| thm:linear | Kept as Corollary 5.2 with its three-line proof, machine-checked (`W.Lower.dicke_linear_lower`). |
| thm:tile16 | Kept as Theorem 5.3, proof reduced to one paragraph, machine-checked (`Layer.Tile16.tile16_stabRankP_eq_three`). |
| prop:gamma-small | Kept as Proposition 5.4 with its short proof. |
| prop:bipartite | Kept as Proposition 5.5, one sentence of justification, machine-checked (`Sym.Bipartite.gamma_le_dicke_two`, `dicke_two_double_le`). |
| thm:sandwich | Kept as Theorem 5.6 with a compressed proof. |
| thm:wproduct | Kept as Theorem 5.7 with its four items; items 1 and 2 machine-checked (`Sym.Block.WBlock.blockBound_le`, `Sym.Gamma.gamma_additive_lower`); items 3 and 4 described in one paragraph with Table 2 (`tab:gamma`). |
| thm:table | Kept as Theorem 5.8 with Table 3 (`tab:values`); the witness column names the Lean module of each decomposition instead of an equation of the appendix. |
| thm:d72, cor:propagate | Merged into Theorem 5.9. |
| conj:quarter | Kept as Conjecture 5.10, closing Section 5. |

Appendix "Conventions" of the original.

| Original | Fate |
|---|---|
| lem:projections | Kept as Lemma 2.1 (statement), proof replaced by a two-line justification, machine-checked (`PostSel.stabRankP_le_of_map`). |
| prop:sym (mod-4 indicator) | Dropped; its two uses (tile16, tile36) are one phrase each. |
| prop:cpsi | Kept as Proposition 2.2 with a compressed proof; not formalized. |
| Definitions | Compressed to Section 2: stabilizer states (canonical form, count, Lagrangian), Clifford gates, chi, decompositions, postselected maps, Dicke states, symmetric subspace, parity-class vectors, slices, spanning number, exponents. Re-proofs of standard facts removed. |

Appendix "Proofs for the transfer" of the original.

| Original | Fate |
|---|---|
| lem:weight, lem:inject, lem:erase, lem:toffoli | Dropped to prose mentions in Sections 3.1 and 4.1 (Lean: `CarrySave`, `Injection`, `Erasure`, `Toffoli`). |
| lem:sector | Statement kept as Equation (eq:sector) with one sentence. |
| lem:toccz | One sentence. |
| lem:round | The round kept as Equation (eq:round), gates in order, with one sentence on why it is exact (Lean `Catalysis.round_cczState`). |
| thm:converse | Kept as Theorem 3.3 (statement), machine-checked (`Converse.converse_transfer`), with a one-paragraph account of the three maps. |
| thm:upper-d, lem:parity | Dropped as separate statements; content in the paragraph "The upper bound" (Lean `UpperD.Letters.eq_of_par_sums`, `UpperD.Transfer.upper_d`). |
| lem:paulitest, lem:transitive, lem:moments, lem:reduction | Kept as Lemmas 3.4 to 3.7 with full proofs, compressed to about one page. Not formalized; the one prose proof the paper still carries in full. |
| Proof of thm:universal, prop:ccz, thm:equivalence, cor:quadratic | thm:universal: kept (shorter). prop:ccz: dropped. thm:equivalence: reduced to the proof of Corollary 4.6. cor:quadratic: replaced by Corollary 3.2. |

Appendices "Spanning number" and "Layer constants" of the original: all
proofs dropped (machine-checked) except the limit argument and the
product inequality of thm:layerconst, which are the proof of Theorem
4.10, and the tile36 justification, which is the paragraph under
Proposition 4.11.

Appendix "Exact values" of the original.

| Original | Fate |
|---|---|
| Witness identities eq:W, eq:rank2, eq:six, eq:d72, eq:chain, eq:d82, eq:d83 | Replaced by the Lean module names in Table 3 (`Dicke.DickeW4Rank2`, ..., `Dicke.DickeD84Rank3`). |
| lem:slice | Prose mention in Section 5.3 (statement in one sentence), machine-checked (`Slice.Basic.slice_item1` and the rest of `Slice/`). |
| prop:exact (uniqueness computations) | One paragraph in Section 5.3; the counts (6, 15, 6, 1, 366 orbits, 102 decompositions) are no longer in the paper. |
| Proof of thm:d72 (rank 3 and rank 4 exclusions) | The rank-3 step is dropped; the rank-4 exclusion is described in three sentences with the item count 655,139 and the symmetry group of order 384. |

Appendix "Second layer" of the original.

| Original | Fate |
|---|---|
| Proofs of thm:tile16, prop:bipartite, thm:sandwich, prop:gamma-small | Compressed into the paragraphs and proofs of Section 5.2. |
| lem:block33 (the two three-term decompositions of psi_{3,3}) | Dropped; the count "exactly two" stays in item 3 of Theorem 5.7. |
| lem:symmetry | One sentence under Theorem 5.7, machine-checked (`Sym.Symmetry.symmetry_terms`). |
| lem:fiber, lem:two, lem:param, prop:search, lem:quotient | Dropped; the gamma(3,4) = 4 computation is one paragraph. |

Appendix "The exclusion computation for D(7,2)" (thm:rank4 and the
certificate policy): saved verbatim to `supplement-d72-exclusion.tex`
for a repository note; the paper points to that note in one sentence.

## Layout of the result

15 pages at 10 pt, 1 inch margins: Introduction pp. 1 to 2, Conventions
with the Lean table pp. 2 to 3, equivalence theorem pp. 4 to 7, Dicke
proxies pp. 8 to 10, lower bounds and exact values pp. 11 to 14,
references pp. 14 to 15 in footnotesize (in small type the paper runs
to 16 pages; that is the one typographic knob used to reach 15).

## Lean names cited in Table 1

`PostSel.stabRankP_le_of_map`, `UpperD.Transfer.upper_d`,
`Converse.converse_transfer`, `TransferCount.dicke_transfer`,
`Span.Generic.thm_spanning_generic`,
`Span.Submult.stabRankSub_symSpace_add_le`, `Span.Middle.middle_layer`,
`Lift.FiveBlock.fiveblock`, `Span.Bound.stabRankSub_symSpace_lift`,
`Span.Bound.stabRankSub_symSpace_le_real`,
`Layer.Hypergraph.dicke_tiling_le`, `Layer.Tile36.tile36_stabRankP_eq_three`,
`W.Pairing.w_theorem`, `W.Lower.w_weighted_lower`,
`W.Lower.dicke_linear_lower`, `Layer.Tile16.tile16_stabRankP_eq_three`,
`Sym.Bipartite.gamma_le_dicke_two`, `Sym.Bipartite.dicke_two_double_le`,
`Sym.Block.WBlock.blockBound_le`, `Sym.Gamma.gamma_additive_lower`,
`Sym.Symmetry.symmetry_terms`, `DickeShared.stabRankP_dickeVec_ge_max`,
`Slice.Basic.slice_item1`, and the fourteen witness theorems
`dicke_<n>_<k>_stabRankP_le_<r>` in `Dicke.Dicke*Rank*`. Every name was
checked against the source under `lean/Dicke/` on 2026-11-27.

## Revision after external review notes (2026-11-27, later the same day)

Two readers' notes on the first short build were checked and adopted where correct.

- Corrections. Equation (eq:w3w3) read delta_{3,1} (x) delta_{3,1} = (u (x) u + v (x) v)/2 - |111>(x)|111>
  with v = S^{(x)3} u = i(delta_{3,1} - delta_{3,3}); the sign of the v (x) v term must be minus (checked
  numerically), and the proof's "u + v = 2 delta_{3,1}" was wrong under that convention. The long version
  (paper/main.tex line 1571 and its proof near line 4007) carries the same sign. The converse proof's last
  step took k = ceil(m/2), which gives 6k = 3m + 3 > 3m for odd m; k = floor(m/2) gives 2k + 1 >= m and
  6k <= 3m in every case.
- Title: "has the stabilizer-rank exponent of the magic state" overclaimed equality; now "has a
  stabilizer-rank exponent within constant factors of the magic state".
- Abstract and introduction: the external exponential claim is now separated from the unconditional
  results (own paragraph, after the paper's results), the slogan "the question never depended on the
  state" is replaced by the statement c_T > 0 iff every non-stabilizer state has positive exponent, the
  popcount refinement h(n) is kept out of the introduction, and the exact-values claim says "except at
  three cells, each to within one".
- W theorem: the sketch now proves the weighted form directly by induction over the class
  zeta|0^m> + sum alpha_i |e_i>, as the Lean proof does (w_weighted_lower), instead of the auxiliary
  g_n argument; g_n is introduced where the two-copy computations use it.
- Not adopted: cutting the two-copy computations and the exact-values census to a supplement (one note
  reached 9 pages that way). That is a scope decision for both authors; it would save about four pages.

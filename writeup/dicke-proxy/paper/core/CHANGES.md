# core/main.tex against ../main.tex (round 1: e36b13f; round 2: 778fc41), 2026-10-04

39 pages after round 2 (43 after round 1; main.tex: 47 to 48). Line numbers in sections (a) to (d) are those of core/main.tex after round 1; round 2 shortened the file, and its own section at the end gives current line numbers. Paragraphs that contain an edit were reflowed to 72 columns, so a plain diff against main.tex shows whitespace-only changes around each edit.

Rule used for the cut: a statement was removed when (1) it is not one of the six core statements and no surviving proof uses it, (2) a core draft removed it, and (3) its text is unchanged between 43fca27 (the version the core drafts were cut from) and HEAD. Anything the author reworked or added after 43fca27 stays.

## (a) Cut relative to main.tex

- `thm:equivalence`: the last sentence only (equality with S(m) for transcendental z), with the matching sentence of its proof (line 2412).
- `prop:s6` (S(5) = 6, S(6) = 8, identity `eq:s6-identity`): replaced by `lem:small` of core-transfer, S(m) = m + 1 for m <= 4, with its Vandermonde proof (lines 488, 2527).
- `cor:finite`: the fourteen bounds `eq:s14` and S(15), ..., S(20), the block-profile lists, and the three-step verification. The uniform bound stays (line 565).
- `thm:middle` and its proof; the remark on the per-qubit normalization.
- `prop:sixblock`, its proof, and the paragraph defining "symmetric on a set B".
- `cor:symmax`, `thm:generic` and their proofs.
- `thm:tiling` as a separate theorem and its proof: now the display `eq:tiling` (line 752), read off `thm:layerconst` at k = 2, as in core-dicke. The 4-cycle and K_5 remark after the proof is gone.
- `thm:nonstab` and its proof; its two mentions in the lists of machine-checked statements (lines 1176, 3365).
- `thm:structure` and its proof; `cor:span`, its proof, and the paragraphs around it; the subsection heading "Permutation-symmetric stabilizer states" (`prop:sym` and `prop:block` now sit under "Dicke states and the symmetric subspace").
- `rem:degree`, and its mention in the list of numerical checks (line 2359).
- `fig:pascal` and the paragraph on the three cells where `eq:pascal` is strict.
- Unnumbered prose: the paragraph "The magic state is an exceptional point ..." with the rates for m <= 20; the paragraph comparing with the H^{(x)6} observation of bravyi2016trading.
- Supplementary section: one clause, the sandwich c**/4 <= c* <= c**/2 with its two inequalities, because it is now proved in the draft (line 1086). Nothing else in that section changed.
- Appendix C attribution paragraph (line 2646): the sentence on `thm:generic` and the claims of novelty for S(6) = 8, the bounds `eq:s14`, and the per-layer bound.

Restored, not cut: `prop:bipartite` and `thm:sandwich` (lines 805, 812; proofs at 3416, 3433) and a table of exact gamma values (`tab:gamma`, line 925). The author moved these to the supplement in c36c876; they are core statement (v).

## (b) Corrections applied

- REVIEW_2026-10-01 GAP 1: `thm:sandwich` states that lim gamma(m,m)/m^2 exists and equals c**, and its proof carries the tiling argument (lines 812, 3446). Proof text is the author's from 43fca27; the statement adds the sentence on the limit, as in core-dicke.
- Referee S0316-S0317 F2: the paragraph after `thm:linear` now says the additive bound gives a second proof of the lower bound chi(W_n) >= ceil(n/2), not of the W rank (line 718).
- Table theorem: `thm:table` says each of D(5,2), D(6,2), D(7,3), D(8,4) has exactly one optimal decomposition (line 948). "Optimal" is defined in Appendix A (line 1291). The proof says why the counts of `prop:exact` are counts of optimal decompositions (line 3360). `lem:slice` item 4, its proof, and the two sentences that quote it say "optimal" where they said "minimal" (lines 3150 to 3154, 3202, 3206, 3215, 3298).
- Referee S0328 F4: the canceling-hidden-pair amendment of Note 5b is in the proof of `thm:rank4` (line 4201), and the closing paragraph cites `results/D72_h2_recheck` (line 4270). The sentence of Note 5b on the re-run "with the corrected candidate cache" was not ported, since it is the F7 topic.
- Referee S0328 F5: "every decision is an integer equality or an exact linear solve" is replaced in three places by what is done: Appendix G opening (line 3979), the proof of `thm:rank4` (line 4219: modular candidate generation, the 65521^-3 step of the pair kernel, the float filter with thresholds 1e-9 to 1e-6 and the measured margin 3.2e-14 against 0.55, exact confirmation), and the Certificates paragraph (line 3373). The reason for "b outside the span of T" is given (line 4173). The sentence "hashing serves only to group candidates" is dropped from Appendix G, since the referee names two modular steps that are not of that form.
- (B1) at gamma(3,4): the rank-4 projection search covers three independent projected terms when the projected target has rank 2 (line 3907). The same passage now lists the case of four visible terms spanning three dimensions, which main.tex omitted and core-dicke has as Case B (line 3902).
- Found in core-transfer, not on the list: "the finite values of qassim2021improved lie below S(4l + 2)" is unproved for l >= 2; now "lie below the bound of Corollary cor:finite at n = 4l + 2" (line 595).

Repointed after cuts (no change of content): `prop:sym` no longer cites `thm:structure` for |0^n> + |1^n> (line 1478); the witness paragraph names the vectors `eq:uv`, point and two-point indicators, and phased flats (line 3113); the proof of `prop:gamma-small` gets v = K_3 u (line 3471); the proof of `thm:tile16` cites `eq:tiling` (line 3412); the proof of `cor:finite` cites `lem:small` (line 2627); Section 2.2 opening and Appendix A opening list only what remains (lines 451, 1171).

## (c) Corrections already present in main.tex

- REVIEW_2026-10-01 GAP 2 and referee S0316-S0317 F1: `thm:wproduct` item 1 says the |0^m> term is removed by the odd-parity projection (line 867), and the proof separates zeta = 0 from zeta != 0 (line 3643).
- Spanning bound: every occurrence reads 4 x 3^{(n-3)/4} or 1.755 x 2^{0.3963 n} (lines 123, 166, 575); 0.3963 > log_2(3)/4, so the inequality is true.
- REVIEW_2026-10-01 MINOR 3 (36 edges), 4 ("confirmed by two earlier runs"), 7 (chi(T^{(x)0}) = 1), 8 (no prose in `eq:lower-d`, `eq:Lmu`, `eq:fiber`), 9 (tau_A defined before `eq:tile16`), 10 ("possibly zero" in the abstract), 11 (six entries, three exact), 12 (bound 3/70 stated for k = 4), 13 (lower direction of `eq:gammak`), 14 (`lem:multislice` relation), 16 (ratio convention stated). MINOR 5 concerned a problem statement that no longer exists. MINOR 15 was reworded by the author.
- REVIEW_2026-10-01 MINOR 6, in part: z_n, vartheta, zeta, tau_A, M_{m,d}, varkappa, upsilon_3, Fib, and script D are already distinct. Still colliding in surviving text: kappa (complex conjugation, the constant kappa_n of `lem:moments`, a scalar in the proof of `prop:search`), L (left qubit set, dictionary L_n, Pauli L_p, set L_mu), V, W, S. Not changed.
- REVIEW_thmW_2026-10-04: ERROR 1, GAP 1, MINOR 1 to 7 are all fixed in main.tex and nothing here touches those passages.

## (d) Author's version kept over a core-draft cut

- The projection-separation proof of `thm:W` (`lem:projsep`, `lem:overlap`, `lem:pairing`, `lem:oddhyper`, `lem:xsparse`), as it stands. core-dicke proved the W theorem from the additive bound alone.
- Sections "Supplementary results" and "Concluding remarks" with `conj:quarter`. The core drafts had open-problem lists.
- `thm:layerconst` in full: the decay bound `eq:gammak` and the records for k = 2, ..., 6 with `eq:tile36` (statement reworked by the author; the abstract cites the records). Hence also `thm:tile16` as a theorem.
- `cor:quadratic` in the author's one-statement form (9f78947).
- `thm:wproduct` with four items and `lem:block33` (added by the author); core-dicke split this into three theorems.
- Results-first layout with all proofs in appendices; the attribution Remark and attribution paragraphs; the Prior work paragraph; the columns of `tab:values`; the `\todo` marks.
- Appendix G in lemma form (`thm:rank4`, `lem:multislice`, `lem:stage0`, `lem:hidden`, `lem:basesym`). core-dicke compressed it into five numbered parts; doing so here would replace the author's wording.
- `fig:tiles`: the Supplementary section cites it.
- `lem:mono`, `prop:cT`, `prop:sym`, `prop:block`, `cor:pascal`, `cor:propagate`, `cor:parity`: used by surviving proofs or kept by both sides.

## Not in the paper text, for the author

Referee S0328, verdict "Not established" until three items close. The paper states `thm:rank4` and `thm:d72` without qualification.

- F1: the pod partition (hash 6854a665), the eleven 4-cover census files, and the aggregate and certificate logs are not in this repository. The paper's description of the certificate (tiling of the census, re-run of batches 25, 393, 423) cannot be checked from here.
- F2: eight (a,a,b) items of class H3 rest on the two-pass matcher alone.
- F7: 3,319 H3 items were decided by the hidden matcher before the candidate-memo fix (9b74b78); the old key collides at H3.
- F3: `lem:stage0` and `lem:hidden` are not needed by the computation as run; chi(D(7,2)) >= 4 has no ledger card. F6: controls for the pencil path are unfinished.

Ledger cards that disagree with the text:

- S0327 says "the minimal decompositions ... are unique". The proof gives uniqueness of optimal decompositions. The draft follows the proof.
- S0328 Description says every decision is an integer equality or an exact solve over Q(i) and that hashing only groups candidates. The referee report says otherwise (F5). The draft follows the report.
- S0317 title and Description call the k = 1 clause "the weighted W theorem" and say it reproves S0030; the sealed Statement is the zeta = 0 lower bound only. The draft follows the Statement.
- S0322 Description says "two independent certificates" at (3,4); main.tex and the draft say an exact certificate confirmed by two earlier runs that share the base enumeration.
- S0331 is deprecated in favor of S0362, which drops the numerical clause; the draft keeps the clause with exponent 0.3963, which is true.

Left as in main.tex although a core draft changed them: `thm:universal` says "state" where core-transfer says "nonzero vector"; `thm:lift` omits "with a + q >= 1" in its last sentence; `thm:upper-d` item 3 does not say "when psi is nonzero"; `prop:submult` keeps its second sentence (chi(psi) <= S(m)^{n/m}), which nothing uses.

## Round 2 (main.tex at 778fc41; cuts approved by the author)

Line numbers are those of the current core/main.tex. Sections (a) to (d) above describe round 1; where this section removes an item listed under (d), this section wins.

Ported from 8ad45f5 and 778fc41:

- `cor:transfer` is the single polynomial statement, with the author's one-paragraph proof (line 426).
- The paragraph after `cor:csym` on a bound 2^{em} for the middle layer, with its pointer to the supplement (line 572).
- The opening sentence of the Supplementary section on the middle-layer growth rate and blocks of six or more qubits (line 989).
- `thm:middle` and `prop:sixblock` were already cut in round 1, which now agrees with main.tex.
- Not ported: main.tex cites `prop:s6` for the base case in the proof of `cor:finite`; here the base case is `lem:small`, already cited. The paragraph "A vector on m qubits is symmetric on a set B ..." stays cut, since it describes the spanning sets behind `eq:s14`, which are not in this draft.

Cuts:

- Appendix G is in the five-part form of core-dicke (line 3734): `lem:multislice`, `lem:stage0`, `lem:hidden`, `lem:basesym` are folded into parts (1) to (3) of the proof of `thm:rank4`. The canceling-pair amendment (line 3840) and the three-step description of the solves with the float margin (line 3852) are kept. The rank-5 cost paragraph and its `\todo` are gone, and the clause "Appendix G gives the relative cost" is removed from the `\todo` in Section 2.6. The sentence on the two classes of items with a separate matcher is gone, as in core-dicke. In the proof of `thm:d72`, "solved exactly for each" now reads "solved for each".
- `fig:tiles` removed with the sentence that cited it. The Supplementary section named "the two tiles of Figure 1"; it now names the sixteen-edge tile of `thm:tile16` and a 3-uniform tile of 36 edges and rank 3.
- `lem:overlap`, its proof, and the paragraph after it removed. Nothing used it.
- `lem:mono` and the second definition of a postselected map at the head of Appendix B removed. Its three uses now cite `lem:projections`; Appendix A already defines postselected maps and derives the monotonicity (line 1562). Nothing inlined.
- `prop:cT` removed. Its uses cite `prop:cpsi` at psi = T. Inlined: the statement of Fekete's lemma with its citation moved into the proof of `prop:cpsi`, and one paragraph after that proof records c_T, the bound chi(T^{(x)m}) >= 2^{c_T m}, and chi(T^{(x)0}) = 1 (line 1552).
- `thm:layerconst`: the decay bound `eq:gammak` and the records sentence removed from the statement; the decay proof, the records proof (`eq:tile36`), and the paragraph on the record at k = 4 removed. The product inequality and its proof stay. The bound c*_2 <= 3/16 stays through `thm:tile16`. The Supplementary section uses vartheta, which `eq:gammak` defined; its value is now given there (line 1007). With `eq:tile36` gone, the bounds on c*_3 and c*_5 that the draft proves are the products 3/32 and 9/512, not 1/12 and 1/64; the abstract's "We bound c*_2, ..., c*_6" remains true through the product inequality.
- `prop:submult`: second sentence and its proof sentence removed.
- Attribution Remark removed. The attribution closed in 5bca290 is made by citation in the Prior work paragraph of the introduction (the inequality in bravyi2016trading and lovitz2022new, the gadget identity in bravyi2016improved, bravyi2019simulation, mehraban2024quadratic, the projections in qassim2021improved, the Toffoli gadget in jones2013low). The Remark was the only place citing gottesman1999teleportation, which is no longer cited.
- Controls: the "Controls:" sentence in the proof of `thm:wproduct`, items 2 to 4, and the paragraph "Controls of the computation" after it removed. The "Certificates" paragraph of Appendix E is kept; it states what each bound rests on.

Left over: `prop:block` is no longer used by any proof (its one use was in `lem:basesym`). It is kept because the witness paragraph names its seven-term block witness; it can go with one further edit.

The two round-1 corrections that were not on the list, before and after:

- gamma(3,4), main.tex: "three visible terms give one of the two optimal decompositions of item 3, and four visible terms spanning four dimensions give a minimal four-term decomposition of g_2 (x) g_2, of which there are 16 080, enumerated by the projection search of Proposition prop:search run at rank 4; every base is then lifted through all patterns of Lemma lem:slice." Now (line 3674): "three visible terms give one of the two optimal decompositions of item 3; four visible terms spanning three dimensions give one of these two with a term repeated, since a scan of L_4 finds no other stabilizer ray in the span of either; and four visible terms spanning four dimensions give a minimal four-term decomposition of g_2 (x) g_2, of which there are 16 080, enumerated by the projection search of Proposition prop:search run at rank 4. [the (B1) sentence] Every base is then lifted through all patterns of Lemma lem:slice, and no base with a repeated term lifts." Reason: the classification is by number of visible terms and rank of their span, and the case (4 visible, rank 3) was missing. The facts are core-dicke's Case B (107,103,750 patterns, no decomposition).
- Spanning, main.tex: "For T itself the finite values chi(T^{(x)(4l+2)}) <= 2 x 3^l of qassim2021improved lie below S(4l + 2)." Now (line 596): "... lie below the bound of Corollary cor:finite at n = 4l + 2." Reason: S(4l + 2) > 2 x 3^l is known only for l <= 1 (S(2) = 3, S(6) = 8); for l >= 2 the best lower bound is S(m) >= m + 1. The bound of `cor:finite` at 4l + 2 is 4 x 3^{l - 1/4} = 3.04 x 3^l, which does exceed 2 x 3^l. Wording from core-transfer.

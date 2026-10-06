# Appendix necessity and novelty audit, 2026-10-04

Scope: writeup/dicke-proxy/paper/main.tex, Appendices A to G. Every
appendix statement and standalone paragraph was traced to the Section 2
statements it serves; anything no result depends on was cut (figures
and the Certificates paragraph kept). Every lemma proving a standard
fact was checked against the source named below; sources were read in
full text (arXiv PDFs via pdftotext, Boyar and Peralta via the
published abstract). No new bibliography entries were needed. The
rizzo2026universal entry lists the authors as Rizzo and Leone, which
matches the arXiv record (2608.13376).

Page count: 45 before, 42 after.

## Decisions

| Statement (label) | Known or new | Source checked | Action |
|---|---|---|---|
| Canonical form, count, Lagrangian (App. A) | known | dehaene2003clifford, vandennest2010classical, aaronson2004improved (Prop. 2 count verified); peleg2022lower cites the same form | kept as conventions; added the one-line commutant fact that later proofs cite |
| Subadditivity and multiplicativity of chi, eq:subadd | known | qassim2020thesis Sec. 2.1.3 (eq. 2.10, 2.11 verified); lovitz2022new calls it standard | one-sentence citation added |
| Projection monotonicity, lem:projections | known | bravyi2016trading App. C ("Pauli measurements and Clifford operations do not increase stabilizer rank", verified); qassim2020thesis eq. 2.11; aaronson2004improved measurement rule | proof replaced by citations plus the one-line arguments for the exact forms used (zero exactly when Qs = -eps s; restriction as Z projection) |
| prop:sym (mod-4 class indicators have rank <= 2) | not found in print | searched bravyi2016trading, qassim2021improved, bravyi2019simulation texts | kept; two commentary paragraphs after it removed (duplicated App. E) |
| prop:cpsi (monotone, submultiplicative, Fekete, invariances) | Fekete known, rest routine | fekete1923verteilung already cited | kept (short); closing paragraph trimmed |
| lem:inject (T injection) | known | bravyi2016trading Sec. V and App. C (gadget consuming one magic state with postselected Pauli measurement, verified) | citation added, three-line computation kept for the scalar |
| lem:erase | trivial | none | kept (one line) |
| lem:toffoli (four-T Toffoli, postselected) | known | jones2013low Fig. 1 (four T gates, measurement, CZ correction on outcome 1, verified); gidney2018halving Fig. 3 (temporary AND, T-count 4, verified) | proof replaced by citation; identity is machine-checked |
| lem:weight (Hamming weight with n - h(n) Toffolis) | known | boyar2008tight abstract (multiplicative complexity exactly n - H^N(n), verified) | proof reduced to the citation plus the reversible translation and the count, about half its length |
| lem:sector (six-copy sector, exact scalar) | known | rizzo2026universal App. B, Thm. 5 proof: A6 = (D_1 - D_5)/sqrt 2, overlap sqrt3 f_6(a,b), eq. B6 to B9 verified | proof replaced by citation plus two-line computation of the scalar |
| lem:toccz (W_4 to CCZ by Z_1 Z_2, X_3, H_1 CNOT CNOT) | known | rizzo2026universal eq. A19 and B11 to B17 verified | proof replaced by citation and one sentence |
| lem:and (four-T AND identity) | known | gidney2018halving Fig. 3 verified | removed: only lem:round used it |
| lem:round (catalyzed CCZ to 3T) | known | gidney2019efficient Fig. 10 (CCZ to three T with Cliffords and one T gate, catalyst interpretation, verified) | proof replaced by citation; identity is machine-checked |
| thm:converse and proof | new | | kept; three provenance paragraphs merged into one |
| thm:upper-d, lem:parity, proofs | new | | kept |
| lem:paulitest (Pauli-spectrum test) | known | gross2021schur Sec. 3.1 (characteristic distribution bounded by 2^-n, stabilizer iff eigenvector of every Pauli in its support, verified) | proof replaced by citation plus the one-line translation to the {-1,0,1} form |
| lem:transitive (Clifford transitive on Paulis) | standard, no source stating it in this form verified (dehaene2003clifford gives the symplectic description only; no transitivity statement found in its text) | dehaene2003clifford, gross2021schur texts searched | seven-line constructive proof kept; the unverified attribution sentence removed |
| 3-design, eq:design | known | kueng2015qubit, webb2016clifford, zhu2017multiqubit already cited | kept |
| lem:moments, lem:reduction | new | | kept |
| affine-support remark after thm:universal | unused | | removed |
| thm:spanning | new for arbitrary U; Sym_m case known | lovitz2022new Prop. 5.3 (via secant varieties, verified) | kept; attribution paragraph kept |
| prop:submult, cor:middle proofs | new (middle layer) | lovitz2022new for chi(T^m) <= S(m) already cited | kept; two one-line commentary sentences removed |
| lem:small (S(m) = m + 1, m <= 4) | known | bravyi2019simulation Lemma 5 (chi(Sym_{n,t}) = dim for t <= 5, verified) | proof reduced to two sentences plus the citation |
| lem:fiveblock, thm:lift, cor:finite, cor:csym | new | | kept; check sentence trimmed |
| cor:pascal, layer-constant proofs, prop:records | new (packing theorem cited) | rodl1985packing, frankl1985near already cited | kept; record remark at k = 4 removed |
| lem:projsep, lem:oddhyper, lem:xsparse, thm:W proof | not found in print | peleg2022lower and lovitz2022new texts searched for a projection-separation lemma; none | kept; forward-looking and post-proof commentary removed |
| lem:pairing (W upper bound) | not found in print | | kept (six lines) |
| cor:linear proof | new | | kept; the paragraph after it removed (duplicated App. E) |
| App. E witnesses, lem:slice, prop:exact, thm:d72 proof, Certificates | new or computational | peleg2022lower searched for a slice lemma; none in this form | kept |
| App. F: tile16, bipartite, sandwich, gamma-small, block33, lem:symmetry, wproduct, fiber, two, param, search | new | lovitz2022new searched for a symmetry lemma; none | kept; unused bidegree notation removed |
| App. G exclusion | computational | | kept |

## Removed without replacement

- Appendix A: the duplicate graph-notation paragraph (Section 2 defines
  it), the unused definition of permutation-symmetric up to phase, the
  two commentary paragraphs after prop:sym.
- Appendix B: lem:and and its commentary; the affine-support remark;
  the "proved here for completeness" paragraph.
- Appendix C: "The only input is the finiteness of Stab_m"; "The
  restriction to D(2m,m) alone is what pins the middle layer".
- Appendix D: the k = 4 record remark; the X-sparsity preview
  paragraph; the paragraph after the proof of thm:W; the paragraph
  after the proof of cor:linear.
- Appendix F: the bidegree sentence.

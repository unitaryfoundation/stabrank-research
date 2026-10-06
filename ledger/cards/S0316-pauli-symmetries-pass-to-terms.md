---
id: S0316
aliases: [S0316]
kind: lemma
title: Pauli symmetries of a target fix every term of every optimal decomposition up to sign
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004]
related: [S0203, S0133]
proofs: [writeup/series/06e_w_product_additive.tex, attacks/dicke-program/proofs/w_product_additive.tex]
referees: [attacks/dicke-program/referees/referee-S0316-S0317.md]
superseded_by:
tags: [W-state, Dicke, symmetry, structure]
lean: proved: Dicke.Sym.Symmetry.stabRankP_pauliProj_eq_of_anticomm, Dicke.Sym.Symmetry.symmetry_terms, Dicke.Sym.Symmetry.symmetry_terms_eq, Dicke.Sym.Gamma.tensorP_wVec_terms_odd_odd, Dicke.Sym.Parity.dicke_terms_parity
statement_sha: cc5aa8727aacfba3
---

## Statement

Let $\phi\ne0$, let $P$ be a Hermitian Pauli operator with $P\phi=\pm\phi$, and let $Q$ be a Hermitian Pauli operator anticommuting with $P$. Then $\chi(\Pi^\epsilon_Q\phi)=\chi(\phi)$ for both signs $\epsilon$, and every term $s$ of every optimal decomposition of $\phi$ satisfies $Ps=\pm s$. Consequently every term of an optimal decomposition of $\psi_{a,b}=W_a\otimes W_b$ is an eigenvector of $Z_L=\prod_{i\le a}Z_i$ and of $Z_R=\prod_{j>a}Z_j$ and is supported on the strings of bidegree (odd, odd); every term of an optimal decomposition of $\delta_{n,k}$, $0<k<n$, is supported on the strings of weight $\equiv k$ modulo $2$.

## Description

Note 6e, Lemma 1 and Corollary 2. $\Pi^\pm_Q$ maps the $P$-eigenspaces onto each other, so each half of an optimal decomposition would be an optimal decomposition of $\phi$; a term not fixed by $P$ would be split and counted twice. Optimality is needed: $|11\rangle=(|00\rangle+|11\rangle)-|00\rangle$ is a minimal decomposition whose first term is not a $Z_1$-eigenvector ([[S0326]]). The structural input of [[S0317]] and of every exact enumeration at the $W$-product cells; its Clifford extension (symmetries permute optimal decompositions without fixing terms) is Note 6h, Theorem 1 ([[S0349]], Description).

## Evidence

`writeup/series/06e_w_product_additive.tex` (Lemma 1, Corollary 2); source `attacks/dicke-program/proofs/w_product_additive.tex`.

Lean (2026-10-05): `Dicke.W.PauliProj.stabRankP_pauliProj_le`; axioms audited in `lean/Dicke/W/Audit.lean` (propext, Classical.choice, Quot.sound only).

## History

- 2026-10-02 card created from Note 6e of the Dicke series.
- 2026-10-03 refereed Correct (`attacks/dicke-program/referees/referee-S0316-S0317.md`): status `proved` -> `refereed`. F4 (both cards): `uses` omits the Pauli projection lemma of Note 0 (Lemma 1), which has no card; the referee file reproves it.
- 2026-10-05 `lean:` field added (partial).
- 2026-10-05 Lean (`lean/Dicke/Sym/`): the lemma proper is formalized, `stabRankP_pauliProj_eq_of_anticomm` (the equality) and `symmetry_terms` (every term of an optimal decomposition is a `+-1`-eigenvector of `mu X^a Z^z`), from the commutant lemma `IsStabP.eigen_or_anticomm_kill` (a Hermitian Pauli either has a stabilizer state as a `+-1`-eigenvector or anticommutes with a Lagrangian element of it); axioms audited in `lean/Dicke/Sym/Audit.lean`. `lean:` field updated.
- 2026-10-05 Lean, the consequences: `tensorP_wVec_terms_odd_odd` (every term of an optimal decomposition of `W_a (x) W_b` is a `-1`-eigenvector of `Z_L` and `Z_R` and vanishes off the bidegree (odd, odd) strings) and `dicke_terms_parity` (every term of an optimal decomposition of `delta_{n,k}`, any `k`, vanishes off the strings of weight `== k mod 2`), both through `symmetry_terms_eq` (the sign of a term is the sign of the target). `lean:` field: partial -> proved.

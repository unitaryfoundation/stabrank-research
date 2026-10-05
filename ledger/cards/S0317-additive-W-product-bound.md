---
id: S0317
aliases: [S0317]
kind: theorem
title: additive bound: chi(sum alpha |e_i1 + ... + e_ik>) >= sum ceil(m_j/2) - (k-1); gamma(a,b) >= ceil(a/2) + ceil(b/2) - 1; k = 1 is the weighted W lower bound without a |0^m> term
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0316]
related: [S0030, S0311, S0062]
proofs: [writeup/series/06e_w_product_additive.tex, attacks/dicke-program/proofs/w_product_additive.tex]
referees: [attacks/dicke-program/referees/referee-S0316-S0317.md]
superseded_by:
tags: [W-state, lower-bound]
lean: proved: Dicke.Sym.Block.WBlock.sum_ceil_le, Dicke.Sym.Gamma.gamma_additive_lower, Dicke.Sym.Gamma.two_block_lower, Dicke.W.Lower.w_weighted_lower
statement_sha: 24b78707b601c18b
---

## Statement

Let $k\ge1$, let $\{1,\dots,n\}=B_1\sqcup\dots\sqcup B_k$ with $|B_j|=m_j\ge1$, and let $\phi=\sum\alpha_{i_1\cdots i_k}|e_{i_1}+\dots+e_{i_k}\rangle$ over $i_j\in B_j$ with every coefficient nonzero. Then $\chi(\phi)\ge\sum_{j=1}^k\lceil m_j/2\rceil-(k-1)$. In particular $\chi(W_{m_1}\otimes\dots\otimes W_{m_k})\ge\sum_j\lceil m_j/2\rceil-k+1$; $\gamma(a,b)\ge\lceil a/2\rceil+\lceil b/2\rceil-1$ for all $a,b\ge1$, also for $\sum_{i,j}\alpha_{ij}|e_i+f_j\rangle$ with nonzero weights; and for $k=1$, $\chi(\sum_{i\le m}\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$ for nonzero $\alpha_i$.

## Description

Note 6e, Theorem 3. Proof in Note 6e, with [[S0316]] controlling the terms; the $k=1$ case reproves the weighted $W$ theorem of the companion paper ([[S0030]], Farrokh's $\chi(W_n)=\lceil n/2\rceil$) inside the series, so Note 3's citation is discharged. Exceeds Note 6b, Theorem 1 ($\lceil(a+b)/2\rceil-1$) by one when $a$ and $b$ are both odd. Tight at $(1,b)$, $(2,b)$, $(3,3)$ and strict from $(3,4)$ on ([[S0322]], [[S0323]], [[S0324]]). Through the block projection [[S0348]] the $k$-factor bound recovers exactly the linear bound [[S0311]] at the Dicke states and nothing more. Equivalently (Note 6g, Theorem 3, not carded) the weighted layer minimum $m_k(n)$ has its own constant $c^w_k\le c^*_k$.

## Evidence

`writeup/series/06e_w_product_additive.tex` (Theorem 3); source `attacks/dicke-program/proofs/w_product_additive.tex`.

Lean (2026-10-05): `Dicke.W.Lower.w_weighted_lower` (`(m + 1) / 2 <= stabRankP 2 psi` for every `psi` in the class `WLike m`, that is `zeta |0^m> + sum_i alpha_i |e_i>` with all `alpha_i != 0`); axioms audited in `lean/Dicke/W/Audit.lean` (propext, Classical.choice, Quot.sound only).

## History

- 2026-10-02 card created from Note 6e of the Dicke series.
- 2026-10-03 refereed Correct (`attacks/dicke-program/referees/referee-S0316-S0317.md`): status `proved` -> `refereed`. Fixes outside the Statement: F1 the title and Description claimed the weighted W theorem at $k=1$, but only the lower bound without a $|0^m\rangle$ component is proved here (title reworded; the form with a $|0^m\rangle$ term follows by the odd projector and has no card yet); F2 the result reproves only the lower bound of [[S0030]]; F3 the two proof pointers differ, the series file being the complete one. F4 (both cards): `uses` omits the Pauli projection lemma of Note 0 (Lemma 1), which has no card; the referee file reproves it.
- 2026-10-05 `lean:` field added (partial).
- 2026-10-05 Lean (`lean/Dicke/Sym/`): the k-block bound is `WBlock.blockBound_le` / `WBlock.sum_ceil_le` (`sum_j ceil(|B_j|/2) - (k - 1) <= chi(psi)` for every `psi` supported exactly on the strings with one `1` in each of `k` disjoint nonempty blocks `B_j` of `Fin n` and `0` elsewhere, any `k >= 0`, blocks as Finsets so no re-indexing); `gamma_additive_lower` is `ceil(a/2) + ceil(b/2) - 1 <= gamma a b` with `gamma a b := stabRankP 2 (tensorP 2 (wVec a) (wVec b))`, and `two_block_lower` the weighted two-block form. The proof restricts by the Pauli projectors `(1 + Z_q)/2` on the same qubits (a block of size 2 is cut to size 1, which keeps the bound, instead of being deleted) and uses the symmetry lemma [[S0316]] through `symmetry_comm`. Axioms audited in `lean/Dicke/Sym/Audit.lean`. `lean:` field updated from partial to proved.

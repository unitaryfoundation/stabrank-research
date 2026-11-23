---
id: S35266
aliases: [S35266]
kind: proposition
title: support constants sigma_k - S_k(K)/K converges to sigma_k = sup |supp g|/chi(g) over weight-k vectors, sigma is supermultiplicative, sigma_k >= 1/c*_k, sigma_1 = 2, sigma_2 >= 120/19, sigma_3 >= 15; all known constructions are linear
status: stated
priority: normal
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0309, S33171, S35120, S34761, S0371]
assumes: []
concludes: []
related: [S35260, S35121, S0334, S0338, S0351, S35268]
proofs: [attacks/round53-pg/02-support-rank-adversary.md]
referees: []
superseded_by:
tags: [support-rank, layer-constant, upper-bound, catalogue]
lean:
statement_sha: 625abfbfc9616198
---

## Statement

Let $S_k(K)$ be as in [[S35260]]. Then (a) $S_k(K_1+K_2)\ge S_k(K_1)+S_k(K_2)$, so $\sigma_k:=\lim_KS_k(K)/K=\sup_KS_k(K)/K=\sup_g|\operatorname{supp}g|/\chi(g)\in[2^k,\infty]$, the last supremum over nonzero $g$ supported on $\{|x|=k\}$; (b) $S_{j+l}(K_1K_2)\ge S_j(K_1)S_l(K_2)$ and $\sigma_{j+l}\ge\sigma_j\sigma_l$; (c) $S_k(1)=2^k$: an affine flat inside $\{|x|=k\}$ has dimension $\le k$; (d) $\sigma_k\ge1/c^*_k$; (e) $\sigma_1=2$, $\sigma_2\ge\frac{120}{19}$, $\sigma_3\ge15$.

## Description

$\sigma_k$ is the arbitrary-coefficient version of the inverse layer constant, so $\sigma_k<\infty$ (a support-form layer conjecture) implies $c^*_k>0$; $\sigma_2<\infty$ implies [[S0338]]. Proofs: (a) disjoint sums and Fekete; (b) tensor products on disjoint qubits; (c) on a flat $x_0+V$ of constant weight the non-constant coordinates are $a_i+\ell_i(v)$, constancy of $\sum(-1)^{a_i+\ell_i(v)}$ forces every occurring $\ell$ to occur an even number of times, the $\ell_i$ span $V^*$, so $k\ge\dim V$, with equality only for $(|01\rangle+|10\rangle)^{\otimes k}$; (d) unit-coefficient hypergraph vectors ([[S0309]]); (e) $W_{2K}$ and [[S33171]], the star tile [[S35120]], the hexad tile [[S34761]].

Catalogue of ratios (support over rank): layer 2: $D^5_2$, $D^6_2$ give 5 ([[S0371]]); $W_4\otimes W_4$ gives 4; $W_{3^j}\otimes W_{t3^j}$ tend to 4 ([[S0350]]); star tile $6.32$. Layer 3: $D^6_3$ 10, $D^7_3$ 11.7, $W_{2K}\otimes$star tile 12.6, hexad 15. Every known family is linear in $K$ at a fixed layer. Free coefficients do not improve the tile families: for affinely independent junk the weighted $W$ bound gives junk rank $\ge\lceil(m-1)/2\rceil$ against $\lceil m/2\rceil$ with unit coefficients ([[S35180]]).

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Lemma F, Proposition 1.1 and the catalogue in Section 1.2.

## History

- 2026-11-22 created in round 53 by line 02.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); downgraded to stated: its key claim is SKETCH per the round-53 referee of line 02.

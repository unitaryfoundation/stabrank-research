---
id: S35545
aliases: [S35545]
kind: proposition
title: barriers for the triple product - uniform tensoring rules cost ceil(c/2); product decompositions across B1B2 | B3 are only bounded by chi(phi) + ceil(c/2) - 1; the linear-gamma conditional is JP2-to-JP3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0030, S35540]
assumes: []
concludes: []
related: [S34138, S35546, S35548, S33596]
proofs: [attacks/round53-pg/10-triple-product.md]
referees: [attacks/round53-pg/14-referee-10.md]
superseded_by:
tags: [W-state, product, barrier, upper-bound]
lean:
statement_sha: d5e412461559f0da
---

## Statement

(a) Let $\mathcal A=\sum_{i\le\kappa}\lambda_i\mathcal A_i$ with each $\mathcal A_i$ linear and sending stabilizer states to multiples of stabilizer states or to $0$. If $\mathcal A(X)=X\otimes W_c$ for some stabilizer state $X$, then $\kappa\ge\lceil c/2\rceil$.

(b) If $\phi\otimes W_c=\sum_{j\le r}t_j\otimes w_j$ with stabilizer states $t_j$ (on the qubits of $\phi$) and $w_j$ (on $c$ qubits), then $r\ge\chi(\phi)+\lceil c/2\rceil-1$.

(c) With $E^{(1)}_m$ as in S35540: $\chi(W_m\otimes W_m)=O(m)$ iff $\chi(\mathbf 1_{E^{(1)}_m}^{\otimes2})=O(m)$, and in that case $\chi(W_m^{\otimes3})\le m^{1+o(1)}$ iff $\chi(\mathbf 1_{E^{(1)}_m}^{\otimes3})\le m^{1+o(1)}$.

## Description

(a) Contract with $\langle X|$: $\lceil c/2\rceil=\chi(W_c)\le\chi(X\otimes W_c)\le\kappa$ ([[S0030]]). So any rule that produces a decomposition of $W_a\otimes W_b\otimes W_c$ from one of $W_a\otimes W_b$ by a fixed sum of stabilizer maps, valid also at $a=b=1$, gives only the trivial $\chi(W_a\otimes W_b\otimes W_c)\le\lceil c/2\rceil\chi(W_a\otimes W_b)$. A proof that linear $\gamma$ forces near-linear triple rank (S35548) must use the specific hypothetical decompositions.

(b) Sylvester's rank inequality for the rank-one matrix $TW^\top=\phi\otimes W_c$, with $\operatorname{rank}T\ge\chi(\phi)$ and $\operatorname{rank}W\ge\chi(W_c)$ because $\phi$ and $W_c$ lie in the column spans. So counting alone gives only an additive bound in the product class; a superlinear product-class bound would be a product-rank statement of the kind of [[S33596]].

(c) Immediate from S35540(a), (b). It shows the open conditional S35548 has the same shape as its hypothesis: whether failure of JP2 at the linear scale propagates to JP3.

## Evidence

`attacks/round53-pg/10-triple-product.md`, Proposition 1.7.

## History

- 2026-11-22 created in round 53 by line 10.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

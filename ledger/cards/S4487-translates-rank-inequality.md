---
id: S4487
aliases: [S4487]
kind: proposition
title: translate inequality - sum_j 2^(rank of A_j mod 2) >= |supp of Walsh transform of f| for every decomposition; a decomposition of delta_0 has a term of rank >= n - log2 s
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S4480, S4484]
proofs: [attacks/round39-fullsupport/L04-note.md]
referees: [attacks/round39-fullsupport/referee-T08.md]
superseded_by:
tags: [full-support, rank, translates, structure, round39]
lean:
statement_sha: 627cd5e78e1a3855
---

## Statement

Let $f=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$ with $\phi_j(x)=i^{x^TA_jx}$, $x\in\{0,1\}^n$, $A_j$ symmetric integer matrices, and let $\bar A_j=A_j$ mod 2. Then $\sum_{j\le s}2^{\mathrm{rk}_{\mathbb F_2}\bar A_j}\ge|\mathrm{supp}\,\hat f|$, with $\hat f$ the Walsh transform. In particular every decomposition of $\delta_0$ into $s$ phases has a term with $\mathrm{rk}\,\bar A_j\ge n-\log_2s$.

## Description

$\phi(x\oplus u)=\phi(x)\phi(u)(-1)^{x^TAu}$, so the translates of $\phi_j$ lie in $\phi_j$ times the characters in $\mathrm{im}\,\bar A_j$. The translates of $f$ span a space of dimension $|\mathrm{supp}\,\hat f|$.

Translating a decomposition of $\delta_0$ to the layer gives $\mathbf 1^n_1=\sum_jc_j\phi_j\sum_i\phi_j(e_i)(-1)^{x^T\bar A_je_i}$. The inner sum compresses only if columns of $\bar A_j$ repeat or vanish. So the loss $\binom nk$ of the translate bound cannot be removed by low rank of all terms when $s$ is polynomial: only by collisions between different terms, or by not using translates, as in [[S4480]].

Checks: $\tfrac12(1+(-1)^x)$ on one bit, $1+1=2$, equality. $\mathbf 1^2_1$: both sides 2. $\delta_{00}$: $1+4\ge4$.

## Evidence

`attacks/round39-fullsupport/L04-note.md`, Section 7.

## History

- 2026-10-31 created in round 39 by agent L04.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T08.md`): Correct. Translate span equals character span of $\mathrm{supp}\,\hat f$, and (P2) puts it in $\sum_j2^{\mathrm{rk}\bar A_j}$ phases; $\bar A$ includes the diagonal; equality on $i^x$ and $(-1)^{x_1x_2}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

---
id: S3786
aliases: [S3786]
kind: lemma
title: Zero-loss hyperplane split for two phases with equal bilinear form
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100]
assumes: []
concludes: []
related: [S2460, S2466, S2904, S3224]
proofs: [attacks/round35-repair/W2-A-note.md#sec-5, attacks/round31-argon/09-single-flat-l1-code-merging.md]
referees: [attacks/round36-referee/referee-N16.md]
superseded_by:
tags: [round35, single-flat, hyperplane-split]
lean:
statement_sha: 3d3bd7c51a56b65e
---

## Statement

Let $\tau_1,\dots,\tau_M$ be independent Clifford phases on an affine flat $A$, $V$ their span, and suppose $\tau_2=\zeta(-1)^\ell\tau_1$ with $\zeta\in\mu_4$ and $\ell$ a non-constant affine form on $A$. Let $b\in\{0,1\}$ be such that $\tau_1,\tau_3,\dots,\tau_M$ are independent on $H_b=\{\ell=b\}$, and let $e\ge0$ be such that $\varpi^ed\in R^{M-1}$ whenever $d_1\tau_1+\sum_{l\ge3}d_l\tau_l\in R^{H_b}$ on $H_b$. Then $a_{\max}(V)\le e$.

## Description

Successor of S2460(3) and S2466(2). What changed: $\bar e_B(M-1)$ was undefined on the root; here the exponent is that of the given family on the given hyperplane. At $M=7$, $e_B(V|_{H_b})\le6$ gives $a_{\max}(V)\le6$, which is the implication of S2466(2). Its parenthetical on S2465 configurations is dropped: it rests on S2465 Case 3.

Proof: restrict $t\in L_V$ to $H_b$; the combination of $\tau_1,\tau_2$ collapses, $e$ clears the coefficients, and the remainder is an $R$-multiple of the stabilizer state $\tau_1\mathbf 1_{H_{1-b}}\in\Sigma(V)$.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 5.
- `attacks/round31-argon/09-single-flat-l1-code-merging.md`, Proposition 1.3(1).
- `attacks/round35-repair/referee-R02.md`, S2460, S2466.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2460(3), S2466(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N16.md`): Correct. On $H_{1-b}$, $\tau_2=-\xi\tau_1$, so $\varpi^et$ is an $R$-combination of $\tau_1,\tau_l$ ($l\ge3$) and $\phi=\tau_1\mathbf 1_{H_{1-b}}\in\Sigma(V)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.

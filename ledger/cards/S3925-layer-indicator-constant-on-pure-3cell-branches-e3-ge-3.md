---
id: S3925
aliases: [S3925]
kind: theorem
title: Layer indicator is constant on each branch of a full-web 3-cell with third depth at least 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S3750]
assumes: []
concludes: []
related: [S3083, S2402, S3673]
proofs: [attacks/round35-repair/W2-H-note.md#sec-2, attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md#thm-41]
referees: [attacks/round36-referee/referee-N20.md]
superseded_by:
tags: [2-adic, 3-cell, mixed-layer-extinction, successor]
lean:
statement_sha: 2a89ffa566deb8af
---

## Statement

In the setting of S3750 at $e_{\mathrm{sh}}=0$, let $T=\{l_1,l_2,l_3\}\subseteq H_{\mathrm{deep}}$ be normalized with $e_{l_1}=e_{l_2}>e_{l_3}\ge3$, let $\zeta\in\mu_4$, and let
$$\Omega^H:=\{x\notin U_{\le T_*}:\ \{l\in H:x\in A_l\}=T,\ \tau_{l_2}(x)=\zeta\tau_{l_1}(x)\}\ne\emptyset.$$
With $\tilde c$ as in S3750, $\mathbf 1_{\Lambda_k}=\tilde c\,\tau_{l_3}$ on $\Omega^H$. Consequently either $\tilde c=0$ and $\Omega^H\cap\Lambda_k=\emptyset$, or $\tilde c\in\mu_4$, $\Omega^H\subseteq\Lambda_k$, and $\tau_{l_1},\tau_{l_2},\tau_{l_3}$ are constant on $\Omega^H$.

## Description

Successor of S3083, stating route 40 Theorem 4.1(1)-(2) on the full-web cell $C_T^H$. It removes the co-lock hypothesis of S2402(3): for $e_{l_3}\ge3$ no branch of a full-web 3-cell is mixed.

What was wrong with S3083. Clause 2 says that at $\delta\ge2$ every off-layer point has $\Phi=-\bar\zeta_{12}$ and that $\mathbf 1_{\Lambda_k}=0$ on that branch. False: $c=(\varpi^{-6},\varpi^{-6}(1+\varpi^3-\varpi^6),\varpi^{-3})$, $\tau_2=-\tau_1$, $\tau_3=\tau_1=1$ at $x\in\Lambda_k$ has sum $1$ on that branch, and point padding makes it an exact decomposition (`attacks/round35-repair/referee-R14.md`). The route keeps this pure in-layer case. S3083 also rests on S3081(2).

What changed. Only the dichotomy survives, and it is stated branch by branch. The hypothesis is on the full web: no piece of $H$ outside $T$ is active, which is what makes the sum equal $\mathbf 1_{\Lambda_k}$ and not merely lie in $R$. At $e_{\mathrm{cut}}=2$, a point of a branch of S3920 may carry pieces of depth $\le2$, so this card does not apply to it directly.

Proof. On $\Omega^H$ no piece of $L$ or of $H\setminus T$ is active, so $\sum_jc_{l_j}\tau_{l_j}=\mathbf 1_{\Lambda_k}$; S3750 gives $\tilde c\,\tau_{l_3}$. If $\tilde c\ne0$ every value is non-zero, hence $1$, so $\tau_{l_3}=\tilde c^{-1}$ is constant.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 2.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3083.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N20.md`): Correct. On $\Omega^H$ the three-term sum equals $\mathbf 1_{\Lambda_k}$ and $\Omega^H\subseteq\Omega_{T,\zeta}$; S3750 gives the formula and the dichotomy is immediate. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

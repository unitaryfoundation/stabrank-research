---
id: S3930
aliases: [S3930]
kind: lemma
title: Hulls of the two odd branches of a gap-one 3-cell are disjoint, separated by the parity of the third phase
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2680, S3920, S3927]
assumes: []
concludes: []
related: [S3087, S2802, S3321, S3666]
proofs: [attacks/round35-repair/W2-H-note.md#sec-4]
referees: [attacks/round36-referee/referee-N20.md]
superseded_by:
tags: [2-adic, 3-cell, parity-separation, hull, successor]
lean:
statement_sha: f1d3c2d9165fd01c
---

## Statement

In the setting of S3920, let $(T,\zeta)$ and $(T,\zeta')$ be branches with $\zeta\ne\zeta'$, and write $\tau_l=i^{\tilde\lambda_l}(-1)^{\tilde q_l}$ with $\tilde\lambda_l$ affine as in S2680. Then $\{\zeta,\zeta'\}=\{i,-i\}$, the affine form $\tilde\lambda_{l_3}-\tilde\lambda_{l_1}$ on $A_T$ is $0$ on $F(T,i)$ and $1$ on $F(T,-i)$, and $F(T,i)\cap F(T,-i)=\emptyset$.

## Description

Successor of S3087 clause 2 and the corrected form of route 40 Theorem 8.1(2).

What was wrong. S3087(2) says the flat $F_*(T)$ is disjoint from every $A_l$ with $l\notin T$. That amounts to $\Omega_T^\circ$ being a flat; S2802 and route Theorem 8.1(2) give only $F\cap F'\subseteq\mathrm{Ov}_4(H_{\mathrm{deep}})$ for $T\ne T'$, which is a trivial inclusion. For one $T$ the route needs its two odd branches separated, and proves that only for $e_{l_3}\ge e_{\mathrm{cut}}+3$, through the lock of $\tau_{l_3}$ (`attacks/round35-repair/referee-R15.md`).

What changed. The boundary case $e_{l_3}=e_{\mathrm{cut}}+2$ is covered. It is the only other case, since gap one and $e_{l_1}\ge e_{\mathrm{cut}}+3$ give $e_{l_3}\ge e_{\mathrm{cut}}+2$. No lock of $\tau_{l_3}$ is needed there, only its parity.

Proof. Set $e_3=e_{l_3}$. Then $\varpi^{e_3}(c_{l_1}+ic_{l_2})\equiv1$ and $\varpi^{e_3}(c_{l_1}-ic_{l_2})\equiv i\pmod{\varpi^2R}$, as in S3923. Scaling the 3-term congruence of S2240(1) by $\varpi^{e_3}\overline{\tau_{l_1}(x)}$ and reducing mod $\varpi^2$ gives $\tau_{l_3}\overline{\tau_{l_1}}\in\{\pm1\}$ on $\Omega_{T,i}$ and $\in\{\pm i\}$ on $\Omega_{T,-i}$. So the affine form is constant on each $\Omega$, hence on each hull.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 4.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3087 clause 2.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N20.md`): Correct. The congruence mod $\varpi^2$ holds at $e_3=e_{\mathrm{cut}}+2$, and the parity of $\tau_{l_3}\overline{\tau_{l_1}}$ separates branches and hulls. S3923 is cited but not listed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

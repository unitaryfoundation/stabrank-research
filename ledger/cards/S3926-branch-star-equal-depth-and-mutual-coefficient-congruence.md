---
id: S3926
aliases: [S3926]
kind: proposition
title: Third pieces of one branch star have equal depth and are congruent modulo the shallow module
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3750]
assumes: []
concludes: []
related: [S3084, S3085, S3086, S3924]
proofs: [attacks/round35-repair/W2-H-note.md#sec-2, attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md#thm-51]
referees: [attacks/round36-referee/referee-N18.md]
superseded_by:
tags: [2-adic, 3-cell, branch-star, coefficient-collapse, successor]
lean:
statement_sha: d7874ccffde581be
---

## Statement

In the setting of S3750, fix normalized $l_1\ne l_2\in H_{\mathrm{deep}}$ of equal depth $e_1$ and $\zeta\in\mu_4$. Let $\mathcal S_\zeta(l_1,l_2)$ be the set of normalized $l_3\in H_{\mathrm{deep}}\setminus\{l_1,l_2\}$ with $e_{\mathrm{sh}}+3\le e_{l_3}<e_1$ and $\Omega_{\{l_1,l_2,l_3\},\zeta}\ne\emptyset$. Then for all $l_3,l_3'\in\mathcal S_\zeta(l_1,l_2)$,
$$e_{l_3}=e_{l_3'}=-v_\varpi(c_{l_1}+\zeta c_{l_2}),\qquad c_{l_3}-c_{l_3'}\in\varpi^{-e_{\mathrm{sh}}}R.$$

## Description

Successor of S3084, stating route 40 Theorem 5.1(1). All third pieces of a branch star have one $\eta$, because S3750 defines $\eta$ from $c_{l_1}+\zeta c_{l_2}$ and the common depth alone. Subtracting the two coefficient locks gives the congruence, whether or not $A_{l_3}$ and $A_{l_3'}$ meet.

What was wrong with S3084. Clause 2 has no normalization: with $(c_3',\tau_3')=(-c_3,-\tau_3)$ the card's star contains both, and $c_3-c_3'=2c_3$ has valuation $2-e_3$. Clause 3, "any root shift", is false at $d_{l_1}=d_{l_2}=0$; it needs $c'_{l_1}+\zeta_bc'_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$, which is S3085(1). See `attacks/round35-repair/referee-R14.md`.

What changed. Stars consist of normalized pieces and are defined by all points of the branch, not only off-layer points. Clause 3 is dropped, as S3085(1) holds its true form. The route's dual lock across two leader pairs is one subtraction with no user, so it gets no card.

This card also provides the star $\mathcal S_\zeta$ for the sealed S3085, S3086, which speak of branch stars: read $\mathcal S_b$ there as $\mathcal S_\zeta$ here.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 2.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3084.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N18.md`): Correct. Unit clause of S3750 fixes the depth, so $\eta$ is common; subtracting the two $\tilde c$ gives the congruence. Third pieces are sealed as normalized. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

---
id: S4561
aliases: [S4561]
kind: lemma
title: Gram matrix averages over a partition - adding independent variables to a list never lowers lambda_min, Schur for phases
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: []
assumes: []
concludes: []
related: [S4452, S4453, S4461]
proofs: [attacks/round40-conditioning/M03-note.md]
referees: [attacks/round40-conditioning/referee-U05.md]
superseded_by:
tags: [gram, conditioning, hadamard-product, round40]
lean:
statement_sha: 0f9a591a93f4068c
---

## Statement

(1) Let $\Omega=\bigsqcup_aA_a$ be a finite probability space with $\mu_a=\mu(A_a)>0$, $\phi_1,\dots,\phi_s$ functions on $\Omega$, $G$ their Gram matrix and $G_a$ their Gram matrix under the conditional measure on $A_a$. Then $G=\sum_a\mu_aG_a$, $\lambda_{\min}(G)\ge\sum_a\mu_a\lambda_{\min}(G_a)$, and if $G$ is positive definite then for all $v\in\mathbb C^s$,
$$\frac1{v^*G^{-1}v}\ge\sum_{a:\,G_a\succ0}\frac{\mu_a}{v^*G_a^{-1}v}.$$
(2) Let $\Omega=\Omega_1\times\Omega_2$ with product measure, $\alpha_j$ functions on $\Omega_1$, $\beta_j$ unimodular functions on $\Omega_2$. Then the Gram matrix of $(\alpha_j\otimes\beta_j)_j$ has least eigenvalue at least that of $(\alpha_j)_j$.

## Description

Clause (2) is Schur's inequality for the Hadamard product of Gram matrices: extra independent variables are free as long as the list stays distinct without them. So in a product family the cost of a coordinate is paid only at collisions, and every coordinate that does not separate new terms can be dropped; at most $s-1$ coordinates matter. The peak form with $K^\infty(G)=\max_{|\tau_j|=1}\tau^*G^{-1}\tau$ gains nothing, since $\lambda_{\min}(G)^{-1}\le K^\infty\le s\lambda_{\min}(G)^{-1}$, and by S4461 this is a property of the list. Proof of (1): $c^*G_ac\ge|v^*c|^2/(v^*G_a^{-1}v)$ and sum. Proof of (2): fibres over $\Omega_2$ have Gram matrix $D^*G^\alpha D$ with $D$ diagonal unitary.

## Evidence

`attacks/round40-conditioning/M03-note.md`, Section 2, Lemma 2.1, Corollary 2.2, Remark 2.3.

## History

- 2026-10-31 created in round 40 by agent M03.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U05.md`): Minor. Clause (2) is Schur. Clause (1) holds for $v\ne0$; at $v=0$ the displayed $1/0$ must be read as $+\infty$. Nothing else needed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

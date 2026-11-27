---
id: S4562
aliases: [S4562]
kind: theorem
title: Robust gluing across a separator - L adds, K is clique sum minus separator, up to the conditional correlation
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4460, S4560]
assumes: []
concludes: []
related: [S4451, S4452, S4464]
proofs: [attacks/round40-conditioning/M03-note.md]
referees: [attacks/round40-conditioning/referee-U05.md]
superseded_by:
tags: [gluing, separator, conditioning, graphical-model, round40]
lean:
statement_sha: c36a4e501a43692b
---

## Statement

Let $(\phi_j)_{j\in I}$ be unit vectors in a Hilbert space with Gram matrix $G$, $I=I_1\cup I_2$, $A=I_1\cap I_2$, $I_i^*=I_i\setminus A$, $G_i=G|_{I_i}$ positive definite, $G_A=G|_A$, $L_i=\lambda_{\min}(G_i)^{-1}$, and $N_H(w)=w^*H^{-1}w$ with $N=0$ on the empty index set. Let $E$ be the $I_1^*\times I_2^*$ matrix $E_{jk}=G_{jk}-G_{jA}G_A^{-1}G_{Ak}$ ($E_{jk}=G_{jk}$ if $A=\emptyset$). If $\theta:=(L_1+L_2)\|E\|_{\mathrm{op}}<1$, then $G$ is positive definite, $\lambda_{\min}(G)^{-1}\le(L_1+L_2)/(1-\theta)$, and for all $v\in\mathbb C^I$,
$$N_G(v)\le\frac{N_{G_1}(v|_{I_1})+N_{G_2}(v|_{I_2})-N_{G_A}(v|_A)}{1-\theta},$$
with equality when $E=0$. In particular, for unimodular functions with $E=0$, $K_{V_1+V_2}=K_{V_1}+K_{V_2}-K_{V_A}$ pointwise, where $V_i=\mathrm{span}(\phi_j)_{j\in I_i}$ and $V_A=\mathrm{span}(\phi_j)_{j\in A}$.

## Description

Extends S4451(1) from independent blocks to any separator in Hilbert space: no variables appear and $A$ may have any size. $E_{jk}=\langle P\phi_j,P\phi_k\rangle$ with $P$ the projection off the span of $A$, and for $A=\{\alpha\}$ it is the covariance of $\phi_j\bar\alpha$ and $\phi_k\bar\alpha$. $E=0$ says $A$ separates in the zero pattern of $G^{-1}$, as in a Gaussian graphical model, so on a junction tree $K$ is the sum over cliques minus the sum over separators. Proof: form the abstract orthogonal sum $V_A\oplus W_1\oplus W_2$, $W_i$ the complement of $V_A$ in the span of $I_i$. Its Gram matrix $G^0$ differs from $G$ by $E$. A coefficient computation gives $\lambda_{\min}(G^0)^{-1}\le L_1+L_2$, additive where S4460(f) would need near-orthogonality of ill-conditioned spans, and squared norms of a functional add over the sum. S4560(1) finishes.

## Evidence

`attacks/round40-conditioning/M03-note.md`, Section 3, Proposition 3.1, Theorems 3.2, 3.3. Checks: path on three vertices ($L\le4$, true $2.457$, $N=7$), two glued copies of S4532 ($K(0)=127$), $s=2$ with $A=\emptyset$. The tower has no separator.

## History

- 2026-10-31 created in round 40 by agent M03.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U05.md`): Correct. $G-G^0$ is exactly $E$ and its adjoint. Additivity of $L$ and $N$ reconfirmed by the independent identity $(G^0)^{-1}=[G_1^{-1}]+[G_2^{-1}]-[G_A^{-1}]$. S4560(1) closes it. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.

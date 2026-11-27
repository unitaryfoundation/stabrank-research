---
id: S4560
aliases: [S4560]
kind: lemma
title: Gram comparison and rank truncation - lambda_min and the peak depend only on pairs of rank at most about 2 log2(s L), with no scale gap
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S3505, S4460]
assumes: []
concludes: []
related: [S4450, S4457, S4509, S4461]
proofs: [attacks/round40-conditioning/M03-note.md]
referees: [attacks/round40-conditioning/referee-U05.md]
superseded_by:
tags: [gram, conditioning, comparison, truncation, round40]
lean:
statement_sha: fae34c2739dc8b2d
---

## Statement

(1) Let $G,G^0$ be Hermitian $s\times s$ matrices, $G^0$ positive definite, $0\le\theta<1$, and $\|G-G^0\|_{\mathrm{op}}\le\theta\lambda_{\min}(G^0)$. Then $G\succeq(1-\theta)G^0$. Hence $\lambda_{\min}(G)\ge(1-\theta)\lambda_{\min}(G^0)$ and $v^*G^{-1}v\le(1-\theta)^{-1}v^*(G^0)^{-1}v$ for all $v\in\mathbb C^s$.

(2) Let $\phi_1,\dots,\phi_s$ be $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ with symmetric forms $M_j$ and Gram matrix $G$, $R\ge0$, and let $G^{(R)}$ agree with $G$ at pairs with $\mathrm{rk}(M_j+M_k)\le R$ and vanish elsewhere. If $G^{(R)}$ is positive definite and $\lambda_{\min}(G^{(R)})\ge2s2^{-R/2}$, then $\lambda_{\min}(G)\ge\frac12\lambda_{\min}(G^{(R)})$, and for every $x$, $K_{\mathrm{span}(\phi_j)}(x)\le2\,\overline{\phi(x)}^{\,*}(G^{(R)})^{-1}\overline{\phi(x)}$, where $\phi(x)=(\phi_j(x))_j$.

## Description

$G^0$ need not come from the same space or from functions. So dimension and saturation of the hull are invisible above rank scale $R\approx2\log_2(s/\lambda)$. Clause (2) asks for no gap between rank scales and no clusters, which is why the cost of S4457 does not arise: the tail of $G$ is discarded instead of separating clusters. Proof of (1): $G^0-G\preceq\theta\lambda_{\min}(G^0)I\preceq\theta G^0$. Proof of (2): an entry dropped has modulus below $2^{-R/2}$ by S3505 at $J=[n]$, so the row sum bound gives norm at most $s2^{-R/2}$; the peak is S4460(a),(c).

## Evidence

`attacks/round40-conditioning/M03-note.md`, Section 1, Lemma 1.1, Corollary 1.2, with checks at $s=1,2$ and the gadget of S4532.

## History

- 2026-10-31 created in round 40 by agent M03.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U05.md`): Correct. (1) is the order argument. (2): diagonal kept, dropped entries below $2^{-R/2}$ by S3505(3) at $J=[n]$ after a character, row sum, $\theta=\frac12$, peak by S4460(a),(c). All rechecked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.

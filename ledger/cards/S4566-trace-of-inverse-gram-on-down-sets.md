---
id: S4566
aliases: [S4566]
kind: proposition
title: Exact trace of the inverse Gram matrix on down-sets of product phases, giving lambda_min at least s^(-log2(1+gamma))
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: []
assumes: []
concludes: []
related: [S4460, S4464, S4564, S0046]
proofs: [attacks/round40-conditioning/M03-note.md]
referees: [attacks/round40-conditioning/referee-U06.md]
superseded_by:
tags: [gram, conditioning, down-set, tower, round40]
lean:
statement_sha: 8f9edd866a914e70
---

## Statement

Let $p_1,\dots,p_m$ be unimodular functions on independent spaces with $\eta_i=|\mathbb Ep_i|<1$, $\gamma_i=(1+\eta_i^2)/(1-\eta_i^2)\le\gamma$, let $\Delta\subseteq2^{[m]}$ be a nonempty down-set with $|\Delta|=s$, $\phi_T=\prod_{i\in T}p_i$, and $G$ the Gram matrix of $(\phi_T)_{T\in\Delta}$. Then
$$\lambda_{\min}(G)^{-1}\le\mathrm{tr}\,G^{-1}=\sum_{U\in\Delta}\prod_{i\in U}\gamma_i\le s^{\log_2(1+\gamma)}.$$
At $\eta_i=\frac12$ the exponent is $\log_2\frac83<1.42$.

## Description

The conditioning companion of S4464, which gives the peak. In the setting of the phases of S4464(2), with its $\kappa$, the two sums have the same shape with $\kappa(p_i)$ for $\gamma_i$. Conditioning of a down-set is polynomial with exponent below $\frac32$ for means $\frac12$, so these lists satisfy the Dicke line of round 40 directly. Proof: the $u_U=\prod_{i\in U}(p_i-m_i)/\sigma_i$ are orthonormal, $\sigma_i^2=1-\eta_i^2$, and $u_U=\prod_{i\in U}\sigma_i^{-1}\sum_{T\subseteq U}\prod_{i\in U\setminus T}(-m_i)\,\phi_T$ stays in $\Delta$; the trace is the squared Frobenius norm of this transition. For the count, split on a coordinate into $\Delta_1\subseteq\Delta_0$ and use $(1+y)^\beta-y^\beta\ge2^\beta-1$ for $y\ge1$, $\beta\ge1$.

## Evidence

`attacks/round40-conditioning/M03-note.md`, Section 4, Proposition 4.4. Check: tower, $\mathrm{tr}\,G^{-1}=(8/3)^m$, true $\lambda_{\min}^{-1}=2^m$.

## History

- 2026-10-31 created in round 40 by agent M03.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U06.md`): Correct. $\bar AGA^T=I$ gives $\mathrm{tr}\,G^{-1}=\lVert A\rVert_F^2=\sum_U\prod_{i\in U}\gamma_i$. Count: $\Delta_1\subseteq\Delta_0$, $\psi(1)=0$, $\psi'\ge0$, $\beta\ge1$. Checked at $m=1$, star, tower. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

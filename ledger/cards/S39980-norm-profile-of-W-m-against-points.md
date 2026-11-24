---
id: S39980
aliases: [S39980]
kind: proposition
title: norm profile of W_m against points - peak 2^m/m, full-support fidelity m 2^(-m), full-support and Clifford extent at most sqrt(m), so every scalar is at most its value on a point of m bits
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004, S2302, S2303, S4460]
assumes: []
concludes: []
related: [S39981, S39982, S39601, S39600, S4483]
proofs: [attacks/round61-gain/03-many-flats-norm.md]
referees: [attacks/round61-gain/07-referee-03.md]
superseded_by:
tags: [full-support, W-state, norm-based, extent, peak, uncertainty-principle, round61]
lean:
statement_sha: d9451960468398cc
---

## Statement

On $\mathbb F_2^n$ let $\mathcal P_n$ be the $\mathbb Z_4$-quadratic phases, $\mathbb E$ the uniform average, and for $g\ne0$: $P(g)=\|g\|_\infty^2/\mathbb E|g|^2$; $F_{\rm fs}(g)=\max_{\varphi\in\mathcal P_n}|\mathbb E\bar\varphi g|^2/\mathbb E|g|^2$; $\Lambda_{\rm fs}(g)=\min\{\sum_j|c_j|:g=\sum_jc_j\varphi_j,\ \varphi_j\in\mathcal P_n\}$; $R_{\rm fs}(g)=\Lambda_{\rm fs}(g)^2/\mathbb E|g|^2$; $R_C(g)=\Lambda_C(\mathrm{diag}\,g)^2/\mathbb E|g|^2$ with $\Lambda_C$ as in S2302; $R_{\rm W}(g)=(\sum_z|\hat g(z)|)^2/\mathbb E|g|^2$ for $g=\sum_z\hat g(z)(-1)^{z\cdot x}$. Let $W_m=\sum_{i\le m}\delta_{e_i}$, $\delta^{(c)}_0$ the point indicator on $c$ bits and $\delta^{(c)}_0\otimes\mathbf 1$ its pullback to $\mathbb F_2^m$ ($1\le c\le m$). Then:
(a) $P(W_m)=2^m/m$ and $P(\delta^{(c)}_0\otimes\mathbf 1)=2^c$;
(b) $F_{\rm fs}(W_m)=m2^{-m}$ and $F_{\rm fs}(\delta^{(c)}_0\otimes\mathbf 1)=2^{-c}$;
(c) $\Lambda_C(\mathrm{diag}\,W_m)\le\Lambda_{\rm fs}(W_m)\le\sum_z|\hat W_m(z)|=\mathbb E_z|m-2|z||\le\sqrt m$, hence $R_C(W_m)\le R_{\rm fs}(W_m)\le2^m$ and $R_{\rm W}(W_m)\le2^m$;
(d) $\Lambda_C(\mathrm{diag}\,\delta^{(m)}_0)=\Lambda_{\rm fs}(\delta^{(m)}_0)=\sum_z|\hat\delta^{(m)}_0(z)|=1$, so $R_C=R_{\rm fs}=R_{\rm W}=2^m$ at $\delta^{(m)}_0$.

## Description

NORM-BASED. The exact sense of "for Sinha–Lovitz the ball is weaker than a point": in every scalar above, $W_m$ is no larger than a point on $\lceil m-\log_2m\rceil$ bits (peak, fidelity) or on $m$ bits (the three extent ratios). Sinha–Lovitz bound $R_C$ by $\mathcal B(s)$ (S2302, S2303) and read off the peak through $\|g\|_\infty\le\Lambda_C$.

Proofs. (a), (b): direct; for (b) $|\mathbb E\bar\varphi W|=2^{-m}|\sum_i\bar\varphi(e_i)|\le m2^{-m}$, equality at $\varphi=1$. (c): $\hat W(z)=2^{-m}(m-2|z|)$, characters are phases, $\mathbb E|S_m|\le(\mathbb ES_m^2)^{1/2}$ for a sum $S_m$ of $m$ signs; phases are diagonal Cliffords (S2303 Description), so $\Lambda_C\le\Lambda_{\rm fs}$. (d): $\delta_0=2^{-n}\sum_z(-1)^{z\cdot x}$ gives $\le1$; $\Lambda_C\ge\|\cdot\|_{\rm op}=1$ and $\Lambda_{\rm fs}\ge\|\cdot\|_\infty=1$ by the triangle inequality.

Not claimed: any lower bound on $\Lambda_{\rm fs}(W_m)$ beyond $1$. The input to the barrier S39981 is only the upper bounds.

## Evidence

`attacks/round61-gain/03-many-flats-norm.md` §1.1 (Claim 1).

## History

- 2026-11-23 created in round 61 by line 03.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/07-referee-03.md (fixes listed there).

---
id: S39406
aliases: [S39406]
kind: theorem
title: reduction - QUP_gamma (S39404) and CMP_abs (S39405) imply chi(W_m^(J(m))) >= m^(2+eps) for large m, hence the goal S0023 through the height lemma S38018
status: refereed
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S39400, S39401, S38018]
assumes: [S39404, S39405]
concludes: [S0023]
related: [S39403, S39408, S38253, S0302]
proofs: [attacks/round60-skeleton-uncertainty/01-formulation.md]
referees: [attacks/round60-skeleton-uncertainty/06-referee-01.md]
superseded_by:
tags: [reduction, W-tower, uncertainty-principle, round60]
lean:
statement_sha: 0ba06dfb0ee31ca3
---

## Statement

If [[S39404]] holds (with some $\gamma<\frac12$, $C$) and [[S39405]] holds, then [[S0023]] holds. More precisely, for every $\epsilon\in(0,\epsilon_1]$ with $(2+\epsilon)\gamma<1$ and $J$ as in S39405 for this $\epsilon$, $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ for all large $m$.

## Description

Proof. By [[S39401]], $\mathrm{def}_D(g)<A(\mathrm{ph}_D(g))+1$ and $\mathrm{ph}_D\le K^D_{\rm eff}$; by S39404 and S39401, $A(s)\le U(s)\le Cs^\gamma$. Fix $\epsilon\le\epsilon_1$ with $(2+\epsilon)\gamma<1$ and take $\eta,J,\zeta,m_0$ from S39405. If a decomposition $T$ of $W_m^{\otimes J(m)}$ had $|T|<m^{2+\epsilon}$, its domain $D$ would give
$$m\le\mathrm{def}_D<A(K^D_{\rm eff}(T))+1\le C\,(m^{\zeta(m)}|T|)^\gamma+1<C\,m^{(2+\epsilon+\zeta(m))\gamma}+1,$$
which is false for large $m$. Hence $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ with $J(m)\le m^\eta$, $\eta<\frac\epsilon2$, and the height lemma [[S38018]] gives S0023.

The exponent. With compression $K_{\rm eff}\le|T|^a$ the same chain needs $(2+\epsilon)\gamma a<1$. **The exponent needed is $\gamma<\frac1{2a}$**: $\gamma<\frac12$ at $a=1+o(1)$. At $\gamma=\frac12$ ([[S2303]]) the chain fails, which is the cap [[S38253]](ii). Neither hypothesis suffices alone. QUP without compression bounds phase counts, not $\chi$ ([[S39403]](a),(b)); CMP with $\gamma=\frac12$ fails as just said.

## Evidence

`attacks/round60-skeleton-uncertainty/01-formulation.md` §1.6.

## History

- 2026-11-23 created in round 60 by line 01 (formulation).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/06-referee-01.md (fixes listed there).

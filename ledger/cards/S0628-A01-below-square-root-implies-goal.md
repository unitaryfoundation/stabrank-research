---
id: S0628
aliases: [S0628]
kind: theorem
title: S0627 (A_01(M) <= C M^theta, theta < 1/2) implies chi(T^m) >= m^alpha for every alpha < 1/theta, hence the goal
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0585, S0626, S0623, S0302, S0303]
assumes: [S0627]
concludes: [S0622, S0023]
related: [S0587, S0386, S0426, S0630]
proofs: [attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [exact, 2-adic, exchange, 0/1-target, reduction, general-k]
lean:
statement_sha: 780607338bae0531
---

## Statement

If $A_{01}(M)\le CM^\theta$ for all $M$ with constants $C$ and $\theta<\frac12$ ([[S0627]]), then for every integer $k>\frac2{1-2\theta}$ and every $\epsilon<\frac{k-2-2k\theta}{1+k\theta}$, $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$ ([[S0622]]); and $\chi(T^{\otimes m})\ge m^{\alpha}$ for every $\alpha<1/\theta$ (every $\alpha$ if $\theta=0$) and all large $m$, so [[S0023]] holds.

## Description

Corollary of [[S0626]]: $k>2/(1-2\theta)$ means $\theta<\frac12-\frac1k$ (and forces $k\ge3$), and $\sup_kk/(1+k\theta)=1/\theta$; transfer by [[S0623]]/[[S0303]]. So any sub-square-root growth law for the exchange depth of $0/1$ targets proves the goal, and its exponent controls the $T$-exponent: $\theta$ gives $1/\theta$. A subpolynomial law $A_{01}(M)=M^{o(1)}$ gives $\chi(T^{\otimes m})=m^{\omega(1)}$.

## Evidence

`attacks/round29-depth/01-general-k.md` §4, Corollaries 4.1, 4.2.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §5). The Statement correctly separates the two quantifiers: each $k>2/(1-2\theta)$ gives [[S0622]] with $\epsilon<\frac{k-2-2k\theta}{1+k\theta}$, and $\alpha<1/\theta$ is reached by letting $k$ grow ($k/(1+k\theta)\uparrow1/\theta$), not at a single $k$. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.

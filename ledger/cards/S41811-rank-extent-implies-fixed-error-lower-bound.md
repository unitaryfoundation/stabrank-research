---
id: S41811
aliases: [S41811]
kind: theorem
title: A sub-square-root rank-extent bound implies superquadratic fixed-error T rank
status: refereed
priority: normal
date: 2026-11-27
round: attacks/round65-exponent
uses: [S0001, S0040, S2301, S4550]
assumes: [S39565]
concludes: [S41800]
related: [S2305, S39566]
proofs: [attacks/round31-argon/01-sinha-lovitz-mod3-lit.md, attacks/round40-conditioning/M02-note.md]
referees: [attacks/auto-S41811-referee/01-referee-S41811.md]
tags: [extent, T-state, approximate-rank, reduction]
statement_sha: 832b47ea2fdb9198
---

## Statement

Assume [[S39565]], so the stabilizer extent of every unit vector of stabilizer rank at most $t$ is bounded by $2^{Ct^\gamma}$ for constants $C>0$ and $0<\gamma<1/2$. Then, for every $n\ge1$ and $0\le\delta<1$,
$$
 C\,\chi_\delta(T^{\otimes n})^\gamma
 \;\ge\; n\log_2(4-2\sqrt 2)+\log_2(1-\delta^2).
$$
At any fixed error this gives $\chi_\delta(T^{\otimes n})=\Omega_\delta(n^{1/\gamma})$ and hence [[S41800]].

## Description

Let $t=\chi_\delta(T^{\otimes n})$ and let $V$ be a span of $t$ stabilizer states with capture at least $1-\delta^2$ ([[S0040]]). The unit vector $v=P_VT^{\otimes n}/\|P_VT^{\otimes n}\|$ has rank at most $t$, and $|\langle T^{\otimes n},v\rangle|^2$ equals the capture. For every decomposition $v=\sum_i c_is_i$ into unit stabilizer states, the triangle inequality gives
$$
 |\langle T^{\otimes n},v\rangle|^2\le F^n\Big(\sum_i|c_i|\Big)^2,
 \qquad F=\cos^2(\pi/8).
$$
Here $F^n$ is the largest squared overlap with one stabilizer state by [[S4550]]. Taking the infimum over decompositions gives $1-\delta^2\le F^n\xi(v)\le F^n2^{Ct^\gamma}$. Take base-two logarithms and use $1/F=4-2\sqrt2$. If [[S39565]] supplies a nonpositive exponent, enlarging it to any $\gamma\in(0,1/2)$ preserves the hypothesis for $t\ge1$. For fixed $\delta$ one may take any $0<\epsilon<1/\gamma-2$ in [[S41800]].

## Evidence

This applies the projection argument in [[S2305]] (round 31, Section 5) with the hypothetical extent bound [[S39565]] in place of its unconditional estimate. [[S39566]] gives the exact-rank case.

## History

- 2026-11-27 Recorded the fixed-error extension mentioned in round 60.
- 2026-12-01 referee (`attacks/auto-S41811-referee/01-referee-S41811.md`): Correct. All seven steps checked against S0040, S2301, S4550 and S39565; $1/\cos^2(\pi/8)=4-2\sqrt2$ recomputed; the passage from S39565 as stated to $C>0$, $0<\gamma<\frac12$ written out in the report. Status set to refereed; `ledger/build.py` not yet re-run.

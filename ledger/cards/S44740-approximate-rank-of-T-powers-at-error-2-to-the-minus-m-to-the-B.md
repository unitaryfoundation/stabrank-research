---
id: S44740
aliases: [S44740]
kind: theorem
title: approximate rank of T powers at error 2^(-m^B) - a span of R < chi(T^m) stabilizer states is at distance at least 2^(-m/2) (R+1)^(-2) R^(-R) from T^m, so chi at error 2^(-m^B) is at least m^B / (2B log2 m) for B > 1, superquadratic for B > 2
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S41800-error-ladder
uses: [S0001, S0040, S41570, S41585]
assumes: []
concludes: []
related: [S41800, S43620, S41579, S41583, S4552, S44741, S44743]
proofs: [attacks/auto-S41800-error-ladder/README.md#01-ladder]
referees: [attacks/auto-S41800-error-ladder/referees.md#02-referee-s44740]
superseded_by:
tags: [T-state, lower-bound, approximate-rank, integrality, error-ladder]
lean:
statement_sha: bcbab337b8204153
---

## Statement

Let $T^{\otimes m}$ be the unit vector $2^{-m/2}\sum_{x\in\mathbb F_2^m}e^{i\pi|x|/4}|x\rangle$, and $\chi_\delta$ the approximate stabilizer rank of [[S0040]].
1. Let $m\ge1$ and let $R\ge1$ be an integer with $\chi(T^{\otimes m})>R$. Every span $W$ of at most $R$ stabilizer states on $m$ qubits satisfies $\mathrm{dist}(T^{\otimes m},W)\ge2^{-m/2}(R+1)^{-2}R^{-R}$. Consequently $\chi_\delta(T^{\otimes m})\ge R+1$ for every $0\le\delta<2^{-m/2}(R+1)^{-2}R^{-R}$.
2. For every $B>1$ and all sufficiently large $m$, $\chi_{2^{-m^B}}(T^{\otimes m})\ge m^B/(2B\log_2m)$.
3. For every $B>2$ and every $0<\epsilon<B-2$, $\chi_{2^{-m^B}}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$.

## Description

The bottom of the error ladder below the goal [[S41800]]. Superquadratic approximate rank is a theorem at every error $2^{-m^B}$ with $B>2$. At $B=2$ the bound is $m^2/(4\log_2m)$, the same order as the chain theorem [[S4552]], which holds at every fixed error. So $2^{-m^2}$ is the error at which the two known methods meet, and the first open rung is [[S44741]].

Proof (`01-ladder.md`, Proposition 1 and Corollary 2). Scale stabilizer states to functions with values in $\{0,\pm1,\pm i\}$ and apply the integrality bound [[S41585]](2) on the whole cube: an element $g$ of the span has $\max_x|g(x)-\tau_m(x)|\ge(D+1)^{-2}D^{-D}$ with $D\le R$. The Euclidean distance is at least $2^{-m/2}$ times the largest pointwise error. Part 2 takes $R=\lceil m^B/(2B\log_2m)\rceil-1$ and uses the exact exponential bound [[S41570]] for $\chi(T^{\otimes m})>R$.

Part 1 uses only [[S41585]]. Parts 2 and 3 also use [[S41570]], so they stand on the Liu and Zhou chain under that card.

Part 1 sharpens [[S41579]], whose distance bound is $2^{-m(R+1)}$ and which gives superquadratic rank only for $B>3$. The new bound is the larger one whenever $\log_2(R+1)\le m/2$, and it is the smaller one at $m=R=1$. That the two cards together give distance $2^{-O(R\log R)}$ is noted in the Description of [[S41583]], and the $\ell_2$ bound itself is in the parenthesis of Proposition 4.2 of `attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md`. Neither was carded, and neither states the consequence for $\chi_\delta$.

Not a new technique: it is the exact bound [[S41570]] read at an error below the integrality gap.

## Evidence

`attacks/auto-S41800-error-ladder/README.md#01-ladder`.

## History

- 2026-12-03 created in the owner's session (claim S41800, pull request 142; ids S44540 to S44579 at the time), status proved.
- 2026-12-03 refereed by a fresh-context referee (`attacks/auto-S41800-error-ladder/referees.md#02-referee-s44740`): Correct. The referee found one false sentence outside the Statement: the proof's remark and this Description said the bound of part 1 beats that of [[S41579]] as soon as $\log_2R<m$, which fails at $m=R=1$. Both were corrected. Its suggestions were applied ($D\ge1$ and monotonicity in $D$ spelled out; which parts use [[S41570]]; the pointer to round 64). It did not re-check [[S41570]]. Status refereed.
- 2026-12-03 renumbered from S44540 to S44740 by the coordinator. Pull requests 141 and 142 were merged with the same four ids S44540 to S44543, and the build rejected the duplicates; pull request 141 has the lower number and keeps them. The Statement is unchanged. The referee report was written against the old id.

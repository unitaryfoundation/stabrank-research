---
id: S36060
aliases: [S36060]
kind: proposition
title: layer-1 giant webs, corrected - W_m is one full term on the odd vectors minus at most m ceil(log2 m) unit-avoiding flats; the sieve-pair form has exactly two terms on weight 1 only for m >= 3
status: proved
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S34343]
assumes: []
concludes: []
related: [S34342, S34580, S34583, S34586, S34345, S32865, S32869]
proofs: [attacks/round54-second-layer/09-referee-03.md, attacks/round54-second-layer/03-adversary.md]
referees: []
superseded_by:
tags: [W-state, junk, giant-web, construction, layer-1, correction]
lean:
statement_sha: 8d4d9d6d8b63d483
---

## Statement

For $m\ge1$ let $\Lambda_1=\{x\in\mathbb F_2^m:|x|=1\}$, $\mathrm{Odd}_m=\{x:|x|\text{ odd}\}$, $J_m=\mathbf 1_{\{|x|\equiv1\ (4),\ |x|\ge5\}}$, and let $\alpha(m)$ be the least number of affine flats whose disjoint union is $\mathrm{Odd}_m\setminus\Lambda_1$; by [[S34343]](d), $\alpha(m)\le m\lceil\log_2m\rceil$. For a graph $G$ on $[m]$ put $\phi_G(x)=(-1)^{e_G(x)}$ for $x\in\mathrm{Odd}_m$ and $\phi_G(x)=0$ otherwise.
(a) For every $G$, $W_m=\phi_G-\sum_{F\in P}\phi_G\mathbf 1_F$, with $P$ a partition of $\mathrm{Odd}_m\setminus\Lambda_1$ into $\alpha(m)$ flats, is a decomposition of $W_m$ into at most $1+\alpha(m)$ stabilizer states of which exactly one, $\phi_G$, of support dimension $m-1$, has support meeting $\Lambda_1$.
(b) $J_m=\sum_{F\in P}\frac12\big(\mathbf 1_F-iS^{\otimes m}\mathbf 1_F\big)$ is a combination of at most $2\alpha(m)$ stabilizer states with supports in $\mathrm{Odd}_m\setminus\Lambda_1$.
(c) For $m\ge3$, $W_m=\frac12\mathbf 1_{\mathrm{Odd}_m}-\frac i2S^{\otimes m}\mathbf 1_{\mathrm{Odd}_m}-J_m$ is a decomposition into at most $2+2\alpha(m)$ stabilizer states of which exactly two, both of support dimension $m-1$, meet $\Lambda_1$; for $m\le2$ these two states are proportional and the decomposition has one term meeting $\Lambda_1$.

## Description

Corrected form of the round-54 line-03 card S35860, whose clause (c) said "exactly two" for all $m\ge1$ (false at $m=1,2$, where $S^{\otimes m}\mathbf 1_{\mathrm{Odd}}=i\,\mathbf 1_{\mathrm{Odd}}$) and whose clause (a) duplicates [[S34343]](d).

Proofs. (a): $e_G(e_i)=0$, so $\phi_G=1$ on $\Lambda_1$ and $\phi_G-\phi_G\mathbf 1_{\mathrm{Odd}\setminus\Lambda_1}=\mathbf 1_{\Lambda_1}=W_m$; $\phi_G$ is a quadratic phase on the flat $\mathrm{Odd}_m$ and $\phi_G\mathbf 1_F$ its restriction to a subflat; the supports are distinct. (b): on odd $x$, $\frac12(1-i\cdot i^{|x|})=[|x|\equiv1\,(4)]$, and odd weight $\ge3$ with $|x|\equiv1$ forces $|x|\ge5$. (c): $\mathbf 1_{\{|x|\equiv1\,(4)\}}=W_m+J_m$; for $m\ge3$ weights 1 and 3 give $i^{|x|}=i,-i$, so the two sieve terms are not proportional, and no other term has support $\mathrm{Odd}_m$.

Since $-iS^{\otimes m}\mathbf 1_{\mathrm{Odd}}=\phi_{K_m}$, (c) is the average of (a) for $G=\emptyset$ and $G=K_m$, so (a) is the efficient form. It is the window pull-back of [[S34342]] read backwards: one full term on the odd vectors and cleaners avoiding the units. With the cleaning number $\rho$ of [[S34342]] in place of $\alpha$, $W_m$ has decompositions with $1+\rho(m)$ terms and one term on $\Lambda_1$; $\rho(\mu)\le2\mu-6$ for $4\le\mu\le8$ ([[S34583]]). Block form (referee file, R3): blocks of size $q$ give $m(\lceil\log_2q\rceil+\frac1q)+q$ terms whose only terms on $\Lambda_1$ have dimension $q-1$, apart from fewer than $q$ remainder terms. Consequences for W-stability at linear excess are in the referee file (remarks R2, R3).

## Evidence

`attacks/round54-second-layer/09-referee-03.md`, Section 1 (S35860 verdict, Remarks R1 and R3); `attacks/round54-second-layer/03-adversary.md`, Section 1.2; [[S34343]](d) for the partition.

## History

- 2026-11-22 created in round 54 by referee 09 (review of line 03) as the corrected form of S35860.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

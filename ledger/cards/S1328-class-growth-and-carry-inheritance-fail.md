---
id: S1328
aliases: [S1328]
kind: proposition
title: no class-growth law and no carry inheritance for 0/1 targets - sieve towers have one valuation class; top carries of 0/1 targets need not be 0/1
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0164, S0169, S0125, S0940, S0583, S0581]
assumes: []
concludes: []
related: [S0173, S0390, S0925, S1060, S0588, S0134, S0589]
proofs: [attacks/round29-depth/36-unit-tower-growth.md]
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [exchange, tower, 0/1-target, counterexample, round29]
lean:
statement_sha: 5b4957832307b305
---

## Statement

(1) For every $m\ge1$, in the rigid span $V_2^{\otimes m}$ of [[S0125]] the product basis is the only stabilizer basis up to $\mu_4$, and the $0/1$ vector $t_2^{\otimes m}=2^{-m}\sum s_{i_1}\otimes\dots\otimes s_{i_m}$ has $e=2m=2\log_2M$ with a single valuation class: $W_0=W_1=\dots=W_{e-1}$ is the whole basis ([[S0164]]). For $m=2$ this decomposition is rank-attaining for every $n_0\ge4$ ([[S0581]]), with class sizes $(4,4,4,4)$. Hence for $c\in\{1,2,3\}$ and every $\delta>0$ it is false that $|W_{j+c}|\ge(1+\delta)|W_j|$ for all $j$ with $j+c<e$ in every rank-attaining decomposition in tower normal form ([[S0169]]) of every $0/1$ target; for a given larger $c$ the same follows once $t_2^{\otimes m}$ is rank-attaining in $V_2^{\otimes m}$ for some $m>c/2$ ([[S0134]], open for $m\ge3$). (2) The rank-attaining decomposition $\mathbf 1_{\{x_0x_1=0=x_2x_3\}}=\frac12(-1)^{x_0x_1}+\frac12(-1)^{x_2x_3}+\delta_{1111}$ ([[S0583]]) has depth $2$, $J_0=\{1,2\}$, $J_1=\emptyset$, and top carry $c_1=\frac12((-1)^{x_0x_1}+(-1)^{x_2x_3})$, which takes the value $-1$ at $1111$.

## Description

Answers the two structural hopes of route 36's brief negatively. The tower normal form [[S0169]] produces depth by free runs (levels with $J_j=\emptyset$, bounded by the lattice exponent of the class, [[S0173]](1)) and by nesting steps; the sieve towers, which attain the conjectured law $2\log_2M$, are pure free runs, so a growth lemma can only count nesting steps and the free runs are the single-class law [[S0390]] (open). The same class profile holds for $V_4^{\otimes m}$ ([[S0940]]: the cell indicator has coefficients $\frac14(1,1,1,1)$), but there it is not a rank-attaining span ($\chi(\mathbf 1_{C_{00}}^{\otimes m})\le3^m<4^m$, [[S0589]]). As a refutation of a growth law with a fixed but arbitrary $c$, (1) is complete only modulo [[S0134]]. (2) The gluing step of [[S1060]] needs values in $\{0,u\}$, so it cannot be applied to carries; "$0/1$ mod $\varpi$" holds for every integral vector and carries no information. Proof: (1) rigidity gives $\Sigma(V)$ = the product pieces, so the basis is lattice-maximal and its coefficients $2^{-m}$ all have valuation $-2m$; (2) direct evaluation, $g=\varpi^2b$.

## Evidence

- `attacks/round29-depth/36-unit-tower-growth.md` Refuted 2.1, Refuted 2.2, Section 5.

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed Correct after fixes by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 8; `uv run --with numpy python scripts/r29_46_checks.py s1328`: $u'\otimes u'$ identity, $v(g)=(0,0,2)$, carry value $-1$ at $1111$, sieve identity and $g=\varpi^4/4=-1$, profile $(4,4,4,4)$, all exact). Statement fixed before first build: old "Hence there are no constants $c\ge1$, $\delta>0$ such that $|W_{j+c}|\ge(1+\delta)|W_j|$ for all $j$ with $j+c<e$, in every rank-attaining decomposition of every $0/1$ target.", new: the same for $c\in\{1,2,3\}$, larger $c$ conditional on [[S0134]] (the only rank-attaining witness has $e=4$, where the condition is vacuous for $c\ge4$). Description: $V_4^{\otimes m}$ is not rank-attaining. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

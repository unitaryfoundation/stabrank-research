---
id: S39446
aliases: [S39446]
kind: theorem
title: reduction - SBP_a (S39444) with constants (a, delta, eps, m_0) and AND_A (S39445) with A > 2 + a + eps imply TG' (S38190), hence S0023; at every base below the cap the same gives UTG (S39261)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38850, S39443]
assumes: [S39660, S39404]
concludes: [S38190]
related: [S38191, S39261, S39263, S39264, S39441, S39447]
proofs: [attacks/round60-skeleton-uncertainty/02-full-support-reduction.md]
referees: [attacks/round60-skeleton-uncertainty/08-referee-02.md]
superseded_by:
tags: [W-tower, reduction, uncertainty, full-support, AND, round60]
lean:
statement_sha: 49a2cc8bb0dbac13
---

## Statement

Suppose S39444 holds with constants $(a,\delta,\epsilon,m_0)$ and S39445 holds with some $A>2+a+\epsilon$. Then there is $m_0'$ such that $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$ for all $m\ge m_0'$ and $1\le j\le3\log_2m/\log_2(1+\delta)$, i.e. S38190 with $(\delta,\epsilon,m_0')$; hence S0023 by S38191. If the inequality of S39444 holds for every base $\Psi$ with $\chi(W_m\otimes\Psi)<(1+\delta)\chi(\Psi)<(1+\delta)m^{2+\epsilon}$ (in place of $W_m^{\otimes j}$), the same proof gives S39261 with $(\delta,\epsilon,m_0')$.

## Description

Proof. If $\chi(W_m^{\otimes j})\ge m^{2+\epsilon}$, a unit bra on one block (S38850(b)) gives $\chi(W_m^{\otimes(j+1)})\ge\chi(W_m^{\otimes j})$. Otherwise suppose a stall and take $T$, $C_b$ from S39444, $K=|T|<(1+\delta)m^{2+\epsilon}$. S39443 on $C_b$ with $\Psi=W_m^{\otimes j}$: $Km^a\ge\sum_t\sigma_{t,b}\ge\frac12Q(m-2)\ge\frac{c_0}2(m-2)^A$ for $m-2\ge N_0$, so $K\ge\frac{c_0}2(m-2)^Am^{-a}$, which exceeds $(1+\delta)m^{2+\epsilon}$ for large $m$ since $A-a>2+\epsilon$. Contradiction. The base-general version is the same, since S39443 holds for every $\Psi$.

Reading. In SUP$_\gamma$ form (support uncertainty with exponent $\gamma$, which gives AND$_{1/\gamma}$) the route needs $\gamma<1/(2+a+\epsilon)$; the brief's $\gamma<\frac12$ is the case $a=0$. The split is genuine: S39444 is implied by TG$'$ only vacuously and does not imply it alone; S39445 is about $\delta_0$ only; their one-line merge relative to $Q(m-2)$ is a restatement of TG$'$ (S39444, check 2). The base-general version at $T$-power bases is goal strength directly (S39264). A tower-slice version with the all-block price of S39441 in place of $\sigma_{t,b}$ also holds by the same proof, with $Q(n-2J)$; it charges $X$-twists and is not carded.

## Evidence

`attacks/round60-skeleton-uncertainty/02-full-support-reduction.md`, Claim 5 (and Claim 6 for the tower-slice version).

## History

- 2026-11-23 created in round 60 by line 02.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): the sealed Statement names [[S39444]], [[S39445]] (deprecated), while `assumes` points at [[S39660]], [[S39404]]. The live reduction from that hypothesis is [[S39661]]; `assumes` left as found.

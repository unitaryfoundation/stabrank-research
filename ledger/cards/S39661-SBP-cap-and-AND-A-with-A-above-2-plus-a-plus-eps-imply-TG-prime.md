---
id: S39661
aliases: [S39661]
kind: theorem
title: reduction - SBP_a^cap (S39660) with constants (a, delta, eps, m_0) and AND_A (S39445) with A > 2 + a + eps imply TG' (S38190), hence S0023; the base-general form gives UTG (S39261); corrects the scope of S39446
status: refereed
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38850, S39443]
assumes: [S39660, S39404]
concludes: [S38190]
related: [S39446, S39662, S38191, S39261, S39264, S39408, S39525]
proofs: [attacks/round60-skeleton-uncertainty/08-referee-02.md]
referees: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
superseded_by:
tags: [W-tower, reduction, uncertainty, full-support, AND, round60]
lean:
statement_sha: 844d7a051fe1033c
---

## Statement

Suppose S39660 holds with constants $(a,\delta,\epsilon,m_0)$ and S39445 holds with some $A>2+a+\epsilon$ (constants $c_0,N_0$). Then there is $m_0'$ such that
$$\chi\big(W_m^{\otimes(j+1)}\big)\ \ge\ \min\Big\{(1+\delta)\chi\big(W_m^{\otimes j}\big),\ m^{2+\epsilon}\Big\}$$
for all $m\ge m_0'$ and $1\le j\le3\log_2m/\log_2(1+\delta)$, that is, S38190 with $(\delta,\epsilon,m_0')$. Hence S0023 follows by S38191. Suppose instead that the conclusion of S39660 holds for every vector $\Psi\ne0$ in place of $W_m^{\otimes j}$ with $\chi(W_m\otimes\Psi)<\min\{(1+\delta)\chi(\Psi),m^{2+\epsilon}\}$ (one block $C$, the new one). Then $\chi(W_m\otimes\Psi)\ge\min\{(1+\delta)\chi(\Psi),m^{2+\epsilon}\}$ for all such $m$ and all $\Psi$ with $\chi(\Psi)<m^{2+\epsilon}$, i.e. S39261 with $(\delta,\epsilon,m_0')$.

## Description

Proof. Choose $m_0'\ge\max(m_0,N_0+2)$ with $\frac{c_0}2(m-2)^Am^{-a}>m^{2+\epsilon}$ for $m\ge m_0'$; this is possible because $A-a>2+\epsilon$. Suppose the displayed inequality fails at some $(m,j)$ in range. Then $(m,j)$ is a step of S39660. Take its optimal $T$ and block $C_b$, and put $K=|T|<m^{2+\epsilon}$. The vectors $\Pi_{C_b}t$ are nonzero stabilizer states with $C_b$-marginals in $O$, and they span $W_m\otimes W_m^{\otimes j}$ (S38850(a)). By S39443,
$$Km^a\ \ge\ \sum_t\sigma_{t,b}\ \ge\ \tfrac12Q(m-2)\ \ge\ \tfrac{c_0}2(m-2)^A,$$
so $K>m^{2+\epsilon}$, a contradiction. The base-general case is the same argument, since S39443 holds for every $\Psi$; there the hypothesis $\chi(\Psi)<m^{2+\epsilon}$ only places $\Psi$ in the range of UTG.

Relation to S39446. S39446 proves the same with the uncapped S39444 as hypothesis, and that hypothesis even gives TG (S39662). S39661 is the form whose hypothesis is implied by TG$'$ (vacuously). Under S39445, therefore, S39660 ⇔ TG$'$, so the split is "TG$'$ modulo AND", like S39408 (line 01) and S39525 (line 04).

Exponent. In SUP$_\gamma$ form (S39404 at $\gamma=1/A$) the route needs $\gamma<1/(2+a+\epsilon)$. The base-general form at $T$-power bases is goal strength directly (S39264).

## Evidence

`attacks/round60-skeleton-uncertainty/08-referee-02.md`, §1 (S39446 and S39444 verdicts); proof above. Same chain as `attacks/round60-skeleton-uncertainty/02-full-support-reduction.md`, Claim 5.

## History

- 2026-11-23 created in round 60 by referee 08 of line 02; corrects the hypothesis of S39446 (via S39660).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md (fixes listed there).

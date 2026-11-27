---
id: S32875
aliases: [S32875]
kind: proposition
title: the direct sum of two copies of D^3_2 has stabilizer rank 2 = chi(D^3_2)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S32873, S0320, S0543]
proofs: [attacks/round52-first-rungs/03-d2-slope.md]
referees: [attacks/round52-first-rungs/07-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, direct-sum, exact-values]
lean:
statement_sha: 75e47314305229b4
---

## Statement

Let $\delta_{3,2}\oplus\delta_{3,2}=\delta_{3,2}\otimes|000\rangle+|000\rangle\otimes\delta_{3,2}$ on six qubits. Then $\chi(\delta_{3,2}\oplus\delta_{3,2})=2=\chi(D^3_2)$.

## Description

On $E_3=\{000,110,101,011\}\cong\mathbb F_2^2$ (coordinates $x_1,x_2$) the indicator $[x\ne0]$ equals $Q(x)\bmod2$ with $Q=x_1+x_2+x_1x_2$. The direct sum is $1$ at $(x,y)\in E_3\times E_3$ exactly when one of $x,y$ is nonzero, i.e. when $Q(x)+Q(y)$ is odd, so it equals $\frac12\mathbf 1_{E_3\times E_3}-\frac12\mathbf 1_{E_3\times E_3}(-1)^{Q(x)+Q(y)}$, two stabilizer states; six points is not a power of $2$, so the rank is $2$. Hence the direct-sum form of superadditivity ([[S32873]], Description) fails at $(3,3)$: direct sums of Dicke layers can merge completely. The trick needs $[x\ne0]$ to be quadratic on $E_a$, which holds only for $a\le3$ (on $E_a\cong\mathbb F_2^{a-1}$ it has degree $a-1$).

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.7 (Proposition G').

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

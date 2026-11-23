---
id: S33097
aliases: [S33097]
kind: theorem
title: Hamming configurations (S33096) give liminf chi(D^n_2)/n >= 4/7, hence R2 (S32867); configurations of rate k/m give slope k/m
status: deprecated
priority: high
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S33190]
assumes: [S33191]
concludes: [S32867]
related: [S32866, S32874, S33098]
proofs: [attacks/round52-first-rungs/12-superadditivity.md]
referees: []
superseded_by: S33192
tags: [Dicke, second-layer, reduction]
lean:
statement_sha: dd5b8b204d02bd09
---

## Statement

If [[S33096]] holds, then $\liminf_n\chi(D^n_2)/n\ge\frac47$; in particular [[S32867]] holds. More generally, if for some $m,k$ and $n_0$ every $n\ge n_0$ has an optimal decomposition of $\delta_{n,2}$ containing an $(m,k)$-configuration in the sense of [[S33095]], then $\liminf_n\chi(D^n_2)/n\ge k/m$.

## Description

Reduction card. [[S33095]] gives $\chi(D^n_2)\ge\chi(D^{n-m}_2)+k$ for $n\ge n_0$; iterate down to $[n_0-m,n_0)$ to get $\chi(D^n_2)\ge k\lfloor(n-n_0)/m\rfloor$ and divide by $n$. With $(m,k)=(7,4)$, $\frac47>\frac12$. With $(6,3)$ (rate exactly $\frac12$) it gives only that $\chi(D^n_2)-\frac n2$ is nondecreasing along each residue class mod $6$, not [[S32866]]. Compare [[S32874]] (superadditivity up to one also gives $\frac47$, through $\chi(D^7_2)\ge5$).

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.7 (Theorem 6).

## History

- 2026-11-21 created in round 52 (wave 2) by line 12.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S33192 (referee).

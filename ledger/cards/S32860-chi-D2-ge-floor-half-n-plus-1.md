---
id: S32860
aliases: [S32860]
kind: theorem
title: chi(D^n_2) >= floor(n/2) + 1 for every n >= 7
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0320, S0323, S0366, S0371]
related: [S0311, S0363, S0364, S1125]
proofs: [attacks/round52-first-rungs/03-d2-slope.md]
referees: [attacks/round52-first-rungs/07-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, lower-bound, W-product]
lean:
statement_sha: 7924e2530c46d148
---

## Statement

For every $n\ge7$, $\chi(D^n_2)\ge\lfloor n/2\rfloor+1$.

## Description

One more than the linear bound $\lceil(n-1)/2\rceil$ of [[S0311]] at every $n\ge7$; for example $\chi(D^{10}_2)\ge6$. Proof: $n=7$ is [[S0371]]. For $n\ge8$, $\chi(D^n_2)\ge\gamma(3,n-3)$ ([[S0320]]); the row step $\gamma(3,b)\ge\gamma(3,b-2)+1$ ([[S0366]]) from $\gamma(3,5)=\gamma(3,6)=5$ ([[S0323]]) gives $\gamma(3,b)\ge\lfloor(b+5)/2\rfloor$ for $b\ge5$.

The same row step holds for every $a$ (from [[S0364]] and [[S0363]] with the sides exchanged), so any cell with $\gamma(a,b_0)\ge\frac{a+b_0}2+t$ gives $\chi(D^n_2)\ge\frac n2+t$ for $n\ge a+b_0$, $n\equiv a+b_0\pmod2$. This transports finite gains only; it never gives $\chi(D^n_2)-\frac n2\to\infty$ ([[S32866]]).

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.1 (Theorem A and Remark).

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

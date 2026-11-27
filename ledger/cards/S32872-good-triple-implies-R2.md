---
id: S32872
aliases: [S32872]
kind: theorem
title: a yes to the good-triple question (S32871) gives chi(D^n_2) >= (1/2 + 2 eps/49) n - 2, hence R2 (S32867)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0367]
assumes: [S32871]
concludes: [S32867]
related: [S0368, S0320]
proofs: [attacks/round52-first-rungs/03-d2-slope.md]
referees: [attacks/round52-first-rungs/07-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, W-product, reduction]
lean:
statement_sha: 95b7127a8cbca831
---

## Statement

If [[S32871]] has a positive answer with constants $\varepsilon,n_0$, then $\chi(D^n_2)\ge(\frac12+\frac{2\varepsilon}{49})n-2$ for all $n\ge n_0$; in particular [[S32867]] holds.

## Description

Reduction card. For every decomposition $T$ of $\delta_{n,2}$ and every $3$-set $C$, the nonzero vectors $\Pi_Cs$ form a decomposition $T_C$ of $\Pi_C\delta_{n,2}$, which is $\psi_{3,n-3}$ up to reordering (the edges with one end in $C$), over the structured dictionary, with $|T_C|\le|T|$ and $|T_{C,E}|\le|\{s:E_C(s)\}|$. [[S0367]] gives $49|T|\ge51\lceil\frac{n-3}2\rceil-2|\{s:E_C(s)\}|$. With the good $C$ and $|T|\le n$: $49|T|\ge\frac{49}2n+2\varepsilon n-\frac{153}2$. More generally a bound $\min_C|\{s:E_C(s)\}|\le\lceil\frac{n-3}2\rceil-g(n)$ gives $\chi(D^n_2)\ge\lceil\frac{n-3}2\rceil+\frac{2g(n)}{49}$.

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.6 (Theorem F).

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

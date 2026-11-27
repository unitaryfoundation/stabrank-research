---
id: S0365
aliases: [S0365]
kind: proposition
title: every optimal decomposition of psi_{3,6} has largest separability constant exactly 1/3, with drop (R) equal to 1 and drop (L) at most 2
status: refereed
priority: archived
date: 2026-10-03
round: attacks/dicke-program
uses: [S0301, S0337, S0372, S0323, S0363, S0364]
related: [S0336, S0325]
proofs: [attacks/dicke-program/proofs/separability_3b/REPORT.md, attacks/round37-referee/referee-R25.md]
referees: [attacks/round37-referee/referee-R35.md]
superseded_by:
tags: [W-state, separability, exact-values]
statement_sha: bbd2c0756b741ebf
---

## Statement

For every optimal decomposition $T$ of $\psi_{3,6}$: the largest drop over triples with $|u_R|\ge2$ is exactly $1$, the largest drop over triples with $|u_L|\ge2$ is $1$ or $2$, and the largest $c$ for which $T$ is $c$-separable is exactly $1/3$.

## Description

Corollary 4 of the report: [[S0363]] with $\gamma(3,6)-\gamma(3,4)=1$ and $\gamma(3,6)-\gamma(1,6)=2$, and [[S0364]]. No enumeration is used. On the 40 known optimal decompositions (3 orbits) the drop (L) is $2$.

## Evidence

`attacks/dicke-program/proofs/separability_3b/analysis_psi36.json` (partial list, 3 orbits).

## History

- 2026-10-03 card created from `attacks/dicke-program/proofs/separability_3b/REPORT.md`; unrefereed.
- 2026-10-04 `uses`: [[S0322]] replaced by [[S0372]] (S0322 deprecated and superseded by S0372 after the paper review of issue 1; the facts used here are unchanged).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R35.md`): Correct. Caps $d_L\le5-3=2$, $d_R\le5-4=1$ from S0363 and its swap; floors $\ge1$ from S0364 and its swap; S0337 then gives largest $c=\max(d_L/6,d_R/3)=\frac13$. Tested on an explicit five-term decomposition. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

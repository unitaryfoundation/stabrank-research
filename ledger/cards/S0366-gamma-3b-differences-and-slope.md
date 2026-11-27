---
id: S0366
aliases: [S0366]
kind: proposition
title: gamma(3,b) - gamma(3,b-2) is 1 or 2 for b >= 3, and lambda(3) = 1/2 + (density of the b with difference 2)/2
status: refereed
priority: archived
date: 2026-10-03
round: attacks/dicke-program
uses: [S0301, S0350, S0363, S0364]
related: [S0336, S0317]
proofs: [attacks/dicke-program/proofs/separability_3b/REPORT.md, attacks/round37-referee/referee-R25.md]
referees: [attacks/round37-referee/referee-R35.md]
superseded_by:
tags: [W-state, layer-constant]
statement_sha: 85da8f86c3e4988b
---

## Statement

For every $b\ge3$, $\gamma(3,b)-\gamma(3,b-2)\in\{1,2\}$. The density $\delta$ of $\{k:\gamma(3,2k)-\gamma(3,2k-2)=2\}$ exists, $\lambda(3)=\frac12+\frac12\delta$, and $\delta\le\frac23$.

## Description

Corollary 4 of the report. Lower bound $1$ from [[S0363]] and [[S0364]], upper bound $\gamma(3,2)=2$ from subadditivity ([[S0350]]). So $\lambda(3)>\frac12$ exactly when two more columns cost two more terms a positive fraction of the time. Known differences: $1,2,2,1$ at $b=3,4,5,6$.

## Evidence

`attacks/dicke-program/proofs/separability_3b/check_props.json`.

## History

- 2026-10-03 card created from `attacks/dicke-program/proofs/separability_3b/REPORT.md`; unrefereed.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R35.md`): Correct. Difference $\ge1$ from S0364 and S0363 swapped to $(b,3)$; $\le2$ from S0350 and $\gamma(3,2)=2$. $h(k)=k+1+D_k$ gives $\delta=2\lambda(3)-1$; $\lambda(3)\le\frac56$ gives $\delta\le\frac23$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

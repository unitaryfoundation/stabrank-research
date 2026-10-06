---
id: S0366
aliases: [S0366]
kind: proposition
title: gamma(3,b) - gamma(3,b-2) is 1 or 2 for b >= 3, and lambda(3) = 1/2 + (density of the b with difference 2)/2
status: proved
priority: normal
date: 2026-10-03
round: attacks/dicke-program
uses: [S0301, S0350, S0363, S0364]
related: [S0336, S0317]
proofs: [attacks/dicke-program/proofs/separability_3b/REPORT.md]
referees: []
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

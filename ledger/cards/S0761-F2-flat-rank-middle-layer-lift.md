---
id: S0761
aliases: [S0761]
kind: lemma
title: middle-layer lift - rho_2(delta_{2k,k}) = rho_2(delta_{2k-1,k-1})
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S4230]
related: [S0060, S0346]
proofs: [attacks/round29-depth/08-layer-followups.md]
referees: [attacks/round29-depth/21-referee-08.md]
superseded_by:
tags: [Dicke, F2, obstruction]
lean:
statement_sha: ea58d15908f408ea
---

## Statement

For every $k\ge1$, $\rho_2(\delta_{2k,k})=\rho_2(\delta_{2k-1,k-1})=\rho_2(\delta_{2k-1,k})$, where $\rho_2$ is the $\mathbb F_2$ flat rank of [[S0342]].

## Description

Lower bound: restricting to the hyperplane $x_{2k}=1$ sends flats to flats or $\emptyset$ and $\delta_{2k,k}$ to $\delta_{2k-1,k-1}$. Upper bound: if $\delta_{2k-1,k-1}=\sum_j\mathbf 1_{G_j}$, the flats $\tilde G_j=(G_j\times\{1\})\cup((G_j+\mathbf 1)\times\{0\})$ (dimension $\dim G_j+1$) sum to $\delta_{2k,k}$, because translation by $\mathbf 1$ takes weight $k-1$ to weight $k$ in length $2k-1$. The second equality is that translation. Consistent with the values $\rho_2(\delta_{4,2})=\rho_2(\delta_{3,1})=2$ and $\rho_2(\delta_{6,3})=\rho_2(\delta_{5,2})=3$ of S0342. Gives $\rho_2(\delta_{8,4})=5$ (S0762).

## Evidence

Route file section B, Lemma B.1; the lift is checked pointwise at $k=4$ by `uv run --with numpy python scripts/r29_08_f2rank.py lift 4`.

## History

- 2026-10-10 created in round 29 by route 08.
- 2026-10-10 refereed by round 29 route 21 (`attacks/round29-depth/21-referee-08.md` (b)): Correct. Both directions re-derived (restriction to $x_{2k}=1$; the lift $\tilde G=(G\times\{1\})+\{0,(\mathbf 1,1)\}$ is a flat of dimension $\dim G+1$); the lift of an independently found 5-flat decomposition of $\delta_{7,3}$ checked pointwise against $\delta_{8,4}$ (`scripts/r29_21_sat.py 7 5 3 --lift`). Status set to refereed.
- 2026-10-31 Takes the definition of $\rho_2$; its sealed text names S0342, read S4230; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

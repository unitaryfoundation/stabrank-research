---
id: S34130
aliases: [S34130]
kind: theorem
title: block-parity projection, chi(D^n_k) >= chi(W_a1 (x) ... (x) W_ak) for every composition of n into k blocks
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0373]
related: [S0320, S0316, S0351]
proofs: [attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md]
referees: [attacks/round52-first-rungs/56-referee-47.md]
superseded_by:
tags: [Dicke, W-state, lower-bound, projection]
lean:
statement_sha: ae8e4f00db3892b6
---

## Statement

Let $n=a_1+\dots+a_k$ with all $a_b\ge1$ and $[n]=B_1\sqcup\dots\sqcup B_k$, $|B_b|=a_b$. Then $\chi(D^n_k)\ge\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})$.

## Description

Apply the commuting Pauli projectors $\frac12(1-Z_{B_b})$, $Z_B=\prod_{i\in B}Z_i$. They keep the strings with odd weight in every block, and a weight-$k$ string with $k$ odd block weights has all block weights equal to $1$. Pauli projections do not increase $\chi$ (item 1 of [[S0373]]). The case $k=2$ is the split inequality [[S0320]]. For $k=3$ it gives $\chi(D^{3m}_3)\ge\chi(W_m^{\otimes3})$, whose terms carry three forced Pauli symmetries by [[S0316]]. That is the source of the question [[S34138]].

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, C3.

## History

- 2026-11-22 created in round 52 by line 47.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/56-referee-47.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

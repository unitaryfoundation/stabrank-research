---
id: S33423
aliases: [S33423]
kind: theorem
title: IL3 (S33292) implies IIL3 (S33421)
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: [S33292]
concludes: [S33421]
related: [S33294, S33422, S33424]
proofs: [attacks/round52-first-rungs/25-referee-15.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, growth-law, reduction]
lean:
statement_sha: 2bdfac3bc166c0c7
---

## Statement

If [[S33292]] holds with constants $\epsilon,n_0$, then $\chi(D^n_3)\ge\epsilon\sum_{m=2}^{n-1}\chi(D^m_2)-C$ for every $n\ge3$, with $C=\epsilon\sum_{m=2}^{n_0-2}\chi(D^m_2)$; that is, [[S33421]] holds.

## Description

Reduction card. For $n\ge n_0$, summing IL3 over $j=n_0,\dots,n$ gives $\chi(D^n_3)\ge\chi(D^{n_0-1}_3)+\epsilon\sum_{m=n_0-1}^{n-1}\chi(D^m_2)\ge\epsilon\sum_{m=2}^{n-1}\chi(D^m_2)-C$. For $3\le n<n_0$ the right side is at most $0$, because $\sum_{m=2}^{n-1}\le\sum_{m=2}^{n_0-2}$. The converse is not known: IIL3 allows plateaus of $\chi(D^n_3)$ in $n$, which IL3 forbids.

## Evidence

`attacks/round52-first-rungs/25-referee-15.md`, Section 1.8.

## History

- 2026-11-21 created in round 52 by referee line 25 (fix card for line 15).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

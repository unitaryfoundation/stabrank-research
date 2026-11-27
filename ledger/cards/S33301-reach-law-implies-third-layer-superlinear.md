---
id: S33301
aliases: [S33301]
kind: theorem
title: the reach law RL3 (S33300) implies chi(D^n_3) >= n^theta chi(D^(n-1)_2)/C, hence S33281
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0311, S33286]
assumes: [S33300]
concludes: [S33281]
related: [S33302]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, growth-law, reduction]
lean:
statement_sha: fb7a4714c8fc5883
---

## Statement

If [[S33300]] holds with constants $\theta,C,n_0$, then $\chi(D^n_3)\ge n^\theta\chi(D^{n-1}_2)/C\ge n^\theta\frac{n-2}{2C}$ for $n\ge n_0$. In particular [[S33281]] holds.

## Description

Reduction card. For the $T$ of [[S33300]], [[S33286]](b) gives $n\chi(D^{n-1}_2)\le\sum_s|N(s)|\le Cn^{1-\theta}|T|$; then use [[S0311]].

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.9.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

---
id: S33282
aliases: [S33282]
kind: theorem
title: S1125 (second layer superlinear) implies S33281 (third layer superlinear)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0314, S1125]
assumes: []
concludes: []
related: [S33280, S33281]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, reduction, slicing]
lean:
statement_sha: 7cd79ebd18e205e8
---

## Statement

If [[S1125]] holds with exponent $\epsilon$, then $\chi(D^n_3)\ge(n-1)^{1+\epsilon}$ for all large $n$; in particular [[S33281]] holds.

## Description

Reduction card. Slice monotonicity ([[S0314]]) gives $\chi(D^n_3)\ge\chi(D^{n-1}_2)\ge(n-1)^{1+\epsilon}$, and $(n-1)^{1+\epsilon}\ge n^{1+\epsilon/2}$ for large $n$. The exponent does not improve: this is all that slicing gives ([[S33280]]).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.1.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-23 rounds 53-56 adoption: hypothesis now a theorem, moved to uses: S1125; one-sided assumes/concludes moved to related: S33281.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

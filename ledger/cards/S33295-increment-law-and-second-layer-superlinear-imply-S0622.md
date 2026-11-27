---
id: S33295
aliases: [S33295]
kind: theorem
title: IL3 (S33292) and S1125 together imply S0622 at k = 3
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S1125]
assumes: [S33292]
concludes: [S0622]
related: [S0623, S33294, S33307, S33309]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, growth-law, reduction, super-quadratic]
lean:
statement_sha: 10fc8903ed6dd279
---

## Statement

If [[S33292]] holds and [[S1125]] holds with exponent $\epsilon'$, then $\chi(D^n_3)\ge n^{2+\epsilon'/2}$ for all large $n$. So [[S0622]] holds with $k=3$.

## Description

Reduction card. For $n>N=\max(n_0,m_0+1)$, telescoping gives $\chi(D^n_3)\ge\epsilon\sum_{m=N}^{n-1}m^{1+\epsilon'}\ge\epsilon\frac{(n-1)^{2+\epsilon'}-N^{2+\epsilon'}}{2+\epsilon'}$, which exceeds $n^{2+\epsilon'/2}$ for large $n$. With [[S0623]] this reaches the goal [[S0023]]. The second-layer milestone [[S1125]], far below the quadratic [[S0338]], reaches the goal through this one cross-layer law. The other two such laws are MW(1) ([[S33307]]) and DD ([[S33309]]).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.8.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-23 rounds 53-56 adoption: hypothesis now a theorem, moved to uses: S1125.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.

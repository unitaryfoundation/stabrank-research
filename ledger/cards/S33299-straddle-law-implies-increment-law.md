---
id: S33299
aliases: [S33299]
kind: theorem
title: the straddle law SL3 (S33298) implies the increment law IL3 (S33292)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S33286]
assumes: [S33298]
concludes: [S33292]
related: [S33294, S33295, S33296]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, growth-law, reduction]
lean:
statement_sha: d5cc60a679abb55c
---

## Statement

If [[S33298]] holds with constants $\epsilon,n_0$, then $\chi(D^n_3)\ge\chi(D^{n-1}_3)+\epsilon\chi(D^{n-1}_2)$ for every $n\ge n_0$; that is, [[S33292]] holds.

## Description

Reduction card. Take the $T$ and $i$ of [[S33298]]. The straddle inequality [[S33286]](a) gives $\chi(D^n_3)=|T|\ge\chi(D^{n-1}_3)+\chi(D^{n-1}_2)-\beta_T(i)\ge\chi(D^{n-1}_3)+\epsilon\chi(D^{n-1}_2)$.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.8.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

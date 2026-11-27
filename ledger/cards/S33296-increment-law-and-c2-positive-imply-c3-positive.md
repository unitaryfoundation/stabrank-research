---
id: S33296
aliases: [S33296]
kind: theorem
title: IL3 (S33292) and S0338 (c*_2 > 0) together imply S0351 (c*_3 > 0), with c*_3 >= eps c*_2
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0309]
assumes: [S33292, S0338]
concludes: [S0351]
related: [S0352, S0353, S33294]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, layer-constant, growth-law, reduction]
lean:
statement_sha: d572a31a866bff03
---

## Statement

If [[S33292]] holds with constants $\epsilon,n_0$ and $c^*_2>0$ ([[S0338]]), then $c^*_3\ge\epsilon c^*_2>0$; in particular [[S0351]] holds.

## Description

Reduction card. Positivity of the layer constant propagates down ([[S0353]]) but is not known to propagate up; this card says what upward propagation needs. Telescoping gives $\chi(D^n_3)\ge\epsilon\sum_{m=n_0-1}^{n-1}\chi(D^m_2)\ge\epsilon c^*_2\sum_{m=n_0-1}^{n-1}\binom m2=\epsilon c^*_2\big(\binom n3-\binom{n_0-1}3\big)$, by [[S0309]] ($\chi(D^m_2)\ge c^*_2\binom m2$) and the hockey-stick identity. Divide by $\binom n3$; the limit defining $c^*_3$ exists ([[S0309]]). With [[S0352]] this gives $\chi(T^{\otimes m})=\Omega(m^3)$.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.8.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.

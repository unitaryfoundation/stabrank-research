---
id: S33283
aliases: [S33283]
kind: theorem
title: S0338 (c*_2 > 0) implies S1125 (chi(D^n_2) >= n^(1+eps))
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0309]
assumes: [S0338]
concludes: [S1125]
related: [S33280]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, second-layer, reduction]
lean:
statement_sha: ed3450baeecf6ef6
---

## Statement

If $c^*_2>0$ ([[S0338]]), then $\chi(D^n_2)\ge n^{3/2}$ for all large $n$; in particular [[S1125]] holds with $\epsilon=\frac12$.

## Description

Reduction card. It records the implication stated in the Description of [[S1125]], whose History notes that no card existed. By [[S0309]], $\chi(D^n_2)\ge c^*_2\binom n2$ for every $n\ge2$, and $c^*_2\binom n2\ge n^{3/2}$ once $n\ge(4/c^*_2)^2$.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.1.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

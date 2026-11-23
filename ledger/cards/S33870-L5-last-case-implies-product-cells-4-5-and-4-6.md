---
id: S33870
aliases: [S33870]
kind: theorem
title: a negative answer to the last case of L5 (S33868) gives P_0(4,5) = P_0(4,6) = 6 (S33869)
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33866, S33867]
assumes: [S33868]
concludes: [S33869]
related: [S0339, S33865]
proofs: [attacks/round52-first-rungs/41-product-milestone.md]
referees: []
superseded_by: S34161
tags: [W-state, reduction, product-class, exact-values]
lean:
statement_sha: 749607a4d8a90bce
---

## Statement

If no $3$-dimensional subspace as in [[S33868]] exists (a negative answer to S33868), then $P_0(4,5)=P_0(4,6)=6$, a positive answer to [[S33869]].

## Description

Line 41, Proposition 6 (c) and Lemma 7. A $5$-term product decomposition at $b\in\{5,6\}$ yields five stabilizer states in general position in a $3$-dimensional subspace through $W_4$ ([[S33866]] (b)). By [[S33867]] such a subspace is of the kind S33868 asks about. If none exists, $P_0\ge6$; the upper bound $6$ is [[S33866]] (c), and $P_0\ge5$ is [[S33866]] (a). Read as an implication, S33868 is about existence and its negation is the hypothesis.

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Sections 1.4 and 1.5.

## History

- 2026-11-22 created in round 52 (wave 4) by line 41; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S34161 (referee).

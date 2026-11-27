---
id: S33891
aliases: [S33891]
kind: theorem
title: singleton-class third layer - every decomposition of D^n_3 by stabilizer states without directions of weight at most 2 has at least n - 1 terms, n >= 4
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33563, S33890]
assumes: []
concludes: []
related: [S33565, S33710, S33892, S33893]
proofs: [attacks/round52-first-rungs/42-junk-charge-third-layer.md]
referees: [attacks/round52-first-rungs/50-referee-42.md]
superseded_by:
tags: [Dicke, third-layer, restricted-class, lower-bound, parity]
lean:
statement_sha: 1171d7b7f835f7c9
---

## Statement

For every $n\ge4$, every set $T$ of stabilizer states on $n$ qubits with $\sum_{|x|=3}|x\rangle\in\operatorname{span}T$, such that the direction space of the support of every element contains no nonzero vector of weight $\le2$, has $|T|\ge n-1$.

## Description

Removes the equality case of [[S33563]] ($|T|\ge n-2$, equality only at $n=2^m-1$ for a large set of relabelled odd Hamming halves with cancelling junk). At equality every triple is covered once, so every term is a unit term ([[S33890]]); all odd Hamming halves contain the all-ones point (the nonzero vectors of $\mathbb F_2^m$ sum to $0$), which is junk, and $n-2=2^m-3$ fourth roots of unity cannot sum to $0$. A $+1$ at the lengths $2^m-1$ only (elsewhere [[S33563]] already gives $n-1$); its point is that the odd Hamming system, which meets every counting constraint, fails a parity constraint at one shared junk point. Partial progress on [[S33565]] (HW); with [[S33893]], $|T|\ge n$ for even $n\ge10$.

## Evidence

`attacks/round52-first-rungs/42-junk-charge-third-layer.md`, Section 1.2 (Theorem 1.2, two proofs).

## History

- 2026-11-22 created in round 52 by line 42.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/50-referee-42.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.

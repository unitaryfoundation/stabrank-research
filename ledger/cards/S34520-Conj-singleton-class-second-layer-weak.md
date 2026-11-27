---
id: S34520
aliases: [S34520]
kind: conjecture
title: weak HW_2 - decompositions of D^n_2 by stabilizer states without directions of weight at most 2 need n + f(n) terms with f unbounded
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S33892]
assumes: []
concludes: []
related: [S33894, S33895, S34190, S34341, S34344, S34345]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, restricted-class, open]
lean:
statement_sha: 75ba460d22115c0b
---

## Statement

With $h_2(n)$ as in [[S33892]]: $h_2(n)-n\to\infty$ as $n\to\infty$.

## Description

The weak form of HW$_2$ ([[S33894]]), carded separately so that reductions concluding only the weak form can point at it: [[S33894]] asserts the strong form $h_2(n)\ge n^{1+\epsilon}$, which implies this one, and the converse is not known. Known: $h_2(n)\ge n$ for even $n\ge6$ and $\ge n+1$ for odd $n\ge7$ ([[S34190]]); $h_2(n)\le\frac25\binom n2+O(n)$ ([[S34341]]). The single-hull cleaning statement [[S34345]] implies it ([[S34344]], whose `concludes` should be this card rather than [[S33894]]). By [[S33892]](1) it gives $h_3(n)-n\to\infty$, the weak half of [[S33895]].

## Evidence

`attacks/round52-first-rungs/61-referee-55.md`, Section 1.4 (frontmatter fix to S34344).

## History

- 2026-11-22 created in round 52 by referee line 61 (review of line 55), splitting the weak form off S33894.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.

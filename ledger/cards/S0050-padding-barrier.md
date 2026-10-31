---
id: S0050
aliases: [S0050]
kind: theorem
title: padding barrier: cell-based bounds on padding-closed classes are equivalent to the goal
status: deprecated
date: 2026-09-28
round: attacks/round23-capture
uses: [S0040, S0041]
proofs: [attacks/round23-capture/43-exclusion.md, attacks/round23-capture/46-referee-41.md]
tags: [capture, barrier]
superseded_by: S4317
statement_sha: 655db36282088413
---

## Statement

The coarsest cellwise rank-one superspace of a family depends only on its span. Adding $n$ hyperplane pieces with independent normals makes every cell a single point, so any cell/incidence-counting capture bound becomes vacuous. Hence on a class of families closed under adding pieces, a cell-based capture bound is equivalent to the lower bound itself; and padding forces multiplicity $K\ge3$, so no bounded-multiplicity class theorem lifts to all families.

## Description

43 Lemma 3.1, Prop 3.2, Cor 3.3 (round 23); referee 46 confirmed that the $K=2$ anchored argument is immune to padding but that cell-based rooting mechanisms (a)–(d) are killed. This is why every class theorem of rounds 23–24 ([[S0049]], [[S0051]], [[S0053]]) is marked "no transfer". In the exact setting padding reappears as decoration, which raises depth ([[S0054]]).

## Evidence

`attacks/round23-capture/REPORT.md` (Route 43, REFEREED route 46).

## History

- 2026-10-02 card created (backfill of round 23).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R22.md`): Overclaimed. Intrinsic cells, singleton cells, padding equivalence (up to a shift of $n$) and $K\ge3$ stand. "So no bounded-multiplicity class theorem lifts to all families" has no proof and no defined meaning. |
- 2026-10-31 Overclaimed (referee R22): last clause has no proof or defined meaning; 'equivalent' holds up to a shift of $n$. S4317 keeps what stands; see attacks/round37-referee/Y15-report.md.

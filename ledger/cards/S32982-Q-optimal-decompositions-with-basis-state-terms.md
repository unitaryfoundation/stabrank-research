---
id: S32982
aliases: [S32982]
kind: question
title: does some optimal decomposition of psi_{3,c} contain p basis-state terms with (gamma(3,c) - p/2)/c < 5/6, e.g. two at c = 4 (gives lambda(3) <= 3/4)?
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0318, S0323, S0325, S32980]
related: [S32897, S32895, S0350, S0369]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, upper-bound, computation]
lean:
statement_sha: 521ae20e6ce3d0d1
---

## Statement

Is there $c\ge1$ and an optimal decomposition of $\psi_{3,c}$ (into $\gamma(3,c)$ stabilizer states) of which $p$ terms are computational basis states, with $\gamma(3,c)-\frac p2<\frac56c$? The smallest instances: $c=4$ with $p\ge2$, $c=5$ with $p\ge2$, $c=6$ with $p\ge1$.

## Description

By [[S32980]] such a decomposition gives $\lambda(3)\le(\gamma(3,c)-\frac p2)/c$. The instances give:
- $c=4$, $p=2$: $\frac34$;
- $c=5$, $p=2$: $\frac45$;
- $c=6$, $p=1$: $\frac34$, which is [[S32897]];
- $c=6$, $p=2$: $\frac23$.

Optimality forces any two of the $p$ coefficients to have ratio outside $\{\pm1,\pm i\}$: otherwise the two basis states merge into one two-point stabilizer state. Line 04's Proposition 10 ([[S32895]]) had excluded $p\ge2$ by a false rank bound for junk with unequal coefficients.

At $c=3$ the two optimal decompositions have one one-point-$L$-support term each, so $p\le1$; $p=1$ is the block decomposition, slope $\frac56$.

At $c=4$ the question is a finite scan of the complete list of [[S0325]]. Only decompositions with at least two one-point-$L$-support terms qualify: profiles $(2,2,0)$ and $(2,1,1)$ of `attacks/dicke-program/proofs/separability_3b/REPORT.md` Section 4.3, $3{,}973$ decompositions. Not decided here (no computation in round 52).

## Evidence

`attacks/round52-first-rungs/08-referee-04.md`, Section 1.6.

## History

- 2026-11-21 created in round 52 by referee line 08 (review of line 04).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.

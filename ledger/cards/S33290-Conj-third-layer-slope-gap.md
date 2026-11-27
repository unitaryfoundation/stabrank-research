---
id: S33290
aliases: [S33290]
kind: conjecture
title: layer-3 slope gap - liminf (chi(D^n_3) - chi(D^(n-2)_2))/n > 0
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S33280, S33288, S33289, S33291, S0351, S32867]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, lower-bound, open]
lean:
statement_sha: af70caf62bb3db08
---

## Statement

$\liminf_{n\to\infty}\big(\chi(D^n_3)-\chi(D^{n-2}_2)\big)/n>0$.

## Description

The third layer exceeds the second by a linear amount. It gives $\liminf_n\chi(D^n_3)/n\ge\liminf_n\chi(D^n_2)/n+c$, so a slope above $\frac12$ at layer 3 with no input at layer 2. Slicing ([[S33280]]) gives only $\chi(D^n_3)\ge\chi(D^{n-1}_2)$. Implied by [[S0351]] (trivially) and by the $D_2$-stability conjecture [[S33289]] ([[S33291]]). It is linear information and does not iterate to a superlinear bound (route file, Lemma 1.7).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.6.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.

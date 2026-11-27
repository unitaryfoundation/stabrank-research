---
id: S33303
aliases: [S33303]
kind: conjecture
title: product law MW(theta) - chi(W_a (x) D^b_2) >= c a^theta chi(D^b_2) for all 1 <= a <= b
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S0339, S33285, S33304, S33305, S33306]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, product, multiplicativity, open]
lean:
statement_sha: b9f68a4dc883a36d
---

## Statement

There are $\theta\in(0,1]$ and $c>0$ such that $\chi(W_a\otimes D^b_2)\ge c\,a^\theta\chi(D^b_2)$ for all integers $1\le a\le b$ with $b\ge2$.

## Description

A weak multiplicativity statement for the $(1,2)$ part of the third layer, one layer above [[S0339]] ($\gamma(a,b)\ge\frac{ab}4$). It enters through the split $2\chi(D^n_3)\ge\chi(W_a\otimes D^{n-a}_2)$ ([[S33285]]). It gives [[S33281]] ([[S33304]]), and with [[S0338]] it gives [[S0622]] ([[S33305]]). The case $\theta=1$ is [[S33306]]. Small cases: $a=1$ is trivial, and $b\le3$ holds with $c=\frac14$ ($D^2_2$ is a basis state, $\chi(D^3_2)=2$, and contraction gives $\chi(W_a\otimes D^3_2)\ge\lceil a/2\rceil$). No case is known to fail.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.10.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.

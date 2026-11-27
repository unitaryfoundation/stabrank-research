---
id: S33308
aliases: [S33308]
kind: conjecture
title: product law DD - chi(D^a_2 (x) D^b_2) >= c chi(D^a_2) chi(D^b_2) for all a, b >= 2
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S0339, S33285, S33306, S33309]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, fourth-layer, product, multiplicativity, open]
lean:
statement_sha: 66e7c01166b9541d
---

## Statement

There is $c>0$ such that $\chi(D^a_2\otimes D^b_2)\ge c\,\chi(D^a_2)\,\chi(D^b_2)$ for all integers $a,b\ge2$.

## Description

Stabilizer rank is multiplicative up to a constant on products of two second Dicke layers. It is a statement about the second layer only, its tensor square, and it is the analog of [[S0339]] ($\gamma(a,b)\ge\frac{ab}4=\chi(W_a)\chi(W_b)$ for even $a,b$) one layer up. It enters the fourth layer through $3\chi(D^n_4)\ge\chi(D^a_2\otimes D^{n-a}_2)$ ([[S33285]]). With [[S1125]] it gives [[S0622]] at $k=4$ ([[S33309]]). With only [[S0311]] it gives $\chi(D^n_4)=\Omega(n^2)$, and with [[S0338]] it gives $\chi(D^n_4)=\Omega(n^4)$. Small cases: $a=2$ holds with $c=1$ ($D^2_2$ is a basis state); $a=3$ needs $c\le\frac12$. Stabilizer rank is far from multiplicative on magic states (tensor powers of $T$), so the content is that Dicke layers behave like $W$.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.10.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.

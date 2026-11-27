---
id: S33306
aliases: [S33306]
kind: conjecture
title: product law MW(1) - chi(W_a (x) D^b_2) >= c a chi(D^b_2) for all 1 <= a <= b (W times the second layer is multiplicative up to a constant)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S0339, S0351, S33284, S33285, S33303, S33307]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, product, multiplicativity, open]
lean:
statement_sha: fc7a43b0d30621fe
---

## Statement

There is $c>0$ such that $\chi(W_a\otimes D^b_2)\ge c\,a\,\chi(D^b_2)$ for all integers $1\le a\le b$ with $b\ge2$.

## Description

The case $\theta=1$ of [[S33303]]. With [[S1125]] it gives [[S0622]] at $k=3$ ([[S33307]]). Two facts are PROVED in the route file (Section 1.10) without cards (no ids left):
- [[S0351]] implies MW(1). $\frac12(1-Z^{B_1})$ maps $\delta_{B,2}$ to $W_{B_1}\otimes W_{B_2}$, so by [[S33284]], $\chi(W_a\otimes D^b_2)\ge c^{(3)}a\lfloor\frac b2\rfloor\lceil\frac b2\rceil\ge\frac{c^{(3)}}2a\binom b2\ge\frac{c^{(3)}}2a\chi(D^b_2)$.
- MW(1) and [[S0338]] imply [[S0351]]. By [[S33285]], $2\chi(D^n_3)\ge c\lfloor\frac n2\rfloor c^*_2\binom{\lceil n/2\rceil}2$, which is cubic.

So, given S0338, MW(1) is equivalent to S0351, and MW(1) is necessary for the layer-constant route at $k=3$. It is the layer-3 analog of [[S0339]]: $W$ times a layer state is multiplicative up to a constant.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.10.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.

---
id: S33292
aliases: [S33292]
kind: conjecture
title: increment law IL3 - chi(D^n_3) >= chi(D^(n-1)_3) + eps chi(D^(n-1)_2) for all large n (Pascal superadditivity up to a constant fraction)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S0211, S0351, S33286, S33293, S33294, S33295, S33296, S33297, S33298, S33299]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, growth-law, open]
lean:
statement_sha: 5837faa021d317dd
---

## Statement

There are $\epsilon>0$ and $n_0$ such that $\chi(D^n_3)\ge\chi(D^{n-1}_3)+\epsilon\,\chi(D^{n-1}_2)$ for every $n\ge n_0$.

## Description

Pascal's rule $\binom n3=\binom{n-1}3+\binom{n-1}2$, up to the factor $\epsilon$, for stabilizer ranks. The upper bound $\chi(D^n_3)\le\chi(D^{n-1}_3)+\chi(D^{n-1}_2)$ is trivial. [[S0211]] asks whether it is strict at layer 5. If $c^*_3,c^*_2>0$, IL3 holds on average over $n$ with $\epsilon\approx c^*_3/c^*_2$; IL3 asks for every large $n$. It fails at $n=6$ ($\chi(D^6_3)=\chi(D^5_3)=2$), hence $n_0$.

It is the cross-layer law that iterates: the exponent of $n$ rises by one. It gives a quadratic third layer from the linear second layer ([[S33294]]); with [[S1125]] it gives [[S0622]] ([[S33295]]); with [[S0338]] it gives [[S0351]] ([[S33296]]); with IL4 ([[S33293]]) it gives [[S0622]] at $k=4$ ([[S33297]]). It follows from the straddle law [[S33298]] ([[S33299]]). By the straddle inequality [[S33286]](a), a linear third layer violates it: there every coordinate is straddled by $\chi(D^{n-1}_2)-O(1)$ terms for at least half of the $n$.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Sections 1.7, 1.8.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.

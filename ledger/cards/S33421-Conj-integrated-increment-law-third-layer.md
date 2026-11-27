---
id: S33421
aliases: [S33421]
kind: conjecture
title: integrated increment law IIL3 - chi(D^n_3) >= eps sum_(m<n) chi(D^m_2) - C (weaker than IL3, implied by c*_3 > 0)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S33292, S33422, S33423, S33424, S33425, S33306, S0351, S1125]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, growth-law, open]
lean:
statement_sha: 724b08b7759d0c72
---

## Statement

There are $\epsilon>0$ and $C$ such that $\chi(D^n_3)\ge\epsilon\sum_{m=2}^{n-1}\chi(D^m_2)-C$ for every $n\ge3$.

## Description

The telescoped form of the increment law IL3 ([[S33292]]), which is all that the reductions of line 15 (S33294 to S33297) use. It is strictly easier to aim at than IL3: IL3 asks for the Pascal increment $\chi(D^n_3)-\chi(D^{n-1}_3)\ge\epsilon\chi(D^{n-1}_2)$ at every large $n$, which nothing known gives even if $c^*_3>0$, while IIL3 is a single comparison between $\chi(D^n_3)$ and the running sum of the second layer.

- IL3 implies IIL3 ([[S33423]]); [[S0351]] implies IIL3 with $\epsilon=c^*_3$, $C=0$ ([[S33424]]). So IIL3 is necessary for the layer-constant route at $k=3$; IL3 is not known to be.
- IIL3 and [[S1125]] imply [[S0622]] at $k=3$ ([[S33422]]); IIL3 and [[S0338]] imply [[S0351]] with $c^*_3\ge\epsilon c^*_2$ ([[S33425]]). Given S0338, IIL3 is therefore equivalent to S0351, like MW(1) ([[S33306]]).
- With only [[S0311]], $\chi(D^m_2)\ge\frac{m-1}2$ gives $\chi(D^n_3)\ge\frac\epsilon2\binom{n-1}2-C$, so IIL3 alone gives a quadratic third layer and [[S33281]] (PROVED in the referee file, one line).
- By monotonicity in $n$ ([[S0314]]), IIL3 lies between $\chi(D^n_3)\ge\epsilon n\chi(D^{n-1}_2)$ (which implies it) and $\chi(D^n_3)\ge\epsilon\lfloor\frac n2\rfloor\chi(D^{\lceil n/2\rceil}_2)-C$ (which it implies): the multiplicative law with $\alpha=1$ of the line-15 Lemma 1.7, up to the argument of the second layer.

A linear third layer violates it, as it violates IL3. The fourth-layer analog (replace 3, 2 by 4, 3) gives, with IIL3, $\chi(D^n_4)=\Omega(n^3)$ as in S33297.

## Evidence

`attacks/round52-first-rungs/25-referee-15.md`, Section 1.8 (item on IL3).

## History

- 2026-11-21 created in round 52 by referee line 25 (fix card for line 15).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.

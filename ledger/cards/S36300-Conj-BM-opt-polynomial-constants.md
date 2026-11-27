---
id: S36300
aliases: [S36300]
kind: conjecture
title: BM for optimal decompositions with polynomial constants - an optimal decomposition of W_a (x) W_b with a term of dimension above C (r+1)^A K^(1 - delta) has a signed Pauli of X-weight at least 3 fixing r + 2 of its terms
status: stated
priority: parked
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S36094, S36095, S36301, S1125, S35824, S35970, S36092]
proofs: []
referees: []
superseded_by:
tags: [cancellation, alignment, multiplicity, optimal-decomposition, second-layer, open]
lean:
statement_sha: 10b3c7faeca62862
---

## Statement

There are $\delta>0$, $C>0$ and $A\ge0$ such that the following holds for all integers $a,b\ge1$ and $r\ge0$. Let $K=\chi(W_a\otimes W_b)$ and let $\sum_{u\in T}c_uu=W_a\otimes W_b$ with $T$ a set of $K$ stabilizer states. If some $u\in T$ has support of dimension $>C(r+1)^AK^{1-\delta}$, then some Hermitian Pauli operator whose $X$-part has Hamming weight at least $3$ fixes at least $r+2$ elements of $T$.

## Description

The form of BM$_{\rm opt}$ ([[S36094]]) with constants $C_r=C(r+1)^A$ polynomial in $r$; it implies S36094. It is what the second part of [[S36095]] actually assumes: S36094 alone (arbitrary $C_r$) gives only $\chi(D^n_2)/n\to\infty$, while this card gives the milestone [[S1125]] through the reduction [[S36301]]. Created by the round-54 referee of line 10 (file 16) to repair the ledger edge S36094 $\to$ S1125, which is not proved.

Calibration (as for S36094, referee file 16, Section 1.6): at $r=0$ the conclusion is the corollary of [[S35822]] (a term without R5 partner has dimension $O(\sqrt{K\log K})$), so it holds there for $\delta<\frac12$ and $C$ large; for $a\le2$ it is vacuous (optimal decompositions of $W_1\otimes W_b$, $W_2\otimes W_b$ restrict to optimal decompositions of $W_b$, whose terms have dimension $O(\sqrt{b\log b})$ by [[S33801]] at $k=1$ and S35822). Without optimality the analogous statement is false at the shape $(1,b)$ (pair decomposition plus a padding triple, route file 10, Section 1.5(a)); local forms are refuted by [[S35970]] and [[S36090]]. Not a restatement of S1125 or [[S0338]] as far as known: it constrains optimal decompositions at every shape, including $a$ fixed and $b\to\infty$.

## Evidence

`attacks/round54-second-layer/16-referee-10.md`, Section 1.6 (gap 2 of S36095 and the corrected reduction); `attacks/round54-second-layer/10-bounded-multiplicity.md`, Sections 1.5 and 2.

## History

- 2026-11-22 proposed in round 54 by the referee of line 10 (file 16).
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.

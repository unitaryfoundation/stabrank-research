---
id: S36094
aliases: [S36094]
kind: conjecture
title: BM for optimal decompositions - an optimal decomposition of W_a (x) W_b with a term of dimension above C_r K^(1 - delta) has a signed Pauli of X-weight at least 3 fixing r + 2 of its terms
status: stated
priority: parked
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S35824, S35970, S36095, S36090, S36091, S36092, S35825, S1125, S33801]
proofs: []
referees: []
superseded_by:
tags: [cancellation, alignment, multiplicity, optimal-decomposition, second-layer, open]
lean:
statement_sha: 7dadf0711f95c57e
---

## Statement

There are $\delta>0$ and constants $C_r$ ($r=0,1,2,\dots$) such that the following holds for all $a,b\ge1$ and all $r\ge0$. Let $K=\chi(W_a\otimes W_b)$ and let $\sum_{u\in T}c_uu=W_a\otimes W_b$ with $T$ a set of $K$ stabilizer states. If some $u\in T$ has support of dimension $>C_rK^{1-\delta}$, then some Hermitian Pauli operator whose $X$-part has Hamming weight at least $3$ fixes at least $r+2$ elements of $T$.

## Description

The form of BM ([[S35824]], refuted by [[S35970]] and, with two terms, [[S36090]]) that survives the counterexamples: they are local splittings (carving, cuts, lifted padding), and padding-type additions are excluded by optimality. It is exactly what the induction of [[S35825]] uses, since that induction takes a fresh optimal decomposition at each level; the reduction is [[S36095]]. Calibration. (1) Without optimality it is false at the shape $(1,b)$ for $r\ge2$ (pair decomposition of $W_b$ plus a padding triple of a full-dimensional state). (2) At layer 1 it is vacuous and true: optimal decompositions of $W_m$ share no Pauli of $X$-weight $\ge2$ ([[S33801]]), so all terms have dimension $O(\sqrt{m\log m})$ by [[S35822]]. (3) Low multiplicity with several strongly aligned partners forces partners larger than the term ([[S36091]]); for a term of maximal dimension whose faces in one block are each cancelled by a single partner, a block-directed Pauli fixes three terms ([[S36092]]); what is open is faces cancelled by combinations of weakly aligned pieces and the middle class of [[S36093]].

Not a restatement of [[S1125]] or [[S0338]]: it constrains optimal decompositions at every shape, including $a$ fixed and $b\to\infty$, where no known lower bound on $\chi(W_a\otimes W_b)$ excludes terms of dimension $\approx b>C_rK^{1-\delta}$; neither milestone is known to imply it. Caveat: a bound $\chi(W_a\otimes W_b)\ge((a+b)/C_r)^{1/(1-\delta)}$ on the near-balanced shapes would make it vacuous there.

## Evidence

`attacks/round54-second-layer/10-bounded-multiplicity.md`, Section 1.5 (a)-(c) and Section 2.

## History

- 2026-11-22 created in round 54 by line 10.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.

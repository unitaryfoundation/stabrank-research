---
id: S34135
aliases: [S34135]
kind: question
title: Q (SC) - do optimal decompositions of D^n_3 cover a positive fraction of triples by terms meeting the layer in at most n^(2-eps) points?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S34131, S34132, S34134, S34136, S34137, S0351, S0312]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, open, lower-bound]
lean:
statement_sha: b697d47a7ae61658
---

## Statement

Do there exist $\varepsilon>0$, $\theta>0$ and $n_0$ such that for every $n\ge n_0$ and every optimal decomposition $\delta_{n,3}=\sum_jc_js_j$ with supports $A_j$, at least $\theta\binom n3$ strings $x$ of weight $3$ lie in some $A_j$ with $|A_j\cap\{|y|=3\}|\le n^{2-\varepsilon}$?

## Description

A positive answer gives $\chi(D^n_3)\ge\frac\theta7n^{1+\varepsilon}$ ([[S34137]]). Read through [[S34131]]: a term covering more than $n^{2-\varepsilon}$ triples carries at least $n^{2-\varepsilon}/32-1$ points of $E_n$ (weights $7,11,\dots$) on every triple face it covers. By [[S34132]] those are the only junk points whose cancellation has lower-bound power. So SC asks whether such essential junk can be cancelled exactly on all but a vanishing fraction of the triple faces. The known constructions ([[S0312]] tiles, bounded support) satisfy SC with $\theta=1$. The Hamming-half configurations that defeat counting arguments violate it. A positive answer is therefore the statement that this obstruction does not lift to an exact decomposition. Per-face reasoning cannot settle it ([[S34134]]).

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, C6 and section 2.

## History

- 2026-11-22 created in round 52 by line 47.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.

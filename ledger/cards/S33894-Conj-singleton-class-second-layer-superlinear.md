---
id: S33894
aliases: [S33894]
kind: conjecture
title: HW_2 - decompositions of D^n_2 by stabilizer states without directions of weight at most 2 need n + f(n) terms with f unbounded (weak) or n^(1+eps) terms (strong)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33892]
assumes: []
concludes: []
related: [S33565, S33893, S33895, S33563, S33710]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, restricted-class, open]
lean:
statement_sha: a83cf58ad7e92089
---

## Statement

With $h_2(n)$ as in [[S33892]]: (weak) $h_2(n)-n\to\infty$; (strong) there is $\epsilon>0$ with $h_2(n)\ge n^{1+\epsilon}$ for all large $n$.

## Description

The layer-2 form of HW ([[S33565]]), and the smaller statement: by [[S33892]](1) the weak form gives $h_3(n)-n\to\infty$ and the strong form gives HW ([[S33895]]). A class term covers a matching of pairs, and its hull is the set of odd sums of those pairs; for a unit term whose pairs are singly covered, its weighted amplitude on the hull is $(-1)^{e_G(y)}$ for a graph $G$ on the matched pairs. Proved: $h_2(n)\ge n+[n\text{ odd}]$ for $n\ge8$ ([[S33893]]). The counting barrier holds here too (matching cosets, a $1$-factorisation by $n-1$ class terms meeting every slice), so a proof must charge junk. No class decomposition with $o(n^2)$ terms is known to me (basis states give $\binom n2$; junk-free class terms cover at most $2$ pairs).

## Evidence

`attacks/round52-first-rungs/42-junk-charge-third-layer.md`, Sections 1.3, 1.4 and 2.

## History

- 2026-11-22 created in round 52 by line 42.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.

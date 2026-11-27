---
id: S0727
aliases: [S0727]
kind: question
title: is e_min(1_{Lambda_k}) <= 2 for every layer, and is it ever 1
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100]
related: [S0112, S0181, S0346, S0720, S0721, S0722, S0723, S0724, S0725, S0726]
proofs: []
referees: []
superseded_by:
tags: [Dicke, 2-adic, exchange, question]
lean:
statement_sha: 6af4a113da068ecd
---

## Statement

Is $e^{\min}(\mathbf 1_{\Lambda_k})\le2$ for all $n\ge1$ and $1\le k\le n$? Is $e^{\min}(\mathbf 1_{\Lambda_k})\in\{0,2\}$ for all $(n,k)$?

## Description

At every cell where $\chi(D^n_k)$ is known exactly ($n\le8$) the value is $0$ ($k=1$ and $(4,2)$) or $2$ (the other six cells), [[S0720]] to [[S0725]]. Every known witness span through $n=10$ has $a_{\max}\le2$ ([[S0726]]). A positive answer would be far stronger than [[S0112]]. The data cannot see the regime $T\le n^{1-2/k}$ of route 01, where $n^{1-2/k}<3.2$ for $n\le10$, $k\le4$. The open cases closest at hand are: $(7,2)$, where $e^{\min}\ge2$ if $\chi=5$ ([[S0346]]) and $\le2$ if $\chi=6$; and the second exponent-$2$ divisor of the $(10,2)$ witness, which is not carried by a same-flat pair.

## Evidence

`attacks/round29-depth/06-layer-depth.md` Question 8.4.

## History

- 2026-10-10 created in round 29 by route 06.
- 2026-10-10 round 29 route 08 (referee route 21): [[S0763]](c) shows that a span with a real lattice-maximal basis has only even nonzero exponents, so the value $1$ needs a rank-attaining span with no real lattice-maximal basis; every known layer span is real. At $(7,2)$ a rank-$5$ decomposition would have depth $\ge3$ ([[S1180]], [[S1181]]), the first layer cell with exchange depth above $2$.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.

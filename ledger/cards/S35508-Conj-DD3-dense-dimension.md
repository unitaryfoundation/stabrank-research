---
id: S35508
aliases: [S35508]
kind: conjecture
title: DD3 - dense weight-3 vectors have near-optimal decompositions of root-mean-square dimension at most m^(1-theta), m the number of vertices
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001]
assumes: []
concludes: []
related: [S35231, S35232, S35509, S35506, S35500, S34739]
proofs: []
referees: []
superseded_by:
tags: [third-layer, support-rank, dimension, normal-form, open]
lean:
statement_sha: 8d7ed0f1ff82acef
---

## Statement

There are $\eta>0$, $\theta\in(\frac\eta2,\frac12]$, $C\ge1$ and $m_0$ such that every nonzero $g\in\mathbb C^{2^n}$ (any $n$) supported on $\{x:|x|=3\}$, whose support hypergraph $H=\{\mathrm{supp}\,x:g(x)\ne0\}$ has $m\ge m_0$ vertices and $|H|\ge m^{3-\eta}$ edges, has a finite set $T$ of stabilizer states with $g\in\operatorname{span}T$, $|T|\le C\chi(g)$ and $\sum_{s\in T}(\dim\mathrm{supp}\,s)^2\le C|T|m^{2-2\theta}$.

## Description

Support-form companion of [[S35506]], for the dense law DL$_3$ ([[S35231]]). By [[S35509]] it gives DL$_3$ with $\epsilon=2\theta-\eta$, hence PG$(\beta)$ for some $\beta<3$ ([[S35232]], [[S34739]]). The restriction to dense vectors is what keeps it off layer 2: the version for all weight-3 vectors, applied to $g\otimes|1\rangle$, would give PG$_2$ and [[S1125]] (route file 1.7 item 3); $g\otimes|1\rangle$ is not dense, and the dense embedding $g\otimes W_m$ of a dense weight-2 vector carries DD$_3$ to layer 2 only when $2\theta-\eta>1$, excluded by $\theta\le\frac12$.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Section 1.7.

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
